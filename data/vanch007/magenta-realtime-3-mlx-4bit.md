# vanch007/magenta-realtime-3-mlx-4bit

## Resumen

`vanch007/magenta-realtime-3-mlx-4bit` es una exportación cuantizada a 4 bits en formato MLX del modelo de generación musical en tiempo real Magenta RealTime 3 de Google DeepMind (`google/magenta-realtime-3`, 2,3B parámetros). El paquete incluye un grafo MLX pre-exportado (`mrt3_base_q4_probe.mlxfn`, 1,69 GB) y los tensores de estado persistente necesarios para la inferencia en streaming, pensado específicamente para Macs con Apple Silicon.

El problema que resuelve es de despliegue: cargar los pesos originales en FP32 (`checkpoints/mrt3_base.safetensors`, 9,47 GB) provoca un pico de inicialización de 19,33 GB en MLX y cerca de 20 GB de RSS, lo que causa OOM o swap severo en máquinas de 16 GB. Esta exportación reduce el peso en disco a 1,69 GB y el pico de GPU MLX a 1,79–1,92 GiB, manteniendo la salida estéreo a 48 kHz gracias a conservar en `float32` las 168 capas `Conv2D`/`Conv2DTranspose` de SpectroStream (52,46M parámetros, 209,85 MB).

Es relevante porque habilita generación musical audio-to-audio en tiempo real (RTF 0,638, 34,28 ms hasta el primer audio, 40,3 pasos/s) en equipos de consumo con memoria unificada de 16–24 GB, algo inviable con los pesos sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Depthformer (transformer) para el modelo generativo + SpectroStream (codec neuronal con Conv2D/Conv2DTranspose) para la decodificación de audio |
| Parametros totales | 2.307B en el Depthformer + 52,46M en SpectroStream (modelo base de 2,3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en el Depthformer; SpectroStream en float32; versión oficial alternativa en 8 bits (`mrt3_base.mlxfn`, 2,69 GB) |
| Idiomas soportados | no disponible (modelo musical instrumental; no canta letras léxicas) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.mlxfn` (grafo MLX pre-exportado) + `.safetensors` (estado de streaming, 23,08 MB); pesos originales en `.safetensors` |
| Tamano del repositorio | 1,7 GB |
| Tarea (pipeline) | audio-to-audio |
| Libreria | magenta-realtime-3 |
| Modelo base | google/magenta-realtime-3 |

## Arquitectura y entrenamiento

El componente generativo es un Depthformer de 2.307B parámetros cuantizado a 4 bits, que opera en streaming a 25 Hz con un control de puerta de 40 ms. La salida de audio la produce SpectroStream, un codec neuronal con 168 capas convolucionales (`Conv2D`/`Conv2DTranspose`) y 52,46M parámetros; la cuantización deliberadamente deja estas capas convolucionales en `float32` porque una cuantización de las mismas degrada la paridad de la forma de onda estéreo a 48 kHz.

El paquete incluye los tensores de estado persistente para la generación continua (`mrt3_base_q4_probe_state.safetensors`) y un fichero de auditoría de cuantización y telemetría de tiempos (`mrt3_quant_and_cpp_probe.json`). La inferencia requiere los recursos auxiliares del repositorio oficial de Magenta RealTime (`musiccoca` + `spectrostream`). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación musical instrumental en streaming a modo audio-to-audio, con guía opcional mediante contexto `musiccoca`.
- Generación de acompañamiento instrumental compuesto por las pistas `bass`, `drums` y `other`.
- Salida de audio estéreo a 48 kHz preservada en formato de onda de alta fidelidad (paridad de forma de onda respecto al modelo original).
- Streaming en tiempo real con puerta de control de 40 ms a 25 Hz (RTF de 0,638 medido sobre Apple M3 Max).
- Ejecución nativa en Apple Silicon vía MLX, con ruta de inferencia en C++ (y binding en Python).
- No canta letras léxicas ni genera voz con contenido lingüístico.
- No consta soporte de tool calling, agentes, razonamiento multi-paso, visión ni modo de razonamiento explícito.

## Casos de uso

- **Pistas de acompañamiento para producción musical**: el modelo genera `bass`, `drums` y `other` en streaming a 48 kHz estéreo, lo que permite usarlo como motor de ideas en una sesión de DAW con salida de ganancia conservadora (LUFS nativos entre -24,7 y -16,0).
- **Generación audio-to-audio guiada en tiempo real**: a partir de un audio de entrada y contexto `musiccoca`, el modelo continúa o transforma material existente con latencia de primer audio de 34,28 ms, adecuado para aplicaciones interactivas de performance.
- **Prototipado musical en portátiles Apple Silicon**: con un pico de GPU MLX de 1,79–1,92 GiB y RSS de 3,03–3,12 GiB, es desplegable en Macs de 16 GB sin recurrir a swap (0 bytes de swap-out en las 16 ejecuciones medidas).
- **Aplicaciones de música en directo sobre macOS**: el streaming nativo a 25 Hz con gate de 40 ms y 40,3 pasos/s en C++ permiten bucles de audio interactivos dentro de aplicaciones de escritorio y plugins.
- **Integración en pipelines de audio offline con MLX**: al exponer un `.mlxfn` autocontenido y el estado de streaming como safetensors, puede cargarse en scripts de procesado por lotes sin la inicialización de 19 GB que requiere el safetensors FP32.
- **Investigación en codecs neuronales cuantizados**: el repositorio sirve como referencia reproducible para estudiar cuantización híbrida (4 bits en transformer, FP32 en convolucionales) con auditoría de capas y telemetría de tiempos incluida.
- **Benchmarking de inferencia en Apple Silicon**: el proyecto asociado (`vanch007/magenta-rt3-mlx`) incluye un benchmark completo YuE2-MLX que permite comparar variantes de conducción (Python y C++).

## Benchmarks y rendimiento

La información disponible incluye telemetría de inferencia, no benchmarks académicos de calidad de audio. Se muestra a continuación la tabla comparativa de rutas de ejecución medida en Apple M3 Max 128 GiB con macOS 27.3.

| Ruta de ejecución | Tamano en disco | RSS pico (Python) | Pico GPU MLX | Footprint C++ | Velocidad (gate 40 ms, 25 Hz) |
|---|---:|---:|---:|---:|---|
| `mrt3_base.safetensors` FP32 directo | 9,47 GB | 19,98 GB | 19,33 GB | no disponible | 46,89–75,44 ms/paso |
| `mrt3_base.mlxfn` oficial 8 bits | 2,69 GB | 3,93–4,12 GiB | 2,72–2,92 GiB | 3,20 GB | 27,96–29,93 ms P50 (35,9 pasos/s C++) |
| **Repositorio actual `.mlxfn` 4 bits** | **1,69 GB** | **3,03–3,12 GiB** | **1,79–1,92 GiB** | **2,21 GB** | **24,85 ms P50** (RTF 0,638; 34,28 ms TTFA; 40,3 pasos/s C++) |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM/memoria unificada**: pico de GPU MLX de 1,79–1,92 GiB y RSS de 3,03–3,12 GiB con el `.mlxfn` de 4 bits; el fichero en disco ocupa 1,69 GB.
- **Footprint del proceso C++**: 2,21 GB con la ruta 4 bits, frente a los 3,20 GB de la ruta 8 bits.
- **Compatibilidad con consumer GPU**: diseñado explícitamente para Apple Silicon; cabe sin problemas en Macs de 16–24 GB de memoria unificada. Con la carga directa de pesos FP32 (pico de 19,33 GB) no es viable en equipos de 16 GB.
- **GPU probadas**: todas las mediciones se realizaron en Apple M3 Max de 128 GiB; no se documentan pruebas en otras GPUs.
- **Opciones de despliegue**: grafo MLX (`.mlxfn`) cargado por el proyecto `vanch007/magenta-rt3-mlx` en C++ o Python; no consta soporte de vLLM, llama.cpp, Ollama ni TGI (no son formatos GGUF ni safetensors de transformer estándar).
- **Latencia y rendimiento medidos (M3 Max, 4 bits)**: 24,85 ms P50 por paso, 34,28 ms de tiempo hasta el primer audio, RTF de 0,638 en streaming con gate de 40 ms y 40,3 pasos/s en la ruta C++.

## Comparativa con modelos similares

| Variante | Tamano en disco | Pico GPU MLX | RSS Python | Velocidad P50 | Licencia |
|---|---:|---:|---:|---:|---:|
| Magenta RT3 FP32 (`mrt3_base.safetensors`) | 9,47 GB | 19,33 GB | 19,98 GB | 46,89–75,44 ms/paso | CC-BY-4.0 |
| Magenta RT3 MLX 8 bits oficial | 2,69 GB | 2,72–2,92 GiB | 3,93–4,12 GiB | 27,96–29,93 ms | CC-BY-4.0 |
| **Este repositorio, MLX 4 bits** | **1,69 GB** | **1,79–1,92 GiB** | **3,03–3,12 GiB** | **24,85 ms** | **CC-BY-4.0** |
| Otras alternativas de generación musical audio-to-audio | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Contenido vocal**: MRT3 genera acompañamiento instrumental (`bass`, `drums`, `other`) y no canta letras léxicas, por lo que no es adecuado para tareas de voz cantada.
- **Nivel de salida conservador**: la ganancia nativa es de 0,5x, con niveles de -24,7 a -16,0 LUFS; requiere normalización posterior.
- **Transitorios sin limitador**: se han observado picos de +0,2 a +0,8 dBTP en baterías y mezclas completas, por lo que es recomendable añadir un limitador de pico real en la cadena de DAW.
- **Paridad de onda dependiente del codec**: dejar las capas convolucionales de SpectroStream en `float32` es condición necesaria para preservar la salida a 48 kHz estéreo; recuantizarlas degradaría la calidad.
- **Dependencias externas**: el uso requiere los recursos `musiccoca` y `spectrostream` del repositorio oficial, además de colocar los ficheros en `$MAGENTA_HOME/models/mrt3_base_q4_probe/` y de aplicar los parches del fork `vanch007/magenta-rt3-mlx` para la decodificación `.mp3`/`.m4a`/WAV de 24 bits y el enrutado `--use-a2a`.
- **Sesgos y riesgo de artefactos**: no se documentan sesgos lingüísticos ni de otro tipo; al ser un modelo generativo de audio existe riesgo de artefactos y de desviación respecto al estilo deseado.
- **Licencia**: CC-BY-4.0 con atribución obligatoria a Google DeepMind (Copyright 2026 Google LLC); el código upstream de `magenta/magenta-realtime` es Apache 2.0.
- **Adopción**: el repositorio no registra descargas ni likes en el momento de la consulta (0 y 0) y es una adaptación de terceros, no un artefacto oficial de Google.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vanch007/magenta-realtime-3-mlx-4bit
- Modelo base: https://huggingface.co/google/magenta-realtime-3
- Código adaptado y benchmark YuE2-MLX: https://github.com/vanch007/magenta-rt3-mlx
- Código upstream: https://github.com/magenta/magenta-realtime
- Perfil del autor en Hugging Face: https://huggingface.co/vanch007
- Perfil del autor en X: https://x.com/vanchYe
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/legalcode
