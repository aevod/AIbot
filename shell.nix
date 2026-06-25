{ pkgs ? import <nixpkgs> {} }:

let
	py = pkgs.python314.withPackages (ps: with ps; [
		pytelegrambotapi
		python-dotenv
		google-genai
		requests
	]);
in
	pkgs.mkShell {
		packages = [ py ];
	}
