# shbv/lfm3-groundedqa-dpo-model

## Resumen

El modelo `shbv/lfm3-groundedqa-dpo-model` es un ajuste fino por DPO (Direct Preference Optimization) sobre la familia LFM3, publicado en Hugging Face por el usuario shbv. El nombre sugiere que el ajuste se ha orientado a tareas de question answering con grounding (respuestas ancladas a contexto documental), aunque la model card no documenta el dataset de preferencias ni el procedimiento de entrenamiento. El repositorio cuenta con 1.728.801.536 parametros de pesos completos, lo que lo situa en el rango de los modelos de aproximadamente 1.700 millones de parametros, y un tamano de repo de 3,5 GB.

La relevancia de este modelo es limitada y fundamentalmente experimental: se publico sin model card sustantiva (la existente es la plantilla autogenerada de Hugging Face con todos los campos marcados como "More Information Needed"), sin licencia declarada, sin idiomas declarados y con cero descargas y cero likes en el momento de la consulta. No hay informacion publica sobre la arquitectura interna, el contexto maximo, los datos de entrenamiento ni los resultados de evaluacion.

Por tanto, esta ficha recoge los datos verificables del Hub (parametros, tamano, tags, pipeline) y marca explicitamente como "no disponible" todo aquello que el autor no ha documentado. Se recomienda tratarlo como un checkpoint de investigacion no validado antes de considerarlo para cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia LFM3, etiqueta `lfm3` y `custom_code`; detalles no documentados) |
| Parametros totales | 1.728.801.536 (aprox. 1,73 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en safetensors; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers, requiere `custom_code`) |

## Arquitectura y entrenamiento

El modelo se etiqueta como perteneciente a la familia LFM3 y se distribuye con `custom_code`, lo que implica que la carga requiere `trust_remote_code=True` y que la definicion arquitectonica no es la estandar de transformers. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, tipo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa.

El entrenamiento documentado se limita a la etiqueta `dpo` (Direct Preference Optimization) y a la referencia a `trl`, la libreria de Hugging Face para ajuste por preferencias. El modelo parte presumiblemente de un checkpoint LFM3 base o ya instruido, pero el autor no indica cual, ni el dataset de preferencias utilizado, ni hiperparametros, ni regimen de precision (fp16, bf16, fp8). No hay informacion sobre volumen de tokens, composicion del dataset ni procesos previos de RLHF o SFT.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es `text-generation` y las etiquetas incluyen `conversational`.
- Question answering con grounding: el nombre del modelo sugiere entrenamiento DPO orientado a respuestas ancladas a contexto, aunque no hay evaluacion publica que lo confirme.
- Ajuste por preferencias: el checkpoint incorpora un paso de DPO, lo que en principio deberia alinear el estilo de respuesta con las preferencias del dataset usado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (vision, audio, modo thinking): no disponible.
- Etiquetas think: no se mencionan en la informacion disponible.

## Casos de uso

- Prototipado de sistemas RAG: el modelo puede integrarse como generador en un pipeline de retrieval-augmented generation para experimentar con respuestas ancladas a documentos, dado el posible enfoque grounded QA de su ajuste DPO. Requiere validacion previa contra un conjunto de evaluacion propio.
- Investigacion sobre DPO: sirve como checkpoint de referencia para estudiar el efecto del ajuste por preferencias en modelos de ~1,7 mil millones de parametros, comparandolo con el modelo base del que deriva (no identificado).
- Generacion de texto en entornos con recursos limitados: con 1,73 mil millones de parametros, cabe en GPUs de consumo en cuantizacion de 8 o 4 bits, lo que permite experimentar en estaciones de trabajo sin clúster.
- Evaluacion comparativa de alineamiento: util para medir como cambia el comportamiento conversacional tras DPO frente a un SFT clasico, siempre que se localice el checkpoint de partida.
- Base para ajuste adicional: al ser un modelo pequeno, puede servir como punto de partida para fine-tuning especifico de dominio en tareas de QA documental.
- Docencia y formacion: ejemplo practico de publicacion de un modelo ajustado con TRL y DPO, util en cursos sobre alineamiento de modelos.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni tareas criticas sin una evaluacion exhaustiva previa, dada la ausencia de documentacion y de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en fp16 (coincide con el tamano del repo), unos 1,8 GB en cuantizacion de 8 bits y alrededor de 1 GB en 4 bits, sin contar overhead de activaciones y cache KV.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM puede ejecutar el modelo en fp16; una RTX 3060, RTX 4060 o superior es suficiente. Para mayor throughput, A10G, L4 o A100.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas, especialmente en cuantizacion.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por `custom_code`); vLLM, TGI y llama.cpp solo si existe soporte para la arquitectura LFM3, lo cual no esta confirmado en la informacion disponible. Ollama no dispone de version publicada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| shbv/lfm3-groundedqa-dpo-model | 1,73 mil millones | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct | 1,54 mil millones | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Llama-3.2-1B-Instruct | 1,24 mil millones | 128.000 tokens | Llama 3.2 Community License | Hugging Face, ampliamente adoptado |
| SmolLM2-1.7B-Instruct | 1,71 mil millones | 8.192 tokens | Apache 2.0 | Hugging Face, ampliamente adoptado |

La comparativa es estructural: los tres modelos alternativos tienen documentacion publica, licencia clara y evaluaciones reproducibles, mientras que el modelo de shbv carece de todos esos elementos. No se dispone de datos de rendimiento del modelo LFM3 ajustado para comparar calidad.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: todos los campos de la plantilla estan sin rellenar, incluidos desarrollador, datos, evaluacion y limitaciones.
- Licencia no declarada: no se puede asumir permiso para uso comercial; en ausencia de licencia explicita, los derechos de uso quedan en un limbo legal.
- Idiomas no declarados: se desconoce si el modelo funciona correctamente en castellano o en otros idiomas distintos del ingles.
- Riesgo de alucinacion: no evaluado; al ser un ajuste DPO sin documentacion de datos de preferencias, el comportamiento frente a contextos ambiguos es impredecible.
- Sesgos conocidos: no documentados; cualquier sesgo del dataset de preferencias se hereda sin trazabilidad.
- Requiere `trust_remote_code=True`: la etiqueta `custom_code` implica ejecutar codigo del autor al cargar el modelo, lo que anade un riesgo de seguridad que debe evaluarse antes de usarlo.
- Sin adopcion verificable: cero descargas y cero likes en el momento de la consulta, sin issues ni discusiones publicas que permitan contrastar su calidad.
- No apto para produccion sin validacion: no hay benchmarks, ni pruebas de robustez, ni garantias de mantenimiento.
- Fecha de creacion futura en los metadatos (2026-12-14): conviene verificar la integridad del repositorio y su procedencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shbv/lfm3-groundedqa-dpo-model
- Repositorio TRL (libreria de entrenamiento DPO): https://github.com/huggingface/trl
- Paper de referencia citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental ML: https://mlco2.github.io/impact
