# xeditai/laiaric-24b

## Resumen

Laiaric-24B es un ajuste fino (fine-tune) del modelo Mistral Small 24B Instruct de Mistral AI, desarrollado por xeditai y especializado en una única tarea: la extracción estructurada de texto libre a JSON conforme a un esquema. El modelo recibe un texto no estructurado (trazas de pila, tickets de SDK, especificaciones de servicios) junto con un esquema JSON objetivo, y devuelve los campos extraídos, cada uno con un valor y un fragmento de evidencia textual que lo respalda, además de valores nulos cuando el esquema lo permite y el texto no contiene el dato.

Técnicamente se distribuye como un adaptador LoRA (PEFT) sobre la base Mistral Small 24B Instruct 2501, entrenado con QLoRA en cuantización NF4, rango 16 y alpha 32 sobre las proyecciones de atención query, key, value y output. El modelo base tiene 23,6 mil millones de parámetros y una ventana de contexto heredada de Mistral Small. El autor publica además builds GGUF (una versión standalone Q4_K_S con el adaptador fusionado y una variante F16 LoRA para conmutar el ajuste sobre la base) y un modelo menor, Laiaric-open 4.3B, orientado a menor cómputo.

Su relevancia práctica radica en que convierte la extracción de datos en un paso determinista y verificable dentro de pipelines de agentes: la salida incluye evidencia por campo y el autor reporta una F1 exacta por campo del 99,17 % frente al 92,59 % del Mistral base en una muestra de 30 filas, con una ganancia de 6,57 puntos porcentuales. El repositorio PEFT ocupa 0,1 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral Small 24B Instruct 2501) con adaptador LoRA |
| Parametros totales | 23,6 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Mistral Small 24B Instruct 2501) |
| Tipos de cuantizacion | NF4 (entrenamiento QLoRA); GGUF Q4_K_S (standalone); GGUF F16 (adaptador LoRA) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF (builds standalone y F16 LoRA) |

## Arquitectura y entrenamiento

El modelo es un fine-tune por adaptadores de bajo rango sobre Mistral Small 24B Instruct 2501, un transformer decoder-only de 23,6 mil millones de parámetros. El entrenamiento se realizó con NF4 QLoRA durante una época sobre 7.528 ejemplos, con 396 ejemplos de validación, completando 471 pasos de optimizador. La configuración LoRA usa rango 16, alpha 32 y se aplica a las proyecciones de atención query, key, value y output. La configuración PEFT apunta al snapshot NF4 concreto de Unsloth empleado durante el entrenamiento, y el modelo standalone se fusionó sobre la revisión oficial de Mistral.

La innovación principal no está en la arquitectura sino en el formato de tarea: el modelo aprende a producir una envoltura de respuesta restringida por esquema en la que cada campo extraído lleva un `value` y un `evidence` (copia exacta del fragmento de texto más corto que prueba el valor), y a emitir `null` cuando el texto no declara el valor y el esquema lo admite. El autor reporta que esta formulación mejora la precisión de nulos (F1 de nulos de 0,9286 en la base a 1,0000 en el ajuste) y reduce el error de calibración esperado (de 0,0390 a 0,0099 en el standalone).

## Capacidades

- Extraccion de texto a JSON conforme a un esquema proporcionado por el usuario.
- Salida por campo con valor y evidencia textual exacta.
- Manejo explicito de valores ausentes mediante null cuando el esquema lo permite.
- Extraccion sobre dominios como especificaciones de aplicaciones, triaje de fallos, configuraciones de agentes, propuestas de hillclimbing en RL, tickets de bugs de SDK y esquemas no vistos.
- Generacion de texto conversacional (pipeline text-generation) heredada del modelo base.
- Soporte de plantilla de chat mediante `apply_chat_template`.
- Capacidades multilingues: solo ingles declarado.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling nativo ni modo de razonamiento extendido.

## Casos de uso

- Triaje automatizado de fallos en produccion: el modelo recibe trazas de pila o mensajes de error y un esquema con campos como `status_code` y `root_cause`, devolviendo JSON con evidencia textual para que el sistema de incidencias registre la causa raiz de forma verificable.
- Procesamiento de tickets de soporte de SDK: convierte descripciones libres de bugs en campos estructurados (version, plataforma, sintoma, pasos de reproduccion) con el fragmento de texto que respalda cada valor, lo que permite auditar la extraccion antes de abrir un ticket.
- Paso de extraccion previo a un planificador de agentes: el JSON resultante alimenta a un planner o a una herramienta que consume la estructura, con la ventaja de que cada campo incluye evidencia comprobable antes de desencadenar acciones.
- Normalizacion de especificaciones de servicios: transforma documentacion tecnica no estructurada en objetos JSON conformes a un esquema interno, util para generar catalogos de servicios o validar contratos de API.
- Enriquecimiento de datos para pipelines de RL o evaluacion: extrae propuestas de configuracion o parametros de experimentos desde texto libre hacia esquemas tipados, con nulos controlados cuando falta informacion.
- Extraccion sobre esquemas nuevos no vistos: al no depender de un conjunto fijo de campos, puede usarse para esquemas ad hoc definidos en tiempo de peticion, lo que el autor reporta como uno de los dominios con mayor mejora (de 0,8500 a 1,0000 de F1 exacta por campo).
- Despliegue local en estaciones con dos GPU consumer: la build standalone Q4_K_S de 13,55 GB permite ejecutar la extraccion en local sin depender de servicios externos, segun la medicion del autor en dos RTX 3060.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre una muestra equilibrada de 30 filas del conjunto S2 (300 filas), con envoltura de respuesta restringida por esquema:

| Metrica | Mistral Small Q4_K_S | Base + LoRA F16 | Standalone Q4_K_S |
|---|---:|---:|---:|
| Field exact F1 | 0,9259 | 0,9917 | 0,9917 |
| Validez de esquema | 1,0000 | 1,0000 | 1,0000 |
| Precision de evidencia | 1,0000 | 1,0000 | 1,0000 |
| Precision de nulos | 0,9070 | 1,0000 | 1,0000 |
| Recuperacion de nulos | 0,9512 | 1,0000 | 1,0000 |
| F1 de nulos | 0,9286 | 1,0000 | 1,0000 |
| Error de calibracion esperado (menor es mejor) | 0,0390 | 0,0127 | 0,0099 |
| Throughput (tok/s) | 21,80 | 19,36 | 20,68 |

Desglose de F1 exacta por campo y dominio (cinco ejemplos por dominio):

| Dominio | Mistral | Base + LoRA | Standalone | Delta standalone |
|---|---:|---:|---:|---:|
| Especificaciones de aplicaciones | 1,0000 | 1,0000 | 1,0000 | 0,00 pp |
| Triaje de fallos | 1,0000 | 1,0000 | 1,0000 | 0,00 pp |
| Configuraciones candidatas de agentes | 1,0000 | 0,9500 | 0,9500 | -5,00 pp |
| Propuestas de hillclimbing en RL | 0,9333 | 1,0000 | 1,0000 | +6,67 pp |
| Tickets de bugs de SDK | 0,7722 | 1,0000 | 1,0000 | +22,78 pp |
| Esquemas generales no vistos | 0,8500 | 1,0000 | 1,0000 | +15,00 pp |

El autor indica que son resultados de vista previa sobre 30 ejemplos y que el rendimiento depende del perfil de servicio. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Adaptador PEFT: requiere una GPU CUDA con memoria suficiente para la base NF4 fijada; el repositorio solo pesa 0,1 GB, pero la inferencia necesita cargar el modelo base de 24B en 4 bits.
- Build standalone Q4_K_S: archivo GGUF de 13,55 GB con el adaptador fusionado; el autor lo midio en dos RTX 3060 con un pico de 13.691 MiB por encima de la linea base sumando ambas GPU.
- Build F16 LoRA GGUF: adaptador de 39,34 MB que se usa junto a un GGUF compatible de Mistral Small 24B, permitiendo activar o desactivar el fine-tune.
- Cabe en GPU consumer de 24 GB (por ejemplo RTX 3090 o RTX 4090) en cuantizacion Q4, y en configuraciones de dos GPU de 12 GB como las reportadas.
- Opciones de despliegue: Transformers con PEFT, Accelerate y bitsandbytes para el adaptador; llama.cpp u otros runners GGUF para las builds standalone y F16 LoRA; vLLM y TGI no se mencionan en la informacion disponible.
- Throughput reportado: 20,68 tok/s en standalone Q4_K_S, 19,36 tok/s con base + LoRA F16 y 21,80 tok/s en el Mistral base Q4_K_S, medidos en el mismo perfil de servicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 exacta por campo (muestra S2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laiaric-24B (standalone Q4_K_S) | 23,6B | no disponible | 0,9917 | Apache 2.0 | Hugging Face (PEFT y GGUF) |
| Mistral Small 24B Instruct 2501 (base) | 23,6B | no disponible | 0,9259 | Apache 2.0 | Hugging Face |
| Laiaric-open 4.3B (Q8_0) | 4,3B | no disponible | 0,9739 (informe de 60 filas, muestra y servicio distintos) | no disponible | Hugging Face |

La comparacion con Laiaric-open 4.3B no es estrictamente equivalente: el autor advierte que la muestra y la configuracion de servicio difieren de las ejecuciones del 24B. No se dispone de datos de otros modelos de extraccion estructurada en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados son de vista previa sobre 30 ejemplos de un conjunto de 300 filas; no constituyen una evaluacion exhaustiva.
- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion mitigado pero no eliminado: el autor recomienda validar esquema y evidencia contra el texto fuente antes de usar la salida para desencadenar acciones.
- En el dominio de configuraciones candidatas de agentes el standalone pierde 5 puntos porcentuales de F1 exacta por campo respecto a la base (0,9500 frente a 1,0000).
- La salida depende de la calidad del esquema proporcionado y de la instruccion de sistema; el ejemplo de la model card exige copiar valores solo del texto y escribir null cuando el dato no aparece.
- El throughput medido (alrededor de 20 tok/s) es bajo para cargas de alta concurrencia y depende del perfil de servicio.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Mistral Small 24B Instruct 2501 para el despliegue combinado.
- El repositorio PEFT requiere la base NF4 fijada y un entorno CUDA con PyTorch, Transformers, PEFT, Accelerate y bitsandbytes; no es un artefacto autónomo.
- No se documentan sesgos especificos en la informacion disponible.

## Enlaces

- Repositorio PEFT en Hugging Face: https://huggingface.co/xeditai/laiaric-24b
- Descargas GGUF e informes: https://huggingface.co/xeditai/laiaric-24b-GGUF
- Modelo menor Laiaric-open: https://huggingface.co/xeditai/laiaric-open
- Modelo base Mistral Small 24B Instruct 2501: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Revision oficial del modelo base usada para fusionar: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501/tree/8f4e4ef338fcc155464a42e15580e27a3bc91dd9
- Snapshot NF4 de Unsloth usado en entrenamiento: https://huggingface.co/unsloth/Mistral-Small-24B-Instruct-2501-bnb-4bit/tree/cb4e166b818799cd769592eed8f7142ceab779ca
- Benchmark base JSON: https://huggingface.co/xeditai/laiaric-24b-GGUF/blob/main/benchmark-mistral-baseline.json
- Benchmark LoRA JSON: https://huggingface.co/xeditai/laiaric-24b-GGUF/blob/main/benchmark-lora.json
- Benchmark standalone JSON: https://huggingface.co/xeditai/laiaric-24b-GGUF/blob/main/benchmark-standalone.json
