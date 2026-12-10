# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r3

## Resumen

El modelo `sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r3` es un ajuste fino supervisado mediante KTO (Kahneman-Tversky Optimisation) sobre una base Qwen 3.5 de aproximadamente 1.880 millones de parámetros (1.881.825.088 exactos segun los pesos en safetensors). Lo publica el usuario sanggusti en Hugging Face y esta disenado para generacion de texto conversacional, con un enfasis aparente en tareas de razonamiento matematico de tipo GSM8K, segun se deduce del propio identificador del repositorio.

Se trata de un modelo pequeno (2B), orientado a despliegues con recursos limitados y a experimentacion con tecnicas de alineacion por preferencias. La nomenclatura del repositorio sugiere una ejecucion de entrenamiento con variantes de configuracion (s01c, "language_medium") y una tercera iteracion (r3), lo que apunta a un proceso de experimentacion sistematica mas que a un lanzamiento de produccion.

La relevancia de esta ficha es acotada: el autor no ha completado la model card (todos los campos figuran como "More Information Needed"), no hay licencia declarada ni idiomas especificados, y no se han publicado resultados de evaluacion. Cualquier uso en produccion requiere una validacion propia previa. La informacion disponible se limita a metadatos tecnicos extraidos de los archivos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer decoder-only (familia Qwen 3.5, tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF/AWQ no publicada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen 3.5 en su variante de texto (`qwen3_5_text`), un transformer decoder-only de aproximadamente 1,88 mil millones de parametros. El tag indica que se trata de la torre de texto, sin modulo de vision. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion (estandar o con variantes como GQA) ni sobre la ventana de contexto nativa.

El entrenamiento se realizo con TRL aplicando KTO, una variante de optimizacion por preferencias derivada de la teoria prospectiva de Kahneman y Tversky que trabaja con etiquetas binarias de deseabilidad (bueno/malo) en lugar de pares de comparacion. El identificador del repositorio (`gsm8k-min-s01c_language_medium-qwen35-2b-kto-r3`) sugiere un conjunto de datos derivado de GSM8K, posiblemente filtrado o minimizado ("min"), y una tercera repeticion del experimento ("r3"). No se han publicado hiperparametros, numero de pasos, composicion del dataset ni detalles sobre el proceso de anotacion de las etiquetas KTO.

## Capacidades

- Generacion de texto conversacional en formato de chat (tag `conversational`).
- Razonamiento matematico basico, presumiblemente orientado a problemas aritmeticos de nivel escolar por el uso de GSM8K en el entrenamiento.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`), lo que facilita su despliegue mediante la API de Hugging Face.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas sin especificar).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Experimentacion con KTO: el modelo sirve como referencia para investigar como afecta KTO a un modelo base de 2B en tareas de razonamiento aritmetico, comparando contra el checkpoint base de Qwen 3.5.
- Prototipado de asistentes conversacionales ligeros: al caber en una sola GPU de consumo, permite iterar rapidamente en el diseno de prompts y flujos conversacionales antes de escalar a modelos mayores.
- Evaluacion de tecnicas de alineacion: util como sujeto de prueba en estudios comparativos entre KTO, DPO y RLHF sobre modelos pequenos.
- Generacion de problemas matematicos de nivel escolar: dado el entrenamiento sobre GSM8K, puede emplearse para producir variaciones de enunciados aritmeticos en pipelines de aumento de datos.
- Despliegue en entornos con recursos restringidos: con ~1,88B parametros, es viable en CPU o en GPUs de gama baja para tareas de generacion de texto no criticas.
- Docencia y formacion: adecuado para demostrar el ciclo completo de ajuste fino con TRL y KTO en un modelo de tamano manejable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa de 5-7 GB en total).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 2 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 1 GB para pesos (si se generan pesos GGUF o AWQ, no publicados en el repositorio).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070) para fp16; A100/H100 no son necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas.
- Opciones de despliegue: transformers (soporte nativo), vLLM y TGI (previa conversion o carga directa si la arquitectura es compatible), llama.cpp/Ollama solo si se generan pesos GGUF (no disponibles).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r3 | ~1,88B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen 2.5 1.5B Instruct | ~1,5B | 32K (segun model card oficial) | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen 2.5 3B Instruct | ~3B | 32K (segun model card oficial) | Apache 2.0 (con condiciones para algunos tamanos) | Hugging Face |
| SmolLM2 1.7B Instruct | ~1,7B | 8K (segun model card oficial) | Apache 2.0 | Hugging Face |

La comparacion con Qwen 2.5 se ofrece como referencia de la familia, no como equivalencia exacta: la base declarada es Qwen 3.5, cuyas especificaciones oficiales no se han incluido en la informacion proporcionada. El modelo de sanggusti carece de licencia declarada, lo que lo hace menos apto para uso comercial que las alternativas con licencia Apache 2.0.

## Limitaciones y advertencias

- Model card practicamente vacia: todos los campos figuran como "More Information Needed", incluidos desarrollador, tipo de modelo, licencia e idiomas.
- Licencia no declarada: sin licencia explicita no se puede asumir permiso de uso comercial; hay que contactar con el autor antes de cualquier despliegue productivo.
- Sin resultados de evaluacion publicados: no hay evidencia cuantitativa de su rendimiento en GSM8K ni en otros benchmarks, pese a la orientacion matematica del nombre.
- Riesgo de alucinacion: inherente a los modelos de 2B, especialmente en razonamiento multi-paso y aritmetica compleja.
- Sesgos conocidos: no documentados; al derivar de Qwen 3.5, hereda los sesgos del modelo base, que tampoco se detallan.
- Contexto e idiomas sin especificar: no se puede garantizar un comportamiento correcto en castellano ni en conversaciones de contexto largo.
- Cero descargas y cero likes en el momento de la consulta: no hay senales de validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-10) en los metadatos: conviene verificar la integridad del repositorio antes de confiar en el.
- Ajuste KTO sobre un dataset presumiblemente pequeno ("min"): riesgo de sobreajuste al formato de GSM8K y degradacion en tareas generales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r3
- Paper de KTO (referenciado en la model card via el calculo de emisiones): https://arxiv.org/abs/1910.09700
- Documentacion de TRL (libreria de entrenamiento citada en los tags): https://huggingface.co/docs/trl
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
