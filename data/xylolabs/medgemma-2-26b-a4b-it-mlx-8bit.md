# Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit

## Resumen

MedGemma 2 26B A4B IT MLX 8bit es la cuantizacion a 8 bits en formato MLX del modelo multimodal medico `google/medgemma-2-26B-A4B-it`, publicada por Xylolabs. El modelo base es un Mixture-of-Experts (MoE) de 26B parametros totales y aproximadamente 4B activos por token, construido sobre la arquitectura Gemma 4 sin modificaciones estructurales y orientado a texto e imagen medica en entornos sanitarios. Esta version concreta traduce los pesos a safetensors cuantizados con MLX para ejecutarse en Apple Silicon con `mlx-lm` y `mlx-vlm`.

La cuantizacion emplea un metodo OBS de dos pasadas con reajuste de escalas y sesgos, manteniendo el codificador de vision SigLIP en BF16 sin cuantizar. El repositorio ocupa 27,957 GB, frente a los 12,953 GB de la variante de 3 bits y los 15,346 GB de la de 4 bits del mismo autor, lo que la convierte en la opcion de mayor fidelidad de la familia pero tambien la mas exigente en memoria.

Su relevancia radica en que permite desplegar un modelo medico multimodal de escala 26B con ventana de 256K tokens en hardware Apple local, sin GPU de datacenter, bajo la licencia Health AI Developer Foundations de Google que restringe usos prohibidos especificos en el ambito sanitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Mixture-of-Experts (Gemma 4), multimodal texto-imagen con codificador de vision SigLIP |
| Parametros totales | 26B (segun nomenclatura del modelo base 26B-A4B) |
| Parametros activos | Aproximadamente 4B por token (MoE) |
| Longitud de contexto | Hasta 256K tokens (segun model card del modelo base) |
| Tipos de cuantizacion | 8 bits MLX con OBS de dos pasadas; vision SigLIP en BF16; disponibles variantes 3, 4 y 6 bits del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations Terms of Use (license: other) |
| Formato de pesos | Safetensors (MLX), cuantizado a 8 bits |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 4 de tipo decoder-only transformer con diseno Mixture-of-Experts en la variante 26B A4B, sin modificaciones en la arquitectura base respecto a Gemma 4. El componente LLM fue post-entrenado partiendo de Gemma 4 sobre un conjunto diverso de datos medicos desidentificados y con licencia, que incluye texto medico, pares de pregunta-respuesta medicos y datos de historia clinica en formato FHIR. El codificador de vision es SigLIP, que en esta build de Xylolabs permanece en BF16 sin cuantizar para preservar la calidad de la rama visual.

La cuantizacion aplicada es especifica de esta build: un esquema OBS (Optimal Brain Surgeon) de dos pasadas con reajuste posterior de escalas y sesgos, aplicado a los pesos del LLM mientras se deja intacto el codificador de vision. El autor indica que las puntuaciones KL publicadas inicialmente se retiraron el 2026-12-28 por haberse medido sobre textos de prueba incorrectos, por lo que no hay actualmente metricas de degradacion publicadas para esta cuantizacion.

## Capacidades

- Generacion de texto y razonamiento clinico en el dominio medico.
- Comprension de imagen medica combinada con texto (pipeline image-text-to-text): radiologia, hallazgos de imagen y resumenes de estudios.
- Conversacion multi-turno con rol de asistente medico instruido (variant `-it`).
- Razonamiento en varios pasos orientado a flujos de trabajo clinicos reales, segun la model card del modelo base.
- Procesamiento de contexto muy largo (hasta 256K tokens) para historiales extensos o documentacion clinica voluminosa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de audio u otras modalidades: no disponibles; la unica modalidad adicional confirmada es imagen.

## Casos de uso

- Resumen de estudios de imagen: el modelo recibe una radiografia o imagen medica junto a un prompt y genera un resumen estructurado de hallazgos, como el ejemplo oficial de la propia build ("Summarize key imaging findings for pneumonia").
- Apoyo a la documentacion clinica: a partir de notas e historiales en formato FHIR o texto libre, generar borradores de informes con la ventana de 256K tokens para absorber episodios completos de un paciente.
- Asistente conversacional de triaje y preguntas frecuentes en portales de salud: la variante instruida permite mantener dialogos multi-turno con contexto clinico extenso sin salir de la memoria de una estacion Apple Silicon.
- Investigacion medica y revision de literatura: preguntas y respuestas sobre corpus extensos de articulos y guias clinicas aprovechando el contexto largo y el entrenamiento especifico en texto biomedico.
- Analisis de imagenes en entornos con privacidad estricta: al ejecutarse localmente con MLX sobre un Mac, los datos de imagen no salen del dispositivo, lo que encaja en escenarios hospitalarios o de investigacion con requisitos de confidencialidad.
- Prototipado de pipelines clinicos multimodales en desarrollo: uso de `mlx-vlm` para iterar rapidamente sobre tareas de vision-texto antes de portar el modelo a infraestructura de produccion con GPU.
- Educacion medica: generacion de explicaciones y casos practicos a partir de imagenes de ejemplo, con control local del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La build de Xylolabs retiro el 2026-12-28 sus puntuaciones KL por haberse medido sobre textos de prueba incorrectos, y la informacion proporcionada del modelo base no incluye tablas de MMLU, HumanEval, GSM8K ni metricas medicas comparativas.

## Requisitos de hardware

- VRAM/memoria unificada para esta build de 8 bits: el repositorio ocupa 27,957 GB, por lo que se necesita al menos alrededor de 28 GB de memoria disponible, mas el margen para activaciones y contexto.
- Alternativas mas ligeras del mismo autor: 21,651 GB (6 bits), 15,346 GB (4 bits) y 12,953 GB (3 bits), utiles para equipos con menos memoria.
- Hardware objetivo: Apple Silicon con memoria unificada; la build esta pensada para `mlx-lm` y `mlx-vlm`, no para CUDA.
- Encaje en GPU consumer: no procede en el ecosistema Apple; en terminos de memoria equivale a un perfil de 24-32 GB o superior, por lo que la variante de 8 bits es exigente incluso en Mac de gama alta, mientras las de 4 o 6 bits son mas realistas en equipos de 16-24 GB.
- Opciones de despliegue: `mlx-vlm` (recomendado por el autor) y `mlx-lm` para el LLM; no aplican vLLM, llama.cpp ni TGI, que no consumen pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedGemma 2 26B A4B IT (original, google) | 26B totales, ~4B activos | Hasta 256K tokens | HAI-DEF Terms of Use | Hugging Face (google/medgemma-2-26B-A4B-it) |
| Xylolabs MLX 8bit (esta build) | 26B totales, ~4B activos | Hasta 256K tokens | HAI-DEF Terms of Use | Hugging Face, 27,957 GB |
| Xylolabs MLX 4bit | 26B totales, ~4B activos | Hasta 256K tokens | HAI-DEF Terms of Use | Hugging Face, 15,346 GB |
| Xylolabs MLX 3bit | 26B totales, ~4B activos | Hasta 256K tokens | HAI-DEF Terms of Use | Hugging Face, 12,953 GB |
| MedGemma 2 4B (E4B) | 4B efectivos (denso) | Hasta 128K tokens | HAI-DEF Terms of Use | Hugging Face (coleccion medgemma-2 de Google) |

Rendimiento comparado: no disponible, al no haber metricas publicadas.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos en la informacion proporcionada; al tratarse de un modelo medico, los sesgos de los datos clinicos de entrenamiento (poblacion, idioma, practica clinica) siguen presentes.
- Riesgo de alucinacion: como todo LLM, puede generar contenido clinico incorrecto; la model card del modelo base no ofrece garantias de exactitud, y el aviso propio de la build indica que no se ha medido la degradacion por cuantizacion (puntuaciones KL retiradas).
- Contexto e idioma: el contexto de 256K es una especificacion del modelo base en su despliegue original; no se confirma el comportamiento de la variante MLX a contextos maximos. Los idiomas soportados no estan documentados.
- Cuantizacion: la build de 8 bits mantiene el vision encoder en BF16, pero el LLM esta cuantizado con OBS sin metricas de evaluacion publicadas; la fidelidad frente al original no esta verificada numericamente.
- Licencia: los pesos estan sujetos a los Health AI Developer Foundations Terms of Use, con restricciones de la seccion 3.2 y una Prohibited Use Policy aplicable a todo uso o redistribucion; es imprescindible revisar estos terminos antes de cualquier despliegue comercial o clinico.
- Disponibilidad de herramienta: requiere Apple Silicon y el stack MLX; no es una opcion en servidores CUDA ni en pipelines basados en vLLM.
- Uso clinico: no sustituye la validacion regulatoria ni la supervision profesional; no se indican certificaciones en la informacion disponible.
- Trazabilidad: la build fue modificada por Jiyong Youn (hletrd), Xylolabs Inc., con detalle en el archivo NOTICE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/medgemma-2-26b-a4b-it-mlx-8bit/
- Repositorio mlx-vlm (Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit
- Terminos de licencia (HAI-DEF): https://developers.google.com/health-ai-developer-foundations/terms
- Documentacion de MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Coleccion MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- Repositorio GitHub de MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Google Cloud Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Referencias arXiv listadas en el modelo: 2604.05081, 2405.03162, 2601.13918, 2308.16458, 2410.21591, 2605.20176, 2506.04405, 2505.11733, 2412.19260, 2203.14371, 2009.13081, 2603.09018, 1909.06146, 2511.15718, 2510.01179, 2411.15640, 1605.01397, 2404.05590, 2102.09542 (enlaces disponibles en https://arxiv.org/abs/<id>)
