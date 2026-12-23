# tkhshtsh0917/gliner2.5-ja-modernbert-130m

## Resumen

`gliner2.5-ja-modernbert-130m` es un modelo de extraccion de informacion en japones desarrollado por el usuario tkhshtsh0917, basado en la arquitectura GLiNER2.5 (de tipo boundary) sobre el encoder ModernBERT-Ja-130m de SB Intuitions. Implementa un enfoque de extraccion zero-shot con etiquetas definidas en tiempo de inferencia, lo que permite adaptar el modelo a dominios concretos sin reentrenamiento.

El modelo cubre cuatro tareas en una sola arquitectura: reconocimiento de entidades nombradas (NER), clasificacion de texto, extraccion de relaciones y extraccion estructurada en JSON, pudiendo combinarlas en una unica llamada. Esta especializado en el dominio laboral (consultas de busqueda, ofertas de empleo y curriculums), aunque incluye texto general japones en su entrenamiento. Con 136 millones de parametros, se presenta como una alternativa ligera capaz de ejecutarse en CPU con latencias de aproximadamente 85 ms por consulta en 8 nucleos.

Es relevante porque demuestra que la extraccion estructurada multietiqueta en japones puede resolverse con modelos de tamano base desplegables en entornos sin GPU, y porque su licencia Apache 2.0 facilita el uso comercial. Se trata de un modelo comunitario no oficial, no afiliado a fastino-ai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2.5 (boundary), entrenada desde cero sobre el encoder ModernBERT-Ja-130m |
| Parametros totales | 136.287.187 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en F32; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (0,55 GB en F32) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura GLiNER2.5 de tipo boundary, entrenada desde cero sobre el encoder ModernBERT-Ja-130m de SB Intuitions. La segmentacion de palabras en japones se realiza con Sudachi (SplitMode.C, diccionario core), configuracion que debe replicarse en inferencia pasando un `word_splitter` personalizado; sin el, el texto se divide por espacios y los spans japoneses no se extraen correctamente.

El entrenamiento se realizo sobre aproximadamente 310.000 ejemplos sinteticos en japones, de dominio propietario y no publicados. La version 0.3.0 se reentreno con ofertas de empleo y curriculums corregidos, lo que mejoro en unos 3 puntos los documentos largos de esos dominios en el split de test, a costa de perder unos 3 puntos en etiquetas no entrenadas sobre texto general (0,726 frente a 0,755 anterior). No se documenta el uso de RLHF ni DPO.

## Capacidades

- Reconocimiento de entidades nombradas (NER) con etiquetas definidas en tiempo de inferencia, incluyendo descripciones de etiqueta, puntuaciones de confianza y offsets de caracteres.
- Clasificacion de texto con etiquetas arbitrarias.
- Extraccion de relaciones entre entidades.
- Extraccion estructurada en JSON.
- Combinacion de las cuatro tareas en una unica llamada al modelo.
- Enfoque zero-shot: permite definir etiquetas nuevas sin reentrenar, aunque con menor rendimiento en etiquetas no vistas durante el entrenamiento.
- Especializacion en dominio laboral: consultas de busqueda, ofertas de empleo y curriculums, con texto general japones como parte del entrenamiento.
- Ejecucion en CPU sin GPU, con latencias de aproximadamente 85 ms por consulta en 8 nucleos.

## Casos de uso

- Extraccion de entidades en ofertas de empleo: el modelo puede identificar empresa, puesto, ubicacion y salario de anuncios en japones con etiquetas definidas en inferencia, gracias a su entrenamiento especifico en este dominio y a los 0,944 de micro F1 reportados en ofertas de empleo.
- Procesamiento de curriculums: permite extraer habilidades, experiencia y formacion de CVs japoneses en formato estructurado JSON, con 0,962 de micro F1 en el dominio de curriculums.
- Motores de busqueda con filtros estructurados: al procesar consultas de busqueda en japones (0,963 de micro F1), puede convertir texto libre en filtros de busqueda estructurados para un sistema de recuperacion.
- Clasificacion documental en pipelines de RRHH: con la tarea de clasificacion integrada, puede etiquetar documentos por categoria sin necesidad de modelos separados.
- Extraccion de relaciones en bases de conocimiento: la tarea de relaciones permite vincular entidades (por ejemplo, empresa-puesto-salario) para construir grafos de conocimiento a partir de texto japones.
- Procesamiento en entornos sin GPU: al ejecutarse en CPU con 85 ms por consulta, es adecuado para servicios de extraccion en produccion sobre infraestructura economica o en el borde.
- Enriquecimiento de datos para analitica: la extraccion JSON estructurada facilita convertir texto no estructurado en tablas o registros para su posterior analisis.

## Benchmarks y rendimiento

| Tarea / dominio | Micro F1 (held-out) |
|---|---|
| Consultas de busqueda | 0,963 |
| Ofertas de empleo | 0,944 |
| Curriculums | 0,962 |
| Texto general | 0,895 |
| Texto general, etiquetas no entrenadas (v0.3.0) | 0,726 |
| Texto general, etiquetas no entrenadas (v0.2.0) | 0,755 |

Nota del autor: las puntuaciones corresponden a datos sinteticos del mismo tipo que los de entrenamiento, por lo que deben interpretarse con cautela. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los pesos en F32 ocupan 0,55 GB y la memoria pico del proceso de evaluacion es de aproximadamente 2,5 GB.
- GPU recomendadas: no disponible; el modelo esta disenado para ejecutarse en CPU.
- Cabe en GPU consumer: si, aunque no se documentan requisitos especificos de GPU; la memoria pico de 2,5 GB es compatible con cualquier GPU consumer moderna.
- Opciones de despliegue: libreria `gliner2` 2.1.x con `transformers>=5` y `sudachipy==0.7.0`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: aproximadamente 85 ms por consulta de busqueda en CPU de 8 nucleos, una entrada a la vez; aproximadamente 160 ms para una oferta de empleo de unos 160 caracteres. El modelo de 310m tarda aproximadamente 2,5 veces mas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gliner2.5-ja-modernbert-130m | 136M | no disponible | micro F1 0,895-0,963 segun dominio | Apache 2.0 | Hugging Face |
| gliner2.5-ja-modernbert-310m | no disponible | no disponible | mejor en ofertas y texto general, sobre todo relaciones | no disponible | Hugging Face |
| ModernBERT-Ja-130m (encoder base) | 130M | no disponible | no disponible (encoder, no extractor) | no disponible | Hugging Face |

El modelo de 310m del mismo autor es la alternativa directa: aproximadamente 2,5 veces mas lento (unos 200 ms por consulta), pesos de 1,29 GB en F32 y memoria pico de unos 3,6 GB, pero superior en ofertas de empleo, texto general y relaciones. El 130m se orienta a consultas cortas, baja latencia y entornos CPU o edge.

## Limitaciones y advertencias

- Rendimiento debil en etiquetas no entrenadas: aproximadamente 0,726 de micro F1 en texto general con etiquetas no vistas, frente a 0,895 con etiquetas entrenadas.
- Clasificacion de texto general: el autor senala explicitamente que es un punto debil.
- Documentos muy largos: el autor advierte de limitaciones en documentos de gran longitud.
- Evaluacion sobre datos sinteticos: las puntuaciones de micro F1 provienen de datos sinteticos similares a los de entrenamiento, por lo que pueden sobreestimar el rendimiento en datos reales.
- Modelo en estado 0.x: la configuracion y la model card pueden cambiar antes de la version 1.0.0.
- Dependencia de versiones: requiere `transformers>=5` y `gliner2` 2.1.x; con gliner2 2.2.0 los resultados de extraccion estructurada cambian ligeramente.
- Segmentacion japonesa obligatoria: sin pasar un `word_splitter` basado en Sudachi (SplitMode.C, diccionario core), los spans japoneses no se extraen correctamente.
- Modelo comunitario no oficial: no esta afiliado ni respaldado por fastino-ai.
- Datos de entrenamiento propietarios y no publicados, lo que limita la reproducibilidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del encoder base ModernBERT-Ja-130m.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tkhshtsh0917/gliner2.5-ja-modernbert-130m
- Model card en japones: https://huggingface.co/tkhshtsh0917/gliner2.5-ja-modernbert-130m/blob/main/README.ja.md
- Demo (Space): https://huggingface.co/spaces/tkhshtsh0917/gliner2.5-japanese-demo
- Repositorio GLiNER2: https://github.com/fastino-ai/GLiNER2
- Coleccion GLiNER2.5 Japanese: https://huggingface.co/collections/tkhshtsh0917/gliner25-japanese
- Modelo de 310m: https://huggingface.co/tkhshtsh0917/gliner2.5-ja-modernbert-310m
- Encoder ModernBERT-Ja-130m: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Sudachi (segmentador): https://github.com/WorksApplications/sudachi.rs
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
