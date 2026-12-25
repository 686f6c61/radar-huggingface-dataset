# Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit

## Resumen

MedGemma 2 26B A4B IT MLX 8bit es la version cuantizada a 8 bits en formato MLX del modelo multimodal medico `google/medgemma-2-26B-A4B-it`, publicada por Xylolabs para su uso con `mlx-lm` y `mlx-vlm` en hardware Apple Silicon. El modelo base es un Mixture-of-Experts (MoE) instruct-tuned construido sobre la arquitectura Gemma 4 sin modificaciones estructurales, con 26B de parametros totales y aproximadamente 4B de parametros activos por token, disenado para despliegues en servidores hospitalarios on-premise y nube privada.

La cuantizacion se ha realizado con el metodo OBS en dos pasadas mas un reajuste de escalas y sesgos, manteniendo los pesos del codificador de vision (SigLIP) en BF16 sin cuantizar, lo que preserva la precision en tareas de imagen-texto. El repositorio ocupa 27,957 GB y declara tasas de acuerdo top-1 frente al modelo en BF16 del 87,44% en WikiText-2, 92,26% en conversacion y 89,24% en texto retenido.

La relevancia actual reside en que permite ejecutar localmente un modelo medico multimodal de razonamiento de 26B en estaciones de trabajo con Apple Silicon, evitando el envio de datos clinicos a servicios externos y cumpliendo con las restricciones de la licencia HAI-DEF que rigen tanto el modelo base como esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 Mixture-of-Experts multimodal (texto + vision); codificador de vision SigLIP en BF16 |
| Parametros totales | 26B (el repo declara 26B en el identificador; recuento de parametros no verificado) |
| Parametros activos | Aproximadamente 4B por token (variante A4B) |
| Longitud de contexto | No disponible en la informacion proporcionada (la variante hermana E4B declara hasta 128K tokens) |
| Tipos de cuantizacion | 8 bits MLX con metodos OBS en dos pasadas y reajuste de escala/sesgo; codificador de vision en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use; el termino `license:other` con identificador `health-ai-developer-foundations` |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 4 sin modificaciones de base, en una configuracion MoE instruct-tuned. El checkpoint base, `google/medgemma-2-26B-A4B-it`, es un modelo mixto de imagen y texto que acepta entrada visual y textual (`pipeline_tag: image-text-to-text`) y es capaz de razonamiento sobre contenido medico. Google lo describe como el salto de MedGemma desde "question answering multimodal pasivo" hacia modeles con capacidad de razonamiento para flujos clinicos reales, aunque en la informacion disponible no se detalla el numero de tokens de entrenamiento, la composicion del corpus, ni si hubo etapas de RLHF o DPO.

La cuantizacion aplicada por Xylolabs incorpora dos decisiones tecnicas destacables: (1) preservar los codificadores de vision y audio en BF16 sin cuantizar, lo que mantiene la precision de las tareas visuales en un modelo cuyo caso de uso principal es la imagen medica; y (2) un esquema OBS (Optimal Brain Quantization) en dos pasadas con refit posterior de escalas y bias. Los pesos son compatibles con el runtime MLX mediante `mlx-lm` y `mlx-vlm`.

## Capacidades

- Generacion de texto y vision-lenguaje (`image-text-to-text`), orientada a contenido clinico y medico.
- Razonamiento en multiples pasos, segun la descripcion del autor ("reasoning-capable models"), con soporte de modo conversacional e instruct.
- Comprension de imagenes medicas mediante el codificador SigLIP preservado en BF16.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de audio: el autor menciona un codificador de audio en BF16, pero la `pipeline_tag` es `image-text-to-text` y no se detalla soporte de audio en produccion.
- Razonamiento multi-agente o workflows de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Resumen de informes de imagen medica: dado un texto e imagen (por ejemplo, radiologia de torax), el modelo genera un resumen de hallazgos principales; el repositorio incluye el ejemplo literal `"Summarize key imaging findings for pneumonia."`, lo que indica que el caso de uso de imagen-texto es el previsto.
- Despliegue on-premise en hospitales: gracias a la cuantizacion 8 bits y el runtime MLX, el modelo puede ejecutarse localmente en una estacion de trabajo Apple Silicon sin enviar datos de pacientes a la nube, cumpliendo con la licencia HAI-DEF.
- Asistencia clinica conversacional multi-turno: el checkpoint `-it` es instruct-tuned y conversacional, adecuado para sesiones de preguntas y respuestas con profesionales sanitarios.
- Prototipado de aplicaciones de salud con desarrolladores: la model card incluye instrucciones "Slowstart for humans" con un unico prompt de linea de comandos para lanzar inferencia via `mlx_vlm.generate`, lo que reduce la friccion de adopcion.
- Integracion en pipelines de evaluacion comparativa: al estar cuantizado en 8 bits y haber sido medido frente al BF16 con metricas de divergencia KL top-1, es util como punto de comparacion en estudios de cuantizacion sobre modelos medicos.
- Razonamiento en contextos de investigacion medica: dado el soporte de `mlx-vlm` y la arquitectura MoE, puede emplearse en entornos de investigacion con aceleracion Apple Silicon para tareas de comprension de imagen y texto.
- Despliegue con codigo via agentes: la tarjeta incluye un prompt para agentes de programacion que ejecutan la instalacion, lo que facilita la automatizacion del arranque del modelo en entornos de desarrollo.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son las metricas de fidelidad de cuantizacion frente al modelo BF16, medidas en NVIDIA H200 con PyTorch:

| Build | Tamano | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| **Xylolabs 8bit** | 27.957 GB | 0.113084 (87.44%) | 0.071283 (92.26%) | 0.097301 (89.24%) |
| Xylolabs MLX 3-bit | 12.953 GB | 0.262191 (79.31%) | 0.318644 (82.16%) | 0.223417 (82.44%) |
| Xylolabs MLX 4-bit | 15.346 GB | 0.239316 (80.50%) | 0.286998 (83.30%) | 0.212312 (83.40%) |
| Xylolabs MLX 6-bit | 21.651 GB | 0.133846 (86.24%) | 0.101730 (90.50%) | 0.110569 (88.30%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 27,957 GB, lo que orienta un requisito de memoria unificada en el orden de 28 GB o mas para cargar los pesos en memoria.
- VRAM equivalente: al ser un formato MLX, el modelo esta pensado para memoria unificada de Apple Silicon (chip M-series). No se indican requisitos de VRAM para GPU NVIDIA en la informacion proporcionada.
- GPU recomendadas: no hay recomendaciones especificas en la informacion disponible. Brahms mediciones del autor se hicieron en NVIDIA H200 con PyTorch para evaluar fidelidad de cuantizacion, no para despliegue productivo del modelo MLX.
- Cabe en GPU de consumo: en Apple Silicon, si el sistema dispone de al menos ~28 GB de memoria unificada; no disponible para GPU consumer discretas.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (runtime oficial indicado); `llama.cpp`, vLLM, Ollama y TGI no se mencionan en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs medgemma-2-26B-A4B-it-MLX-8bit (este) | 26B / ~4B activos | No disponible | 87,44% top-1 en WikiText-2 frente a BF16 | HAI-DEF Terms of Use | Hugging Face, runtime MLX |
| Xylolabs medgemma-2-26B-A4B-it-MLX-6bit | 26B / ~4B activos | No disponible | 86,24% top-1 en WikiText-2 | HAI-DEF Terms of Use | Hugging Face, runtime MLX |
| Xylolabs medgemma-2-26B-A4B-it-MLX-4bit | 26B / ~4B activos | No disponible | 80,50% top-1 en WikiText-2 | HAI-DEF Terms of Use | Hugging Face, runtime MLX |
| google/medgemma-2-26B-A4B-it (BF16) | 26B / ~4B activos | No disponible | Referencia BF16 | HAI-DEF Terms of Use | Hugging Face, ecosistema Google |

No se dispone de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: como modelo instruct de salud, puede generar contenido clinicamente incorrecto; la informacion proporcionada no cuantifica este riesgo.
- El modelo es una cuantizacion, no el original; las metricas de KL y top-1 muestran divergencia respecto al BF16 (hasta un 12,56% de desacuerdo top-1 en WikiText-2), lo que puede traducirse en degradacion en tareas sensibles.
- Longitud de contexto no confirmada en la informacion disponible; no asumir ventanas largas sin verificacion.
- Idiomas soportados no disponibles; no asumir soporte multilingue.
- Restricciones de licencia: la licencia HAI-DEF Terms of Use incluye las restricciones de la Seccion 3.2 y una Prohibited Use Policy que aplican a todo uso y redistribucion. No es una licencia permisiva generica y puede impedir usos comerciales concretos.
- Para produccion: es una cuantizacion comunitaria (Xylolabs) de un modelo de Google; el codigo de cuantizacion, la calibracion y el mantenimiento no estan respaldados por el autor original. Verificar `/BENCHMARKS.md`, `NOTICE` y `PROHIBITED_USE_POLICY.md` antes de desplegar.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de los pesos ni la VRAM a partir de el; la medida fiable es el tamano del repo (27,957 GB).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Run guide / Model Zoo: https://modelzoo.xylolabs.com/m/medgemma-2-26b-a4b-it-mlx-8bit/
- Repositorio mlx-vlm de Neywa-Labs: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio tensix-bfp-gptq de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/
- Licencia HAI-DEF Terms of Use: https://developers.google.com/health-ai-developer-foundations/terms
- Google Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Coleccion Hugging Face de MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- GitHub de Google Health: https://github.com/google-health/medgemma
- Launch Blog: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Research Blog: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentacion de MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Variantes cuantizadas hermanas: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit, https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit, https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit
- Referencias citadas en la model card (arXiv): 2604.05081, 2405.03162, 2601.13918, 2308.16458, 2410.21591, 2605.20176, 2506.04405, 2505.11733, 2412.19260, 2203.14371, 2009.13081, 2603.09018, 1909.06146, 2511.15718, 2510.01179, 2411.15640, 1605.01397, 2404.05590, 2102.09542
- Model cards previas de MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1 y https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
