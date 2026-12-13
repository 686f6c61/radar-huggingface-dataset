# NeuronSpeed/precise-e4b

## Resumen

Precise es un adaptador LoRA desarrollado por NeuronSpeed que se aplica sobre el modelo base google/gemma-4-E4B-it para una tarea muy concreta: extraer de registros fechados un valor, una revision y una seccion, devolviendo un objeto JSON estricto con cuatro campos (`decision`, `answer`, `revision`, `section`). Cuando no hay evidencia suficiente en el documento, el modelo debe abstenerse devolviendo `{"decision":"abstain","answer":null,"revision":null,"section":null}`. Forma parte de la competicion White Circle Halo (categoria `ft-gemma`).

El adaptador no es un modelo generalista: es un ajuste fino supervisado (SFT) con LoRA sobre 258 proyecciones de texto del transformer de Gemma 4 E4B-it, entrenado durante una epoca sobre 1.728 chats sinteticos. Su relevancia actual radica en que aborda el problema de la extraccion estructurada con abstención controlada, un patron cada vez mas demandado en pipelines de recuperacion documental y verificacion de citas.

El repositorio contiene unicamente los pesos del adaptador (0,1 GB), no los pesos base, que deben obtenerse por separado de Google. La model card reporta mejoras notables frente al modelo base en el conjunto sintetico Fresh (42/72 documentos resueltos frente a 29/72), aunque tambien documenta degradaciones en preguntas dificiles y en el orden de los identificadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32, dropout 0.05) sobre transformer Gemma 4 E4B-it |
| Parametros totales | no disponible (adaptador de 0,1 GB; pesos base aparte) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (limitado por `max_position_embeddings` del modelo base; el entrenamiento uso 2.048 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors sin cuantizar) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 (solo el adaptador; los pesos base tienen licencia propia de Google) |
| Formato de pesos | safetensors (PEFT / LoRA) |

## Arquitectura y entrenamiento

Precise es un adaptador PEFT de tipo LoRA aplicado sobre 258 proyecciones de texto del modelo base Gemma 4 E4B-it. El entrenamiento consistio en un SFT (supervised fine-tuning) sobre 1.728 chats sinteticos durante una sola epoca, con semilla 1209, 216 actualizaciones, batch efectivo de 8, limite de secuencia de 2.048 tokens y tasa de aprendizaje de 1,5e-5. Se ejecuto en una unica GPU H200 mediante Hugging Face Jobs. El adaptador usa rank 16, alpha 32 y dropout 0,05.

La tarea de entrenamiento es la extraccion estructurada con abstención: dado un registro fechado, el modelo debe devolver un JSON con la decision, el valor, la revision y la seccion, o abstenerse si no hay evidencia. La evaluacion se realizo con thinking habilitado, decodificacion greedy y batch de 16 sobre una H200, con el juez fusionando Precise en memoria. Las semillas 42 a 44 produjeron recuentos identicos. El adaptador se distribuye con hashes SHA-256 publicados para `adapter_model.safetensors` y `adapter_config.json`.

## Capacidades

- Extraccion de un valor, una revision y una seccion a partir de registros fechados, con salida en JSON estricto de cuatro campos.
- Abstención controlada: devuelve `decision: abstain` con tres valores nulos cuando no hay evidencia suficiente.
- Generacion de texto condicionada a un formato de respuesta fijo (JSON valido en las 288 preguntas evaluadas dentro de 1.536 tokens).
- Modo thinking heredado del modelo base (la evaluacion se realizo con thinking habilitado).
- Capacidades generales del modelo base Gemma 4 E4B-it (generacion de texto, razonamiento basico), aunque el adaptador esta especializado en la tarea de extraccion.
- Soporte de tool calling y function calling: no disponible de forma especifica para el adaptador.
- Capacidades de agente multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Extraccion de clausulas en contratos fechados: dado un contrato con revisiones y secciones, el modelo devuelve el valor vigente en una fecha concreta junto con la revision y seccion de origen, lo que permite auditar la cita.
- Verificacion de citas normativas: en documentos regulatorios con secciones y revisiones, Precise localiza el dato y su referencia, y se abstiene cuando la evidencia no aparece, reduciendo respuestas no sustentadas.
- Enriquecimiento de bases de datos documentales: procesamiento por lotes de registros fechados para poblar campos estructurados (valor, revision, seccion) con un JSON parseable directamente por el pipeline.
- Control de vigencia de politicas internas: consultas del tipo "que valor aplica en esta fecha" sobre documentos versionados, con abstención explicita cuando la fecha queda fuera de la evidencia disponible.
- Preprocesado para sistemas RAG: el adaptador actua como extractor determinista que devuelve citas verificables antes de pasar el resultado a un modelo generativo mayor, reduciendo alucinaciones en la respuesta final.
- Auditoria de respuestas en atencion al cliente: cuando un agente automatico cita una clausula, Precise puede validar que el valor, la revision y la seccion existen en el documento fuente.
- Filtrado de preguntas no respondibles: la abstención controlada permite descartar consultas sin evidencia antes de escalarlas a un humano o a otra herramienta.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto sintetico Fresh (72 documentos, 288 preguntas, thinking habilitado, greedy, batch 16, H200):

| Metrica | Base | Precise |
|---|---:|---:|
| Documentos con las cuatro preguntas correctas | 29/72 | 42/72 |
| Respuestas correctas | 201/288 | 239/288 |
| Cita correcta en preguntas con evidencia | 153/216 | 182/216 |
| Abstención pese a haber evidencia | 31/216 | 23/216 |
| Respuesta sin evidencia | 3/72 | 7/72 |

Una ejecucion anterior puntuo Base en 31/72 documentos (206/288 respuestas) y Precise en 44/72 (248/288); los hashes de tokens de entrada coincidian y el autor no explica el cambio. Una prueba sintetica separada tras el congelado resulto no concluyente (22/32 frente a 25/32 documentos, intervalo pareado que incluye cero). En preguntas dificiles del Federal Register, Precise obtuvo 36/48 frente a 39/48 del base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 0,1 GB y requiere cargar el modelo base Gemma 4 E4B-it completo en memoria.
- GPU recomendadas: la evaluacion se realizo en una NVIDIA H200; no se documentan pruebas en otras GPU.
- Cabe en GPU de consumo: no disponible (depende del tamano y cuantizacion del modelo base, no especificados).
- Opciones de despliegue: el autor documenta carga con Transformers 5.26.0 y PEFT 0.22.0 a traves del modulo `judge.gemma` del repositorio de la competicion; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica batch de 16 y limite de 1.536 tokens de salida en la evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Precise (este adaptador) | no disponible (LoRA sobre Gemma 4 E4B-it) | no disponible | Extraccion estructurada con abstención | Apache 2.0 (adaptador) | Hugging Face |
| Gemma 4 E4B-it (base) | no disponible | no disponible | Modelo generalista instruct | Licencia de Google | Hugging Face |
| Alternativas de extraccion estructurada | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados sobre otros adaptadores comparables de la misma competicion ni sobre modelos especializados equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo se distribuye como pesos LoRA; es necesario descargar por separado el modelo base google/gemma-4-E4B-it en la revision `4ecc2ba63bcac23ba4a767fc87025b1450f84c9c`.
- Idioma limitado al ingles segun la model card; no se documenta soporte multilingue.
- Fragilidad en el orden de identificadores: las citas correctas caen de 82/96 con la revision primero a 18/96 con la seccion primero, y Precise intercambio identificadores 68 veces.
- Degradacion en preguntas dificiles: 36/48 frente a 39/48 del base en el conjunto Federal Register.
- Aumento de respuestas sin evidencia (de 3 a 7 sobre 72 documentos), lo que eleva el riesgo de afirmaciones no sustentadas pese a la abstención.
- Inconsistencia entre ejecuciones: el autor reporta un cambio no explicado entre dos evaluaciones con hashes de entrada identicos.
- Entrenado sobre datos sinteticos (1.728 chats), lo que puede no generalizar a documentos reales con formatos heterogeneos.
- Licencia Apache 2.0 aplica solo al adaptador; el uso comercial esta sujeto ademas a la licencia de los pesos base de Google.
- Requiere verificar siempre la fuente y ambos identificadores antes de usar la salida en produccion, segun recomienda el propio autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NeuronSpeed/precise-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
