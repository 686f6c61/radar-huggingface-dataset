# omko-ai/Inkling-2-Mini-AppleSilicon-MLX

## Resumen

Inkling-2-Mini-AppleSilicon-MLX es una cuantizacion de 2 bits del modelo de razonamiento Inkling-2-Mini (26.388.641.280 parametros) desarrollado por Thinking Machines Lab, empaquetada por Omko para su ejecucion en Macs con Apple silicon mediante el runtime oMLX. El repositorio ofrece dos builds: una de 11,5 GB pensada para equipos con 24 GB o mas de memoria unificada y otra de 9,5 GB para Macs de 16 GB con contexto limitado a 24k tokens. El modelo base es un transformer de razonamiento con decodificacion especulativa mediante un modulo MTP (multi-token prediction) que acelera la generacion.

La relevancia de esta ficha radica en que demuestra que un modelo de 26B parametros puede ejecutarse en hardware de consumo Apple con un rendimiento util (unos 64 tokens por segundo en un M5 Pro de 48 GB) y una precision agregada del 82,1% en seis benchmarks de razonamiento y codigo, frente al 86,9% del modelo original en BF16. La compilacion de 9,5 GB baja al 77,1%, lo que la hace viable en portatiles de 16 GB.

El modelo se distribuye bajo la Omko Open Model License (OOML) v1.0, mientras que el modelo base original esta bajo Apache 2.0. La cuantizacion esta optimizada exclusivamente para el runtime oMLX y no es compatible con llama.cpp ni con otros motores de inferencia sin conversion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con modulo MTP (multi-token prediction) para decodificacion especulativa |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 24k tokens en el build de 16 GB; no disponible para el build de 11,5 GB |
| Tipos de cuantizacion | 2 bits (builds Omko MLX de 11,5 GB y 9,5 GB) |
| Idiomas soportados | no disponible |
| Licencia | OOML v1.0 (modelo base bajo Apache 2.0) |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer de 26B parametros orientado a razonamiento, con un modo de pensamiento (thinking) que genera cadenas de razonamiento antes de la respuesta final. La cuantizacion de Omko incorpora un draft MTP que actua como modelo especulativo para acelerar la decodificacion: el build de 11,5 GB activa "Lightning MTP" de forma automatica en oMLX. Los tensores no expertos y el draft MTP del build de 11,5 GB provienen de mlx-community/Inkling-2-Mini-oQ2.5e-mtp.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La cuantizacion se evaluo con thinking activado, temperatura 1.0, top-p 1.0, sin top-k ni min-p, y un maximo de 61.440 tokens de salida; las puntuaciones MLX se calcularon en GPU a partir de copias exactas en BF16 de los pesos cuantizados.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think).
- Razonamiento matematico de competicion (AIME 2025, HMMT febrero 2025 y febrero 2026).
- Razonamiento cientifico de nivel graduado (GPQA Diamond) y conocimiento general avanzado (MMLU-Pro).
- Generacion de codigo evaluada en LiveCodeBench v6.
- Conversacion multi-turno (pipeline text-generation, tag conversational).
- Decodificacion especulativa mediante MTP en el build de 11,5 GB para mayor throughput.
- API compatible con OpenAI servida por oMLX en el puerto 8000.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico asistido en un Mac de 16 GB: el build de 9,5 GB permite resolver problemas de competicion (AIME, HMMT) con un 77,1% de precision agregada, adecuado para prototipado local sin GPU dedicada.
- Generacion y revision de codigo en local: el modelo obtiene puntuaciones en LiveCodeBench v6 y puede integrarse en el flujo de trabajo de un desarrollador en macOS mediante la API OpenAI-compatible de oMLX en el puerto 8000.
- Analisis cientifico y tecnico: con GPQA Diamond y MMLU-Pro en su evaluacion, sirve para responder consultas de nivel graduado en fisica, quimica y biologia desde un portatil Apple.
- Asistente conversacional multi-turno: el pipeline conversational y el contexto de hasta 24k tokens en el build de 16 GB permiten mantener dialogos largos con historial extenso.
- Servicio local de inferencia para herramientas internas: omlx-cli serve expone un endpoint compatible con OpenAI que puede consumir cualquier cliente o framework sin depender de la nube.
- Evaluacion y experimentacion con cuantizacion de 2 bits: util para investigadores que comparan la degradacion de precision entre el modelo original (86,9%) y los builds cuantizados (82,1% y 77,1%) en el mismo conjunto de 358 preguntas.
- Prototipado de agentes de razonamiento en Apple silicon: el modo thinking y la decodificacion especulativa MTP permiten iterar rapidamente sobre cadenas de razonamiento sin infraestructura GPU.

## Benchmarks y rendimiento

Precision agregada sobre seis benchmarks (GPQA Diamond, MMLU-Pro, AIME 2025, HMMT febrero 2025, HMMT febrero 2026 y LiveCodeBench v6), con 358 preguntas, thinking activado, temperatura 1.0, top-p 1.0 y hasta 61.440 tokens de salida:

| Build | Tamano (GB) | Precision |
|---|---:|---:|
| Omko MLX | 11,5 | 82,1% |
| Omko MLX 16GB | 9,5 | 77,1% |
| mlx-community oQ2.5e | 11,5 | 65,7% |
| Modelo original (BF16) | 20,2 | 86,9% |

Throughput medido en un Mac mini con Apple M5 Pro (48 GB): aproximadamente 64 tokens por segundo en oMLX para ambos builds, 1,6 veces el rendimiento del GGUF Omko IQ2_XXS en llama.cpp (39,6 tokens por segundo).

No se han publicado resultados desglosados por benchmark individual en la informacion disponible.

## Requisitos de hardware

- VRAM (memoria unificada) estimada: 11,5 GB para el build Omko MLX y 9,5 GB para el build de 16 GB; se recomienda al menos 24 GB y 16 GB de memoria unificada respectivamente.
- GPU recomendadas: Apple silicon con al menos 16 GB de memoria unificada; medido en Apple M5 Pro de 48 GB.
- Cabe en GPU de consumo: si, en Macs con Apple silicon de 16 GB o mas; no esta pensado para GPU NVIDIA o AMD.
- Opciones de despliegue: runtime oMLX 0.8.4 o superior sobre macOS 15 o superior; API OpenAI-compatible en el puerto 8000; omlx-cli serve para servir sin la app abierta. No compatible con llama.cpp, vLLM, TGI ni Ollama sin conversion.
- Latencia y throughput: unos 64 tokens por segundo en M5 Pro (48 GB) con ambos builds; 39,6 tokens por segundo para el GGUF IQ2_XXS en llama.cpp como referencia comparativa.
- Requisitos de software: macOS 15 o superior, oMLX 0.8.4 o superior, uv para la descarga via Hugging Face CLI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision agregada | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Inkling-2-Mini-AppleSilicon-MLX (Omko MLX) | 26,4B | no disponible | 82,1% | OOML v1.0 | Hugging Face, oMLX |
| Inkling-2-Mini-AppleSilicon-MLX 16GB | 26,4B | 24k | 77,1% | OOML v1.0 | Hugging Face, oMLX |
| mlx-community oQ2.5e | 26,4B | no disponible | 65,7% | no disponible | Hugging Face, MLX |
| thinkingmachines/Inkling-2-Mini (original) | 26,4B | no disponible | 86,9% | Apache 2.0 | Hugging Face |
| Omko IQ2_XXS GGUF (llama.cpp) | 26,4B | no disponible | no disponible | OOML v1.0 | Hugging Face, llama.cpp |

## Limitaciones y advertencias

- La cuantizacion de 2 bits degrada la precision: 82,1% frente al 86,9% del modelo original en BF16 (una perdida de 4,8 puntos) y 77,1% en el build de 16 GB (9,8 puntos).
- El build de 16 GB limita el contexto a 24k tokens, lo que restringe casos de uso con documentos largos o conversaciones extensas.
- Las puntuaciones MLX se calcularon en GPU a partir de copias exactas en BF16 de los pesos cuantizados, no en un Mac real, por limitaciones de velocidad del hardware Apple.
- Una respuesta truncada al limite de 61.440 tokens se contabiliza como incorrecta, lo que puede infravalorar la precision en problemas de razonamiento muy largos.
- El modelo esta empaquetado exclusivamente para el runtime oMLX; no funciona en llama.cpp, vLLM, TGI u Ollama sin conversion.
- Requiere macOS 15 o superior y oMLX 0.8.4 o superior; no es portable a Linux ni Windows en este formato.
- La licencia OOML v1.0 es distinta de la Apache 2.0 del modelo base; es necesario revisar LICENSE y NOTICE antes de un uso comercial.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni capacidades de tool calling del modelo base.
- El uso de thinking con hasta 61.440 tokens de salida puede incrementar notablemente el consumo de memoria y la latencia en tareas complejas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Inkling-2-Mini-AppleSilicon-MLX
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Inkling-2-Mini-llama_cpp-GGUF
- Build para Intel Panther Lake: https://huggingface.co/omko-ai/Inkling-2-Mini-PTL-OV
- Build para Snapdragon NPU: https://huggingface.co/omko-ai/Inkling-2-Mini-QNN
- Draft MTP de origen: https://huggingface.co/mlx-community/Inkling-2-Mini-oQ2.5e-mtp
- Runtime oMLX: https://github.com/jundot/omlx
- Releases de oMLX: https://github.com/jundot/omlx/releases
- Instalador de uv: https://astral.sh/uv/install.sh
- Perfil del autor: https://huggingface.co/omko-ai
