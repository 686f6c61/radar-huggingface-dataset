# VinyVan/soloni-ic-slot-fintech-v0

## Resumen

`soloni-ic-slot-fintech-v0` es un modelo de comprension del habla de extremo a extremo (spoken-language-understanding, SLU) para **bambara** (`bm`), desarrollado por VinyVan sobre el checkpoint base `RobotsMali/soloni-114m-tdt-ctc-v3`. Convierte audio directamente en una representacion estructurada con `scenario`, `action` y `entities`, sin pasar por una transcripcion intermedia ni por un LLM generativo. Resuelve un problema acotado: mapear ordenes de voz hacia una ontologia cerrada de banca movil (transferencias a cuenta y a mobile money, consulta de saldo, navegacion a paginas, cierre de sesion y busqueda de FAQ).

Es relevante porque el bambara cuenta con pocos recursos de voz etiquetados para tareas de intencion y extraccion de entidades, y este modelo (arquitectura NeMo `SLUIntentSlotBPEModel`, con encoder Conformer de 17 capas y `d_model=512`) demuestra que se puede ejecutar un pipeline de SLU en un dispositivo movil Android mediante ONNX (`NeMoOnnxSharp`). El paquete `.nemo` ocupa aproximadamente 475 MB y el repositorio en Hugging Face unos 0,5 GB. La longitud de contexto en sensores de audio y los parametros exactos no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Conformer de 17 capas (`d_model=512`) + decoder Transformer de 3 capas y 8 cabezas + clasificador de tokens; NeMo `SLUIntentSlotBPEModel` |
| Parametros totales | no disponible (heredados del base `soloni-114m-tdt-ctc-v3`, tamano no detallado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio a 16 kHz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bambara (`bm`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `.nemo` (archivo de NeMo, ~475 MB); el repo ocupa ~0,5 GB |

## Arquitectura y entrenamiento

El modelo sigue el ejemplo de *speech intent and slot filling* de NVIDIA NeMo. El encoder es un Conformer de 17 capas con dimension de modelo 512, inicializado desde `soloni-114m-tdt-ctc-v3`, seguido de un tokenizador SentencePiece de 58 piezas, un decoder Transformer de tres capas y ocho cabezas, y un clasificador de tokens entrenado con *negative log-likelihood*. El decoder emite una estructura serializada al estilo de Python (un mapeo con `scenario`, `action` y una lista `entities`). El preprocesado de audio se realiza a 16 kHz.

El entrenamiento se llevo a cabo con NeMo 2.5.0 sobre 588 comandos de voz anotados en bambara (361 de `Operation`, 222 de `Navigate` y 5 de `FAQ`), una coleccion fuertemente desbalanceada recogida para el prototipo MobileBAMking. Se usaron lotes de 16, encoder preentrenado sin congelar, AdamW con tasa de aprendizaje `5e-4` para el decoder y `1e-4` para el encoder, *cosine annealing* y hasta 50 epocas. No se mencionan etapas de RLHF ni DPO. El pipeline de preparacion y los manifiestos estan en el repositorio `bambara-asr/slu-ic-slot-filling`.

## Capacidades

- Clasificacion de intencion de voz y extraccion de entidades (slot filling) en bambara directamente desde audio, sin transcripcion previa.
- Ontologia cerrada de banca movil con las acciones `transfer_to_account`, `transfer_to_momo`, `get_balance`, `Maps_to`, `logout` y `search_faq`.
- Extraccion de entidades como `amount`, numero de cuenta/telefono, pagina de destino y topic/categoria de FAQ.
- Salida estructurada (`scenario`, `action`, `entities`) pensada para consumo programatico directo.
- Inferencia en dispositivo via ONNX en Android (`NeMoOnnxSharp`), integrandose en `mobilebamspeech` y `mobileBAMking`.
- No es un agente conversacional ni soporta tool calling, razonamiento multi-paso, vision, audio de entrada distinto de comandos de voz ni generacion de texto libre.

## Casos de uso

- **Transferencias por voz en banca movil**: el modelo mapea audio del usuario directamente a `transfer_to_account` o `transfer_to_momo` con `amount` y cuenta/telefono como entidades, evitando implementar un LLM en el dispositivo; el backend debe validar entidades antes de ejecutar la operacion.
- **Consulta de saldo hablada en Android**: un patron de confirmacion ("di el importe a transferir y confirma") usando `get_balance` y confirmacion explicita, aprovechando que el modelo produce salidas sintacticamente validas (60/60 en evaluacion).
- **Navegacion por voz dentro de la app**: `Maps_to` con entidad de pagina de destino permite a usuarios con baja alfabetizacion moverse entre pantallas del prototipo MobileBAMking.
- **Asistencia a la pagina de FAQ**: `search_faq` con topic/category para dirigir consultas frecuentes (recordar que solo hay 5 ejemplos FAQ, coverage muy limitada).
- **Cierre de sesion y control de la app**: `logout` como accion directa y de bajo riesgo para usuarios en dispositivos compartidos.
- **Investigacion SLU en idiomas de bajos recursos**: reutilizar el checkpoint y el pipeline para adaptar el modelo a otras ontologias o idiomas comparando F1 de intencion y entidades.
- **Integracion en prototipos de banca rural con conectividad intermitente**: al ejecutarse via ONNX en el dispositivo, parte de la inferencia ocurre sin red, y las operaciones financieras se confirman en backend.

## Benchmarks y rendimiento

Evaluacion retenida sobre 60 ejemplos del split de test de MobileBAMking (solo in-domain; micro-promediado). Resultados declarados por el autor:

| Metrica | Precision (%) | Recall (%) | F1 (%) |
|---|---:|---:|---:|
| Scenario | 96.67 | 96.67 | 96.67 |
| Action | 91.67 | 91.67 | 91.67 |
| Combined intent | 91.67 | 91.67 | 91.67 |
| Exact entities | 84.62 | 68.75 | 75.86 |
| Entities, word distance | 85.71 | 70.59 | 77.42 |
| Entities, character distance | 87.50 | 71.79 | 78.87 |
| Overall SLU | 86.60 | 71.19 | 78.14 |

Las 60 predicciones fueron sintacticamente validas. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del artefacto: archivo `.nemo` de ~475 MB; repo HF ~0,5 GB.
- VRAM estimada para inferencia: no disponible en la informacion. Por volumen de pesos (~0,5 GB en punto flotante de 32 bits y menos en FP16) cabria en GPUs de consumo, pero no se aportan mediciones.
- GPU recomendadas: no disponible.
- Equipos de consumo: no disponible de forma documentada; se menciona despliegue en Android via ONNX (`NeMoOnnxSharp`), lo que implica ejecucion en CPU movil.
- Opciones de despliegue: NeMo (`nemo-toolkit[asr]`, `SLUIntentSlotBPEModel`), ONNX en Android (`NeMoOnnxSharp`); compatibilidad con vLLM, llama.cpp u Ollama no aplica (el formato `.nemo` y la tarea SLU no estan soportados).
- Notas de compatibilidad: con NeMo 2.x hay que aplicar parches de congelacion del decoder y de `decode_semantics_from_tokens`; probado con NeMo 2.5.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `VinyVan/soloni-ic-slot-fintech-v0` | Conformer+Transformer SLU | bambara | intencion + slots (6 acciones) | CC BY 4.0 | HF, repo 0,5 GB |
| `RobotsMali/soloni-114m-tdt-ctc-v3` | ASR (TDT+CTC) | bambara | transcripcion | no disponible | HF (modelo base) |
| Otros SLU del ecosistema NeMo para idiomas con pocos recursos | no disponible | no disponible | intencion + slots | no disponible | no disponible |

El unico termino de comparacion documentado en la informacion es el modelo base ASR, ya que se trata de tareas distintas (transcripcion frente a SLU). De `soloni-114m-tdt-ctc-v3` se desconoce la licencia y el tamano exacto en la informacion disponible.

## Limitaciones y advertencias

- Reconoce solo la ontologia de la aplicacion; puede enrutar erroneamente habla fuera de dominio con alta confianza. Consumidores deben tratar la salida como cerrada y rechazar acciones no permitidas.
- Los datos de entrenamiento son pequenos (588 comandos), desbalanceados y ligados a un unico flujo de recogida; 5 ejemplos de FAQ no permiten afirmar cobertura amplia.
- La recall de entidades (68,75% exacta) es sensiblemente inferior a la de intencion; no asumir jamas valores de importe o cuenta ausentes o mal formados.
- Salida serializada en estilo Python: hay que parsear de forma defensiva, validar sintaxis, acciones en lista blanca, tipos de entidad y estado de la aplicacion antes de ejecutar nada.
- El modelo no autentica al usuario, no verifica hablante, no confirma consentimiento ni autoriza actividad financiera.
- Licencia CC BY 4.0 en el modelo; la coleccion de voz de origen puede tener restricciones adicionales de privacidad o distribucion no detalladas.
- Evaluacion in-domain y con solo 60 ejemplos; no generaliza a dominios ni variedades dialectales no vistas.
- En produccion: confirmacion explicita, validacion determinista, controles en backend seguro y registro de auditoria son obligatorios.
- Compatibilidad NeMo: requiere parches documentados en NeMo 2.x; sin ellos `transcribe()` puede fallar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VinyVan/soloni-ic-slot-fintech-v0
- Modelo base: https://huggingface.co/RobotsMali/soloni-114m-tdt-ctc-v3
- Repositorio `mobilebamspeech`: https://github.com/RobotsMali-AI/mobilebamspeech
- Repositorio `mobileBAMking`: https://github.com/RobotsMali-AI/mobileBAMking
- Inferencia ONNX Android (`NeMoOnnxSharp`): https://github.com/RobotsMali-AI/NeMoOnnxSharp
- Ejemplo SLU de NeMo: https://github.com/NVIDIA-NeMo/NeMo/tree/main/examples/slu/speech_intent_slot
- Pipeline SLU en `bambara-asr`: https://github.com/RobotsMali-AI/bambara-asr/tree/main/slu-ic-slot-filling
- Configuracion de entrenamiento: https://github.com/RobotsMali-AI/bambara-asr/blob/main/slu-ic-slot-filling/configs/soloni-ic-slot-fintech-v0.yaml
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
