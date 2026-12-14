# optimatechlabs/ternzip-9b

## Resumen

Ternzip 9B es un archivo de compresion sin perdidas (lossless) que empaqueta el modelo cuantizado Ternary Bonsai 2 9B de Prism ML, un transformer de 9.000 millones de parametros en precision ternaria (1,58 bits) derivado de la familia Qwen 3.5. Lo desarrolla Optimatech Labs LLC y no es un modelo nuevo: es un contenedor propietario (formato `.trits`) junto con un cargador que reconstruye bit a bit el GGUF original `Ternary-Bonsai-2-9B-PTQ1_0.gguf` de 1.997.486.976 bytes, incluidos los 427 tensores, los bits de escala, el tokenizador, los metadatos y el relleno.

El archivo ocupa 1.834.157.871 bytes, un 8,18 % menos que el GGUF denso de Prism (163.329.105 bytes ahorrados), y se restaura con un unico comando. El interes practico esta en el cargador para Apple Silicon: la version v0.3.1 reduce el arranque en caliente de 17,51 s a 11,27 s y el pico de memoria del proceso de 5,372 GB a 2,876 GB, con una velocidad de generacion de 58,83 tokens/s en modo de espera y 61,08 tokens/s con `--fast`, siempre con salidas identicas a la referencia de Prism.

La relevancia ahora es de nicho pero concreta: permite ejecutar un modelo de 9B en un presupuesto de 2 GB de memoria en Macs con Apple Silicon y Metal, algo que los GGUF convencionales no consiguen sin sacrificar exactitud. No obstante, el proyecto tiene 0 descargas y 0 likes en Hugging Face, no esta auditado por terceros y el CLI de macOS no lleva notarizacion de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen 3.5 segun tags), cuantizacion ternaria 1,58 bits (PTQ1_0) |
| Parametros totales | 9B (segun nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria 1,58 bits (PTQ1_0); el paquete es lossless sobre esa cuantizacion |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.trits`; restaurable a GGUF (`Ternary-Bonsai-2-9B-PTQ1_0.gguf`) |

Datos adicionales del paquete: tamano del repo 1,8 GB; archivo `ternzip-9b.trits` de 1.834.157.871 bytes; SHA-256 del archivo `47f52b0d8e0ec4d38f61d61e7100ec3b17fec6dbe2fe58a7904fa4a57c07a66b`; SHA-256 del GGUF restaurado `3561df7ac7d26a71ffa991ac2db740b10841c3a350aa2676ccd3ff5d428b4e8b`; CLI precompilado para macOS arm64 de 29,61 MB.

## Arquitectura y entrenamiento

El modelo subyacente es Ternary Bonsai 2 9B, un transformer denso de 9B parametros con pesos ternarios (valores en {-1, 0, +1} con factores de escala) que reducen el peso en disco a unos 2 GB frente a los ~18 GB de un modelo de 9B en FP16. Los tags indican que deriva de Qwen 3.5 y que fue cuantizado por Prism ML mediante PTQ (post-training quantization) al formato PTQ1_0. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card de Prism, no a este repositorio.

La innovacion de Ternzip no esta en el modelo sino en el empaquetado y el cargador. El formato `.trits` aplica compresion sin perdidas sobre el GGUF ternario y el loader descomprime por bloques acotados directamente en los buffers finales de Metal, evitando materializar el GGUF completo en memoria. El resultado es una reduccion del 46,5 % en el pico de memoria de arranque y un 35,6 % menos de tiempo de arranque en caliente. El modo `--fast` usa aproximadamente un nucleo completo de CPU durante la generacion (98,9 %) frente al 7,9 % del modo de espera por defecto, a cambio de 2,25 tokens/s adicionales.

## Capacidades

- Generacion de texto en ingles: las pruebas del autor usan ocho prompts en ingles y 256 tokens por chat.
- Razonamiento y generacion de codigo: heredados del modelo base Qwen 3.5, aunque no hay evaluaciones publicadas en este repositorio.
- Salida determinista verificable: cada ID generado, token siguiente y decision de parada coincide con la referencia de Prism Q2_0 (24/24 chats).
- Ejecucion local en Apple Silicon con Metal, sin conexion a red una vez descargados el CLI y el archivo.
- Restauracion exacta a GGUF: reconstruye los 427 tensores, bits de escala, tokenizador, metadatos y relleno, verificable contra el SHA-256 publicado por Prism.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito; no disponible.

## Casos de uso

- Ejecucion local de un 9B en Macs con poco margen de memoria: el paquete cabe en un presupuesto de 2 GB para pesos, embeddings, cache y reserva del decodificador (1.999.911.846 bytes medidos, con 88.154 bytes libres), lo que permite cargar el modelo en equipos donde un GGUF de 2 GB mas el overhead del runtime no cabria.
- Prototipado offline en Apple Silicon: el CLI precompilado de 29,61 MB incluye Python, los codecs y el backend Metal, y funciona sin red tras la descarga, adecuado para entornos air-gapped o de campo.
- Distribucion con ancho de banda limitado: el 8,18 % de ahorro (163 MB) reduce el coste de descarga y almacenamiento en espejos internos o despliegues masivos en flotas de Macs.
- Verificacion de integridad en pipelines de MLOps: la restauracion produce un GGUF con SHA-256 conocido, lo que permite comprobar la cadena de custodia del modelo antes de servirlo.
- Inferencia en modo bateria: el modo de espera por defecto consume el 7,9 % de un nucleo de CPU durante la generacion, frente al 98,9 % de `--fast`, util en portatiles sin conexion a corriente.
- Comparacion reproducible de cuantizaciones: al restaurar exactamente el PTQ1_0 de Prism, sirve como referencia para validar que otras herramientas de compresion o cuantizacion no alteran las salidas.
- Generacion de texto en ingles de uso general (resumenes, redaccion, chat) con 58-61 tokens/s en un M4 Pro de 48 GB, suficiente para uso interactivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos son de rendimiento del cargador y de velocidad de generacion, medidos por el autor en un M4 Pro de 48 GB con macOS 26.5:

| Metrica | v0.3.0 | v0.3.1 |
|---|---:|---:|
| Arranque en caliente (mediana) | 17,51 s | 11,27 s |
| Pico de memoria del proceso al arrancar | 5,372 GB | 2,876 GB |
| Tokens/s en modo espera | no disponible | 58,83 |
| Tokens/s con `--fast` | no disponible | 61,08 |
| Chats con 60+ tokens/s (espera) | no disponible | 6/24 |
| Chats con 60+ tokens/s (`--fast`) | no disponible | 23/24 |
| Coincidencia exacta con Prism | no disponible | 24/24 |

Comparativa de formatos en una sesion v0.3.0 con los mismos prompts:

| Formato | Tamano de descarga (bytes) | Tokens/s (mediana) |
|---|---:|---:|
| Prism PTQ1_0 | 1.997.486.976 | 50,42 |
| Prism PQ2_0 (por defecto en Mac) | 2.416.851.840 | 55,16 |
| Prism Q2_0 | 2.556.640.128 | 55,09 |
| Ternzip v0.3.0 | 1.834.157.871 | 60,12 |

En una comparacion anterior independiente, Ternzip v0.3.0 midio 59,33 tokens/s frente a 53,09 de Prism Q2_0.

## Requisitos de hardware

- Presupuesto de memoria del modelo: 2 GB para pesos, embeddings, cache y reserva del decodificador; medido 1.999.911.846 bytes, con 88.154 bytes de margen.
- Pico de memoria del proceso al arrancar: 2,876 GB en v0.3.1 (incluye otras asignaciones del proceso).
- GPU: requiere Apple Silicon con Metal para el chat directo. Probado en un unico M4 Pro de 48 GB con macOS 26.5.
- Macs de 8 GB: no probadas; la configuracion minima de RAM no esta establecida.
- GPU NVIDIA/AMD: no soportadas por el cargador de chat; la restauracion a GGUF si es independiente de plataforma y permitiria usar llama.cpp, Ollama o vLLM sobre el GGUF restaurado (no documentado por el autor).
- Espacio en disco: 2,00 GB adicionales para el GGUF restaurado, mas el archivo `.trits` de 1,83 GB.
- Rendimiento: 58,83 tokens/s en modo espera y 61,08 tokens/s con `--fast`; 23 de 24 chats superan 60 tokens/s en modo rapido.
- Toolchain para compilar desde fuente: CPython 3.14 y Rust estable.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano en disco | Contexto | Licencia | Notas |
|---|---|---|---|---|---|---|
| Ternzip 9B (este) | 9B | Ternaria 1,58 bits, lossless | 1,83 GB | No disponible | Apache 2.0 | Cargador solo Apple Silicon; 58-61 tokens/s en M4 Pro |
| Prism Ternary Bonsai 2 9B (PTQ1_0) | 9B | Ternaria 1,58 bits | 2,00 GB | No disponible | Apache 2.0 | Referencia original; 50,42 tokens/s en la misma sesion |
| Prism Ternary Bonsai 2 9B (PQ2_0) | 9B | Ternaria, empaquetado PQ2_0 | 2,42 GB | No disponible | Apache 2.0 | Formato por defecto en Mac; 55,16 tokens/s |
| Prism Ternary Bonsai 2 9B (Q2_0) | 9B | Q2_0 | 2,56 GB | No disponible | Apache 2.0 | 55,09 tokens/s |

No se dispone de comparativas con modelos de 9B en FP16 o INT4 (por ejemplo, variantes de Qwen a 9B) en la informacion proporcionada.

## Limitaciones y advertencias

- El proyecto tiene 0 descargas y 0 likes en Hugging Face y fue creado y actualizado en noviembre de 2026; no hay auditoria externa ni revision por pares de las afirmaciones de rendimiento.
- El chat directo solo funciona en Apple Silicon con Metal; no hay soporte documentado para CUDA, ROCm ni CPU generica.
- El CLI de macOS usa firma ad hoc y no esta notarizado por Apple; requiere desactivar la advertencia de desarrollador no identificado y verificar el SHA-256 antes de ejecutarlo.
- Las mediciones se hicieron en un unico M4 Pro de 48 GB; no se ha establecido la configuracion minima de RAM y los Macs de 8 GB no se han probado.
- La duracion de bateria en modo espera no se ha medido.
- El modelo base es ternario (1,58 bits), lo que implica una perdida de calidad frente a pesos FP16 no cuantificada en este repositorio; no hay benchmarks de calidad publicados.
- Los idiomas soportados no estan documentados; las pruebas del autor son solo en ingles.
- La longitud de contexto no esta documentada; el presupuesto de 2 GB no incluye el overhead de contextos largos.
- Riesgo de alucinacion y sesgos del modelo base Qwen 3.5: no evaluados en este repositorio.
- Licencia Apache 2.0 en el paquete, heredada del modelo base; conviene verificar las condiciones de la model card de Prism ML antes de uso comercial.
- El formato `.trits` es propietario: sin el cargador de Ternzip no se puede leer el archivo, lo que introduce dependencia de un unico proveedor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/optimatechlabs/ternzip-9b
- Archivo del modelo: https://huggingface.co/optimatechlabs/ternzip-9b/resolve/main/ternzip-9b.trits?download=true
- Checksums del archivo: https://huggingface.co/optimatechlabs/ternzip-9b/blob/main/SHA256SUMS
- Modelo base en Hugging Face: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Guia de empaquetado de Prism: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf#choosing-a-packing
- Checksums de Prism: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf/blob/82265ccc78ddaac4700286a35e9badcc32376dd9/SHA256SUMS
- Release v0.3.1 en GitHub: https://github.com/Optimatech-Labs-LLC/ternzip/releases/tag/v0.3.1
- Codigo del cargador v0.3.1: https://github.com/Optimatech-Labs-LLC/ternzip/tree/v0.3.1
- Instalacion desde fuente: https://github.com/Optimatech-Labs-LLC/ternzip/tree/v0.3.1#restore-ternary-bonsai-2-9b
- Mediciones de arranque: https://github.com/Optimatech-Labs-LLC/ternzip/blob/v0.3.1/9B-STARTUP.md
- Benchmarks por chat: https://github.com/Optimatech-Labs-LLC/ternzip/blob/v0.3.1/benchmark-9b-wait.json
- Benchmarks v0.3.0: https://github.com/Optimatech-Labs-LLC/ternzip/blob/v0.3.0/benchmark-9b.json
- CLI para macOS arm64: https://github.com/Optimatech-Labs-LLC/ternzip/releases/download/v0.3.1/ternzip-macos-arm64-v0.3.1.tar.gz
- Checksums del release: https://github.com/Optimatech-Labs-LLC/ternzip/releases/download/v0.3.1/SHA256SUMS-v0.3.1.txt
- Instrucciones de Apple para abrir apps no notarizadas: https://support.apple.com/en-us/102445
