# RedHatAI/GLM-5.3-Flash-NVFP4

## Resumen

GLM-5.3-Flash-NVFP4 es una version cuantizada en FP4 (NVFP4) del modelo multimodal zai-org/GLM-5.3-Flash, publicada por RedHatAI el 27 de agosto de 2026. El modelo original lo desarrolla Z-AI (GLM) y esta pensado para tareas de imagen-a-texto y texto-a-texto con arquitectura MoE (Glm5NextForConditionalGeneration), segun los identificadores de la model card.

La optimizacion cuantiza a FP4 los pesos y activaciones de los operadores lineales de los expertos MoE, manteniendo las capas MTP en FP8, lo que reduce aproximadamente un 50% el tamano en disco y la memoria GPU de los pesos cuantizados respecto al checkpoint de origen. El resultado es un checkpoint de 197,9 GB en el repositorio, orientado a servir con vLLM y a hardware Blackwell (B200), con soporte de decodificacion especulativa via MTP.

Su relevancia actual es doble: por un lado, permite desplegar un modelo de razonamiento y codigo agentico de gran tamano con requisitos de memoria reducidos; por otro, la model card documenta una evaluacion de recuperacion de precision frente al checkpoint FP8 original, con cifras de recuperacion entre el 95,8% y el 102,2% en tareas de razonamiento, conocimiento y codigo agentico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glm5NextForConditionalGeneration (MoE, segun la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 en pesos y activaciones de expertos MoE); capas MTP en FP8 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |
| Tamano del repositorio | 197,9 GB |
| Modalidad de entrada | texto e imagen |
| Modalidad de salida | texto |
| Fecha de publicacion | 2026-08-27 |
| Modelo base | zai-org/GLM-5.3-Flash |

## Arquitectura y entrenamiento

La model card indica que el modelo sigue la arquitectura Glm5NextForConditionalGeneration, con entrada de texto e imagen y salida de texto, y que el checkpoint de origen es un modelo MoE. La cuantizacion se aplica exclusivamente a los pesos y activaciones de los operadores lineales de los expertos MoE, usando LLM Compressor con el esquema NVFP4 y exportando en formato compressed-tensors. Las capas MTP (multi-token prediction) se conservan en FP8, igual que en el checkpoint fuente, lo que habilita la decodificacion especulativa con `--speculative-config '{"method":"mtp","num_speculative_tokens":5}'`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si el modelo base utilizo RLHF o DPO. Tampoco se detalla si la arquitectura incorpora attention lineal u otras innovaciones mas alla del bloque MoE y las capas MTP. La model card si documenta que el proceso de evaluacion se realizo con vLLM (API compatible con OpenAI), lm-evaluation-harness, lighteval e Inspect AI, y que el checkpoint NVFP4 se sirvio en GPUs B200 con cache KV en FP8, mientras que la linea base FP8 se ejecuto en 8x H200 con cache KV en BF16.

## Capacidades

- Generacion de texto y razonamiento: la evaluacion cubre GSM8K Platinum, MATH-500, AIME 2025 y GPQA Diamond, con resultados entre el 86,67% y el 97,74%.
- Codigo agentico: evaluado en Terminal-Bench 2.1 y SWE-bench Verified con el agente ReAct de Inspect AI, con resultados del 77,5% y 77,2% respectivamente.
- Entrada multimodal de imagen: el pipeline declarado es image-text-to-text, por lo que acepta imagenes junto con texto.
- Soporte de tool calling y function calling: la model card incluye `--tool-call-parser glm47` y `--enable-auto-tool-choice` en el despliegue con vLLM.
- Razonamiento con etiquetas think: la model card configura `--reasoning-parser glm45`, lo que indica soporte de modo de razonamiento con etiquetas think.
- Decodificacion especulativa: soporte de MTP con 5 tokens especulativos mediante la configuracion de vLLM.
- Multilingue: ingles y chino (en, zh).
- Compatible con endpoints: la etiqueta `endpoints_compatible` aparece en los metadatos del repositorio.

## Casos de uso

- Atencion al cliente automatizada: el modelo acepta conversaciones multimodales (texto e imagen) y dispone de parser de razonamiento y de tool calling en vLLM, lo que permite integrarlo en flujos de soporte con consulta a sistemas internos. La longitud de contexto no esta documentada, por lo que habria que validarla antes de fijar politicas de historial.
- Generacion de codigo en produccion: los resultados de SWE-bench Verified (77,2%) y Terminal-Bench 2.1 (77,5%) con agente ReAct lo hacen adecuado para pipelines de resolucion de issues y tareas de terminal, siempre que se disponga de GPUs Blackwell para servir el checkpoint NVFP4.
- Agentes de codigo multi-paso: el soporte de tool calling (`--tool-call-parser glm47`) y de razonamiento (`--reasoning-parser glm45`) permite construir agentes que encadenan llamadas a herramientas y razonamiento intermedio.
- Asistentes con entrada de imagen: el pipeline image-text-to-text permite tareas de descripcion, extraccion de informacion y respuesta a preguntas sobre imagenes, con salida en texto.
- Razonamiento matematico y cientifico asistido: con MATH-500 al 94,87% y GPQA Diamond al 90,57% en la evaluacion con lm-evaluation-harness, es util para tutoria o verificacion de problemas tecnicos.
- Despliegue de bajo coste por token: la cuantizacion NVFP4 reduce aproximadamente un 50% la memoria de los pesos cuantizados respecto al checkpoint FP8, lo que permite servir el modelo con menos GPUs o con mayor margen de cache KV.
- Evaluacion y benchmarking reproducible: la model card documenta el stack completo (Inspect AI, lm-evaluation-harness, lighteval, vLLM 0.32.0 pre-release), lo que facilita reproducir las cifras en entornos propios.

## Benchmarks y rendimiento

Evaluacion con lm-evaluation-harness y lighteval, servido con vLLM (API compatible con OpenAI), media de 3 semillas (8 en AIME 2025):

| Categoria | Benchmark | RedHatAI/GLM-5.3-Flash-NVFP4 |
|---|---|---|
| Razonamiento | GSM8K Platinum (strict-match) | 97,74% |
| Razonamiento | MATH-500 (pass@1) | 94,87% |
| Razonamiento | AIME 2025 (pass@1) | 86,67% |
| Razonamiento | GPQA Diamond (pass@1) | 90,57% |

Evaluacion con Inspect AI (agente ReAct para benchmarks agenticos), comparando con el checkpoint FP8 original:

| Categoria | Benchmark | zai-org/GLM-5.3-Flash (FP8) | RedHatAI/GLM-5.3-Flash-NVFP4 | Recuperacion |
|---|---|---|---|---|
| Razonamiento | GPQA Diamond | 89,4 ± 2,0 (avg@3) | 91,4 ± 2,0 (pass@1) | 102,2% |
| Conocimiento | MMLU-Pro (pass@1) | 87,6 ± 0,3 | 86,9 ± 0,3 | 99,2% |
| Codigo agentico | Terminal-Bench 2.1 (pass@1) | 80,9 ± 4,2 (72/89) | 77,5 ± 4,4 (69/89) | 95,8% |
| Codigo agentico | SWE-bench Verified (pass@1) | 75,6 ± 1,9 (378/500) | 77,2 ± 1,9 (386/500) | 102,1% |

Advertencia de la propia model card: la linea base FP8 se ejecuto en 8x H200 con cache KV en BF16, mientras que el modelo NVFP4 requiere GPUs Blackwell y se ejecuto en B200 con cache KV en FP8; las dos columnas difieren en hardware y precision de cache. Ademas, estas cifras no son directamente comparables con las publicadas en la model card de GLM-5.3-Flash, que usa otros harnesses de agente, muestreo y timeouts.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 197,9 GB en disco; la model card indica que la cuantizacion reduce aproximadamente un 50% la memoria GPU de los pesos cuantizados respecto al checkpoint FP8, pero no publica una cifra de VRAM total.
- GPU recomendadas: la model card indica que los pesos NVFP4 requieren GPUs Blackwell; la evaluacion se realizo en B200. El ejemplo de despliegue usa `--tensor-parallel-size 4`.
- Compatibilidad con GPU de consumo: no disponible. No se documenta soporte en RTX 4090 ni en otras GPU consumer; el requisito de NVFP4 apunta a Blackwell.
- Opciones de despliegue: vLLM mediante la imagen `vllm/vllm-openai:glm53-flash`, con `--tool-call-parser glm47`, `--enable-auto-tool-choice`, `--reasoning-parser glm45` y, opcionalmente, decodificacion especulativa MTP (`num_speculative_tokens: 5`, `--gpu-memory-utilization 0.85`, `--disable-custom-all-reduce`). No se documentan otras rutas de despliegue (llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/GLM-5.3-Flash-NVFP4 | no disponible | no disponible | NVFP4 (expertos MoE), MTP en FP8 | MIT | Hugging Face (13.365 descargas, 53 likes) |
| zai-org/GLM-5.3-Flash | no disponible | no disponible | FP8 (checkpoint original) | no disponible en la informacion | Hugging Face (modelo base) |
| RedHatAI/GLM-5.3-Flash-MXFP4xFP8 | no disponible | no disponible | MXFP4 x FP8 | no disponible en la informacion | Hugging Face (citado en la model card) |

No se dispone de datos de parametros, contexto ni licencia de los modelos comparados mas alla de lo indicado; no se han encontrado en la informacion proporcionada alternativas de otros fabricantes con las que comparar de forma rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se publica una evaluacion de tasas de alucinacion; como modelo de razonamiento y codigo, conviene validar salidas en produccion.
- Contexto e idioma: la longitud de contexto no esta documentada y los idiomas soportados se limitan a ingles y chino (en, zh).
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion y sin garantia; el modelo base zai-org/GLM-5.3-Flash tiene su propia licencia, no detallada en la informacion disponible.
- Hardware: los pesos NVFP4 requieren GPUs Blackwell; no se documenta funcionamiento en GPU Ampere, Ada o consumer.
- Comparabilidad de benchmarks: las cifras de Inspect AI no son directamente comparables con las de la model card de GLM-5.3-Flash por diferencias de harness, muestreo y timeouts; ademas, la comparacion NVFP4 frente a FP8 mezcla hardware (B200 frente a H200) y precision de cache KV (FP8 frente a BF16).
- Calidad tras cuantizacion: la recuperacion frente al checkpoint FP8 baja al 95,8% en Terminal-Bench 2.1; en tareas agenticas sensibles a precision conviene medir en el dominio propio.
- Despliegue: la model card recomienda `VLLM_ENGINE_READY_TIMEOUT_S=3600` y `--no-enable-flashinfer-autotune`, lo que sugiere tiempos de arranque largos y necesidad de ajuste especifico.
- Datos incompletos: no se publican parametros totales ni activos, longitud de contexto, ni requisitos exactos de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/GLM-5.3-Flash-NVFP4
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Checkpoint MXFP4xFP8 de referencia: https://huggingface.co/RedHatAI/GLM-5.3-Flash-MXFP4xFP8
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- lm-evaluation-harness (Neural Magic): https://github.com/neuralmagic/lm-evaluation-harness
- lighteval (Neural Magic): https://github.com/neuralmagic/lighteval
- Inspect AI: https://inspect.aisi.org.uk/
- inspect_evals: https://github.com/UKGovernmentBEIS/inspect_evals
- inspect_harbor: https://github.com/meridianlabs-ai/inspect_harbor
- Licencia MIT: https://choosealicense.com/licenses/mit/
