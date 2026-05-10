{ pkgs ? import <nixpkgs> {} }:

let
	py = pkgs.python314.withPackages (ps: with ps; [
		pytelegrambotapi
		python-dotenv
		requests
	]);
in
	pkgs.mkShell {
		packages = [ py ];
	}
