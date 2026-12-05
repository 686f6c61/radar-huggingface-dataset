# Xylolabs/medgemma-2-E4B-it-MLX-4bit

## Resumen

MedGemma 2 E4B IT es un modelo multimodal (imagen, audio y texto) desarrollado por Google dentro de la familia MedGemma, orientado a tareas de comprensión de texto e imagen de ambito medico. Se construye sobre la arquitectura Gemma 4 sin modificaciones estructurales y se distribuye como checkpoint instruction-tuned de tamano efectivo 4B, pensado para despliegues en edge, movil y entornos locales. Esta ficha concreta describe la cuantizacion MLX de 4 bits publicada por Xylolabs, una conversion del checkpoint oficial `google/medgemma-2-E4B-it` al formato MLX para ejecucion eficiente en Apple Silicon.

La relevancia de esta version radica en el metodo de cuantizacion: frente a la cuantizacion RTN (round-to-nearest) habitual, Xylolabs aplica un esquema OBS (Optimal Brain Surgeon) con Hessian completo en dos pasadas y un refit Gauss-Seidel de `(scale, bias)`, preservando los codificadores de vision (SigLIP) y audio (Conformer) en BF16. El resultado es un payload de 5,139 GB con una divergencia KL frente al BF16 de referencia muy inferior a la de la alternativa RTN de tamano similar.

El modelo conserva la ventana de contexto de hasta 128K tokens del E4B original y anade capacidades de razonamiento respecto a MedGemma 1. Su licencia HAI-DEF (Health AI Developer Foundations) restringe el uso a aplicaciones sanitarias y exige cumplimiento de terminos especificos, lo que condiciona su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), multimodal con vision SigLIP y audio Conformer |
| Parametros totales | 7.941.100.874 (checkpoint cuantizado; tamano efectivo declarado 4B) |
| Parametros activos | no aplica (variante densa; el MoE A4B es un checkpoint distinto) |
| Longitud de contexto | hasta 128K tokens |
| Tipos de cuantizacion | 4 bits afine (MLX), con vision y audio en BF16; existen builds 3, 6 y 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | safetensors en formato MLX (`format="mlx"`), libreria mlx / mlx-vlm |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura de Gemma 4: un transformer decoder-only denso de 42 capas con PLE (per-layer embeddings) y comparticion de KV (KV-sharing), sin modificaciones respecto al modelo Gemma 4 subyacente. La modalidad visual se procesa con un codificador SigLIP y la de audio con un codificador Conformer. En esta build de Xylolabs, ambos codificadores se mantienen en BF16 sin cuantizar, de modo que solo el LM de texto se cuantiza a 4 bits.

El proceso de cuantizacion emplea Hessians de activacion del prefijo cuantizado por capas (128 x 2048 tokens de un corpus multilingue, de codigo y tecnico disjunto de las particiones de evaluacion), ordenacion de saliencia por grupo y por activacion intra-grupo, y un refit acoplado de `(scale, bias)` con cuatro barridos Gauss-Seidel, con una guarda monotona estricta por fila frente a RTN. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de texto y razonamiento clinico en formato instruction-tuned.
- Comprension de imagen medica (radiologia y otras modalidades) mediante el codificador SigLIP.
- Comprension de audio a traves del codificador Conformer.
- Capacidades multimodales de image-text-to-text y audio-text-to-text.
- Ventana de contexto de hasta 128K tokens, adecuada para historiales clinicos extensos.
- Modo de razonamiento (reasoning) heredado de MedGemma 2, orientado a flujos clinicos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Resumen de hallazgos de imagen: el modelo puede recibir una radiografia o estudio y generar un resumen estructurado de hallazgos, aprovechando el codificador SigLIP preservado en BF16.
- Asistencia a la documentacion clinica: con 128K tokens de contexto puede resumir historiales largos y notas de evolucion en un unico pase.
- Triaje de informes radiologicos: clasificacion y priorizacion de estudios segun hallazgos sospechosos, para su revision posterior por personal facultativo.
- Despliegue local en Apple Silicon: al estar en formato MLX 4 bits (5,139 GB), permite prototipado y demos en portatiles Mac sin GPU dedicada.
- Investigacion en IA medica multimodal: base para experimentos de evaluacion de razonamiento clinico con imagen y texto en entornos academicos.
- Procesamiento de audio clinico: transcripcion y analisis de consultas o dictados medicos gracias al codificador Conformer.
- Educacion y formacion medica: generacion de explicaciones y preguntas de repaso sobre casos con imagen asociada.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Lo que si aporta son metricas de fidelidad de la cuantizacion frente al BF16 de referencia, evaluadas en FP32 log-softmax sobre 80 fragmentos de WikiText-2, 39 de chat y 40 held-out con contexto de 512 tokens:

| Build | Tamano | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs OBS 3bit | 4,568 GB | 0,342485 (76,84%) | 0,341373 (79,71%) | 0,334280 (77,44%) |
| Xylolabs OBS 4bit (este repo) | 5,139 GB | 0,161905 (84,03%) | 0,122656 (88,15%) | 0,160928 (84,60%) |
| nativ-community RTN 4bit | 5,155 GB | 0,860323 (65,21%) | 0,409720 (78,72%) | 0,751016 (68,86%) |
| nativ-community RTN 6bit | 7,021 GB | 0,086856 (88,24%) | 0,033124 (93,87%) | 0,070765 (90,00%) |
| Xylolabs OBS 6bit | 7,021 GB | 0,034923 (93,37%) | 0,013198 (96,60%) | 0,023754 (94,56%) |
| nativ-community RTN 8bit | 8,887 GB | 0,020256 (94,78%) | 0,007510 (97,51%) | 0,020826 (95,17%) |
| Xylolabs OBS 8bit | 8,887 GB | 0,015266 (95,88%) | 0,005897 (98,12%) | 0,012237 (96,51%) |

Frente a la build RTN de 4 bits de tamano practicamente identico, esta version reduce la KL de WikiText-2 un 81,2% y la held-out un 78,6%.

## Requisitos de hardware

- VRAM/ memoria unificada: el payload safetensors ocupa 5,139 GB; para inferencia conviene disponer de al menos 8-12 GB de memoria unificada considerando cache KV y contexto.
- Plataforma objetivo: Apple Silicon (M1/M2/M3/M4) mediante MLX; no es un formato para GPU NVIDIA.
- Cabe en consumer hardware: si, en Mac con 16 GB o mas de memoria unificada; en 8 GB puede ser ajustado para contextos largos.
- Opciones de despliegue: `mlx-vlm` (`python -m mlx_vlm.generate`) y `mlx-lm`; no compatible directamente con vLLM, TGI, llama.cpp u Ollama sin conversion adicional.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs medgemma-2-E4B-it MLX 4bit (este) | 7,94B (efectivo 4B) | 128K | 4 bits OBS, vision/audio BF16 | HAI-DEF | MLX safetensors |
| nativ-community medgemma-2-E4B-it 4bit (RTN) | 7,94B (efectivo 4B) | 128K | 4 bits RTN | HAI-DEF | safetensors |
| google/medgemma-2-E4B-it (BF16) | 7,94B (efectivo 4B) | 128K | sin cuantizar | HAI-DEF | safetensors |
| google/medgemma-2-26B-A4B-it (MoE) | 26B (4B activos) | 256K | sin cuantizar | HAI-DEF | safetensors |

La diferencia clave entre las builds de 4 bits es la fidelidad: la version OBS de Xylolabs obtiene una KL held-out de 0,160928 frente a 0,751016 de la RTN, con un tamano casi identico.

## Limitaciones y advertencias

- Licencia HAI-DEF: el uso comercial esta sujeto a los terminos de Health AI Developer Foundations de Google; no es una licencia open source permisiva.
- No es un dispositivo medico: el modelo no sustituye el juicio clinico y no debe usarse para diagnostico autonomo sin validacion y supervision profesional.
- Riesgo de alucinacion: como todo LLM, puede generar hallazgos o afirmaciones clinicas incorrectas con aparente seguridad.
- Sesgos: no se documentan en la informacion disponible los sesgos de los datos de entrenamiento del modelo base.
- Idiomas soportados: no disponible; el rendimiento fuera del ingles puede degradarse.
- Perdida de precision por cuantizacion: aunque reducida, la KL held-out de 0,160928 implica una divergencia no nula respecto al BF16; para uso clinico critico conviene evaluar la build de 6 u 8 bits.
- Compatibilidad limitada: el formato MLX solo se ejecuta en Apple Silicon; no hay soporte directo en ecosistemas CUDA.
- Tool calling, agentes y multilingue: sin confirmacion en la informacion proporcionada; no asumir estas capacidades sin validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Coleccion MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- Repositorio GitHub: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentacion: https://developers.google.com/health-ai-developer-foundations/medgemma
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Pagina de Gemma 4: https://gemma.ai/models/gemma-4/
- Model card de MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card de MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
