# Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit

## Resumen

MedGemma 2 26B A4B es un modelo multimodal de Google, construido sobre la arquitectura Gemma 4 y especializado en comprension de texto e imagen de ambito medico. Se distribuye como un Mixture-of-Experts (MoE) de 26B parametros totales con aproximadamente 4B parametros activos por token, disenado para despliegues en servidores on-premises hospitalarios y nubes privadas, con una ventana de contexto de hasta 256K tokens. Esta ficha describe la cuantizacion de 6 bits realizada por Xylolabs para el ecosistema MLX (Apple Silicon), no el checkpoint original de Google.

La relevancia de esta variante concreta reside en su metodo de cuantizacion: frente al redondeo clasico (RTN), Xylolabs aplica un algoritmo de Optimal Brain Surgeon (OBS) con Hessianos completos y un refit de `(scale, bias)` por Gauss-Seidel. Segun la model card, esto reduce la divergencia KL frente al BF16 de referencia en un 20,3% en WikiText-2 y un 17,8% en un conjunto held-out, manteniendo el mismo tamano de payload (21,651 GB) que la cuantizacion RTN equivalente.

El modelo base combina un codificador de vision SigLIP y un LM MoE de texto con 30 capas, 128 expertos enrutados (top-8) y un MLP denso. Esta pensado para tareas clinicas que requieren razonamiento multimodal, no solo respuesta pasiva a preguntas, y su licencia HAI-DEF impone condiciones especificas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4) + vision encoder SigLIP; MoE con 30 capas, 128 expertos enrutados top-8 + MLP denso |
| Parametros totales | 25.805.936.206 (~25,8B) |
| Parametros activos | ~4B por token (variante A4B) |
| Longitud de contexto | Hasta 256K tokens (modelo base) |
| Tipos de cuantizacion | 6 bits afin (MLX affine), vision y audio en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | safetensors (formato MLX, `format="mlx"`) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only que reutiliza la arquitectura Gemma 4 sin modificaciones estructurales, segun la model card de Google. Incorpora un codificador de vision SigLIP para el procesamiento de imagenes medicas y un LM de texto con estructura MoE: 30 capas, 128 expertos enrutados con activacion top-8 y un MLP denso compartido. La variante A4B activa aproximadamente 4B parametros por token, lo que reduce el coste computacional por inferencia frente a un modelo denso de 26B. La model card menciona tambien un codificador de audio, aunque no detalla su papel en las tareas descritas.

Sobre el entrenamiento del modelo base, la informacion disponible no especifica el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles en el material proporcionado. La innovacion tecnica documentada en esta ficha corresponde a la cuantizacion de Xylolabs: preservacion de vision y audio en BF16, calculo de Hessianos de activacion por prefijo cuantizado (128 x 2048 tokens de un corpus multilingue/codigo/tecnico disjunto de evaluacion), ordenacion de saliencia por grupo e intra-grupo, y un refit acoplado de `(scale, bias)` por Gauss-Seidel con 4 barridos y guarda monotona por fila frente a RTN.

## Capacidades

- Generacion de texto y razonamiento clinico sobre contenido medico, con modo de razonamiento segun la model card de Google ("reasoning-capable models").
- Comprension de imagen medica (image-text-to-text) mediante el codificador SigLIP.
- Procesamiento de audio, segun la mencion al codificador de audio en la model card.
- Razonamiento multi-paso orientado a flujos de trabajo clinicos reales.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Etiquetas think: la model card no las menciona explicitamente para esta variante.

## Casos de uso

- Resumen de hallazgos de imagen: el modelo puede recibir una radiografia o estudio de imagen y generar un resumen estructurado de hallazgos, aprovechando el codificador SigLIP y el contexto de hasta 256K tokens para incorporar historial clinico extenso en el mismo prompt.
- Asistencia a la documentacion clinica: transcripcion y sintesis de notas de consulta o informes, con el modo de razonamiento del modelo base para estructurar diagnosticos diferenciales a partir de texto largo.
- Triaje de derivaciones en servidor on-premises: despliegue en infraestructura hospitalaria privada, donde los ~4B parametros activos por token permiten atender multiples solicitudes concurrentes sin salir del perimetro de datos del centro.
- Analisis de informes con contexto largo: ingestión de historiales completos de paciente (hasta 256K tokens) para responder preguntas que requieren correlacionar episodios separados en el tiempo.
- Prototipado en Apple Silicon: la cuantizacion MLX de 6 bits (21,651 GB) permite ejecutar el modelo en Macs con memoria unificada alta para validar pipelines de vision-lenguaje antes de moverlos a produccion.
- Investigacion en cuantizacion: el repositorio sirve como referencia reproducible del metodo OBS + Gauss-Seidel, con metricas KL comparadas frente a RTN para estudiar el impacto de la cuantizacion en modelos MoE multimodales.
- Formacion medica simulada: generacion de casos y preguntas de estudio a partir de imagenes y texto, con la salvedad de que la salida requiere supervision clinica.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks clinicos estandar (MMLU, HumanEval, GSM8K, MedQA, etc.). Lo que si publica son metricas de fidelidad de la cuantizacion: divergencia KL y top-1 frente al checkpoint BF16 original, evaluadas en PyTorch FP32 log-softmax sobre 80 chunks de WikiText-2, 39 de chat y 40 held-out a 512 tokens de contexto.

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) |
|---|---:|---:|---:|---:|
| Xylolabs OBS 3bit | 12,953 GB | 0,262191 (79,31%) | 0,318644 (82,16%) | 0,223417 (82,44%) |
| nativ-community RTN 4bit | 15,346 GB | 0,547502 (71,24%) | 0,539548 (76,59%) | 0,430959 (76,02%) |
| Xylolabs OBS 4bit | 15,346 GB | 0,239316 (80,50%) | 0,286998 (83,30%) | 0,212312 (83,40%) |
| nativ-community RTN 6bit | 21,651 GB | 0,167966 (84,27%) | 0,125190 (89,33%) | 0,134481 (86,76%) |
| Xylolabs OBS 6bit (este repo) | 21,651 GB | 0,133846 (86,24%) | 0,101730 (90,50%) | 0,110569 (88,30%) |
| nativ-community RTN 8bit | 27,957 GB | 0,109541 (87,47%) | 0,086207 (91,67%) | 0,103028 (88,95%) |
| Xylolabs OBS 8bit | 27,957 GB | 0,113084 (87,44%) | 0,071283 (92,26%) | 0,097301 (89,24%) |

No se han publicado resultados de benchmarks de tareas clinicas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el payload de pesos es de 21,651 GB; se recomienda al menos 24 GB de memoria unificada o VRAM para cargar el modelo con margen para KV cache.
- El formato es MLX, por lo que el despliegue esta orientado a Apple Silicon (M-series con memoria unificada de 32 GB o superior recomendable).
- GPU NVIDIA (A100, H100, RTX 4090) no son compatibles directamente con este repositorio MLX; para esas plataformas habria que usar el checkpoint original de Google o una cuantizacion GGUF/AWQ equivalente.
- En consumer GPU: no aplica a este repo; el modelo base BF16 (25,8B parametros) no cabe en GPUs de 24 GB sin cuantizacion.
- Opciones de despliegue: `mlx-vlm` / `mlx-lm` segun la model card (`python -m mlx_vlm.generate --model Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit`). No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs medgemma-2-26B-A4B-it MLX 6bit (este repo) | 25,8B totales / ~4B activos | 256K (base) | 6 bits OBS + Gauss-Seidel | HAI-DEF | Hugging Face, MLX |
| nativ-community medgemma-2-26B-A4B-it-6bit | 25,8B totales / ~4B activos | 256K (base) | 6 bits RTN | HAI-DEF | Hugging Face |
| google/medgemma-2-26B-A4B-it (base) | 25,8B totales / ~4B activos | 256K | BF16 | HAI-DEF | Hugging Face, Model Garden |
| MedGemma 2 4B (E4B) | ~4B efectivos | 128K | BF16 (original) | HAI-DEF | Hugging Face, Model Garden |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion disponible no incluye otros modelos medicos multimodales comparables con datos verificables.

## Limitaciones y advertencias

- Modelo de ambito medico: no esta validado como dispositivo medico y sus salidas no deben usarse para decision clinica sin supervision de un profesional sanitario.
- Riesgo de alucinacion: como todo LLM, puede generar hallazgos o referencias inexistentes; la cuantizacion a 6 bits anade una divergencia adicional medible (KL de 0,134 en WikiText-2 frente a BF16).
- La licencia HAI-DEF (Health AI Developer Foundations Terms of Use) impone condiciones especificas para uso comercial y despliegue; es necesario revisar los terminos antes de integrarlo en un producto.
- Idiomas soportados no documentados en la informacion disponible; el rendimiento fuera del ingles puede degradarse.
- El repositorio es una cuantizacion de terceros (Xylolabs), no un checkpoint oficial de Google; la responsabilidad sobre la fidelidad recae en el publicador de la cuantizacion.
- Formato MLX: no es portable a ecosistemas CUDA sin reconversion.
- Sin datos publicados de benchmarks clinicos ni de evaluacion de sesgos en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Coleccion MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub de Google Health: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentacion HAI-DEF: https://developers.google.com/health-ai-developer-foundations/medgemma
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Model card de MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card de MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
