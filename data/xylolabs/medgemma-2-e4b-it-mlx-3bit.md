# Xylolabs/medgemma-2-E4B-it-MLX-3bit

## Resumen

medgemma-2-E4B-it-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo multimodal medico google/medgemma-2-E4B-it, publicada por el usuario Xylolabs. El modelo base es la variante compacta de la familia MedGemma 2 de Google, construida sobre la arquitectura Gemma 4 (transformer decoder-only denso) y especializada en comprension de texto e imagen de ambito clinico. Esta version reduce el checkpoint original a 4,568 GB mediante cuantizacion afina de 3 bits con preservacion de los codificadores de vision (SigLIP) y audio (Conformer) en BF16.

El interes practico de esta ficha radica en que permite ejecutar un modelo medico multimodal en hardware Apple Silicon con un consumo de memoria muy contenido, manteniendo una fidelidad declarada frente al BF16 original de aproximadamente 76-79% de top-1 en las evaluaciones de calibracion. La cuantizacion emplea una tecnica de Optimal Brain Surgeon (OBS) con Hessianos completos y refit Gauss-Seidel de escalas y sesgos, en lugar del redondeo simple (RTN) habitual.

El modelo soporta ventanas de contexto de hasta 128K tokens segun la model card del modelo base, y esta pensado para despliegues en edge, movil y entornos locales de desarrollador. La licencia es la Health AI Developer Foundations (HAI-DEF) de Google, con restricciones especificas para uso comercial en el ambito sanitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Gemma 4 E4B), con encoder de vision SigLIP y encoder de audio Conformer |
| Parametros totales | 7.941.100.874 (pesos almacenados en safetensors); el modelo base se describe como "4B efectivos" |
| Parametros activos | No aplica (variante densa; la variante MoE es la 26B A4B) |
| Longitud de contexto | Hasta 128K tokens (segun model card del modelo base) |
| Tipos de cuantizacion | 3 bits afina (MLX affine) con OBS de Hessiano completo y refit Gauss-Seidel; codificadores de vision y audio en BF16 |
| Idiomas soportados | No disponible (la model card no detalla el listado de idiomas) |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use de Google) |
| Formato de pesos | safetensors en formato MLX (`format="mlx"`), compatible con mlx-lm y mlx-vlm |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Gemma 4 sin modificaciones estructurales: un transformer decoder-only denso de 42 capas con Per-Layer Embeddings (PLE) y comparticion de KV (KV-sharing), acompanado de un encoder visual SigLIP y un encoder de audio Conformer. La variante E4B esta disenada para despliegues en edge y movil, con un tamano efectivo de 4B parametros y contexto de hasta 128K tokens. Google indica que MedGemma 2 se entrena sobre datos medicos de texto e imagen y se publica como checkpoint instruction-tuned, aunque la model card disponible no detalla el volumen exacto de tokens ni la composicion del dataset.

La contribucion especifica de esta publicacion es el proceso de cuantizacion. Se aplica una cuantizacion afina de 3 bits en formato MLX con dos pasadas de OBS sobre Hessianos de activacion por prefijo cuantizado (128 x 2048 tokens de un corpus multilingue, de codigo y tecnico disjunto de las evaluaciones), ordenacion de saliencia por grupo y dentro de grupo, y un refit acoplado de escalas y sesgos con 4 barridos Gauss-Seidel y guarda monotona por fila frente a RTN. Los codificadores de vision y audio se mantienen en BF16 sin cuantizar, de modo que las capacidades multimodales no se degradan por la compresion.

## Capacidades

- Generacion de texto y razonamiento clinico sobre contenido medico, con modo de razonamiento segun la model card del modelo base.
- Comprension de imagen medica (image-text-to-text) mediante el encoder SigLIP preservado en BF16: interpretacion de hallazgos en radiologia y otras modalidades.
- Procesamiento de audio mediante el encoder Conformer, tambien preservado en BF16.
- Conversacion multi-turno con contexto de hasta 128K tokens.
- Capacidades multilingues: la model card no detalla el listado, pero el corpus de calibracion incluye contenido multilingue.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: la model card del modelo base menciona razonamiento, pero no se detalla el soporte de agentes.
- Ejecucion local en Apple Silicon mediante mlx-vlm y mlx-lm, sin sobrecoste en tiempo de ejecucion por el formato MLX.

## Casos de uso

- Asistente clinico local en portatil Apple Silicon: el modelo cabe en 4,568 GB de pesos y puede ejecutarse con mlx-vlm en un Mac con memoria unificada de 16 GB o superior, permitiendo prototipado de aplicaciones medicas sin enviar datos a la nube.
- Resumen de hallazgos de imagen: dado un estudio radiologico y una pregunta en lenguaje natural, el modelo genera un resumen de hallazgos clave; el encoder SigLIP en BF16 conserva la calidad de representacion visual pese a la cuantizacion del LM.
- Triage de consultas medicas multi-turno: con 128K tokens de contexto puede mantener historiales de paciente extensos y documentos clinicos adjuntos en una sola ventana.
- Documentacion clinica asistida: transcripcion y analisis de audio de consulta gracias al encoder Conformer, seguido de generacion de notas estructuradas.
- Investigacion y educacion medica: despliegue en entornos academicos con hardware limitado para experimentar con modelos medicos multimodales sin infraestructura de GPU dedicada.
- Evaluacion de pipelines de cuantizacion: este checkpoint sirve como referencia para comparar tecnicas de cuantizacion (OBS + Gauss-Seidel frente a RTN) en modelos multimodales medicos, con metricas KL y top-1 publicadas por tamano.
- Prototipado de aplicaciones de salud en movil o edge: al ser una variante compacta de 4B efectivos con contexto largo, encaja en escenarios de inferencia local con requisitos de privacidad estrictos.

## Benchmarks y rendimiento

La model card de esta cuantizacion publica metricas de fidelidad frente al checkpoint BF16 original, evaluadas en PyTorch FP32 log-softmax sobre 80 fragmentos de WikiText-2, 39 de chat y 40 held-out a contexto 512:

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) |
|---|---:|---:|---:|---:|
| Xylolabs OBS + Gauss-Seidel 3bit (este repo) | 4,568 GB | 0,342485 (76,84%) | 0,341373 (79,71%) | 0,334280 (77,44%) |
| Xylolabs OBS + Gauss-Seidel 4bit | 5,139 GB | 0,161905 (84,03%) | 0,122656 (88,15%) | 0,160928 (84,60%) |
| nativ-community RTN 4bit | 5,155 GB | 0,860323 (65,21%) | 0,409720 (78,72%) | 0,751016 (68,86%) |
| nativ-community RTN 6bit | 7,021 GB | 0,086856 (88,24%) | 0,033124 (93,87%) | 0,070765 (90,00%) |
| Xylolabs OBS + Gauss-Seidel 6bit | 7,021 GB | 0,034923 (93,37%) | 0,013198 (96,60%) | 0,023754 (94,56%) |
| nativ-community RTN 8bit | 8,887 GB | 0,020256 (94,78%) | 0,007510 (97,51%) | 0,020826 (95,17%) |
| Xylolabs OBS + Gauss-Seidel 8bit | 8,887 GB | 0,015266 (95,88%) | 0,005897 (98,12%) | 0,012237 (96,51%) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, MedQA, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 4,568 GB; con overhead de ejecucion en MLX, se recomienda un minimo de 8 GB de memoria unificada, y 16 GB para trabajar con contextos largos o imagenes de alta resolucion.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y superiores) con memoria unificada; el formato MLX no esta pensado para GPUs NVIDIA o AMD.
- Cabe en GPU consumer: si, en cualquier Mac con chip Apple Silicon y al menos 8-16 GB de memoria unificada.
- Opciones de despliegue: mlx-vlm y mlx-lm (`python -m mlx_vlm.generate --model Xylolabs/medgemma-2-E4B-it-MLX-3bit ...`); no es compatible directamente con vLLM, llama.cpp, Ollama o TGI por el formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medgemma-2-E4B-it-MLX-3bit (este) | 7,94B almacenados (4B efectivos) | 128K | MLX safetensors, 4,568 GB | HAI-DEF | Hugging Face (Xylolabs) |
| google/medgemma-2-E4B-it (BF16) | 4B efectivos | 128K | safetensors BF16, ~8-9 GB estimado | HAI-DEF | Hugging Face (Google) |
| Variante 4bit Xylolabs | 7,94B almacenados | 128K | MLX safetensors, 5,139 GB | HAI-DEF | Hugging Face (Xylolabs) |
| Variante 8bit Xylolabs | 7,94B almacenados | 128K | MLX safetensors, 8,887 GB | HAI-DEF | Hugging Face (Xylolabs) |

La comparativa con modelos medicos de otros fabricantes (por ejemplo, variantes de LLaVA-Med o Med-Flamingo) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 3 bits degrada la fidelidad respecto al BF16: top-1 de 76,84% en WikiText-2 y 77,44% en held-out, frente a 84-88% de la variante 4bit; para tareas clinicas sensibles se recomienda la version 4bit o 6bit.
- Modelo de investigacion y asistencia: no es un dispositivo medico y no debe usarse para diagnostico o decision clinica sin supervision profesional.
- Riesgo de alucinacion en contenido medico: la model card del modelo base no publica tasas de alucinacion, pero es un riesgo conocido en modelos generativos de dominio sanitario.
- Licencia HAI-DEF con restricciones: el uso comercial esta sujeto a los terminos de Google Health AI Developer Foundations, que pueden exigir condiciones adicionales para despliegues en produccion sanitaria.
- Idioma: la model card no detalla el listado de idiomas soportados; el rendimiento en castellano no esta verificado.
- Formato MLX exclusivo: no se puede desplegar en infraestructura NVIDIA sin reconvertir los pesos, lo que limita su uso en servidores tradicionales.
- Solo disponible en Apple Silicon: requiere macOS con chip M-series; no funciona en Linux ni Windows de forma nativa.
- Sin datos de benchmarks de tareas clinicas publicados para esta cuantizacion concreta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentacion MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Coleccion MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- Repositorio GitHub de Google Health: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/
- Model card de MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card de MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
