# Xylolabs/medgemma-2-E4B-it-MLX-6bit

## Resumen

MedGemma 2 E4B IT es la variante multimodal de 4B parametros de la coleccion MedGemma 2 de Google, construida sobre la arquitectura Gemma 4 sin modificaciones en la base y ajustada para comprension de texto e imagenes de caracter medico. Esta ficha corresponde a la cuantizacion MLX de 6 bits publicada por Xylolabs, derivada de `google/medgemma-2-E4B-it` (revision `394ee9f08c07`), con los codificadores de vision y audio mantenidos en BF16.

El modelo resuelve tareas de tipo image-text-to-text en el dominio sanitario: interpretacion de imagenes medicas, resumen de hallazgos, razonamiento clinico y conversacion multi-turno. Su relevancia actual radica en que MedGemma 2 pasa de respuesta multimodal pasiva a modelos con capacidad de razonamiento orientados a flujos de trabajo clinicos reales, tanto en despliegue de servidor como en entornos de recursos limitados.

La version de Xylolabs ocupa 7,02 GB en disco y se ejecuta con `mlx-lm` y `mlx-vlm` en hardware Apple Silicon, lo que permite inferencia local de un modelo medico multimodal en un portatil con memoria unificada suficiente, sin cuantizacion adicional por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 multimodal (texto, vision y audio); sin modificaciones sobre la base de Gemma 4 |
| Parametros totales | no disponible (la model card no publica el recuento; el identificador E4B indica la variante de 4B) |
| Parametros activos | no aplica (variante densa; la variante MoE es la A4B de 26B, no esta ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6 bits en el modelo de texto (OBS en dos pasadas, con reajuste posterior de escalas y sesgos); codificadores de vision y audio en BF16. Existen variantes del mismo autor en 3, 4 y 8 bits |
| Idiomas soportados | no disponible en los metadatos; las pruebas de fidelidad de cuantizacion usan preguntas en ingles y coreano |
| Licencia | Health AI Developer Foundations Terms of Use (HAI-DEF) de Google, con restricciones de uso de la seccion 3.2 y politica de usos prohibidos |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`, pipeline `mlx-vlm`) |
| Tamano en disco | 7,02 GB (repo de 7,1 GB) |
| Modalidades de entrada | imagen y texto; la model card menciona tambien codificador de audio |
| Revision base | `394ee9f08c07` de `google/medgemma-2-E4B-it` |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Gemma 4. Google no introduce cambios en la arquitectura base de Gemma 4 respecto al modelo generalista; el ajuste se concentra en datos y objetivos de instruccion del dominio medico. El pipeline declarado es image-text-to-text, con codificadores separados para vision y audio que, en esta cuantizacion, permanecen en BF16 mientras el decodificador de texto se comprime a 6 bits.

La cuantizacion aplicada por Xylolabs usa OBS (Observed-based quantization, segun la model card) en dos pasadas sobre el modelo de texto, seguida de un reajuste de escalas y sesgos. La calibracion se amplio en la revision del 25 de diciembre de 2026 con mas codigo y conversaciones, lo que redujo la divergencia KL en respuestas propias de 0,0029 a 0,0024. No se dispone de datos publicos sobre numero de tokens de entrenamiento, composicion del corpus ni sobre si se emplearon RLHF o DPO.

## Capacidades

- Comprension de imagen medica combinada con texto (pipeline image-text-to-text).
- Generacion de texto y respuestas conversacionales de tipo instruccion.
- Razonamiento clinico multi-paso, segun el posicionamiento de Google para MedGemma 2.
- Procesamiento de audio mediante codificador especifico (referenciado en la model card, en BF16).
- Capacidad multilingue: no documentada en los metadatos; las pruebas del cuantizador cubren ingles y coreano.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Compatibilidad con `mlx-lm` y `mlx-vlm` para ejecucion local en Apple Silicon.

## Casos de uso

- Analisis asistido de radiologia en local: el modelo recibe una imagen de estudio y un prompt pidiendo resumir hallazgos (el ejemplo de la model card es "Summarize key imaging findings for pneumonia"); al ejecutarse con MLX no requiere enviar imagenes clinicas a un servicio externo.
- Prototipado rapido de asistentes medicos en macOS: con `pip install -U mlx-vlm` y un unico comando de generacion se puede iterar sobre prompts clinicos en un portatil, util para validar ideas antes de escalar a servidor.
- Documentacion clinica asistida: transcripcion o nota breve mas datos de imagen para generar resumenes estructurados, aprovechando la combinacion de texto y vision en un mismo modelo.
- Investigacion academica en salud digital: el peso de 7,02 GB permite desplegar el modelo en estaciones de trabajo individuales para estudios con datos sensibles bajo control del investigador.
- Comparacion de cuantizaciones para despliegue: al existir variantes de 3, 4, 6 y 8 bits con metricas de fidelidad publicadas (KL y top-1), se puede seleccionar la cuantizacion que encaje en la memoria disponible sin perder calidad medible.
- Evaluacion de pipelines con audio: para casos que combinen audio y texto (el codificador de audio esta presente en BF16), puede servir como base en prototipos de triaje o consulta oral.
- Formacion y demostraciones: al ser ejecutable sin GPU dedicada en Apple Silicon, es adecuado para talleres y demos presenciales sin infraestructura en la nube.

## Benchmarks y rendimiento

Xylolabs publica metricas de fidelidad frente al modelo BF16 (divergencia KL menor es mejor, y acuerdo top-1), medidas en una NVIDIA H200 sobre 120 preguntas en ingles y coreano, con WikiText-2 y texto retenido introducidos dentro de un turno de modelo.

| Variante | Tamano | KL respuestas propias (top-1) | KL WikiText-2 (top-1) | KL retenido (top-1) |
|---|---:|---:|---:|---:|
| MLX 3 bits | 4,57 GB | 0,1411 (88,4 %) | 0,1154 (85,2 %) | 0,1122 (88,0 %) |
| MLX 4 bits | 5,14 GB | 0,0358 (94,4 %) | 0,0313 (92,5 %) | 0,0314 (93,4 %) |
| MLX 6 bits (esta ficha) | 7,02 GB | 0,0024 (98,4 %) | 0,0027 (97,7 %) | 0,0026 (98,0 %) |
| MLX 8 bits | 8,89 GB | 0,0006 (99,4 %) | 0,0011 (98,6 %) | 0,0009 (98,8 %) |

No se han publicado resultados de benchmarks clinicos estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Tamano de pesos: 7,02 GB en esta cuantizacion de 6 bits; la variante de 4 bits ocupa 5,14 GB y la de 3 bits 4,57 GB para equipos con menos memoria.
- Entorno de ejecucion: libreria `mlx` y `mlx-vlm`, orientadas a Apple Silicon (memoria unificada). No se indica compatibilidad con CUDA en esta ficha; las mediciones de calidad se hicieron en una H200, pero la inferencia objetivo es MLX.
- Memoria recomendada en Apple Silicon: no disponible de forma explicita; el peso de 7,02 GB mas los estados internos sugiere equipos con al menos 16 GB de memoria unificada, aunque el autor no publica un minimo verificado.
- GPU consumer Nvidia: esta cuantizacion concreta no esta pensada para CUDA; las alternativas del mismo autor en formato MLX tampoco. Para Nvidia habria que acudir a los pesos originales de `google/medgemma-2-E4B-it`.
- Opciones de despliegue: `mlx-vlm` para vision-texto (`python -m mlx_vlm.generate --model Xylolabs/medgemma-2-E4B-it-MLX-6bit --prompt "..."`) y `mlx-lm` para componentes de texto. Existe una guia en Model Zoo de Xylolabs.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion/Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 E4B IT (BF16, Google) | no disponible (variante E4B) | no disponible | BF16, safetensors | HAI-DEF | Hugging Face (Google) |
| MedGemma 2 A4B IT (Google) | 26B MoE (variante A4B) | no disponible | BF16 | HAI-DEF | Hugging Face (Google) |
| Xylolabs MLX 4 bits | no disponible | no disponible | 5,14 GB, MLX | HAI-DEF | Hugging Face |
| Xylolabs MLX 8 bits | no disponible | no disponible | 8,89 GB, MLX | HAI-DEF | Hugging Face |

Las cuatro variantes comparten arquitectura base y licencia; la diferencia esta en el tamano en disco y la fidelidad frente al BF16 (de 94,4 % a 99,4 % de acuerdo top-1 en respuestas propias). No se dispone de datos de otros modelos medicos multimodales para una comparacion cruzada en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restringida: HAI-DEF Terms of Use de Google, con las restricciones de la seccion 3.2 y una politica de usos prohibidos que afecta a quien use o redistribuya los pesos. No es una licencia permisiva para uso comercial generico; hay que revisar los terminos antes de cualquier despliegue.
- Uso clinico: es un modelo medico orientado a desarrolladores; no debe presentarse como dispositivo medico ni sustituir juicio profesional. La model card del autor no documenta validacion clinica de esta cuantizacion concreta.
- Cuantizacion: aunque la perdida frente al BF16 es baja (KL 0,0024 y 98,4 % de acuerdo top-1 en respuestas propias), existe una degradacion medible. La variante de 6 bits no es identica al modelo original.
- Idiomas: los metadatos no declaran idiomas soportados; las pruebas se limitan a ingles y coreano. El rendimiento en castellano no esta verificado.
- Alucinacion: no hay datos especificos; en un modelo medico de 4B la generacion de hallazgos inexistentes o imprecisos es un riesgo real en produccion y requiere revision humana.
- Sesgos: no se publica informacion sobre sesgos en la model card, ni sobre poblaciones subrepresentadas en datos medicos.
- Contexto: la longitud de ventana no esta publicada, lo que impide planificar tareas de documentos clinicos largos.
- Hardware: solo ejecutable en el ecosistema MLX (Apple Silicon); no hay soporte CUDA para estos pesos concretos.
- Actualizacion de pesos: la revision del 25 de diciembre de 2026 sustituyo ambos shards; descargas anteriores deben repetirse para obtener la cuantizacion recalibrada.
- Soporte de agentes y tool calling: no documentado, por lo que no conviene asumirlo en arquitecturas basadas en herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Variante MLX 3 bits: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-3bit
- Variante MLX 4 bits: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-4bit
- Variante MLX 8 bits: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/medgemma-2-e4b-it-mlx-6bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Terminos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Coleccion MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- Repositorio Google Health MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentacion: https://developers.google.com/health-ai-developer-foundations/medgemma
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
