# optimatechlabs/ternzip-27b

## Resumen

Ternzip 27B es un archivo de pesos comprimido de forma sin pérdidas (extensión `.trits`, 5.512 GB) que empaqueta el modelo Ternary Bonsai 2 27B de Prism ML, un transformer ternario (1.58-bit) derivado de la familia Qwen 3.5. Lo desarrolla Optimatech Labs y se distribuye bajo licencia Apache 2.0. El problema que aborda es el de la huella de memoria en inferencia: el archivo permite reconstruir los pesos ternarios y ejecutarlos con runtimes específicos para Apple Silicon con un consumo de RAM sensiblemente inferior al de la cuantización de referencia PQ2_0.

La propuesta no es un modelo nuevo, sino una capa de compresión y un conjunto de runtimes Metal para macOS arm64. En una máquina con M4 Pro de 48 GB y macOS 26.5, el runtime "all-RAM" reduce la memoria pico de inferencia de 7.645 GB (referencia PQ2_0) a 6.083 GB, un 20,4 % menos, manteniendo coincidencia exacta en las 32 conversaciones evaluadas (3.746 tokens generados idénticos). El coste es una caída de velocidad: de 20,433 a ~18,31 tokens/s de mediana.

Es relevante ahora porque demuestra que un modelo de 27B en formato ternario puede ejecutarse íntegramente en RAM en equipos de consumo Apple Silicon de 48 GB, con verificaciones reproducibles de fidelidad numérica frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ternario (1.58-bit), base Qwen 3.5 según tags del repositorio; detalles de capas y atención no disponibles |
| Parametros totales | 27B (según nombre del modelo); desglose no disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria 1.58-bit; el archivo `.trits` es una compresión sin pérdidas de los pesos ternarios; referencia comparativa PQ2_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Archivo `.trits` (5.512 GB) propietario de Ternzip; modelo base en GGUF (PQ2_0) |

## Arquitectura y entrenamiento

El modelo subyacente es Ternary Bonsai 2 27B, un transformer con pesos ternarios (1.58-bit) de Prism ML, etiquetado en el repositorio como derivado de Qwen 3.5. Ternzip no modifica la arquitectura: actúa sobre el almacenamiento de los pesos mediante una codificación sin pérdidas que permite reconstruir el modelo ternario byte a byte. Los runtimes incluidos implementan la multiplicación por signo y la transformada de Hadamard como operaciones Metal separadas, con estado recurrente en FP32, y cubren también la variante SwiGLU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica documentada por el autor es de inferencia: extracción limpia del archivo `.trits` con coincidencia exacta frente a PQ2_0 en 3.746 IDs de token y 32 decisiones de siguiente token, más una auditoría de replay Metal con 2.200 vectores de score sin divergencias en configuración FP32.

## Capacidades

- Generación de texto en modo chat, con coincidencia exacta de salida frente al modelo ternario de referencia en las pruebas publicadas.
- Razonamiento y edición de texto: el autor menciona pruebas de prefijo de razonamiento y edición (648 decisiones coincidentes en el runtime all-RAM).
- Ejecución local en Apple Silicon con pesos completos en RAM.
- Restauración byte a byte de los tres GGUF de lenguaje publicados por Prism.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Chat local en Mac de 48 GB: ejecutar el modelo ternario de 27B íntegramente en RAM con 6,08 GB de memoria pico, útil para equipos donde la referencia PQ2_0 (7,65 GB) deja menos margen.
- Evaluación reproducible de compresión: usar el pack de benchmark y `audit.py` para recomputar métricas de memoria y fidelidad sin descargar los pesos, útil en revisión técnica de técnicas de compresión.
- Archivado y distribución de pesos: almacenar el modelo en un único archivo de 5,512 GB con compresión sin pérdidas y reconstruir los GGUF originales cuando se necesiten.
- Investigación sobre cuantización ternaria: comparar el comportamiento de un 27B 1.58-bit frente a cuantizaciones de mayor precisión en tareas de razonamiento y edición.
- Integración en pipelines de CI de modelos: verificar checksums SHA-256 y ejecutar benchmarks de regresión de tokens/s y memoria en macOS arm64.
- Prototipado de runtimes Metal: el código y los binarios separados de signo y Hadamard sirven como base para optimizar operadores ternarios en Apple Silicon.

## Benchmarks y rendimiento

Datos publicados por el autor en M4 Pro de 48 GB con macOS 26.5 (32 chats puntuados por ejecución):

| Configuración | Memoria pico de inferencia | Mediana tokens/s | Chat más lento, tokens/s | Chats exactos |
|---|---:|---:|---:|---:|
| Referencia stock PQ2_0 | 7.645 GB | 20.433 | 19.934 | 32/32 |
| All-RAM, extracción limpia 1 | 6.083 GB | 18.311 | 18.246 | 32/32 |
| All-RAM, extracción limpia 2 | 6.083 GB | 18.318 | 18.273 | 32/32 |

Prototipo de baja memoria (misma sesión, 32 chats):

| Configuración | Pico inferencia | Pico carga | Mediana generación | Chats exactos vs. stock |
|---|---:|---:|---:|---:|
| Prototipo, primera ejecución | 5.993 GB | 6.063 GB | 18.26 tokens/s | 30/32 |
| Stock Prism PQ2_0 | 7.647 GB | 7.449 GB | 20.56 tokens/s | Referencia |
| Prototipo, segunda ejecución | 5.993 GB | 6.065 GB | 18.35 tokens/s | 31/32 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: 5,512 GB de archivo en disco; pico de inferencia medido de 5,993 a 6,083 GB y pico de carga de ~6,06 GB en los runtimes Ternzip.
- GPU recomendadas: Apple Silicon con Metal; las mediciones se hicieron en un M4 Pro de 48 GB. No hay datos para NVIDIA ni otras plataformas.
- Cabe en GPU de consumo: sí, en Apple Silicon con al menos ~8 GB de memoria unificada disponible para el proceso según las cifras medidas; no hay datos para RTX 4090 u otras.
- Opciones de despliegue: runtimes propios de Ternzip para macOS arm64 (all-RAM, prototipo de baja memoria y v0.4.0 con herramientas de restauración); el modelo base está en GGUF y puede usarse con el stack habitual de GGUF, aunque no se documenta en esta ficha.
- Latencia y throughput: mediana de 18,31 a 18,35 tokens/s en all-RAM y 18,26 a 18,35 tokens/s en el prototipo, frente a 20,43 a 20,56 tokens/s de la referencia PQ2_0; el chat más lento medido fue 18,246 tokens/s. Los tiempos excluyen prefill y warm-up.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternzip 27B (sobre Ternary Bonsai 2 27B) | 27B, ternario 1.58-bit | No disponible | 6,08 GB pico, ~18,3 tokens/s, 32/32 exactos vs. PQ2_0 | Apache 2.0 | Hugging Face, runtimes macOS arm64 |
| Ternary Bonsai 2 27B PQ2_0 (Prism ML) | 27B, ternario | No disponible | 7,645 GB pico, 20,43 tokens/s | No disponible en esta ficha | GGUF en Hugging Face |
| Otras alternativas de 27B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo se han publicado mediciones en Apple Silicon (M4 Pro de 48 GB, macOS 26.5); no hay datos de rendimiento en NVIDIA, Linux ni otros aceleradores.
- Los runtimes no están notarizados por Apple: Gatekeeper puede bloquear el ejecutable y requiere verificar el checksum y autorizar la apertura manual.
- El prototipo de baja memoria no es determinista al 100 %: 62/64 textos y 61/64 chats coincidieron con stock en dos ejecuciones.
- El autor señala que la contribución de la transformada de Hadamard fusionada a una deriva observada en una versión anterior no está resuelta.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto del modelo base.
- La licencia Apache 2.0 aplica al repositorio; no se detallan restricciones adicionales del modelo base Prism.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: es un artefacto reciente y poco validado por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/optimatechlabs/ternzip-27b
- Archivo de pesos: https://huggingface.co/optimatechlabs/ternzip-27b/resolve/main/ternzip-27b-final.trits
- Runtime all-RAM macOS arm64: https://huggingface.co/optimatechlabs/ternzip-27b/resolve/main/ternzip-27b-all-ram-separate-fwht-macos-arm64.tar.gz
- Pack de benchmark de baja memoria: https://huggingface.co/optimatechlabs/ternzip-27b/resolve/main/prism-27b-memory-benchmark.tar.gz
- Validación y auditoría de replay: https://huggingface.co/optimatechlabs/ternzip-27b/resolve/main/ternzip-27b-all-ram-validation.tar.gz
- Checksums: https://huggingface.co/optimatechlabs/ternzip-27b/resolve/main/SHA256SUMS-separate-fwht.txt
- Herramientas v0.4.0: https://github.com/Optimatech-Labs-LLC/ternzip/releases/download/v0.4.0/ternzip-27b-tools-macos-arm64.tar.gz
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- GGUF PQ2_0 de referencia: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/839bd57023c1558945afea70a74fa83c054f35f9/Ternary-Bonsai-2-27B-PQ2_0.gguf
- Instrucciones de primera ejecución en macOS: https://support.apple.com/en-us/102445
