# Sanju1234567/rakuten-query-parser-3b

## Resumen

rakuten-query-parser-3b es un modelo de generacion de texto publicado en Hugging Face por el usuario Sanju1234567 bajo el identificador `Sanju1234567/rakuten-query-parser-3b`. Por el nombre y la etiqueta de arquitectura `qwen2`, se trata presumiblemente de un ajuste fino (fine-tuning) de un modelo de la familia Qwen2 de aproximadamente 3.000 millones de parametros, orientado a la tarea de analisis y parseo de consultas (query parsing), probablemente en el contexto del ecosistema de Rakuten. El repositorio tiene 0 descargas y 0 likes, y fue creado el 9 de diciembre de 2026.

El dato mas solido disponible es el recuento real de parametros a partir de los pesos en safetensors: 3.085.938.688 parametros (unos 3,09 mil millones), con un tamano de repositorio de 6,2 GB, lo que es coherente con pesos en bf16/fp16 para esa magnitud. La model card es la plantilla autogenerada por Hugging Face y no contiene informacion sustantiva: no especifica autor real, datos de entrenamiento, licencia, idiomas ni procedimiento de ajuste.

Por tanto, esta ficha debe leerse con cautela: la mayor parte de las especificaciones tecnicas (contexto, cuantizacion, licencia, composicion del dataset) no estan documentadas por el autor y se marcan como "no disponible". El interes del modelo es limitado a efectos practicos dado su caracter no documentado y sin traccion, pero resulta util como ejemplo de ajuste fino de Qwen2 para una tarea concreta de parsing de consultas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Qwen2 (según tag `qwen2`) |
| Parametros totales | 3.085.938.688 (~3,09 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/otros no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La unica informacion fiable sobre la arquitectura es la etiqueta `qwen2` del repositorio y el recuento de parametros (3,09 B), lo que situa al modelo en la horquilla de los Qwen2 de 3B (Qwen2-1.5B y Qwen2-7B son los tamanos oficiales mas cercanos; un 3B sugiere un modelo base distinto o un ajuste con vocabulario/embeddings modificados). Se trata de un transformer decoder-only con atencion causal, el estandar en la familia Qwen2, que incorpora mecanismos como RoPE para posiciones, RMSNorm y SwiGLU en las capas feed-forward.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF/DPO o si hubo destilacion. La model card autogenerada no aporta detalles de preprocesado, hiperparametros ni regimen de entrenamiento (fp16, bf16, etc.). El nombre "rakuten-query-parser" sugiere un ajuste supervisado (SFT) sobre pares consulta-estructura para una tarea de extraccion de intencion/entidades, pero esto es una inferencia a partir del nombre y no un dato documentado.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Conversacional: la etiqueta `conversational` indica que el modelo esta preparado para formato de chat multi-turno, presumiblemente con la plantilla de chat de Qwen2.
- Parsing de consultas: por el nombre del modelo, se espera que transforme consultas en lenguaje natural en una representacion estructurada (intencion, entidades, filtros), aunque no hay ejemplos ni especificacion del esquema de salida.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Parseo de consultas de busqueda en e-commerce: dado el nombre del modelo, se usaria para convertir una consulta de usuario ("zapatillas running talla 42 rojas") en una estructura de filtros e intencion que alimente el motor de busqueda de Rakuten. Es adecuado por su tamano pequeno (3 B) y su especializacion declarada, aunque la falta de documentacion obliga a validar el esquema de salida.
- Clasificacion de intencion en asistentes conversacionales: el modelo puede etiquetar la intencion de un turno de usuario y extraer entidades para enrutar la conversacion, aprovechando su formato conversacional.
- Extraccion de entidades en pipelines de datos: para normalizar consultas en logs y construir datasets de entrenamiento o analitica de busqueda.
- Prototipado rapido de parsers de lenguaje natural: al ser un modelo de 3 B, se puede desplegar en una sola GPU consumer para iterar sobre el esquema de salida y el prompt antes de escalar.
- Generacion de texto asistida en dominios acotados: con un ajuste fino adicional (LoRA) sobre el propio modelo para nuevas taxonomias de consultas.
- Filtrado y enriquecimiento de catalogos: convertir descripciones libres de producto en campos estructurados (categoria, atributos) en un pipeline batch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: ~6,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para secuencias cortas.
- En cuantizacion 8 bits (int8): ~3,5 GB de pesos; en 4 bits (NF4/GPTQ): ~2 GB de pesos, aunque no se han publicado pesos cuantizados para este modelo.
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente en bf16 para secuencias moderadas; A100/H100 no son necesarias salvo para alto throughput o contextos muy largos.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en bf16 para contextos cortos, y en 6-8 GB con cuantizacion 8/4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp/Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rakuten-query-parser-3b | ~3,09 B | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen2-1.5B (Alibaba) | 1,5 B | 32.768 tokens (base) | Apache 2.0 | Ampliamente disponible |
| Qwen2-7B (Alibaba) | 7,6 B | 131.072 tokens (base) | Apache 2.0 | Ampliamente disponible |
| Phi-3-mini (Microsoft) | 3,8 B | 4.096/128.000 tokens | MIT | Ampliamente disponible |

La comparativa con Qwen2-1.5B y Qwen2-7B es la mas pertinente por compartir familia arquitectonica; el modelo aqui descrito se situa entre ambos en numero de parametros pero carece de la documentacion, licencia clara y benchmarks de los modelos oficiales, lo que limita su uso en produccion frente a estos.

## Limitaciones y advertencias

- Model card autogenerada sin informacion sustantiva: no hay datos de entrenamiento, evaluacion ni limitaciones declaradas por el autor.
- Licencia no disponible: no se puede asumir uso comercial; hay que contactar con el autor o tratar el modelo como no licenciado para produccion.
- Riesgo de alucinacion: sin benchmarks ni evaluacion, no se puede caracterizar la fiabilidad del parseo; en tareas estructuradas, una alucinacion puede producir campos invalidos.
- Idiomas no documentados: no se puede garantizar soporte de castellano ni de otros idiomas distintos del que se uso en el ajuste.
- Longitud de contexto desconocida: impide planificar el uso con consultas largas o historiales de conversacion extensos.
- Sin traccion (0 descargas, 0 likes) y creado recientemente: no hay evidencia de uso en comunidad ni de mantenimiento.
- El nombre sugiere una especializacion muy concreta (query parsing de Rakuten); usarlo fuera de ese dominio probablemente requiera reajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sanju1234567/rakuten-query-parser-3b
- Paper de referencia citado en la model card (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact#compute
