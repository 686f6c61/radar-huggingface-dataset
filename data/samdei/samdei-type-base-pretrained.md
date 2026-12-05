# samdei/samdei-type-base-pretrained

## Resumen

Samdei Type Base (pretrained) es un modelo de traduccion character-level desarrollado por Samdei Labs que convierte jemer romanizado (transliteracion latina del jemer) en escritura jemer nativa. Se trata del checkpoint de la etapa 1 (pretrained) de la familia Samdei Type, con 18,63 millones de parametros y una arquitectura encoder-decoder tipo Transformer Pre-LN. Su proposito es servir como base para fine-tuning: ha aprendido vocabulario y ortografia jemer a partir de millones de frases reales, pero aun no ha aprendido como escriben realmente los usuarios en chats.

El modelo es relevante porque aborda un problema practico muy concreto para los usuarios de jemer: escribir en escritura nativa desde un teclado latino es lento y propenso a errores. Samdei Type propone un conversor automatico de romanizacion a jemer, y este checkpoint pretrained permite a terceros adaptar el conversor a sus propios habitos de escritura, dominios o datos recogidos. La licencia Apache 2.0 facilita su uso comercial y su integracion en productos.

Con 18,63M de parametros y un tamano de repositorio de 0,1 GB, es un modelo ligero que se puede entrenar y ejecutar en hardware modesto. La version v1 fue entrenada en 2,2 horas en una GPU de portatil (Apple M5 Pro), lo que demuestra su accesibilidad para investigadores y desarrolladores con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Pre-LN (6 capas encoder, 3 capas decoder, d_model 384, 6 cabezas, FFN 1536) |
| Parametros totales | 18.625.595 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entradas recomendadas de hasta 8 palabras por fragmento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | jemer (km) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Transformer encoder-decoder Pre-LN con 6 capas en el encoder y 3 en el decoder, d_model de 384, 6 cabezas de atencion y FFN de 1536. Cuenta con 215 simbolos de entrada y 228 de salida, con un espacio de identificadores compartido entre ambos vocabularios (los simbolos de salida primero). Se carga como `BlenderbotForConditionalGeneration` porque la arquitectura es compatible, aunque no tiene ninguna otra relacion con BlenderBot. El modelo es character-level: opera sobre caracteres individuales en lugar de subpalabras.

El entrenamiento de pretraining utilizo 13,0 millones de pares generados aplicando dos veces (dos semillas) la segunda version del generador de teclado a 1,41 millones de frases web y 2.400 frases de chat escritas por un LLM, mas romanizaciones de Gemma 4 de 2.000 frases reales (x3). El lado jemer son textos reales de HPLT v2, FineWeb-2, Wikipedia en jemer y ALT, ademas de las frases de chat. Se entrenaron 60.000 pasos con learning rate pico de 7e-4 durante 2,2 horas en una GPU Apple M5 Pro. El checkpoint se selecciono sobre Dev-Sentences y Akkhara-Preview, una vista previa publica de 110 filas nunca entrenada. No se entreno con datos de evaluacion.

Una innovacion tecnica destacable es el uso de un generador de teclado basado en reglas con "personas" de escritura para producir los pares romanizado-jemer, lo que permite generar datos de entrenamiento a escala sin anotacion manual. Ademas, el modelo usa un esquema de etiquetas donde los simbolos de salida se almacenan en el tokenizer como `"\ue000"` + caracter, y requiere `dropout=0.0` en el embedding durante el fine-tuning para evitar que la perdida de validacion aumente.

## Capacidades

- Conversion de jemer romanizado a escritura jemer nativa a nivel de caracter.
- Manejo de vocabulario y ortografia jemer aprendidos de millones de frases reales.
- Capacidad de fine-tuning para adaptarse a nuevos habitos de escritura, dominios o datos propios.
- Entrada en fragmentos cortos (recomendado maximo 8 palabras por fragmento).
- Soporte de beam search (beam 5 en la evaluacion).
- Compatible con el ecosistema transformers (`AutoModelForSeq2SeqLM`, `AutoTokenizer`).
- Compatible con la libreria `samdei-type` para carga y reranking.
- Soporte de reranking mediante un fichero `rerank.json` y sus ficheros LM.
- No soporta tool calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Fine-tuning para un dominio especifico: partiendo de este checkpoint, un desarrollador puede entrenar un conversor especializado en terminologia medica, legal o tecnica en jemer, usando pares propios y mezclando datos de pretraining para conservar el jemer general.
- Adaptacion a un estilo de escritura concreto: una empresa puede ajustar el modelo a los habitos de romanizacion de sus usuarios (por ejemplo, abreviaturas o convenciones internas) para mejorar la exactitud en su aplicacion de mensajeria.
- Investigacion en transliteracion de lenguas de bajos recursos: el modelo sirve como base para experimentos academicos sobre romanizacion y normalizacion de escrituras no latinas, con un coste computacional muy bajo.
- Generacion de datos sinteticos: el checkpoint pretrained puede usarse para producir pares romanizado-jemer de dominio que alimenten otros modelos o sistemas de aumento de datos.
- Prototipado rapido de teclados inteligentes: un equipo puede integrar el modelo en un prototipo de teclado jemer y evaluar la calidad antes de invertir en un modelo fine-tuned completo.
- Educacion y aprendizaje del jemer: una aplicacion didactica puede usar el modelo para mostrar la forma correcta en escritura jemer de lo que el estudiante escribe en romanizacion, ayudando a corregir errores ortograficos.
- Preprocesamiento en pipelines de NLP en jemer: normalizar texto romanizado a escritura nativa antes de tareas posteriores como traduccion automatica o analisis de sentimiento.

## Benchmarks y rendimiento

Resultados en Samdei Type Bench (beam 5, entradas en fragmentos de maximo 8 palabras, coma contada como espacio):

| Checkpoint | CER | Exact |
|---|---|---|
| Este checkpoint (pretrained v1) | 0,065 | 22% |
| Samdei Type Base v1 (fine-tuned desde este) | 0,050 | 32% |
| Samdei Type Base v1 con reranking LM | 0,040 | 41% |

La version v1 (2026-11-24) mejoro el CER de 0,091 a 0,065 respecto a la primera version del generador de teclado.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB en precision completa dado el tamano de 18,63M de parametros (aproximadamente 75 MB en fp32).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo se entreno en una Apple M5 Pro, lo que indica que hardware de portatil es viable.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (con `AutoModelForSeq2SeqLM`), libreria `samdei-type`, y potencialmente llama.cpp u Ollama si se convierte a GGUF (no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles de forma explicita; el entrenamiento de 60.000 pasos en 2,2 horas sugiere una latencia de inferencia muy baja por fragmento.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La model card menciona la version Mini (`samdei-type-mini-pretrained`) como variante de menor tamano de la misma familia, pero no se ofrecen sus especificaciones detalladas ni resultados comparativos mas alla de la referencia. No se identifican alternativas externas de transliteracion jemer en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Samdei Type Base Pretrained | 18,63M | no disponible | Apache 2.0 | Hugging Face |
| Samdei Type Mini Pretrained | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas externas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es un checkpoint pretrained: no ha aprendido como escriben realmente las personas en chats, por lo que su rendimiento en texto conversacional real es inferior al de la version fine-tuned.
- Las entradas romanizadas siguen las "personas" del generador de teclado, no el chat real; maneja mucho mejor la ortografia cuidadosa que la escritura informal.
- Requiere entradas cortas (fragmentos de maximo 8 palabras); no esta disenado para mensajes largos sin segmentacion.
- El modelo es character-level y solo cubre jemer; no soporta otros idiomas.
- Riesgo de alucinacion en la generacion de caracteres jemer, especialmente en palabras poco frecuentes o romanizaciones ambiguas.
- Para fine-tuning es critico usar `dropout=0.0` en el embedding; con dropout activo, la perdida de validacion aumenta durante el entrenamiento.
- Las etiquetas de salida deben construirse con el prefijo `"\ue000"` + caracter; ignorar esta convencion produce errores silenciosos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad en dominios no representados en los datos de entrenamiento.
- No se han publicado datos sobre sesgos especificos; el modelo se entreno con textos web y de Wikipedia, que pueden contener sesgos de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samdei/samdei-type-base-pretrained
- Version fine-tuned (Samdei Type Base): https://huggingface.co/samdei/samdei-type-base
- Version Mini pretrained: https://huggingface.co/samdei/samdei-type-mini-pretrained
- Revision v0.1 del checkpoint: https://huggingface.co/samdei/samdei-type-base-pretrained/tree/v0.1
- Dataset de pretraining: https://huggingface.co/datasets/samdei/samdei-type-pretraining-data
- Dataset de evaluacion (Samdei Type Bench): https://huggingface.co/datasets/samdei/samdei-type-bench
- Articulo de lanzamiento: https://huggingface.co/blog/mengsay/samdei-type
- Repositorio GitHub: https://github.com/Samdei-Labs/samdei-type
