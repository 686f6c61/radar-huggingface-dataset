# VishnuViez/claims-extractor-lora

## Resumen

`claims-extractor-lora` es un adaptador LoRA de PEFT desarrollado por el usuario independiente VishnuViez sobre el modelo base Qwen2.5-1.5B-Instruct. Su proposito es convertir transcripciones de llamadas telefonicas entre un departamento de facturacion medica y una aseguradora en un objeto JSON estructurado con cuatro campos: numero de reclamacion (`claim_number`), estado (`status`), importe facturado (`amount`) y siguiente paso (`next_step`). Es, por tanto, un modelo especializado en extraccion de informacion (information extraction) de dominio vertical sanitario.

El modelo resuelve un problema concreto y bien delimitado: los modelos pequenos genericos, aun con instrucciones detalladas, cometen errores sistematicos al normalizar etiquetas y al distinguir el importe facturado de otros importes presentes en la conversacion (copagos, deducibles, importes permitidos o pagados). El autor documenta que el modelo base con prompting alcanzaba un 80 % de llamadas con los cuatro campos correctos, mientras que el adaptador LoRA alcanza el 100 % sobre un conjunto de test de 100 llamadas sinteticas.

La relevancia del proyecto es mas metodologica que de rendimiento bruto: demuestra que un fine-tuning LoRA de 18,5 millones de parametros entrenables (1,18 % del total), realizado en una unica NVIDIA T4 gratuita de Google Colab, puede superar a un modelo base bien promptado en una tarea de extraccion estructurada. El adaptador ocupa 0,1 GB y se distribuye como pesos PEFT en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA sobre proyecciones de atencion y feed-forward |
| Parametros totales | 1,5 mil millones (modelo base Qwen2.5-1.5B-Instruct); adaptador LoRA: 18,5 M entrenables (1,18 %) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base al que se fusione) |
| Idiomas soportados | no disponible (el modelo base Qwen2.5 soporta multiples idiomas, pero la model card no lo declara para el adaptador) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Pipeline | text-generation |
| Rango / alpha / dropout LoRA | 16 / 32 / 0,05 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5 mil millones de parametros. El fine-tuning emplea LoRA (PEFT) sobre todas las proyecciones de atencion y feed-forward, con rango 16, alpha 32 y dropout 0,05, lo que resulta en 18,5 millones de parametros entrenables. El entrenamiento se realizo con AdamW, tasa de aprendizaje 2e-4 con decaimiento lineal y 10 pasos de warmup, batch de 4, 2 epocas y 250 pasos totales, en una unica NVIDIA T4 en float16 con gradient checkpointing.

Un detalle tecnico relevante es que la perdida se calcula unicamente sobre los tokens de respuesta (los tokens del prompt se etiquetan con -100), de modo que el modelo aprende a producir la salida JSON y no a reproducir la transcripcion. Los datos son completamente sinteticos: `make_data.py` genera 500 llamadas de entrenamiento y 100 de test con semilla fija. La generacion es "respuesta primero": se elige la respuesta correcta y despues se redacta la transcripcion, garantizando etiquetas correctas. El dataset incorpora dificultad deliberada: aproximadamente un 20 % de llamadas contienen un numero de reclamacion mal leido que luego se corrige, un 15 % nunca menciona el importe facturado y un 50 % incluye un importe en dolares distractorio (copago, deducible, importe pagado o permitido). El conjunto de test retiene una formulacion por componente para medir generalizacion y no memorizacion.

## Capacidades

- Extraccion de informacion estructurada: convierte una transcripcion de llamada en un JSON con los campos `claim_number`, `status`, `amount` y `next_step`.
- Normalizacion de etiquetas: mapea expresiones coloquiales ("Rebill it with the corrected codes") a la etiqueta canonica permitida (`resubmit_claim`).
- Desambiguacion de importes: distingue el importe facturado de copagos, deducibles, importes permitidos y pagados, y devuelve `null` cuando no se menciona importe facturado.
- Manejo de correcciones en la conversacion: usa el numero de reclamacion corregido cuando el representante rectifica uno mal leido.
- Generacion de JSON valido: el 100 % de las salidas del conjunto de test son JSON parseables.
- Seguimiento de instrucciones con esquema fijo: respeta las claves y las etiquetas permitidas definidas en el prompt.
- No dispone de capacidades documentadas de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no documentadas para el adaptador.

## Casos de uso

- Extraccion de reclamaciones en facturacion medica: procesar transcripciones de llamadas entre facturacion y aseguradora para poblar automaticamente un sistema de gestion de reclamaciones con numero, estado, importe y siguiente accion, evitando la introduccion manual de datos.
- Automatizacion de flujos de seguimiento (follow-up): a partir del campo `next_step` (por ejemplo `file_appeal` o `resubmit_claim`), disparar tareas en el sistema de gestion, como generar un borrador de apelacion o reenviar una reclamacion con codigos corregidos.
- Auditoria y control de calidad: comparar la extraccion automatica con la revision humana para detectar discrepancias en importes o estados y priorizar las llamadas que requieren revision.
- Enriquecimiento de registros historicos: reprocesar un archivo de transcripciones para extraer campos estructurados y construir un dataset analizable de estados de reclamacion e importes facturados.
- Despliegue en infraestructura propia con datos sensibles: al ser un modelo de 1,5 B con adaptador de 0,1 GB, puede ejecutarse en GPU modestas on-premises, lo que facilita procesar transcripciones sanitarias sin enviarlas a servicios externos, tal como recomienda el autor.
- Prototipado rapido de extractores de dominio: reutilizar el pipeline (`make_data.py`, `train_lora.py`, `evaluate.py`) como plantilla para otras tareas de extraccion estructurada con esquema fijo y datos sinteticos.
- Evaluacion comparativa coste/precision: usar el adaptador como referencia para medir si un modelo de 1,5 B ajustado supera en precision, latencia y coste de GPU a modelos mayores solo promptados.

## Benchmarks y rendimiento

Resultados sobre 100 llamadas de test retenidas, con las mismas instrucciones para el modelo base promptado y para el modelo ajustado:

| Metrica | Antes (base promptado) | Despues (LoRA) |
|---|---|---|
| JSON valido | 100 % | 100 % |
| Numero de reclamacion | 100 % | 100 % |
| Estado | 100 % | 100 % |
| Importe facturado | 90 % | 100 % |
| Siguiente paso | 89 % | 100 % |
| Los cuatro campos correctos | 80 % | 100 % |

Analisis de errores del modelo base en las 20 llamadas fallidas (21 campos erroneos): 9 etiquetas inventadas (por ejemplo `rebill_with_corrected_codes` en lugar de `resubmit_claim`), 10 importes erroneos (tomar el importe permitido en vez del facturado, o devolver un numero o `0` cuando correspondia `null`) y 2 casos en los que "hang tight" se interpreto como `no_action` en lugar de `wait`. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5 B en float16 requiere aproximadamente 3 GB de VRAM; en cuantizacion de 8 bits, alrededor de 2 GB; en 4 bits, en torno a 1-1,5 GB. El adaptador LoRA anade un coste minimo (0,1 GB en disco).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para float16. Una NVIDIA T4 (16 GB) es suficiente, como demuestra el entrenamiento del autor. Tambien cabria en RTX 3060, RTX 4060, RTX 4090, A100 y H100, aunque estas ultimas estarian sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna con 6 GB o mas de VRAM, y potencialmente en configuraciones de 4 bits con menos memoria.
- Opciones de despliegue: transformers + peft (carga del adaptador segun el ejemplo de la model card); fusion del adaptador en el modelo base y exportacion a GGUF para llama.cpp u Ollama; vLLM o TGI para servir el modelo fusionado en produccion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| claims-extractor-lora (este) | 1,5 B + LoRA 18,5 M | no disponible | Extraccion de reclamaciones medicas a JSON | no disponible | Hugging Face (adaptador PEFT) |
| Qwen2.5-1.5B-Instruct (base) | 1,5 B | no disponible en esta ficha | Instrucciones generales, multilingue | no disponible en esta ficha | Hugging Face |
| Qwen2.5-7B-Instruct | 7 B | no disponible en esta ficha | Instrucciones generales | no disponible en esta ficha | Hugging Face |

La comparacion directa mas significativa es contra su propio modelo base: con prompting detallado, el base logra un 80 % de llamadas con los cuatro campos correctos, frente al 100 % del adaptador. No se dispone de datos para comparar con otros adaptadores de extraccion de informacion de dominio sanitario.

## Limitaciones y advertencias

- El autor reconoce sobreentrenamiento: la perdida de entrenamiento llego a aproximadamente 0 en el paso 60 de 250, lo que sugiere riesgo de memorizacion; recomienda una epoca con early stopping sobre un conjunto de validacion separado.
- El conjunto de test es sintetico y estructuralmente homogeneo: cada llamada sigue la misma estructura general, con una formulacion retenida por componente. No cubre errores de speech-to-text, interrupciones, importes expresados en palabras ni multiples reclamaciones en una misma llamada.
- El autor probo un unico caso estresante escrito a mano (numero de reclamacion deletreado y corregido, importe en palabras, jerga de facturacion) y lo extrajo correctamente, pero advierte que un ejemplo no es prueba suficiente; propone construir un test de 50-100 llamadas redactadas por otra persona.
- Todos los datos son sinteticos; el rendimiento sobre transcripciones reales de-identificadas no esta medido.
- No se declara licencia, lo que impide determinar las condiciones de uso comercial.
- No se declaran idiomas soportados; el modelo esta entrenado sobre llamadas en ingles segun los ejemplos de la model card.
- Riesgo de alucinacion de etiquetas fuera del esquema permitido, especialmente con expresiones no vistas en entrenamiento; el autor observo este patron en el modelo base y el adaptador lo corrige en su test, pero no hay garantia fuera de la distribucion de entrenamiento.
- Sesgos conocidos: no documentados.
- Para produccion, el autor recomienda ajustar sobre transcripciones reales de-identificadas en GPUs on-premises y no enviar datos de pacientes a servicios externos.
- No hay comparacion publicada de coste y latencia frente a modelos mayores promptados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VishnuViez/claims-extractor-lora
- Repositorio con codigo, generador de datos y evaluacion: https://github.com/VishnuViez/claims-extractor-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
