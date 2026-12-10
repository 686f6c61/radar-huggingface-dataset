# OfflineBase/Muse-Glimmer-30B-2026-Knowledge-LoRA

## Resumen

Muse Glimmer 30B 2026 Knowledge LoRA es un adaptador LoRA de actualizacion de conocimiento publicado por OfflineBase sobre el modelo base Muse Glimmer 30B de Meta. Su objetivo es extender el corte de conocimiento del modelo base (4 de enero de 2026) hasta el 29 de octubre de 2026, incorporando noticias y eventos ocurridos durante ese periodo, y ensenar al modelo a admitir desconocimiento con mas frecuencia ante preguntas fuera de su alcance. El adaptador se entreno entre el 30 de octubre y el 1 de noviembre de 2026 en el marco del Meta Global AI Developer Hackathon.

El modelo base es un transformer de 30.000 millones de parametros con capacidades de razonamiento multi-paso, generacion de codigo, JSON e instrucciones, segun los tests del autor. El adaptador ocupa aproximadamente 1,7 GB en formato safetensors y se distribuye como modulo PEFT para aplicar sobre los pesos BF16 del modelo base. Existen tambien versiones fusionadas BF16 y archivos GGUF cuantizados (Q4_K_M de 16,9 GB e IQ2_XXS de 7,96 GB) en repositorios separados del mismo autor.

La relevancia de esta ficha radica en que ejemplifica una tendencia practica: actualizar el conocimiento temporal de un modelo abierto mediante fine-tuning ligero sin reentrenar el modelo completo, manteniendo a la vez las capacidades previas. El autor reporta que el adaptador conserva los 40 hechos pre-2026 evaluados y casi todo el rendimiento de razonamiento del modelo base, aunque con un aumento notable de rechazos ante preguntas ordinarias y una tasa de alucinacion aun elevada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Muse Glimmer 30B); adaptador LoRA/PEFT |
| Parametros totales | 30.000 millones (modelo base); adaptador de aproximadamente 1,7 GB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (fusionado), GGUF Q4_K_M (16,9 GB), GGUF IQ2_XXS (7,96 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 mas condiciones de la Muse Model License (apache-2.0-and-muse-model-license) |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Muse Glimmer 30B, un modelo transformer de 30.000 millones de parametros desarrollado por Meta. El adaptador en si es un modulo LoRA entrenado con la libreria PEFT, con rango y modulos objetivo no especificados en la informacion disponible. El entrenamiento se realizo sobre el dataset OfflineBase/Muse-Glimmer-30B-2026-Knowledge-Data, que segun la model card incluye pasajes de noticias y paginas de Wikipedia correspondientes al periodo entre el 4 de enero y el 29 de octubre de 2026.

El autor no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es metodologica: un fine-tune ligero (stage-b-r30b) que actualiza el conocimiento temporal sin degradar las capacidades previas del modelo base. El entrenamiento se ejecuto en el marco del hackathon de Meta, con registro completo de pasos en el repositorio GitHub del autor. No se mencionan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles con contexto multi-turno.
- Razonamiento multi-paso: el autor reporta 147 de 150 problemas multi-paso resueltos con razonamiento activado (el base resuelve 150).
- Generacion de codigo, JSON e instrucciones: el autor reporta 60 de 60 comprobaciones superadas en estas areas.
- Conocimiento actualizado de eventos de 2026 hasta el 29 de octubre de ese ano.
- Mayor tendencia a admitir desconocimiento o corregir premisas falsas (44,7% frente a 26,3% del base en 190 preguntas).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: parcialmente evidenciadas por los tests de razonamiento del autor; sin detalle de soporte nativo de agentes.
- Capacidades multilingues: solo ingles declarado.
- Modo de razonamiento (thinking): mencionado en la model card como opcion activable, con recomendacion de desactivarlo para consultas factuales.

## Casos de uso

- Consulta de actualidad reciente en ingles: el modelo puede responder preguntas sobre eventos de 2026 hasta octubre de ese ano, con una tasa de acierto del 69,1% en titulares segun el autor. Adecuado para prototipos de asistentes informativos con corte de conocimiento reciente.
- Atencion al cliente con base de conocimiento temporal: util para escenarios donde el modelo debe reconocer eventos o productos lanzados en 2026 y admitir desconocimiento ante lo posterior, gracias a su mayor tasa de rechazo honesto.
- Generacion de codigo y estructuras JSON: el modelo supera los 60 tests de codigo, JSON e instrucciones del autor, por lo que puede integrarse en pipelines de generacion de configuraciones o respuestas estructuradas.
- Razonamiento multi-paso en entornos controlados: con 147 de 150 problemas resueltos, es adecuado para tareas de analisis que requieran varios pasos, siempre con validacion humana.
- Filtrado de premisas falsas en moderacion o verificacion: su capacidad de corregir premisas falsas (44,7% en 190 preguntas) lo hace util como primera capa en sistemas de deteccion de afirmaciones erroneas, aunque insuficiente en solitario.
- Investigacion sobre actualizacion de conocimiento: el adaptador y su registro de entrenamiento sirven como caso de estudio reproducible para investigadores que quieran replicar fine-tunes de actualizacion temporal sobre modelos abiertos.
- Despliegue en dispositivos con recursos limitados: la version IQ2_XXS de 7,96 GB permite ejecutar el modelo en GPUs de consumo con 8-10 GB de VRAM, a costa de una caida de rendimiento (17,1% en el test de 2.500 preguntas).

## Benchmarks y rendimiento

Los datos provienen de la model card del autor. Todas las puntuaciones usan decodificacion greedy (temperatura 0).

| Test | Este modelo (BF16) | Base Muse Glimmer 30B | Notas |
|---|---|---|---|
| Eventos titulares de 2026 (246 preguntas) | 69,1% | 26,0% | Base evaluado en Q4_K_M |
| Preguntas reformuladas sobre pasajes de 2026 (2.500) | 29,0% | 18,4% | Base en Q4_K_M |
| Admite no saber o corrige premisa falsa (190) | 44,7% | 26,3% | Preguntas retenidas y evaluadas a ciegas |
| De esas, eventos posteriores al 29 de octubre de 2026 (70) | 67,1% | 24,3% | |
| Hechos pre-2026 (40 comprobaciones) | 40/40 | 40/40 | |
| Problemas multi-paso (150) | 147/150 | 150/150 | Con razonamiento activado |
| Comprobaciones de codigo, JSON, instrucciones y chat multi-turno (60) | 60/60 | 60/60 | |
| Q4_K_M en test de 2.500 preguntas | 28,8% | 18,4% | Cuantizacion de 16,9 GB |
| IQ2_XXS en test de 2.500 preguntas | 17,1% | 18,4% | Cuantizacion de 7,96 GB; conserva los 40 hechos pre-2026 |

Comparativa con modelos abiertos de tamano similar en eventos de 2026 (segun el autor, todos en 4-bit): Qwen3.8 27B, Gemma 4 31B y Granite 4.2 30B obtienen 7 o menos aciertos de 100, frente a aproximadamente 70 de este modelo y 27 del base. En tareas de razonamiento, Qwen3.8 y Gemma 4 igualan o superan a este modelo.

## Requisitos de hardware

- VRAM para BF16: aproximadamente 60 GB para los pesos del modelo base fusionado (30.000 millones de parametros a 2 bytes por parametro), mas overhead de inferencia.
- VRAM para Q4_K_M: 16,9 GB de pesos; se recomienda al menos 20-24 GB de VRAM (RTX 4090, A100 40 GB, H100).
- VRAM para IQ2_XXS: 7,96 GB de pesos; cabe en GPUs de consumo con 8-10 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB), con margen limitado.
- GPU recomendadas: A100 o H100 para BF16; RTX 4090 o A100 40 GB para Q4_K_M; RTX 3060/4060 Ti para IQ2_XXS.
- Opciones de despliegue: llama.cpp y Ollama para los archivos GGUF; vLLM o TGI para el modelo fusionado BF16; PEFT/Transformers para cargar el adaptador sobre el base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en eventos 2026 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 30B 2026 Knowledge LoRA | 30B (base) | no disponible | 69,1% en 246 titulares | Apache 2.0 + Muse Model License | Hugging Face (adaptador, BF16 fusionado, GGUF) |
| Muse Glimmer 30B (base) | 30B | no disponible | 26,0% en 246 titulares | Muse Model License | Hugging Face |
| Qwen3.8 27B | 27B | no disponible | 7 o menos de 100 | no disponible | no disponible en la informacion |
| Gemma 4 31B | 31B | no disponible | 7 o menos de 100 | no disponible | no disponible en la informacion |
| Granite 4.2 30B | 30B | no disponible | 7 o menos de 100 | no disponible | no disponible en la informacion |

En razonamiento general, Qwen3.8 y Gemma 4 igualan o superan a este modelo segun el autor. La ventaja de este adaptador es especifica: conocimiento actualizado a 2026 y mayor honestidad ante preguntas fuera de alcance.

## Limitaciones y advertencias

- Alucinacion elevada: el modelo inventa una respuesta en el 55,3% de las 190 preguntas retenidas (el base, 70,0%).
- Premisas falsas: acepta premisas falsas el 80% de las veces, sin mejora respecto al base.
- Rechazos excesivos: rechaza preguntas ordinarias el 18% de las veces, frente al 6% del base.
- Sesgo de evaluacion: las 246 preguntas de titulares fueron seleccionadas y calificadas por un unico autor, y muchas respuestas de noticias aparecen en las paginas de Wikipedia usadas en entrenamiento; el revisor de la comparativa con otros modelos no fue ciego a los modelos evaluados.
- Idioma: solo ingles declarado; no se garantiza buen rendimiento en castellano ni en otros idiomas.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible.
- Licencia: Apache 2.0 mas condiciones adicionales de la Muse Model License; no es un lanzamiento oficial de Meta ni esta revisado o respaldado por la compania. No destinado a menores de 18 anos.
- Uso comercial: requiere revisar las condiciones de la Muse Model License enlazadas en el repositorio antes de desplegar en produccion.
- Razonamiento y hechos: el autor recomienda desactivar el razonamiento para consultas factuales, ya que con razonamiento activado aumenta la fabricacion de respuestas.
- Decodificacion: todas las puntuaciones usan temperatura 0; el comportamiento en chats servidos con muestreo puede diferir.
- Madurez: modelo con 19 descargas y 0 likes en el momento de la consulta; sin validacion independiente de terceros.

## Enlaces

- Repositorio del adaptador LoRA: https://huggingface.co/OfflineBase/Muse-Glimmer-30B-2026-Knowledge-LoRA
- Modelo fusionado BF16: https://huggingface.co/OfflineBase/Muse-Glimmer-30B-2026-Knowledge
- Archivos GGUF: https://huggingface.co/OfflineBase/Muse-Glimmer-30B-2026-Knowledge-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/OfflineBase/Muse-Glimmer-30B-2026-Knowledge-Data
- Repositorio de codigo: https://github.com/Offline-Base/muse-muse
- Registro del entrenamiento: https://github.com/Offline-Base/muse-muse/blob/main/docs/KNOWLEDGE_RUN_LOG.md
- Documentacion de dispositivos: https://github.com/Offline-Base/muse-muse/blob/main/docs/GLIMMER_DEVICES.md
- Licencia Muse Model License: https://huggingface.co/OfflineBase/Muse-Glimmer-30B-2026-Knowledge-LoRA/blob/main/MUSE_MODEL_LICENSE.md
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
