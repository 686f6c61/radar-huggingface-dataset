# saostad/avaznevis

## Resumen

AvazNevis (آوازنویس, version 4.12) es un sistema de transcripcion automatica de voz cantada en persian (farsi), desarrollado por Saeid Ostad. No es un modelo unico, sino un pipeline que combina dos reconocedores upstream congelados (Givia y Taraneh) con tres componentes entrenados propios: modelos acusticos, de espaciado y de seleccion de palabras. Su objetivo es transcribir letras de canciones persas a partir de una pista vocal aislada, con correccion opcional contra una hoja de letras proporcionada por el usuario.

El sistema esta disenado para karaoke y transcripcion de letras, no para voz hablada generica. Segun el informe tecnico del autor, sobre 56 canciones completas reduce el WER medio del 25,91% al 15,60% (un 39,8% de reduccion relativa) cuando solo se dispone de la pista vocal, y del 11,51% al 8,31% (27,8%) cuando se dispone de coincidencias automaticas de letras almacenadas. El proyecto se publica como codigo Python con pesos aprendidos en el repositorio de Hugging Face, sin redistribuir los checkpoints upstream.

Es relevante como ejemplo de sistema especializado de ASR para canto en un idioma de bajos recursos como el persa, con un enfoque de evaluacion por canciones completas en lugar de clips cortos, y con documentacion de reproducibilidad y limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline hibrido: dos reconocedores ASR congelados (Givia y Taraneh) mas tres modelos aprendidos (acustico, de espaciado y de seleccion de palabras) |
| Parametros totales | No disponible (no se publican cifras de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa canciones completas, sin limite de tokens documentado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Persa (fa) |
| Licencia | MIT para el software; sin concesion separada para el informe ni para los parametros aprendidos; los checkpoints upstream tienen sus propias condiciones |
| Formato de pesos | Artefactos propios del pipeline; los checkpoints upstream se descargan por separado (formato no detallado) |

## Arquitectura y entrenamiento

AvazNevis no entrena un modelo de lenguaje grande, sino que orquesta varios componentes. Los reconocedores upstream (Givia v6 y Taraneh) permanecen congelados y actuan como transcripcion base. Sobre sus salidas se aplican tres modelos entrenados: uno acustico, uno de espaciado y uno de seleccion de palabras, que refinan la segmentacion y la eleccion de terminos. El pipeline admite dos modos: transcripcion pura desde la pista vocal, o transcripcion asistida con una hoja de letras en texto UTF-8 que se usa como correccion opcional.

El entrenamiento se realizo sobre material privado no redistribuido (audio, voces, letras, subtitulos, listas de pistas, transcripciones por grabacion y caracteristicas). El autor documento un experimento separado con LoRA sobre 15,16 horas que redujo errores de caracteres en pasajes cortos pero los aumento en pistas completas, por lo que ese adaptador no se incluye en la version liberada. El informe tecnico incluye referencias y una declaracion de asistencia de IA, y no ha sido revisado por pares. La plataforma de investigacion fue Apple Silicon MPS; CPU y CUDA no estan validados.

## Capacidades

- Transcripcion de voz cantada en persa (farsi) a partir de una pista vocal aislada en WAV mono a 16 kHz.
- Correccion opcional contra una hoja de letras proporcionada por el usuario (modo asistido).
- Salida con marcas de tiempo por palabra en segundos, apta para karaoke y subtitulado.
- Identificacion en la salida del modelo usado y de si se emplearon letras.
- Ejecucion local y offline una vez cacheados los cuatro checkpoints upstream (con `HF_HUB_OFFLINE=1`).
- No separa la mezcla musical ni busca letras en la web: requiere la pista vocal ya aislada.
- No cubre persa hablado: el entrenamiento y la evaluacion se centran en canto.

## Casos de uso

- Generacion de karaoke sincronizado: el pipeline produce tiempos por palabra en segundos, lo que permite construir pistas de karaoke a partir de la vocal aislada de una cancion persa.
- Subtitulado de videoclips musicales: la salida con marcas temporales por palabra sirve para generar subtitulos en persa de videos musicales.
- Transcripcion de archivos de artistas persas: util para sellos o archivos musicales que quieran digitalizar letras de catalogo con pista vocal disponible.
- Correccion asistida con letra conocida: cuando se dispone de la letra en texto, el modo `--lyrics` reduce el WER (8,31% frente a 15,60% en la evaluacion del autor), lo que ayuda en catalogos con letras documentadas.
- Investigacion en ASR de canto para idiomas de bajos recursos: el codigo de investigacion y el formato de datos permiten replicar experimentos y comparar variantes sobre persa.
- Evaluacion comparativa de modelos: los comandos `--raw givia` y `--raw v412` generan JSON por grabacion para comparar el sistema base frente al candidato sobre audio propio.
- Integracion en herramientas de analisis musical: la salida estructurada en JSON permite alimentar visores de letras o analisis de repeticiones y silencios.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 56 canciones completas (cada cancion con el mismo peso; menor es mejor):

| Entrada disponible | Original | V4.12 | Reduccion relativa de WER | Canciones mejoradas / empatadas / peores |
|---|---:|---:|---:|---:|
| Solo voces | 25,91% | 15,60% | 39,8% | 56 / 0 / 0 |
| Voces y coincidencias automaticas de letras almacenadas | 11,51% | 8,31% | 27,8% | 43 / 5 / 8 |

El autor advierte que se trata de un estudio exploratorio: las 56 canciones incluyen 38 de desarrollo evaluadas con folds por artista y 18 comprobaciones examinadas repetidamente; las referencias son borradores de escucha generados por IA sin verificacion humana independiente; la comparacion de audio usa Givia v6 en bruto como linea base; y no se prueba busqueda en vivo. Los resultados no establecen precision en bibliotecas nuevas ni en persa hablado. El experimento LoRA de 15,16 horas redujo errores de caracteres en pasajes cortos y los aumento en pistas completas, y no se incluye en la version liberada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El pipeline descarga varios gigabytes de checkpoints upstream en la primera ejecucion, pero no se publican cifras de memoria.
- GPU recomendadas: no disponible. La plataforma de investigacion fue Apple Silicon MPS.
- CPU y CUDA: no validados segun la documentacion del autor.
- Cabe en GPU de consumo: no confirmado; al ejecutarse en Apple Silicon MPS, es plausible en equipos con memoria unificada suficiente, pero no hay datos publicados.
- Opciones de despliegue: ejecucion local con Python 3.12 y el paquete `persian_karaoke`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la informacion disponible. El unico punto de comparacion documentado es el sistema base Givia v6 en bruto, frente al cual V4.12 reduce el WER del 25,91% al 15,60% en modo solo voces y del 11,51% al 8,31% en modo asistido. No hay datos sobre alternativas de ASR para canto en persa.

## Limitaciones y advertencias

- Estudio exploratorio: 56 canciones, referencias generadas por IA sin verificacion humana independiente y sin prueba en bibliotecas nuevas.
- No valido para persa hablado; solo canto.
- No separa la mezcla musical ni busca letras en la web; requiere pista vocal aislada en WAV mono a 16 kHz.
- La alineacion puede ser aproximada; el autor recomienda revisar palabras inciertas, introducciones silenciosas, repeticiones, nombres, pausas largas y finales.
- CPU y CUDA no estan validados; solo Apple Silicon MPS fue la plataforma de investigacion.
- Licencia: MIT cubre el software, pero no hay concesion separada para el informe ni para los parametros aprendidos; los cuatro checkpoints upstream tienen condiciones propias que deben revisarse antes de usar.
- El material de entrenamiento y evaluacion es privado y no se redistribuye, lo que limita la reproduccion exacta.
- El informe tecnico no ha sido revisado por pares e incluye una declaracion de asistencia de IA.
- El repositorio de Hugging Face figura con 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo es de 0,0 GB, lo que sugiere que el paquete se distribuye principalmente via GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/saostad/avaznevis
- GitHub del proyecto: https://github.com/saostad/persian-karaoke-asr
- Release v4.12: https://github.com/saostad/persian-karaoke-asr/releases/tag/v4.12
- Perfil del autor: https://github.com/saostad
