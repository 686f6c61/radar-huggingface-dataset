# OrilinZ/Willow-4B

## Resumen

Willow-4B es un modelo multimodal de 4.547 millones de parametros publicado por el usuario OrilinZ en Hugging Face. Su proposito no es la generacion de texto libre, sino la resolucion de decisiones tipadas sobre un estado compartido de texto o imagen: recibe un conjunto de preguntas junto con un contexto (texto o una o varias imagenes ordenadas) y, en un unico forward pass, devuelve respuestas estructuradas como elecciones, valoraciones o cajas delimitadoras (bounding boxes). El pipeline declarado en el hub es `feature-extraction`, lo que refleja ese caracter de modelo de extraccion de decisiones mas que de chat.

El modelo se presenta con una arquitectura basada en transformer multimodal con cabezas especificas de decision y de grounding, construida a partir de una fusion con los pesos del backbone linguistico de SingVL (variante S1 de 4B, de inclusionAI). Segun la model card, la etapa final de entrenamiento actualizo las cabezas de decision y grounding, el modulo de fusion visual (visual merger) y las capas 28 a 31 del modelo linguistico. El checkpoint empaqueta codigo propio (`willow_engine`) y requiere un motor de inferencia especifico para su explotacion.

La relevancia actual es limitada pero concreta: se trata de un experimento de evaluacion orientado a un benchmark propio, el Decision Index Public v0.3, con resultados publicados en texto (70,15) y vision (77,91). No es un modelo generalista de proposito abierto, sino un artefacto de investigacion con un contrato de inferencia muy definido y una licencia ambigua en lo relativo a los pesos heredados de SingVL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con cabezas de decision y grounding; backbone linguistico derivado de SingVL S1 4B |
| Parametros totales | 4.547.291.949 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 65.536 tokens compilados en el perfil evaluado; el config empaquetado por defecto fija 16.384 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible como licencia unica; los componentes upstream cubiertos son Apache 2.0 y el snapshot de pesos de SingVL no declara licencia |
| Formato de pesos | safetensors (repo de 9,1 GB, libreria transformers, con codigo propio) |

## Arquitectura y entrenamiento

Willow-4B es un transformer multimodal que combina un backbone linguistico con un codificador visual y un modulo de fusion (visual merger). Sobre esa base monta dos cabezas especializadas: una de decision, que produce elecciones y valoraciones, y otra de grounding, que produce cajas delimitadoras. La innovacion operativa es el contrato de inferencia: todas las preguntas de una peticion comparten un mismo estado (texto o conjunto ordenado de imagenes) y se resuelven en un solo forward pass, con probabilidades nativas de decision a temperatura 1.0. El perfil evaluado acepta hasta 1.638.400 pixeles por imagen y 65.536 tokens compilados, aunque el config empaquetado por defecto baja a 16.384 tokens; es el motor `willow_engine:Willow64K` el que selecciona el limite evaluado.

El entrenamiento se describe en tres fases: una fusion inicial con los pesos del backbone linguistico de SingVL S1 4B, una etapa final que actualiza las cabezas de decision y grounding, el visual merger y las capas 28 a 31 del modelo linguistico, y un ultimo tramo de 512 actualizaciones de optimizador sobre 2.048 presentaciones de ejemplo. La receta muestreo directamente 384 ejemplos de texto y 384 de vision del Decision Index Public, junto con datos limpios, ejemplos de habilidades especificas y replay de benchmarks internos. La model card declara una auditoria de contaminacion sobre toda la receta: 407 peticiones de texto y 410 de vision del suite Public coincidieron exactamente, incluyendo coincidencias procedentes de otras fuentes de entrenamiento; la comparacion uso entradas completas de una sola pregunta y hashes ordenados de contenido de imagen. Quedaron fuera de la auditoria la exposicion a ancestros, las coincidencias parciales y los casi duplicados. No se documentan fases de RLHF ni DPO.

## Capacidades

- Resolucion de decisiones tipadas sobre un estado compartido de texto o imagen en un unico forward pass.
- Salidas estructuradas de tres tipos: elecciones (choices), valoraciones (ratings) y cajas delimitadoras (bounding boxes).
- Procesamiento multimodal con varias imagenes ordenadas por peticion y hasta 1.638.400 pixeles por imagen en el perfil evaluado.
- Grounding visual: localizacion de elementos mediante bounding boxes.
- Extraccion de caracteristicas (pipeline `feature-extraction` declarado en el hub).
- Soporte de contexto largo: 65.536 tokens compilados en el motor de evaluacion.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking ni audio.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion controlada de decision multimodal: usar el motor `willow_engine:Willow64K` con el perfil de 65.536 tokens para reproducir los resultados del Decision Index Public y comparar variantes del checkpoint en un entorno fijado.
- Grounding en interfaces graficas: dada una captura de pantalla y una lista de preguntas tipadas ("donde esta el boton de enviar"), obtener bounding boxes en una sola pasada, adecuado por su cabeza de grounding y su tolerancia a imagenes de alta resolucion.
- Anotacion asistida de datasets: plantear preguntas de eleccion y valoracion sobre imagenes o textos para preetiquetar registros, aprovechando que varias preguntas se resuelven sobre el mismo estado.
- Clasificacion y rating de contenido visual: pedir valoraciones tipadas sobre un lote de imagenes ordenadas, util en moderacion o control de calidad donde la salida deba ser estructurada y no texto libre.
- Investigacion sobre contaminacion de benchmarks: el modelo y su auditoria documentada sirven como caso de estudio para metodologias de deteccion de solapamiento entre datos de entrenamiento y suites de evaluacion.
- Reproduccion de experimentos de fusion de backbones: al incorporar pesos de SingVL S1 4B, permite estudiar el efecto de actualizar solo las capas 28-31 y las cabezas sobre el rendimiento de decision.
- Extraccion de caracteristicas para pipelines downstream: usar el modelo como extractor en un pipeline de `transformers` cuando se necesiten representaciones multimodales con contrato de decision, no generacion abierta.

## Benchmarks y rendimiento

Los unicos resultados publicados son los del Decision Index Public v0.3, medidos con el motor y perfil indicados en la model card.

| Benchmark | Modalidad | Indice | Peticiones correctas |
|---|---|---:|---:|
| Decision Index Public v0.3 | Texto | 70,15 | 140.178 / 140.178 |
| Decision Index Public v0.3 | Vision | 77,91288855818588 | 12.210 / 12.210 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud, 4.547 millones de parametros en safetensors ocupan unos 9,1 GB en precision de 16 bits; a eso hay que sumar el codificador visual, el merger y el coste de atencion sobre contextos de hasta 65.536 tokens, que puede dominar el consumo en el perfil largo.
- GPU recomendadas: no disponible. Por tamano, un checkpoint de 4B en fp16 encaja en GPU profesionales (A100, H100) y, con cuantizacion, en consumer de gama alta; no se documentan requisitos oficiales.
- Cabe en consumer GPU: previsiblemente en tarjetas con 16-24 GB en fp16, y en menos memoria si se cuantiza, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: el modelo exige el motor propio `willow_engine:Willow64K` incluido con los resultados de evaluacion; la libreria declarada es `transformers` con codigo personalizado. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La informacion disponible no permite una comparativa fiable con alternativas de la misma categoria, ya que Willow-4B no es un modelo generativo generalista sino un decisor multimodal con benchmark propio. Se incluye una referencia estructural con su backbone de origen.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Willow-4B | 4.547 M | 65.536 tokens (perfil evaluado); 16.384 por defecto | Decision multimodal tipada (elecciones, ratings, bounding boxes) | Ambigua: Apache 2.0 en componentes cubiertos, pesos SingVL sin licencia declarada | Hugging Face, requiere motor propio |
| SingVL S1 4B (inclusionAI) | ~4B | no disponible | Modelo multimodal base del que se hereda el backbone linguistico | No declara licencia de pesos en el snapshot enlazado | Hugging Face |

No disponible para el resto de alternativas comparables.

## Limitaciones y advertencias

- No es un modelo de generacion de texto libre ni de chat: su contrato es responder preguntas tipadas sobre un estado compartido; usarlo fuera de ese contrato no esta soportado.
- Requiere el motor `willow_engine:Willow64K` y codigo personalizado; no hay soporte documentado para runtimes estandar de inferencia, lo que complica el despliegue en produccion.
- Licencia ambigua: los pesos heredados de SingVL no declaran licencia, por lo que el uso comercial no esta garantizado y requiere revision legal.
- Riesgo de contaminacion del benchmark: la propia model card reconoce que la receta muestreo ejemplos del Decision Index Public y que la auditoria detecto 407 coincidencias exactas en texto y 410 en vision; los indices publicados deben interpretarse con cautela.
- La auditoria excluyo coincidencias parciales, casi duplicados y exposicion a ancestros, de modo que el solapamiento real podria ser mayor.
- Sesgos conocidos: no disponibles; no se documenta evaluacion de sesgo, toxicidad ni robustez.
- Idiomas soportados: no disponibles; no hay garantia de comportamiento fuera del ingles u otros idiomas no declarados.
- Riesgo de alucinacion en las decisiones: las salidas son probabilisticas (temperatura 1.0 en el perfil evaluado) y no se documentan umbrales de calibracion.
- Discrepancia de contexto: el config empaquetado fija 16.384 tokens frente a los 65.536 del perfil evaluado; usar el valor por defecto sin el motor adecuado puede degradar resultados.
- Modelo practicamente sin adopcion: 0 descargas y 0 likes en el momento de la consulta, sin comunidad ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrilinZ/Willow-4B
- Resultados del Decision Index y runner de reproduccion: https://huggingface.co/datasets/OrilinZ/Willow-4B-Decision-Index-results
- Snapshot de pesos upstream de SingVL S1 4B: https://huggingface.co/inclusionAI/SingVL_S1_4B/tree/c0846efa6a53bd21537f0f78e262dadcdabf39f7
- Texto de licencia Apache 2.0 incluido en el repo: licenses/Willow-Apache-2.0.txt (ruta relativa dentro del repositorio del modelo)
