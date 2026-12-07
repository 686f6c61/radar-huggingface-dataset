# sanggusti/dev-gsm8k-min-dpo-sigmoid-e3-s01a-qwen35-2b-pref-r1

## Resumen

`dev-gsm8k-min-dpo-sigmoid-e3-s01a-qwen35-2b-pref-r1` es un checkpoint de ajuste fino publicado por el usuario sanggusti en Hugging Face. El nombre del repositorio indica que se trata de un modelo derivado de la familia Qwen (etiqueta `qwen3_5_text` en los tags) de aproximadamente 2 mil millones de parametros, sometido a un proceso de DPO (Direct Preference Optimization) con una funcion de perdida de tipo sigmoide, sobre un subconjunto de GSM8K, y entrenado con la libreria TRL. El identificador sugiere tambien una variante de preferencias ("pref") y una semilla o configuracion concreta ("s01a").

Se trata de un modelo de generacion de texto en formato transformers con pesos safetensors, orientado a conversacion y con soporte declarado para endpoints compatibles. El numero real de parametros almacenados en safetensors es de 1.881.825.088, lo que concuerda con un transformer denso de clase 2B.

La relevancia de esta ficha es limitada en terminos practicos: la model card esta generada automaticamente y no contiene informacion sustantiva sobre datos de entrenamiento, hiperparametros, evaluacion ni licencia. No registra descargas ni likes en el momento de la consulta, y no se han encontrado publicaciones, papers ni demos asociados en la busqueda web. Se documenta aqui como checkpoint experimental de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer denso, familia Qwen (tag `qwen3_5_text`); detalles no disponibles |
| Parametros totales | 1.881.825.088 (aprox. 1,88 B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La informacion disponible no permite reconstruir la arquitectura con detalle. El tag `qwen3_5_text` apunta a un transformer de la familia Qwen orientado a texto, sin modulo de vision declarado. El tamano de pesos (1,88 B de parametros) y el tamano del repositorio (3,9 GB) son coherentes con pesos en precision bf16 o fp16.

El entrenamiento se realizo con TRL y consistio, segun el nombre del repositorio, en un ajuste por preferencias con DPO y variante de perdida sigmoide, partiendo de un modelo base Qwen de 2B y utilizando un conjunto derivado de GSM8K (el prefijo "min" sugiere una version reducida del dataset). No se documentan el numero de tokens de entrenamiento, la composicion del dataset de preferencias, la existencia de RLHF previo, ni los hiperparametros concretos (beta de DPO, tasa de aprendizaje, epocas). La model card no aporta ningun dato adicional: todas las secciones estan marcadas como "More Information Needed".

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es `text-generation` y el tag `conversational` indica formato de chat.
- Razonamiento matematico basico: el entrenamiento sobre GSM8K sugiere especializacion en problemas aritmeticos de nivel escolar, aunque no hay evaluacion publicada que lo confirme.
- Alineacion por preferencias: el ajuste DPO busca favorecer respuestas preferidas frente a respuestas rechazadas, aunque el efecto real no esta medido.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre DPO: el checkpoint sirve como referencia para reproducir o comparar variantes de DPO con perdida sigmoide sobre modelos de 2B; su valor esta en el proceso de entrenamiento, no en el rendimiento final.
- Experimentos de alineacion a pequena escala: util para estudiar como afecta el ajuste por preferencias a un modelo base Qwen de 2B en tareas de aritmetica, dado su bajo coste de inferencia.
- Evaluacion de tecnicas de preferencias en GSM8K: permite medir si el DPO sobre un subconjunto minimo de GSM8K mejora la exactitud en problemas aritmeticos frente al modelo base.
- Prototipado rapido en local: con 1,88 B de parametros, el modelo cabe en GPUs de consumo y sirve para probar pipelines de generacion antes de escalar a modelos mayores.
- Generacion de texto en entornos con recursos limitados: su tamano permite desplegarlo en una sola GPU consumer para tareas de chat simple, siempre que se acepte la ausencia de garantias de calidad.
- Docencia y formacion: ejemplo practico de como se construye y publica un checkpoint ajustado con TRL, util en cursos de fine-tuning y alineacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion con datos y la busqueda web no ha devuelto resultados relacionados con el modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 5 y 7 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB para pesos; en 4 bits, alrededor de 1 GB, aunque no se publican pesos cuantizados oficiales.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090, A10, L4). Para despliegue en servidor, A100 o H100 no son necesarias por tamano, pero funcionan.
- Cabe en GPU de consumo: si, en la mayoria de GPU consumer con 8 GB o mas, y en configuraciones de 4 bits en GPUs con 4-6 GB.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servir en produccion, llama.cpp u Ollama solo si se generan pesos GGUF (no publicados). El tag `endpoints_compatible` indica compatibilidad con el endpoint de inferencia de Hugging Face.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| dev-gsm8k-min-dpo-sigmoid-e3-s01a-qwen35-2b-pref-r1 | 1,88 B | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32 768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,09 B | 32 768 tokens | Qwen Research License | Hugging Face |
| Gemma-2-2B-it | 2,61 B | 8 192 tokens | Gemma Terms of Use | Hugging Face |

La comparativa se ofrece como referencia de categoria (modelos densos de 1,5-3 B orientados a chat); no se dispone de datos de rendimiento del modelo descrito para comparar metricas. Los datos de los modelos alternativos corresponden a sus fichas publicas y pueden variar segun la version.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card es una plantilla automatica sin datos de entrenamiento, evaluacion ni uso previsto.
- Licencia no especificada: no se puede asumir uso comercial permitido; hay que contactar con el autor o tratar el modelo como no licenciado para produccion.
- Sin evaluacion publicada: no hay evidencia de que el ajuste DPO mejore al modelo base; el checkpoint puede degradar capacidades generales por sobreajuste a GSM8K.
- Riesgo de alucinacion: inherente a los modelos de 2B, agravado por la falta de evaluacion y de datos de alineacion documentados.
- Idiomas no declarados: se desconoce si conserva el multilingueismo del modelo base; el entrenamiento sobre GSM8K (en ingles) puede haber sesgado la distribucion hacia el ingles.
- Contexto desconocido: no se puede planificar su uso en conversaciones largas sin conocer la ventana efectiva.
- Cero traccion comunitaria: 0 descargas y 0 likes en el momento de la consulta, sin issues ni discusiones que permitan validar su calidad.
- Nombre altamente especifico de experimento: sugiere un checkpoint intermedio de una linea de investigacion, no un modelo listo para produccion.
- Fecha de creacion futura (2026-12-07) en los metadatos: conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-dpo-sigmoid-e3-s01a-qwen35-2b-pref-r1
- TRL (libreria de entrenamiento): https://github.com/huggingface/trl
- DPO, paper original (Rafailov et al., 2023): https://arxiv.org/abs/2305.18290
- GSM8K, paper original (Cobbe et al., 2021): https://arxiv.org/abs/2110.14168
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
- Lacoste et al. (2019), cuantificacion de emisiones: https://arxiv.org/abs/1910.09700
