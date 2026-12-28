# Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit

## Resumen

MedGemma 2 26B-A4B-it es un modelo multimodal de Google, ajustado para instrucciones y especializado en texto e imagen de ambito medico, construido sobre la arquitectura Gemma 4 sin modificaciones en el diseno base. Se distribuye como un Mixture-of-Experts de 26B parametros totales con aproximadamente 4B parametros activos por token, pensado para despliegues en servidores hospitalarios on-premise y nube privada, con una ventana de contexto de hasta 256K tokens.

La ficha que nos ocupa, `Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit`, es una cuantizacion a 4 bits en formato MLX realizada por Xylolabs sobre el checkpoint oficial `google/medgemma-2-26B-A4B-it`, destinada a ejecucion en Apple Silicon mediante `mlx-lm` y `mlx-vlm`. El proceso de cuantizacion emplea OBS en dos pasadas con reajuste de escalas y sesgos, y mantiene el codificador de vision SigLIP en BF16 sin cuantizar.

Su relevancia radica en que permite ejecutar un modelo medico multimodal de gran tamano en hardware Apple con un peso de 15,346 GB, manteniendo la licencia HAI-DEF del modelo original y sus restricciones de uso. Esta orientado a desarrolladores que construyen aplicaciones clinicas y necesitan inferencia local sobre imagen y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Gemma 4, Mixture-of-Experts (variante A4B) |
| Parametros totales | 26B (segun denominacion del modelo base) |
| Parametros activos | Aproximadamente 4B por token |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | 4-bit MLX (OBS en dos pasadas); disponibles builds de 3, 4, 6 y 8 bits de Xylolabs |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations Terms of Use (HAI-DEF) |
| Formato de pesos | MLX safetensors (vision SigLIP en BF16) |
| Tamano del repo | 15,4 GB |
| Pipeline | image-text-to-text |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Gemma 4 decoder-only, en su variante 26B Mixture-of-Experts con aproximadamente 4B parametros activos por token, sin modificaciones estructurales respecto a Gemma 4. El componente de lenguaje de MedGemma 2 se post-entrena partiendo de Gemma 4 con datos medicos diversos, desidentificados y con licencia, que incluyen texto medico, pares de pregunta-respuesta medicos y datos basados en FHIR. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO.

La cuantizacion de Xylolabs aplica dos tecnicas: preservacion multimodal en BF16 para el codificador de vision SigLIP (que no se cuantiza) y cuantizacion OBS en dos pasadas con reajuste de escalas y sesgos. El modelo incorpora capacidades de razonamiento orientadas a flujos de trabajo clinicos reales, segun la model card del autor original.

## Capacidades

- Comprension de imagen y texto medico (pipeline image-text-to-text).
- Razonamiento multimodal orientado a flujos de trabajo clinicos.
- Generacion de texto y respuesta a preguntas en dominio medico.
- Capacidad de razonamiento multi-paso (el modelo base se describe como reasoning-capable).
- Soporte de conversacion multi-turno con ventana de contexto de hasta 256K tokens.
- Capacidad de procesar datos clinicos estructurados derivados de FHIR en el entrenamiento.
- No se documenta en la informacion disponible el soporte explicito de tool calling, function calling ni agentes.
- No se documenta el conjunto de idiomas soportados.

## Casos de uso

- Resumen de hallazgos de imagen medica: el modelo puede recibir una radiografia o imagen clinica junto con una instruccion y generar un resumen de hallazgos, como se muestra en el ejemplo de la model card ("Summarize key imaging findings for pneumonia"). Es adecuado por su entrenamiento especifico en imagen y texto medico.
- Asistencia a la documentacion clinica: generacion y estructura de notas clinicas a partir de texto e imagenes, aprovechando la ventana de 256K tokens para incluir historiales extensos en una sola pasada.
- Preguntas y respuestas sobre literatura y protocolos medicos: el modelo puede responder consultas de dominio medico con razonamiento multi-paso, util en herramientas internas de soporte a profesionales.
- Despliegue hospitalario on-premise: al ser un MoE con aproximadamente 4B parametros activos y cuantizacion 4-bit, puede ejecutarse en servidores locales o nube privada sin depender de APIs externas, lo que encaja con requisitos de privacidad de datos clinicos.
- Prototipado en Apple Silicon: desarrolladores que trabajan en macOS pueden ejecutar el modelo con `mlx-vlm` mediante un unico comando, lo que facilita la evaluacion rapida de casos de uso medicos antes de escalar a produccion.
- Investigacion en IA medica: el modelo sirve como base para experimentos de evaluacion multimodal, comparacion de cuantizaciones (builds de 3, 4, 6 y 8 bits) y analisis de rendimiento en tareas de imagen-texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la cuantizacion indica que las puntuaciones KL fueron retiradas el 2026-12-28 porque se habian medido sobre textos de prueba incorrectos.

## Requisitos de hardware

- Tamano de pesos de la build 4-bit: 15,346 GB (segun la model card); el repo ocupa 15,4 GB.
- Builds alternativas: 3-bit (12,953 GB), 6-bit (21,651 GB) y 8-bit (27,957 GB).
- VRAM/memoria unificada estimada para inferencia: no disponible de forma explicita; el peso de 15,346 GB mas el codificador de vision en BF16 y la cache KV condicionan el consumo, que no se detalla en la informacion proporcionada.
- Hardware objetivo: Apple Silicon mediante MLX (`mlx-lm` y `mlx-vlm`); no se documentan GPU NVIDIA (A100, H100, RTX 4090) ni otros backends en la informacion disponible.
- Opciones de despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate`) y `mlx-lm`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedGemma 2 26B-A4B-it (MLX 4-bit, Xylolabs) | 26B totales, ~4B activos | Hasta 256K | HAI-DEF | Hugging Face, MLX |
| MedGemma 2 26B-A4B-it (Google, original) | 26B totales, ~4B activos | Hasta 256K | HAI-DEF | Hugging Face, Google Model Garden |
| MedGemma 2 4B (E4B, Google) | ~4B efectivos | Hasta 128K | HAI-DEF | Hugging Face, Google Model Garden |
| MedGemma 1.5 / MedGemma 1 | No disponible en la informacion | No disponible | HAI-DEF | Hugging Face |

La comparativa se limita a variantes de la misma familia MedGemma, ya que la informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de otros autores.

## Limitaciones y advertencias

- Licencia HAI-DEF: las restricciones de uso de la seccion 3.2 de los terminos, incluida la Prohibited Use Policy, aplican a cualquiera que use o redistribuya los pesos. No es una licencia permisiva generica; el uso comercial esta sujeto a dichos terminos.
- Modelo de ambito medico: no sustituye el juicio clinico profesional; cualquier aplicacion en produccion debe contemplar supervision humana y validacion regulatoria segun jurisdiccion.
- Riesgo de alucinacion: como todo modelo generativo, puede producir informacion clinica incorrecta; no se documentan tasas de alucinacion en la informacion disponible.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingue sin verificacion.
- Cuantizacion 4-bit: la compresion puede degradar la precision respecto al checkpoint original en BF16; la model card indica que las metricas KL previas fueron retiradas por medirse sobre textos incorrectos, por lo que no hay evaluacion cuantitativa publicada de la perdida de calidad.
- Dependencia de hardware Apple: el formato MLX limita el despliegue a Apple Silicon y a las librerias `mlx-lm`/`mlx-vlm`.
- Capacidades de agentes y tool calling no documentadas: no deben asumirse en disenos de produccion sin validacion previa.
- Datos de entrenamiento no detallados en la informacion disponible: no se conoce la composicion exacta del dataset ni el volumen de tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/medgemma-2-26b-a4b-it-mlx-4bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Build 3-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit
- Build 6-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit
- Build 8-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- Terminos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentacion MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Coleccion MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- Repositorio Google Health MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Model card Gemma 4: https://gemma.ai/models/gemma-4/model-card/
- Model card MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
