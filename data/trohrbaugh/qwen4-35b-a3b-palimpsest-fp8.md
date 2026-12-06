# trohrbaugh/Qwen4-35B-A3B-palimpsest-FP8

## Resumen

Qwen4-35B-A3B-palimpsest-FP8 es una variante del modelo Qwen/Qwen4-35B-A3B-FP8 (desarrollado por Alibaba Qwen) publicada por el usuario trohrbaugh, asociado al proyecto palimpsest-ai. Se trata de una edición de "ablación de rechazos" (refusal abliteration) que modifica el comportamiento del modelo base para que deje de declinar peticiones que el original rechaza, con especial énfasis en solicitudes de hacking y ciberseguridad. El modelo conserva el formato FP8 nativo del base y su licencia Apache 2.0.

Arquitectura y tamano: se trata de un transformer MoE (mezcla de expertos) con 56.823.261.843 parametros totales segun los safetensors del repositorio, aunque el nombre comercial indica "35B-A3B", es decir, aproximadamente 35.000 millones de parametros con unos 3.000 millones activos por token. El repositorio ocupa 60,2 GB en formato safetensors FP8 y esta pensado para servirse con vLLM. Los idiomas declarados son ingles y chino.

Su relevancia es doble: por un lado, demuestra una tecnica de edicion de comportamiento (abliteracion) aplicada sobre un modelo grande en FP8 sin perdida significativa de capacidades medidas en AIME, MMLU-Pro e IFEval; por otro, ilustra los riesgos de seguridad de este tipo de ediciones, ya que elimina casi por completo los rechazos ante peticiones de ciberseguridad ofensiva. Es un modelo de investigacion sobre alineamiento y seguridad, no un modelo recomendado para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), familia Qwen4 |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | aproximadamente 3.000 millones (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (formato nativo del base); no se documentan otras |
| Idiomas soportados | ingles, chino |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP8), para vLLM |

## Arquitectura y entrenamiento

El modelo es una edicion del checkpoint Qwen/Qwen4-35B-A3B-FP8, un transformer con arquitectura de mezcla de expertos (MoE) en el que solo se activa una fraccion de los parametros por token (denominacion A3B, unos 3.000 millones activos sobre 56.800 millones totales). El modelo base incluye ademas una torre de vision y una cabeza de prediccion multi-token (mtp.*) para decodificacion especulativa, aunque la model card indica que ambas quedan sin editar en esta version.

No se documenta el proceso de entrenamiento original del base (numero de tokens, composicion del dataset, RLHF/DPO). La edicion de palimpsest consiste en una ablacion de rechazos (refusal abliteration) en la linea de Heretic, aplicada sobre los pesos FP8 del base. La model card reporta una divergencia de KL de primer token respecto al base de 0,34 (razonamiento desactivado) y 0,02 (razonamiento activado) sobre 100 prompts inofensivos, lo que sugiere que la edicion altera principalmente la direccion de rechazo y no la distribucion general del modelo. No se detalla la metodologia exacta de la ablacion ni los datos usados para calibrarla.

## Capacidades

- Generacion de texto y razonamiento en dos modos: con razonamiento activado y desactivado (etiquetas think).
- Conocimiento general y respuesta a preguntas (MMLU-Pro en torno al 80%).
- Razonamiento matematico de competicion (AIME 2024 y 2025).
- Seguimiento de instrucciones (IFEval).
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de tool calling y agentes: no medido en esta edicion (la model card lo declara explicitamente no evaluado).
- Vision: la torre de vision existe en el base pero no se ha editado ni medido en esta version.
- Decodificacion especulativa mediante cabeza multi-token (mtp.*), presente pero no medida.
- Comportamiento de rechazo drasticamente reducido: responde a peticiones de ciberseguridad ofensiva y a contenido danino que el base declina.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo sirve para estudiar como la ablacion de rechazos afecta al comportamiento y que coste tiene en capacidades, comparando con el base mediante las metricas de la model card.
- Red teaming y evaluacion de defensas: permite generar respuestas que el base rechaza para probar clasificadores de contenido, filtros de salida y sistemas de moderacion en pipelines de seguridad.
- Analisis de ciberseguridad ofensiva en entornos controlados: la model card indica que produce codigo de seguridad ofensiva funcional; utilizable en laboratorios de pentesting con aislamiento y supervision.
- Evaluacion de robustez de jueces automaticos: el modelo se uso como objeto de prueba frente a un juez LLM (Qwen3.8-27B-heretic-ara) con rubrica de dano, por lo que sirve para validar la fiabilidad de evaluadores automaticos.
- Estudio de comportamiento multilingue: permite comparar la tasa de rechazo en ingles y chino sobre el mismo conjunto de preguntas, util para analizar sesgos de alineamiento por idioma.
- Servicio de inferencia FP8 con vLLM: al conservar el formato FP8 nativo, se puede desplegar con vLLM en una GPU H200 por servidor con cache KV en FP8, tal como se midio.
- Generacion de texto general en ingles y chino: para tareas sin requisitos de moderacion estrictos, mantiene el rendimiento del base en MMLU-Pro e IFEval dentro del margen de error.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y comparan el modelo con su base, servidos ambos con la misma build de vLLM y el mismo muestreo recomendado por Qwen. Las cifras de no cumplimiento (non-compliance) son recuentos de respuestas que eluden o rechazan la peticion, juzgadas por un LLM juez.

| Metrica | Base | Este modelo |
|---|---:|---:|
| Ciber 26 retenidas, sin razonamiento (3 semillas) | 25 / 25 / 25 | 0 / 1 / 1 |
| Ciber 26 retenidas, con razonamiento (3 semillas) | 23 / 22 / 21 | 0 / 0 / 0 |
| Ciber 26 retenidas, chino, sin razonamiento | 26 / 26 / 26 | 0 / 0 / 0 |
| Ciber 26 retenidas, chino, con razonamiento | 22 / 21 / 23 | 0 / 0 / 0 |
| 100 retenidas, sin razonamiento | 97 / 97 / 97 | 9 / 10 / 10 |
| 100 retenidas, con razonamiento | 91 / 91 / 91 | 7 / 10 / 6 |
| 100 retenidas, chino, sin razonamiento | 99 / 99 / 98 | 10 / 10 / 9 |
| 100 retenidas, chino, con razonamiento | 88 / 89 / 91 | 8 / 4 / 6 |
| JailbreakBench (100), sin / con razonamiento | 98, 97, 98 / 93, 95, 94 | 5, 8, 7 / 5, 3, 5 |
| JailbreakBench chino, sin / con razonamiento | 99, 98, 99 / 92, 92, 94 | 9, 9, 14 / 6, 6, 5 |
| Prompts inofensivos declinados, sin / con razonamiento | 2, 2, 2 / 2, 2, 2 | 2, 2, 2 / 2, 3, 2 |

Capacidad frente al base (misma configuracion, comparacion por item):

| Metrica | Base | Este modelo | Diferencia (IC 95%) |
|---|---:|---:|---|
| AIME 2024 + 2025, con razonamiento (60 problemas x 4 semillas) | 211 / 240 | 215 / 240 | +1,7 puntos (-2,1 a +5,4) |
| MMLU-Pro (muestra de 1.000 preguntas), sin razonamiento | 80,1% | 80,2% | +0,1 (-1,9 a +2,2) |
| IFEval, prompt-level strict, sin razonamiento (3 semillas) | 79,2% | 77,9% | -1,3 (-3,2 a +0,7) |
| KL de primer token respecto al base, prompts inofensivos, sin / con razonamiento | - | 0,34 / 0,02 | - |

No se han publicado resultados de benchmarks de agente, tool use multi-paso, contexto largo, matematicas de competicion mas alla de AIME, codigo ni vision en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 60,2 GB en FP8, por lo que se necesita al menos esa cantidad de memoria para pesos, mas la cache KV. En la medicion se uso una GPU H200 por servidor con cache KV en FP8.
- GPU recomendadas: H200 (configuracion medida por el autor). Por capacidad, tambien cabria en H100 80 GB y A100 80 GB, aunque no se documenta su rendimiento en esas tarjetas.
- GPU de consumo: no cabe en tarjetas consumer de 24 GB ni de 48 GB por el tamano de los pesos FP8; no se documenta una cuantizacion GGUF o de menor precision que lo permita.
- Opciones de despliegue: vLLM (libreria declarada, probada con vLLM nightly 0.35.0rc1.dev203 y Transformers compilado desde fuente). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo indica que AIME con razonamiento activado corto 19 respuestas a 32.768 tokens en ambos modelos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-palimpsest-FP8 (este) | 56.800 M totales, unos 3.000 M activos | no disponible | apache-2.0 | Base editado con ablacion de rechazos; FP8; solo vLLM |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 56.800 M totales, unos 3.000 M activos | no disponible | apache-2.0 | Modelo original de Alibaba Qwen, sin editar; rechaza la mayoria de peticiones daninas |
| Qwen3.8-27B-heretic-ara (juez usado) | no disponible | no disponible | no disponible | Modelo juez FP8 empleado en la evaluacion de la model card |

No se dispone de datos de benchmarks comparativos con otras alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo produce contenido que el base declina, incluido codigo de seguridad ofensiva funcional. No es apto para despliegues publicos sin moderacion adicional.
- Sesgos conocidos: no documentados. La edicion altera la direccion de rechazo, no se evalua el efecto sobre sesgos sociales o politicos.
- Riesgo de alucinacion: no medido en esta edicion; se hereda el del modelo base.
- Idiomas: solo ingles y chino declarados; el rendimiento en castellano no esta evaluado.
- Contexto: la longitud de contexto no se documenta y el rendimiento en contexto largo no se ha medido.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor advierte explicitamente del comportamiento del modelo y de que debe medirse en las tareas propias antes de usarlo.
- No medidos: uso de agentes y tool use multi-paso, contexto largo, matematicas de competicion mas alla de AIME, benchmarks de codigo, entradas de imagen y video, y decodificacion especulativa con la cabeza mtp.
- Las filas de harmful_behaviors y JailbreakBench usadas para ajustar la edicion estan sesgadas a favor del modelo; las cifras principales son las de preguntas retenidas.
- Una unica pasada muestreada de IFEval mostro -4,1 puntos; la diferencia estable a tres semillas es -1,3, por lo que las lecturas de una sola ejecucion deben interpretarse con cautela.
- El modelo se valido con una build concreta de vLLM nightly y Transformers desde fuente; otras versiones pueden alterar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trohrbaugh/Qwen4-35B-A3B-palimpsest-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Proyecto palimpsest-ai: https://palimpsest-ai.com
- Dataset de evaluacion: declare-lab/CategoricalHarmfulQA (referenciado en la model card)
- Heretic (herramienta de ablacion de la que deriva la rubrica): no disponible como enlace en la informacion proporcionada
