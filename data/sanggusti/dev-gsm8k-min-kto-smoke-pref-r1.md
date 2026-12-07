# sanggusti/dev-gsm8k-min-kto-smoke-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-kto-smoke-pref-r1` es un modelo de generacion de texto en formato transformers publicado en Hugging Face por el usuario `sanggusti`. Por su identificador y sus etiquetas, se trata de un checkpoint experimental ("smoke", es decir, de prueba) entrenado con TRL mediante KTO (Kahneman-Tversky Optimization) sobre un subconjunto de GSM8K, un conjunto de problemas matematicos de primaria. El nombre sugiere un ajuste de preferencias con respuestas de referencia ("pref-r1"), aunque la model card no documenta el procedimiento.

El modelo declara la arquitectura `qwen3_5_text` y cuenta con 1.881.825.088 parametros totales segun los pesos en safetensors, lo que lo situa en la franja de los modelos pequenos (aproximadamente 1,9 mil millones de parametros). El repositorio ocupa 3,9 GB y esta pensado para text-generation conversacional.

La relevancia de esta ficha es limitada desde el punto de vista practico: el modelo acumula cero descargas y cero likes, la model card es la plantilla automatica de Hugging Face sin rellenar y no se publican datos de entrenamiento, licencia, idiomas ni evaluacion. Debe considerarse un artefacto de investigacion o de prueba interna, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer decoder-only, segun tag del Hub) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repositorio | 3,9 GB |
| Metodo de ajuste declarado | KTO (TRL) |
| Fecha de creacion | 2026-12-06 |

## Arquitectura y entrenamiento

La unica informacion arquitectonica disponible es la etiqueta `qwen3_5_text`, que apunta a la familia Qwen 3.5 en su variante de texto, es decir, un transformer decoder-only. No se especifica el numero de capas, dimensiones ocultas, cabezas de atencion, vocabulario ni longitud de contexto. El recuento de parametros (1,88 mil millones) es coherente con un modelo pequeno de esa familia, pero no se puede confirmar el checkpoint base exacto.

En cuanto al entrenamiento, las etiquetas indican el uso de TRL con KTO, un algoritmo de optimizacion de preferencias que trabaja con senales binarias de deseabilidad en lugar de pares preferidos/rechazados como DPO. El identificador menciona `gsm8k-min`, lo que sugiere un subconjunto minimo de GSM8K, y `smoke`, que indica una ejecucion de prueba. No hay informacion sobre volumen de tokens, composicion del dataset, hiperparametros, precision de entrenamiento ni si hubo etapas previas de SFT o RLHF. Tampoco se documentan innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto conversacional en formato transformers, segun el pipeline declarado.
- Ajuste orientado a respuestas de preferencia mediante KTO, presumiblemente para mejorar el estilo o la utilidad de las respuestas.
- Posible especializacion en razonamiento matematico basico derivada del uso de GSM8K en el nombre, aunque no se aporta evidencia de ello.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Experimentacion con KTO: el modelo sirve como referencia para reproducir o comparar pipelines de optimizacion de preferencias con TRL sobre un modelo de ~1,9 mil millones de parametros y un dataset pequeno.
- Pruebas de humo en infraestructura de entrenamiento: por su tamano reducido y su naturaleza de checkpoint "smoke", permite validar pipelines de carga, inferencia y evaluacion sin consumir grandes recursos.
- Investigacion sobre ajuste en dominios acotados: si el entrenamiento se centro en GSM8K, puede emplearse para estudiar como un ajuste pequeno afecta al rendimiento en aritmetica elemental frente al modelo base.
- Generacion de texto en entornos de bajo presupuesto: con 1,9 mil millones de parametros cabe en GPUs de consumo, lo que facilita prototipos locales de generacion de texto.
- Evaluacion de sesgos y alucinacion en modelos pequenos ajustados con preferencias: util para estudiar si KTO introduce deriva estilistica o degradacion factual en modelos de esta escala.
- Docencia y formacion: ejemplo practico de publicacion de un checkpoint en el Hub con la plantilla automatica de model card, util para ilustrar buenas y malas practicas de documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 5 y 7 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB para pesos; en 4 bits, alrededor de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, L4). Para cuantizacion 4 bits puede ejecutarse en GPUs con 4-6 GB (GTX 1650 Super, RTX 3050).
- Cabe en GPU de consumo: si, en la mayoria de modelos recientes con al menos 8 GB de VRAM en precision completa.
- Opciones de despliegue: transformers de forma nativa; llama.cpp y Ollama requeririan conversion a GGUF, no publicada en el repositorio; vLLM y TGI son compatibles en teoria con arquitecturas Qwen, pero no hay confirmacion para esta variante concreta.
- Latencia y throughput estimados: no disponible. Como referencia orientativa para un modelo denso de ~1,9 mil millones de parametros en una RTX 4090, cabria esperar decenas de tokens por segundo en fp16, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/dev-gsm8k-min-kto-smoke-pref-r1 | 1,88 B | no disponible | no disponible | Hugging Face, 0 descargas | Checkpoint experimental sin documentacion |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens (segun model card publica de Qwen) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base de referencia de la familia Qwen |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens | Qwen Research License | Hugging Face | Alternativa de mayor capacidad en la misma familia |
| SmolLM2-1.7B-Instruct | 1,71 B | 8.192 tokens | Apache 2.0 | Hugging Face | Modelo pequeno con documentacion completa |

La comparacion con Qwen2.5 y SmolLM2 se ofrece como referencia de categoria (modelos densos de 1-3 mil millones de parametros), no como equivalencia funcional: el modelo de `sanggusti` carece de datos publicados que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Model card sin completar: todos los campos relevantes (autoria, datos, licencia, evaluacion) figuran como "More Information Needed".
- Licencia no disponible: no se puede determinar si el uso comercial esta permitido; debe asumirse riesgo legal hasta confirmacion del autor.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- Naturaleza "smoke": el identificador indica una ejecucion de prueba, por lo que la calidad del ajuste puede ser marginal o no representativa.
- Riesgo de alucinacion: no evaluado; los modelos de ~2 mil millones de parametros suelen presentar tasas elevadas de error factual.
- Sesgos conocidos: no documentados; el dataset GSM8K y el checkpoint base pueden introducir sesgos no analizados.
- Limitaciones de contexto e idioma: desconocidas; no se declara ventana de contexto ni cobertura linguistica.
- Sin garantias para produccion: ausencia de evaluacion, de versionado estable y de soporte del autor desaconsejan su uso en sistemas criticos.
- Fecha de creacion futura (2026-12-06): conviene verificar la integridad y procedencia del repositorio antes de descargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-kto-smoke-pref-r1
- Repositorio TRL (libreria de ajuste declarada): https://github.com/huggingface/trl
- Paper de KTO (Kahneman-Tversky Optimization): https://arxiv.org/abs/2402.01306
- Paper de referencia sobre impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
