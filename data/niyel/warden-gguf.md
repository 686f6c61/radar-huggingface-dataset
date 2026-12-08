# niyel/warden-gguf

## Resumen

Warden es una familia de modelos ajustados (fine-tuned) mediante LoRA sobre las bases LiquidAI LFM2.5-350M y LFM3-1.7B, pensada para funcionar como motor de un asistente de voz local-first. El autor, niyel, publica en este repositorio las versiones cuantizadas a 4 bits en formato GGUF (Q4_0) listas para ejecutarse con llama.cpp sobre CPU de portátil, sin GPU. El objetivo es un modelo pequeño que traduzca lenguaje natural a llamadas de herramienta (function calling) y comandos de sistema operativo: abrir aplicaciones, leer el estado de la máquina y encadenar pasos.

El repositorio incluye cuatro ficheros: dos versiones (v2 y v3) en dos tamanos (350M y 1.7B). La v3 incorpora un prompt de sistema revisado con una linea de estado de la máquina (`os=... user=...`) y una linea `open: ...` al inicio del mensaje de usuario. Los modelos son derivados de las bases LiquidAI y quedan sujetos a la LFM Open License v1.0.

La relevancia actual esta en el nicho de asistentes de voz y agentes de escritorio que deben correr en hardware modesto: el 350M genera a unos 59 tokens por segundo en un portátil sin GPU y resuelve una petición completa en torno a 0,8 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base LiquidAI LFM2.5-350M / LFM3-1.7B), ajuste LoRA fusionado en los ficheros de 1.7B |
| Parametros totales | 1.728.801.600 (variante 1.7B); 350M en la variante pequena |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (post-entrenamiento, sin datos de calibracion) |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Los modelos base son los transformers de LiquidAI LFM2.5-350M y LFM3-1.7B. Sobre ellos se aplico un ajuste supervisado (SFT) con LoRA orientado a function calling y control de escritorio; en los ficheros de 1.7B el adaptador LoRA se fusiono en el modelo base antes de la conversion a GGUF. La cuantizacion es Q4_0 estandar de post-entrenamiento, sin conjunto de calibracion, lo que segun el autor cuesta menos de un punto porcentual de precision en la tarea de seleccion de herramienta.

El entrenamiento esta especializado en un formato de prompt concreto: un system prompt fijo, una linea final con el estado de la maquina (`os=... user=...`) y, en el mensaje de usuario, una linea inicial `open: ...`. Las versiones v2 usan un prompt mas corto y antiguo, sin linea de maquina, y solo para Windows. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional orientada a un asistente de voz.
- Function calling y tool use: selecciona la herramienta correcta y extrae argumentos exactos.
- Planificacion multi-paso: en las peticiones de tipo plan encadena varias llamadas, aunque con perdida notable tras la cuantizacion.
- Lectura del estado de la maquina y de las aplicaciones abiertas (v3 en Windows, Mac y Linux).
- Apertura de aplicaciones mediante la linea `open: ...` del mensaje de usuario.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Asistente de voz local en portátil: el 350M resuelve una peticion completa en unos 0,8 segundos con llama-server en CPU, lo que permite conversacion por turnos sin latencia perceptible y sin enviar audio ni texto a la nube.
- Control de escritorio por comandos de voz: el modelo traduce "abre el navegador" o "que aplicaciones tengo abiertas" a llamadas de herramienta concretas, leyendo la linea de estado de la maquina del prompt v3.
- Enrutado de intenciones en pipelines de agentes: dado un catalogo de herramientas, el modelo elige la correcta con un 90,1% de acierto en la variante 1.7B v3 cuantizada, suficiente para un primer salto de enrutado con validacion posterior.
- Automatizacion de tareas de escritorio en Windows, Mac y Linux: la v3 cruza plataformas, mientras que la v2 queda restringida a Windows.
- Prototipado rapido de asistentes con llama.cpp: el binario llama-server con `-t 4 -np 1` y `temperature: 0` sirve como backend compatible con la API de chat completions.
- Despliegue en hardware sin GPU: el fichero de 350M ocupa 219 MB y el de 1.7B unos 1.050 MB, por lo que caben en cualquier portatil con 16 GB de RAM.
- Evaluacion de modelos pequenos para function calling: los conjuntos de validacion de 1.132 y 1.135 peticiones permiten comparar variantes con y sin cuantizacion.

## Benchmarks y rendimiento

Precision tras compresion, medida con llama.cpp (greedy, thinking off, 160 tokens nuevos) sobre las mismas peticiones reservadas que los modelos en precision completa. Se muestra el porcentaje de herramienta correcta / coincidencia exacta:

| Modelo | Peticiones | Precision completa | Q4_0 |
|---|---|---|---|
| 350M v2 | 1.135 | 86,8% / 58,7% | 86,8% / 58,0% |
| 1.7B v2 | 1.135 | 92,4% / 66,0% | 91,9% / 65,0% |
| 350M v3 | 1.132 | 86,0% / 59,2% | 85,3% / 59,0% |
| 1.7B v3 | 1.132 | 90,4% / 65,0% | 90,1% / 64,8% |

En peticiones de tipo plan (109 casos) la perdida es mayor: el 1.7B v3 baja del 85,3% al 77,1% de herramienta correcta, y el 350M del 86,2% al 81,7%. Solo el conjunto principal de Windows se reevaluo a 4 bits; los conjuntos de estado, Mac y Linux solo se midieron en precision completa.

Velocidad en un HP EliteBook 830 G7 (Core i5-10310U, 16 GB, sin GPU), 4 hilos, ficheros v2:

| Modelo | Generacion | Peticion completa |
|---|---|---|
| 350M | ~59 tok/s | ~0,8 s |
| 1.7B | ~11-12 tok/s | ~3,3 s |

La velocidad varia un 20% o mas entre ejecuciones y cae dos tercios o mas con bateria. No hay medicion limpia de velocidad para los ficheros v3.

## Requisitos de hardware

- RAM/VRAM: 219 MB para el 350M y 1.050 MB para el 1.7B en Q4_0; cabe holgadamente en cualquier portatil con 16 GB.
- GPU: no requiere GPU; el autor lo ejecuta en CPU. No se han publicado requisitos de GPU.
- GPU de consumo: irrelevante para el caso de uso; el modelo esta disenado para CPU.
- Despliegue: llama.cpp (compilado con release b13019), concretamente llama-server; tambien puede usarse con otros frontends compatibles con GGUF.
- Latencia y throughput: ver tabla de velocidad; alrededor de 59 tok/s (350M) y 11-12 tok/s (1.7B) en el portátil de referencia con 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Function calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Warden 1.7B v3 (Q4_0) | 1,73B | no disponible | 90,1% herramienta correcta | lfm1.0 | GGUF en HF |
| Warden 350M v3 (Q4_0) | 350M | no disponible | 85,3% herramienta correcta | lfm1.0 | GGUF en HF |
| LiquidAI LFM3-1.7B (4 bits oficial) | 1,7B | no disponible | no disponible | lfm1.0 | GGUF en HF |
| LiquidAI LFM2.5-350M | 350M | no disponible | no disponible | lfm1.0 | HF |

El autor senala que una ejecucion alterna contra el 4 bits oficial de Liquid del 1.7B no mostro diferencias de velocidad. No se dispone de datos de benchmarks de los modelos base en esta informacion.

## Limitaciones y advertencias

- No es una capa de seguridad: el runtime debe validar cada llamada de herramienta antes de ejecutarla.
- El modelo solo entiende ingles; no hay soporte multilingue.
- Requiere el prompt exacto de cada version (v3 con linea de maquina y `open: ...`; v2 con el prompt antiguo); mezclarlos degrada el resultado.
- La cuantizacion Q4_0 sin calibracion penaliza sobre todo las tareas de planificacion multi-paso (hasta 8 puntos en el 1.7B v3).
- Solo el conjunto principal de Windows se reevaluo a 4 bits; el rendimiento en Mac y Linux a esa cuantizacion no esta medido.
- Licencia LFM Open License v1.0: revisar condiciones antes de uso comercial; los datos de entrenamiento tienen sus propias licencias.
- Riesgo de alucinacion en la seleccion de herramienta y argumentos; el 350M acierta la herramienta en torno al 85% y la coincidencia exacta ronda el 59%.
- Repositorio sin descargas ni likes en el momento de la consulta; proyecto de un solo autor, sin garantias de mantenimiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/niyel/warden-gguf
- Modelo 1.7B v3: https://huggingface.co/niyel/warden-lfm3-17b-lora-v3
- Modelo 350M v3: https://huggingface.co/niyel/warden-lfm25-350m-sft-v3
- Modelo 1.7B v2: https://huggingface.co/niyel/warden-lfm3-17b-lora-v2
- Modelo 350M v2: https://huggingface.co/niyel/warden-lfm25-350m-sft-v2
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
