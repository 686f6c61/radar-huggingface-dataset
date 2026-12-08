# Xylolabs/medgemma-2-E4B-it-MLX-3bit

## Resumen

medgemma-2-E4B-it-MLX-3bit es una cuantizacion afín de 3 bits en formato MLX del modelo multimodal medico google/medgemma-2-E4B-it, publicada por Xylolabs. El modelo base, desarrollado por Google dentro de la familia MedGemma 2, es un transformer decoder-only denso construido sobre la arquitectura Gemma 4 (sin modificaciones estructurales), con una ventana de contexto de hasta 128K tokens y disenado para despliegues en edge, movil y entornos locales. Integra codificadores de vision (SigLIP) y audio (Conformer) junto al modelo de lenguaje de 42 capas.

El problema que resuelve esta publicacion concreta es el de reducir el peso del checkpoint para que quepa en hardware con memoria limitada. El payload pasa de un BF16 completo a 4,568 GB, manteniendo vision y audio en BF16 sin cuantizar y aplicando la cuantizacion solo al LM de texto. El checkpoint resultante tiene 7.941.100.874 parametros en safetensors.

Es relevante ahora porque permite ejecutar un modelo medico multimodal con contexto largo en equipos Apple Silicon mediante mlx-vlm, con una perdida de fidelidad medida y documentada frente al BF16 exacto (KL de 0,342 en WikiText-2 y 0,334 en held-out). La contrapartida es una degradacion notable de la precision top-1 respecto a las variantes de 4, 6 y 8 bits del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Gemma 4 E4B) con vision SigLIP y audio Conformer; LM de 42 capas con PLE y KV-sharing |
| Parametros totales | 7.941.100.874 |
| Parametros activos | No aplica (variante densa E4B; el modelo base tiene una variante MoE A4B de 26B separada) |
| Longitud de contexto | Hasta 128K tokens (modelo base) |
| Tipos de cuantizacion | Afín de 3 bits en MLX (grupos), con vision y audio en BF16; existen variantes 4, 6 y 8 bits del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | safetensors, formato MLX (`format="mlx"`) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Gemma 4 sin modificaciones: un transformer decoder-only denso de 42 capas con PLE (per-layer embeddings) y KV-sharing. A esto se anaden dos codificadores multimodales, SigLIP para imagen y Conformer para audio, que en esta cuantizacion se conservan en BF16 sin tocar. El modelo es instruction-tuned y esta post-entrenado a partir del LLM de Gemma 4; la model card del autor no detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset, por lo que esos datos no estan disponibles.

La innovacion tecnica de esta publicacion esta en el proceso de cuantizacion, no en el modelo: se aplica un esquema de Optimal Brain Surgeon (OBS) con Hessiano completo en dos pasadas, usando activaciones de prefijo cuantizado capa a capa (128 x 2048 tokens de un corpus multilingue, de codigo y tecnico disjunto de las particiones de evaluacion), ordenacion de saliencia por grupo y dentro del grupo, y un refit acoplado de (scale, bias) mediante Gauss-Seidel con 4 barridos y una guarda monotona por fila frente al redondeo RTN estandar. El resultado es un checkpoint MLX sin sobrecoste en tiempo de ejecucion.

## Capacidades

- Generacion de texto y razonamiento conversacional en el dominio medico.
- Comprension de imagen medica mediante el codificador SigLIP (image-text-to-text).
- Comprension de audio mediante el codificador Conformer.
- Razonamiento clinico multi-paso, segun la orientacion del modelo base hacia flujos de trabajo clinicos reales.
- Conversacion multi-turno con contexto de hasta 128K tokens.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: la model card no lo detalla para esta variante; no disponible.

## Casos de uso

- Resumen de hallazgos de imagenologia: el modelo puede recibir una radiografia o imagen medica junto a una consulta textual y generar un resumen de hallazgos (por ejemplo, signos de neumonia), aprovechando el pipeline image-text-to-text y el codificador SigLIP en BF16.
- Asistente clinico local en Apple Silicon: al ocupar 4,568 GB, puede ejecutarse en un Mac con memoria unificada mediante mlx-vlm, lo que permite prototipar aplicaciones medicas sin depender de la nube.
- Triage documental con contexto largo: gracias a la ventana de 128K tokens del modelo base, puede procesar historiales o informes extensos y responder preguntas sobre ellos en una sola pasada.
- Analisis de notas de voz clinicas: el codificador de audio Conformer permite transcribir y razonar sobre grabaciones de consulta dentro del mismo modelo.
- Educacion medica y simulacion de casos: generacion de explicaciones y dialogos sobre casos clinicos para formacion, con la ventaja de un despliegue local y bajo coste de memoria.
- Evaluacion comparativa de cuantizaciones: util como checkpoint de referencia para medir el impacto de 3 bits frente a 4, 6 y 8 bits en tareas medicas, usando las metricas KL y top-1 publicadas.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente al checkpoint BF16 exacto, evaluadas en PyTorch FP32 log-softmax sobre 80 fragmentos de WikiText-2, 39 de chat y 40 held-out, con contexto de 512 tokens.

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 3bit | 4,568 GB | 0,342485 (76,84%) | 0,341373 (79,71%) | 0,334280 (77,44%) |
| Xylolabs MLX 4-bit | 5,139 GB | 0,161905 (84,03%) | 0,122656 (88,15%) | 0,160928 (84,60%) |
| Xylolabs MLX 6-bit | 7,021 GB | 0,034923 (93,37%) | 0,013198 (96,60%) | 0,023754 (94,56%) |
| Xylolabs MLX 8-bit | 8,887 GB | 0,015266 (95,88%) | 0,005897 (98,12%) | 0,012237 (96,51%) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 4,6 GB solo para los pesos; anadir overhead de activaciones y cache KV, que crece con el contexto (hasta 128K tokens).
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (series M1 a M4 con memoria unificada). En GPUs NVIDIA no es el formato nativo.
- Cabe en hardware de consumo: si, en Macs con al menos 8 GB de memoria unificada, aunque se recomienda 16 GB o mas para contextos largos.
- Opciones de despliegue: mlx-vlm / mlx-lm (soporte nativo). Otros runtimes (vLLM, llama.cpp, Ollama, TGI) no estan indicados en la informacion disponible para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Precision relativa |
|---|---:|---|---|---|---|
| Xylolabs medgemma-2-E4B-it MLX 3bit | 7,94B (4,568 GB) | 128K | MLX safetensors | HAI-DEF | Top-1 held-out 77,44% |
| Xylolabs medgemma-2-E4B-it MLX 4bit | 7,94B (5,139 GB) | 128K | MLX safetensors | HAI-DEF | Top-1 held-out 84,60% |
| Xylolabs medgemma-2-E4B-it MLX 6bit | 7,94B (7,021 GB) | 128K | MLX safetensors | HAI-DEF | Top-1 held-out 94,56% |
| google/medgemma-2-E4B-it (BF16) | 7,94B | 128K | safetensors | HAI-DEF | Referencia (100%) |

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la fidelidad de forma significativa: el top-1 held-out baja al 77,44% frente al 84,60% de la variante de 4 bits y al 96,51% de la de 8 bits. Para uso clinico real conviene valorar 4 bits o superior.
- Solo el LM de texto esta cuantizado; vision y audio permanecen en BF16, por lo que el ahorro de memoria se concentra en el componente de lenguaje.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en un dominio de alta responsabilidad como el medico. No debe usarse como sustituto del juicio clinico.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de idioma: los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: la licencia HAI-DEF Terms of Use de Google impone condiciones especificas para uso comercial y sanitario; es necesario revisar los terminos antes de desplegar.
- El formato MLX limita el despliegue a entornos Apple Silicon; no es portable directamente a CUDA sin conversion.
- Modelo base con fecha de publicacion posterior a la creacion de esta ficha segun los metadatos del repositorio; conviene verificar la revision `394ee9f08c07` citada por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Variante 4 bits: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-8bit
- Benchmarks del autor: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-3bit/blob/main/BENCHMARKS.md
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentacion MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- GitHub MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
