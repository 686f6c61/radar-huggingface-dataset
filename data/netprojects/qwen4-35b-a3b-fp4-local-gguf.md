# netprojects/Qwen4-35B-A3B-FP4-Local-GGUF

## Resumen

Qwen4-35B-A3B-FP4-Local-GGUF es una cuantizacion en 4 bits, en formato GGUF y lista para llama.cpp, del checkpoint `nvidia/Qwen4-35B-A3B-FP4-Local`, una version optimizada por NVIDIA para sus GPUs Blackwell del modelo multimodal `Qwen/Qwen4-35B-A3B` del equipo Qwen (Alibaba). El modelo original es un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, orientado a texto e imagenes, con una tabla de embeddings de n-gramas de gran tamano, una cabeza de prediccion multi-token (MTP) y una ventana de contexto de hasta 1.048.576 tokens.

La ficha que nos ocupa la publica el usuario netprojects (Paris Michalas) el 23 de diciembre de 2026 como una conversion practica para inferencia local: mantiene exactamente los valores de 4 bits de NVIDIA en los expertos enrutados y en la tabla de n-gramas (tipo de tensor NVFP4) y convierte a Q8_0 las partes que NVIDIA almacenaba en MXFP8 (atencion, expertos compartidos y cabeza de salida). Incluye ademas un proyector de imagen de 0,9 GB derivado de los pesos de vision en BF16 originales de Qwen.

Su relevancia ahora es doble: por un lado, permite ejecutar en hardware de consumo y en Apple Silicon un modelo MoE multimodal de 35B con contexto de un millon de tokens; por otro, demuestra que la cuantizacion consciente de cuantizacion (quantization-aware distillation) aplicada por NVIDIA a 4 bits conserva el rendimiento del modelo BF16 en benchmarks de razonamiento y agentes, algo hasta hace poco reservado a precisiones mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) multimodal texto-imagen, con cabeza de prediccion multi-token (MTP) y tabla de embeddings de n-gramas |
| Parametros totales | 35.000 millones (56.376.752.769 segun metadatos del Hub, con inclusion de embeddings y cabezas) |
| Parametros activos | 3.000 millones por token |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 en expertos enrutados y tabla de n-gramas; Q8_0 en atencion, expertos compartidos y cabeza de salida; proyector de imagen en BF16 |
| Idiomas soportados | No disponible (la model card menciona evaluacion en cinco idiomas, pero no enumera la lista) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de 35B parametros totales con 3B activos por token. La arquitectura combina una torre de vision (cuyos pesos BF16 originales se usan para construir el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf`), un transformer de lenguaje con expertos enrutados y expertos compartidos, una tabla de embeddings de n-gramas de gran tamano y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa nativa. El contexto maximo declarado es de 1.048.576 tokens.

NVIDIA produjo el checkpoint `Qwen4-35B-A3B-FP4-Local` mediante destilacion consciente de cuantizacion (quantization-aware distillation), entrenando a 4 bits para igualar al modelo original en BF16. Esta conversion a GGUF (revision fuente `fffdb878884da620f04712f9f7c787ef8c5cd546` de NVIDIA, derivada de la revision `849378c8` de Qwen) se hizo con llama.cpp `868803eb50d0` y un parche conversor incluido en el repositorio (`llama.cpp-nvfp4-ple.patch`), que no es necesario para ejecutar el archivo. Los expertos enrutados y la tabla de n-gramas conservan el tipo NVFP4; atencion, expertos compartidos y cabeza de salida pasan de MXFP8 a Q8_0. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes (image-text-to-text) mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf`.
- Modo de razonamiento con etiquetas think, verificado en llama-server.
- Soporte de tool calling / function calling, segun las comprobaciones del autor.
- Capacidad de agentes y razonamiento multi-paso, reflejada en los benchmarks Terminal-Bench 2.1 y AA-LCR.
- Generacion de codigo y resolucion de problemas cientificos (SciCode, GPQA Diamond).
- Razonamiento matematico: 49 de 50 problemas de GSM8K resueltos con el modo think desactivado.
- Capacidades multilingues: la evaluacion de divergencia KL se hizo sobre texto en cinco idiomas, aunque la lista no se detalla.

## Casos de uso

- Asistente de atencion al cliente multi-turno: la ventana de hasta 1.048.576 tokens permite mantener historiales muy largos y documentacion de producto en contexto sin truncar; el modelo activa solo 3B parametros por token, lo que reduce el coste por consulta frente a un modelo denso de 35B.
- Agente de terminal y automatizacion de desarrollo: los resultados de Terminal-Bench 2.1 (84,27 en la version NVIDIA FP4 frente a 83,71 en BF16) y el soporte de tool calling lo hacen adecuado para agentes que ejecutan comandos y editan ficheros en pipelines de CI/CD.
- Analisis de documentos e imagen tecnica: combinando la torre de vision y el contexto largo se pueden procesar capturas de pantalla, diagramas o planos junto con texto de referencia extenso, por ejemplo en soporte tecnico o revision de incidencias.
- Generacion de codigo asistida y revision de parches: con SciCode (45,97) y soporte de function calling, encaja en herramientas de autocompletado con contexto de repositorio amplio.
- Razonamiento cientifico y matematico de nivel avanzado: GPQA Diamond de 85,77 permite usarlo como asistente de estudio o de apoyo a investigacion para preguntas de posgrado, con trazabilidad via modo think.
- Transcripcion y extraccion de datos de facturas o formularios escaneados: el modelo acepta imagenes y puede devolver estructuras JSON mediante tool calling, integrable en procesos de back-office.
- Ejecucion local en portatil con Apple Silicon: con Metal y llama.cpp se obtienen 84 tokens/s de salida, lo que hace viable prototipado y demos sin GPU de datacenter.

## Benchmarks y rendimiento

Resultados publicados por NVIDIA para el checkpoint base (no re-ejecutados por el autor de la conversion):

| Pesos | GPQA Diamond | IFBench | MMMU-Pro | SciCode | AA-LCR | Terminal-Bench 2.1 |
|---|---|---|---|---|---|---|
| Original (BF16) | 86.53 | 51.90 | 73.66 | 45.58 | 82.41 | 83.71 |
| NVIDIA FP4-Local | 85.77 | 53.21 | 72.68 | 45.97 | 82.81 | 84.27 |

Mediciones adicionales del autor de la conversion GGUF:

- GSM8K: 49/50 problemas de matematica escolar resueltos con el modo think desactivado.
- Divergencia KL media frente al modelo BF16 de Qwen: 0,098 en texto de 8 dominios y cinco idiomas (49 ventanas de 512 tokens), 0,110 en documentos (25 ventanas) y 0,043 en respuestas del propio modelo (7 ventanas). Medido con llama.cpp `868803e`.
- Velocidad: 84 tokens/s de salida y 2.327 tokens/s para un prompt de 2.048 tokens en un MacBook Pro M5 Max con Metal, medido el 23 de diciembre de 2026.

## Requisitos de hardware

- VRAM estimada: el fichero de modelo ocupa 34,1 GB; el proyector de imagen, 0,9 GB. Como referencia practica para cargarlo completo sin pagina, se necesita un dispositivo con al menos unos 36-40 GB de memoria unificada o VRAM.
- GPUs recomendadas: no se publican requisitos especificos, pero por tamano encaja en A100 40GB/80GB, H100, H200 y GPUs Blackwell (su origen NVFP4 esta disenado para esta ultima). En Apple Silicon se ha probado en un MacBook Pro M5 Max con Metal.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) a cuantizacion FP4/Q8_0 completa; haria falta una cuantizacion mas agresiva (por ejemplo Q4_K_M o inferior, no publicada en este repositorio) o dividirla en varios dispositivos.
- Opciones de despliegue: llama.cpp (llama-server) es el unico soportado y verificado. Requiere una version reciente con soporte del tipo de tensor NVFP4 y de Qwen4 (probada en el commit `868803eb50d0`). Existe una variante MLX (`netprojects/Qwen4-35B-A3B-FP4-Local-MLX`) para Apple Silicon. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 84 tokens/s de generacion y 2.327 tokens/s de preprocesado de un prompt de 2.048 tokens en MacBook Pro M5 Max con Metal. No hay datos para GPUs de datacenter.
- Comando de arranque recomendado en la model card: `llama-server -hf netprojects/Qwen4-35B-A3B-FP4-Local-GGUF --jinja -c 32768` (se sugiere 32K de contexto, muy por debajo del maximo de 1M).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Valoracion de rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-FP4-Local-GGUF | 35B (3B activos) MoE multimodal | 1.048.576 | GPQA Diamond 85,77; Terminal-Bench 2.1 84,27 (NVIDIA) | Apache-2.0 | Hugging Face, GGUF para llama.cpp |
| nvidia/Qwen4-35B-A3B-FP4-Local | 35B (3B activos) MoE multimodal | 1.048.576 | Igual que la fila anterior; es el checkpoint fuente | Apache-2.0 | Hugging Face, pesos NVFP4/MXFP8 para Blackwell |
| Qwen/Qwen4-35B-A3B (BF16) | 35B (3B activos) MoE multimodal | 1.048.576 | GPQA Diamond 86,53; Terminal-Bench 2.1 83,71 | Apache-2.0 | Hugging Face, pesos BF16 |
| netprojects/Qwen4-35B-A3B-FP4-Local-MLX | 35B (3B activos) MoE multimodal | 1.048.576 | No disponible | Apache-2.0 | Hugging Face, formato MLX |

## Limitaciones y advertencias

- Sesgos: no se aporta informacion sobre sesgos conocidos mas alla de lo implicito en un modelo entrenado mayoritariamente con datos web para ingles y multilingue.
- Alucinacion: el modelo alcanza cifras altas en GPQA y SciCode, pero no se publican metricas de fidelidad en generacion libre ni tasas de alucinacion.
- Contexto: aunque la ventana es de 1.048.576 tokens, la model card propone `-c 32768`; el uso de contextos mayores no esta verificado y consumira memoria adicional muy considerable (KV cache).
- Idiomas: no se lista el conjunto exacto de idiomas soportados; la evaluacion de KL cubre cinco idiomas, pero el espanol no aparece explicitamente.
- Licencia: Apache-2.0 en la conversion y en los pesos de NVIDIA y Qwen, con atribucion y NOTICE; no hay restricciones especificas para uso comercial mas alla del propio termino Apache-2.0.
- Compatibilidad: requiere llama.cpp reciente con tipo NVFP4 y soporte Qwen4; versiones antiguas no cargaran los tensores NVFP4. La inferencia solo esta verificada en llama-server.
- Rendimiento de codigo y agentes variable segun hardware y precision: los numeros de benchmarks corresponden al checkpoint NVIDIA FP4-Local, no a una re-evaluacion del GGUF, que puede divergir ligeramente (la divergencia KL medida frente a BF16 ronda 0,04-0,11).
- Fichero grande (34,1 GB): no cabe en GPU de consumo de 24 GB a esta cuantizacion.
- No afiliado a NVIDIA, Alibaba Group ni al equipo Qwen; soporte y mantenimiento dependen del autor de la conversion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-FP4-Local-GGUF
- Checkpoint base de NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-FP4-Local
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MLX: https://huggingface.co/netprojects/Qwen4-35B-A3B-FP4-Local-MLX
- Sitio del autor: https://netprojects.com
- Parche conversor (incluido en el repositorio): `llama.cpp-nvfp4-ple.patch`
- Fichero de licencia y avisos: `LICENSE` y `NOTICE` en el repositorio
