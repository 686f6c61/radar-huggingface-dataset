# prithivMLmods/CIG-9B-SFT-NVFP4

## Resumen

CIG-9B-SFT-NVFP4 es una compilacion cuantizada en NVFP4 del modelo CIG-9B-SFT (renombrado posteriormente como Pictor-9B-SFT por el equipo CodeImageGen), un modelo de 9.197 millones de parametros construido sobre Qwen3.5-9B y ajustado con supervisión fina (SFT) sobre el dataset CodeImageGen/CIG-SFT-35k. Su particularidad es que no genera pixeles directamente: convierte prompts de texto en programas JavaScript que se ejecutan y renderizan en un Chrome headless para producir imagenes, un enfoque de generacion de imagen basada en codigo.

Esta version concreta, publicada por prithivMLmods, aplica cuantizacion GPTQ con esquema NVFP4 (formato de 4 bits de NVIDIA para hardware Blackwell), orientada a acelerar la inferencia en GPUs con soporte nativo de FP4 como la RTX Pro 6000, B200 y B300. Incluye pesos auxiliares de Multi-Token Prediction (MTP) para decodificacion especulativa, lo que permite acelerar la generacion sin sacrificar demasiada calidad.

El modelo es relevante por dos motivos: demuestra un paradigma alternativo de generacion visual (codigo ejecutable como representacion intermedia) y ejemplifica el ecosistema emergente de cuantizacion FP4 para hardware Blackwell, con compresion a ~8 GB de pesos totales. La licencia es Apache 2.0 y el idioma declarado es exclusivamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-9B) con modulo auxiliar MTP; quantizacion NVFP4 via GPTQModifier |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (4 bits, block_size 128, weight_observer imatrix_mse); existe variante GGUF publicada aparte |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (2 shards: 4.99 GB + 2.97 GB) + model_mtp.safetensors (487 MB); repo total 8.5 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer decoder-only de ~9.200 millones de parametros, y fue ajustado con SFT sobre CodeImageGen/CIG-SFT-35k, un dataset orientado a la generacion de codigo JavaScript que produce imagenes al ejecutarse. Segun la model card, el entrenamiento no incluye recompensas de aprendizaje por refuerzo, solo supervision fina. Tambien se menciona el uso de HuggingFaceH4/ultrachat_200k como dataset asociado en los metadatos.

La innovacion tecnica principal de esta compilacion es la cuantizacion NVFP4 aplicada mediante GPTQModifier con calibracion por imatrix_mse, que estabiliza la compresion a 4 bits manteniendo la precision cercana a los pesos completos. Se ignoran lm_head y las capas visuales en el proceso de cuantizacion. Ademas, el modelo incluye pesos MTP (Multi-Token Prediction) que habilitan decodificacion especulativa, reduciendo la latencia de generacion en hardware compatible. El esquema esta pensado para GPUs Blackwell con soporte nativo SM120/FP4.

## Capacidades

- Generacion de codigo JavaScript a partir de prompts de texto, orientado a la produccion de imagenes mediante renderizado en Chrome headless.
- Generacion de imagen basada en codigo (code-based image generation): el modelo no emite pixeles, emite programas ejecutables.
- Decodificacion especulativa mediante pesos MTP, con aceleracion de la generacion en hardware compatible.
- Inferencia cuantizada en NVFP4 optimizada para GPUs NVIDIA Blackwell (RTX Pro 6000, B200, B300).
- Conversacion multi-turno (tag conversational) con plantilla de chat Jinja incluida.
- Compatibilidad con endpoints y despliegue via vLLM y text-generation-inference (segun tags).
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Generacion de ilustraciones programaticas: dado un prompt descriptivo, el modelo emite JavaScript que se renderiza en Chrome headless; util para pipelines que necesitan imagenes deterministas y auditables a partir de codigo.
- Prototipado rapido de graficos y diagramas: el modelo puede producir scripts que dibujan formas, layouts y composiciones, integrables en herramientas de diseno generativo.
- Automatizacion de contenido visual en entornos web: al generar codigo ejecutable, los resultados encajan directamente en stacks frontend sin conversion intermedia.
- Investigacion en generacion de imagen basada en codigo: sirve como referencia para estudiar el paradigma code-as-image frente a modelos de difusion.
- Despliegue de bajo coste en hardware Blackwell: con ~8 GB de pesos en NVFP4 y MTP, es viable en una sola GPU con FP4 nativo, adecuado para entornos de inferencia con presupuesto de VRAM ajustado.
- Evaluacion de cuantizacion FP4: util para medir la degradacion de calidad de GPTQ+NVFP4 frente a los pesos completos en tareas de generacion de codigo.
- Experimentacion con decodificacion especulativa: los pesos MTP permiten probar tecnicas de aceleracion en pipelines de investigacion.

## Benchmarks y rendimiento

La model card reporta, para el modelo original (no verificado en esta compilacion NVFP4), las siguientes metricas en GenEval2:

| Benchmark | Modelo original | Esta compilacion NVFP4 |
|---|---|---|
| GM score (GenEval2) | 26.4 | no verificado |
| AM score (GenEval2) | 57.5 | no verificado |

No se han publicado resultados de benchmarks independientes para esta version cuantizada en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~8-9 GB para los pesos NVFP4 (repo de 8.5 GB), mas overhead de activaciones y cache KV; el contexto efectivo no esta documentado, por lo que la VRAM total depende de la longitud de secuencia.
- GPU recomendadas: NVIDIA RTX Pro 6000, B200 y B300 (soporte nativo FP4/SM120). Tambien GB202.
- En GPUs consumer: no se garantiza compatibilidad, ya que NVFP4 requiere hardware Blackwell con soporte nativo; en generaciones anteriores el formato no se ejecutaria de forma eficiente o no seria compatible.
- Opciones de despliegue: vLLM y text-generation-inference (tags); transformers con compressed-tensors; existe variante GGUF para llama.cpp/Ollama publicada aparte.
- Latencia y throughput: no disponibles en la informacion proporcionada; se espera mejora por FP4 y MTP, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| CIG-9B-SFT-NVFP4 | 9.197 M | no disponible | NVFP4 (GPTQ) | Apache 2.0 | Imagen via codigo JS |
| CIG-9B-SFT (original) | 9.197 M | no disponible | BF16/FP16 | Apache 2.0 | Imagen via codigo JS |
| CIG-9B-SFT-GGUF | 9.197 M | no disponible | GGUF | Apache 2.0 | Imagen via codigo JS, CPU/consumer |
| Qwen3.5-9B (base) | ~9.200 M | no disponible | multiples | segun Qwen | LLM generalista |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; el rendimiento en castellano no esta garantizado.
- La generacion de imagen depende de la ejecucion de JavaScript en Chrome headless, lo que introduce riesgos de seguridad (codigo generado por el modelo ejecutado en un navegador) y requiere sandboxing.
- Riesgo de alucinacion en el codigo generado: scripts invalidos o que no renderizan la imagen esperada.
- Los benchmarks GenEval2 (GM 26.4, AM 57.5) corresponden al modelo original y no han sido verificados en esta compilacion NVFP4; la cuantizacion a 4 bits puede degradar la calidad.
- Requiere hardware Blackwell para aprovechar NVFP4; en otras GPUs el modelo puede no cargar o no ser eficiente.
- La longitud de contexto no esta documentada, lo que limita la planificacion de despliegues con prompts largos.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones heredadas de Qwen3.5-9B para uso comercial.
- El modelo ha sido renombrado por el equipo original (Pictor-9B-SFT); esta compilacion puede quedar desactualizada respecto a la version oficial.

## Enlaces

- Hugging Face: https://huggingface.co/prithivMLmods/CIG-9B-SFT-NVFP4
- Modelo base (renombrado): https://huggingface.co/CodeImageGen/Pictor-9B-SFT
- Modelo original CIG-9B-SFT: https://huggingface.co/CodeImageGen/CIG-9B-SFT
- Variante GGUF: https://huggingface.co/prithivMLmods/CIG-9B-SFT-GGUF
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Dataset CIG-SFT-35k: https://huggingface.co/datasets/CodeImageGen/CIG-SFT-35k
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Licencia Apache 2.0: https://huggingface.co/datasets/choosealicense/licenses/blob/main/markdown/apache-2.0.md
