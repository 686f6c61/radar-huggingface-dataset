# xaitalk/gemma-4-26B-A4B-it-mirror

## Resumen

Gemma 4 26B-A4B-it es un modelo de lenguaje multimodal con arquitectura de mezcla de expertos (MoE) desarrollado por Google DeepMind, publicado originalmente bajo el identificador `google/gemma-4-26B-A4B-it`. Esta ficha corresponde a `xaitalk/gemma-4-26B-A4B-it-mirror`, una copia espejo mantenida por el usuario xaitalk que replica byte a byte los ficheros del repositorio del publicador, verificado mediante hashes SHA-256. El modelo esta afinado para instrucciones (instruction-tuned) y combina capacidades de texto y vision.

La nomenclatura 26B-A4B indica 26 mil millones de parametros totales con aproximadamente 4 mil millones de parametros activos por token, lo que lo situa en la categoria de MoE de activacion dispersa: ofrece la capacidad de un modelo grande con el coste computacional de inferencia de uno mucho mas pequeno. Es relevante porque permite desplegar un modelo de razonamiento y vision con requisitos de VRAM y latencia propios de un modelo de ~4B activos.

El repositorio espejo no anade modificaciones tecnicas: su proposito es la redundancia y la disponibilidad. Toda la responsabilidad sobre el modelo, su credito y su licencia recae en el publicador original (Google). El espejo fue creado el 7 de diciembre de 2026 y ocupa 1,7 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal |
| Parametros totales | 26B (segun nomenclatura del modelo) |
| Parametros activos | ~4B (segun nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con terminos adicionales de Google en ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | safetensors (2 shards: model-00001-of-00002, model-00002-of-00002) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) dentro de un transformer multimodal, segun los tags del repositorio (`mixture-of-experts`, `multimodal`). La activacion dispersa implica que solo una fraccion de los 26B parametros totales (~4B) se computa por token, reduciendo el coste de inferencia frente a un modelo denso del mismo tamano. El repositorio incluye `processor_config.json`, lo que confirma el soporte de entradas multimodales (presumiblemente vision y texto).

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO, mas alla de que el modelo esta instruction-tuned. El informe tecnico citado (Gemma Team, *Gemma 4 Technical Report*, arXiv:2607.02770) es la fuente autorizada para estos detalles, pero su contenido no esta incluido en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en modo instrucciones (instruction-tuned).
- Procesamiento multimodal: el tag `multimodal` y la presencia de `processor_config.json` indican soporte de entradas que combinan texto e imagenes.
- Razonamiento de multiples pasos y capacidad de agente (inferido de la categoria de modelos instruction-tuned de la familia Gemma 4).
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible el listado de idiomas.
- Modo de razonamiento explicito (thinking mode): no confirmado en la informacion disponible.

## Casos de uso

- Asistencia conversacional multimodal: el modelo puede gestionar dialogos multi-turno que incluyan imagenes junto a texto, adecuado para soporte tecnico donde el usuario adjunta capturas de pantalla o diagramas.
- Procesamiento de documentos con imagenes: extraccion de informacion de facturas, formularios o graficos combinando OCR implicito con razonamiento textual.
- Razonamiento y analisis de datos: la activacion de solo ~4B parametros por token permite ejecutar tareas de razonamiento en hardware mas modesto que un modelo denso de 26B.
- Generacion asistida de codigo: uso como asistente de programacion en entornos con recursos limitados, aprovechando la relacion capacidad/coste de la arquitectura MoE.
- Despliegue en produccion con redundancia: el espejo permite configurar el publicador como fuente primaria y este repositorio como fallback, garantizando disponibilidad si el repositorio original no responde.
- Investigacion y evaluacion reproducible: al ser una copia verificada por SHA-256, sirve para replicar experimentos con garantia de que los pesos son identicos a los del publicador.
- Clasificacion y moderacion de contenido multimodal: analisis de imagenes y texto combinados para detectar contenido inapropiado en plataformas.

## Benchmarks y rendimiento

El repositorio incluye un fichero de resultados de evaluacion (`.eval_results/mmmu_pro.yaml`), lo que indica que se han ejecutado evaluaciones sobre el benchmark MMMU-Pro (razonamiento multimodal). Sin embargo, los valores numericos de dicho fichero no estan incluidos en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 26B parametros totales, en precision completa (bf16/fp16) se requieren aproximadamente 52 GB de VRAM solo para pesos. Con cuantizacion a 8 bits, ~26 GB; a 4 bits, ~13-15 GB. Al ser MoE con ~4B activos, la latencia es comparable a un modelo de 4B, aunque la memoria necesaria sigue dependiendo de los parametros totales.
- GPU recomendadas: A100 80GB o H100 para precision completa sin cuantizar; A100 40GB o RTX 6000 Ada para 8 bits; RTX 4090 (24 GB) para cuantizacion a 8 bits o 4 bits.
- Cabe en GPU de consumo: si, con cuantizacion a 4 bits en GPUs de 16-24 GB (RTX 4080, 4090, etc.), siempre que el runtime soporte la arquitectura MoE.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI (sujeto a soporte de la arquitectura Gemma 4 MoE en cada runtime; no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles. La arquitectura MoE con ~4B activos sugiere un throughput significativamente mayor que un modelo denso de 26B, pero no hay cifras publicadas en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas (contexto, benchmarks) de este modelo ni de alternativas concretas en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B-it (este espejo) | 26B | ~4B | no disponible | Apache 2.0 | Hugging Face (espejo) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio es un espejo no oficial: el publicador autorizado es `google/gemma-4-26B-A4B-it`. Cualquier actualizacion, correccion o cambio de licencia debe consultarse en el repositorio original.
- La licencia Apache 2.0 va acompanada de los terminos adicionales de Google para Gemma 4; es imprescindible revisar `ai.google.dev/gemma/docs/gemma_4_license` antes de un uso comercial.
- Riesgo de alucinacion: inherente a los modelos de lenguaje generativos; no hay datos especificos de mitigacion en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto y el listado de idiomas no estan disponibles, lo que impide garantizar su idoneidad para tareas que requieran ventanas largas o idiomas distintos del ingles.
- Soporte de tool calling y de modo de razonamiento explicito no confirmados: verificar en la model card del publicador antes de disenar agentes que dependan de estas capacidades.
- El espejo tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/xaitalk/gemma-4-26B-A4B-it-mirror
- Repositorio original del publicador: https://huggingface.co/google/gemma-4-26B-A4B-it
- Informe tecnico: Gemma Team, *Gemma 4 Technical Report*, arXiv:2607.02770 (https://arxiv.org/abs/2607.02770)
- Terminos de licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
