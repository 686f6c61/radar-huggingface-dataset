# ryugyosoft/llm-jp-4.1-8b-thinking-onw

## Resumen

llm-jp-4.1-8b-thinking-onw es una conversion del modelo llm-jp-4.1-8b-thinking de LLM-jp (Instituto Nacional de Informatica de Japon) preparada por el autor ryugyosoft para su motor de inferencia onw ("Ore no NPU ga konna ni ugoku wake nai"), que ejecuta modelos de lenguaje unicamente sobre las NPU integradas de Intel. El modelo original es un transformer de tipo Llama de 8.000 millones de parametros, entrenado desde cero por LLM-jp con enfasis en japones, con un vocabulario de 197.000 tokens y un modo de razonamiento "thinking" inspirado en la convencion harmony de gpt-oss.

La relevancia de esta ficha es practica: demuestra que un modelo de 8B en japonés e inglés puede ejecutarse sin GPU dedicada en portatiles con NPU Intel Core Ultra (Meteor Lake, Arrow Lake, Lunar Lake y Panther Lake) bajo Windows 11 o Ubuntu 22.04, con un consumo de memoria de entorno a 10 GB y velocidades de generacion de 4,2 a 4,7 tok/s que suben a 6,6-16,8 tok/s con la decodificacion especulativa EAGLE-3.

El repositorio pesa 8,7 GB aunque la descarga indicada en la model card es de 4,9 GB; los pesos estan cuantizados en INT4 con GPTQ para las capas del transformer e INT8 para la capa de salida. Se distribuye bajo licencia Apache-2.0 y expone una API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de tipo Llama, 32 capas, 4 secciones de 8 capas mas seccion de salida |
| Parametros totales | 8.000 millones (modelo base llm-jp-4.1-8b-thinking); el modelo borrador EAGLE-3 anade aproximadamente 490 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (grupo 128) en pesos del transformer; INT8 en la capa de salida; embebidos INT4 en shared.bin; variante INT8 de referencia en repositorio separado |
| Idiomas soportados | Japones y ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | Grafos XML + binarios para el motor onw (seg*_S1.xml, seg*_S16.xml, seg*_S64.xml, seg*_S2.xml, seg*_S4.xml, eagle3_S4.xml, eagle3_S64.xml, shared.bin, eagle3.bin, eagle3_vocab.npy); no es safetensors ni GGUF |
| Vocabulario | 197.000 tokens |
| Motor de ejecucion | onw 3.10.0 o superior (biblioteca onw, OpenAI-compatible API) |
| Hardware objetivo | NPU Intel Core Ultra serie 1/2 (Meteor Lake, Arrow Lake, Lunar Lake) y serie 3 (Panther Lake); Windows 11 o Ubuntu 22.04+ |

## Arquitectura y entrenamiento

El modelo base llm-jp-4.1-8b-thinking es un transformer de tipo Llama desarrollado por LLM-jp (National Institute of Informatics, Japon) y entrenado desde cero, con vocabulario de 197.000 piezas y especializacion en japones e ingles. Su comportamiento de razonamiento sigue la convencion "harmony" de la familia gpt-oss: el modelo razona internamente antes de responder y expone ese razonamiento en el campo `reasoning_content` cuando se activa el modo thinking, con control de profundidad mediante `reasoning_effort` (low, medium, high). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO; esos datos deben consultarse en la ficha del modelo base.

La conversion llevada a cabo por ryugyosoft no reordena los pesos de forma convencional, sino que genera grafos estaticos optimizados para la NPU: 32 capas divididas en cuatro segmentos de 8 capas mas un segmento de salida, con cuantizacion INT4 en grupo de 128. La capa de salida de 197.000 entradas se mantiene en INT8 en un segmento independiente y se omite durante el preprocesado de prompt, cuando aun no hacen falta logits.

La cuantizacion se rehizo con fecha 2026-12-26 usando GPTQ (calibracion con muestras de texto para compensar el error de redondeo en columnas posteriores). Frente a la version anterior de redondeo simple, la coincidencia de token mas probable sube del 85,3 % al 92,3 % en una comparacion de 400 posiciones sobre 10 textos (8 de conversacion y 2 de documentos), y la divergencia KL media baja de 0,184 a 0,030.

El repositorio incluye ademas el modelo borrador EAGLE-3 de LLM-jp (atencion de una sola capa, aproximadamente 490 millones de parametros, Apache-2.0) convertido para onw. EAGLE-3 utiliza las salidas de las capas 2, 16 y 29 para predecir los tres tokens siguientes, y el modelo principal valida los cuatro tokens en un unico grafo `seg*_S4.xml`. La validacion emplea grafos sin fusiones, por lo que la model card afirma que el resultado es bit a bit identico al de la inferencia sin especulacion, incluso con temperatura.

## Capacidades

- Generacion de texto en japones e ingles, con modo thinking en el que el modelo razona antes de responder.
- Control de esfuerzo de razonamiento mediante `reasoning_effort` (low, medium, high; en onw, fuera del modo thinking se usa low).
- Llamada a herramientas (tool calling) mediante el parametro `tools` de la API compatible con OpenAI, incluida la llamada en paralelo.
- Uso en agentes y razonamiento multi-paso, según los tags del repositorio (agent, tool-use).
- Conversacion multi-turno con formato de mensajes estilo OpenAI.
- Atencion especializada en japones: segun el modelo base, obtiene 7,58 en MT-Bench japones frente a 7,33 de gpt-oss-20b, y supera a Qwen3.5-9B en instrucciones centradas en japones (si bien Qwen3.5-9B es superior en matematicas, codigo y uso de herramientas multi-turno).
- Capacidades especulativas: decodificacion con EAGLE-3 integrada en onw 3.10.0 o superior, activada por defecto en NPU 3720, 4000 y 5010 (desactivable con `ONW_EAGLE=0`).
- No dispone de vision, audio ni generacion de imagenes.

## Casos de uso

- Atencion al cliente en japones sobre hardware con NPU: el modelo puede gestionar conversaciones multi-turno con estilo y calidad comparables a modelos mas grandes en japones (MT-Bench 7,58), sin necesidad de GPU y con un conjunto de trabajo de aproximadamente 10 GB, adecuado para portatiles equipados con Core Ultra.
- Agentes locales con tool calling: integrando el endpoint `http://localhost:8000/v1` con la libreria `openai` de Python, puede orquestar llamadas a herramientas en paralelo para tareas de escritorio, automatizacion de ficheros o consultas a APIs internas, manteniendo los datos en local.
- Generacion de codigo asistida en portatil sin GPU: aunque el modelo base es menos fuerte que Qwen3.5-9B en codigo, alcanza velocidades de 10 a 16,8 tok/s con EAGLE-3 en NPU 3720 y 5010, suficiente para autocompletado interactivo en el editor.
- Resumen de documentos largos en japones: la model card mide 5,7 tok/s con EAGLE-3 sobre una entrada de 2.200 tokens, lo que permite resumir actas o correos sin salir del dispositivo.
- Despliegue de un asistente offline en entornos con requisitos de confidencialidad: al ejecutarse solo en NPU y almacenar los pesos en local, el modelo es adecuado para hospitales, despachos juridicos o entornos industriales sin conexion cloud.
- Prototipado rapido de agentes con razonamiento: el modo thinking permite depurar el proceso de razonamiento en `reasoning_content` sin coste adicional de hardware, activando `reasoning_effort` en high solo cuando la precision importa.
- Investigacion sobre cuantizacion y motores para NPU: el repositorio incluye grafos XML y variantes de cuantizacion documentadas (INT4 GPTQ frente a INT8), que sirven como referencia para el estudio de conversiones para aceleradores Intel.

## Benchmarks y rendimiento

Datos del modelo base reportados en la model card (referidos a llm-jp-4.1-8b-thinking):

| Benchmark | llm-jp-4.1-8b-thinking | gpt-oss-20b | Qwen3.5-9B |
|---|---|---|---|
| MT-Bench japones | 7,58 | 7,33 | no disponible |
| Instrucciones centradas en japones | superior a Qwen3.5-9B | no disponible | inferior |
| Matematicas, codigo y tool use multi-turno | inferior | no disponible | superior |

Rendimiento medido de la conversion onw en NPU:

| NPU | Version | Generacion (tok/s) | Procesado de prompt |
|---|---|---|---|
| NPU 3720 (Core Ultra 9 285HX) | sin EAGLE-3 | 4,5-4,7 | 1024 tokens a ~111 tok/s en onw 2.0+ |
| NPU 3720, japones/ingles | EAGLE-3 | ~6,6 | no disponible |
| NPU 3720, codigo/thinking | EAGLE-3 | ~10 | no disponible |
| NPU 3720, resumen 2.200 tokens | sin / con EAGLE-3 | 2,9 / 5,7 | no disponible |
| Lunar Lake (NPU 4000), japones/ingles | EAGLE-3 | 8,2-10,4 | no disponible |
| Lunar Lake (NPU 4000), codigo/thinking | EAGLE-3 | 13,3-13,6 | no disponible |
| Panther Lake (NPU 5010), japones/ingles | EAGLE-3 | 10,7-11,1 | no disponible |
| Panther Lake (NPU 5010), codigo/thinking | EAGLE-3 | 15,7-16,8 | no disponible |

## Requisitos de hardware

- VRAM: no aplica, la inferencia es sobre NPU Intel; la memoria de trabajo del sistema tras la carga es de aproximadamente 10 GB, reducible a unos 5 GB en espera con el "modo de ahorro de memoria" (picos de ~9 GB durante el intercambio, el cual cuesta 4-5 segundos por trayecto y ralentiza la generacion).
- GPU recomendadas: no se require GPU; el motor onw esta disenado para NPU Intel Core Ultra (Meteor Lake, Arrow Lake, Lunar Lake, Panther Lake).
- Cabe en consumer: si, en portatiles y mini-PC con Core Ultra y al menos 16 GB de RAM.
- Despliegue: motor onw (instalacion mediante script de PowerShell en Windows o `curl | bash` en Ubuntu), con servidor local que expone API OpenAI-compatible en `http://localhost:8000/v1`; tambien admite `onw serve <carpeta>` tras descargar con `hf download ryugyosoft/llm-jp-4.1-8b-thinking-onw`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: el procesado de prompt es inferior a 1 segundo para preguntas cortas; 1024 tokens a ~111 tok/s con onw 2.0 o superior (unos 46 en la version anterior).
- Arranque: la primera carga requiere compilacion para NPU de aproximadamente 11 minutos (unas 20 s posteriores); con EAGLE-3 se anaden ~100 s en NPU 3720 y de 146 a 380 s en Panther Lake.
- Descarga: 4,9 GB (8,7 GB en el repositorio); el EAGLE-3 anade unos 0,26 GB y ~0,6 GB de memoria.
- Nota: un `git clone` sin Git LFS no descarga correctamente los pesos y el motor onw lo detecta y se detiene.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Motivo de comparacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llm-jp-4.1-8b-thinking-onw | 8B (INT4/INT8) | no disponible | Modelo analizado | Apache-2.0 | Hugging Face, motor onw |
| llm-jp-4.1-8b-thinking (bf16) | 8B | no disponible | Modelo base original | Apache-2.0 | Hugging Face |
| llm-jp-4.1-8b-thinking-eagle3 | ~0,49B | no disponible | Modelo borrador EAGLE-3 | Apache-2.0 | Hugging Face |
| Qwen3.5-9B | ~9B | no disponible | Alternativa de tamano similar; mejor en codigo/mates/tool use, peor en japones | no disponible | no disponible |
| gpt-oss-20b | ~20B | no disponible | Alternativa de gran tamano; inferior en MT-Bench japones | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad reducida por la cuantizacion INT4: aun tras la actualizacion a GPTQ, la coincidencia de token mas probable es del 92,3 % frente al modelo bf16, con KL media 0,030; no sustituye a la version bf16 para tareas que exijan fidelidad maxima.
- Dependencia exclusiva del ecosistema onw: no existe soporte para vLLM, llama.cpp, Ollama ni TGI; los grafos XML son especificos del motor.
- Restriccion de hardware: solo funciona en NPU Intel Core Ultra de Meteor Lake, Arrow Lake, Lunar Lake o Panther Lake; no se ha probado en otras plataformas.
- Umbral de tokens: el razonamiento se cuenta dentro de `max_tokens`, por lo que se recomienda fijar al menos 300 tokens para evitar respuestas truncadas en modo thinking.
- Idiomas limitados a japones e ingles; el uso en castellano u otros idiomas no esta respaldado por el modelo base.
- El modelo base tiene rendimiento inferior a Qwen3.5-9B en matematicas, codigo y uso de herramientas en multi-turno; no es la eleccion optima para esas tareas aunque el autor la destaque para japonés.
- La decodificacion EAGLE-3 anade ~0,6 GB de memoria y aumenta el tiempo de prim ra carga (100 a 250 s adicionales), y se desactiva automaticamente con el modo de ahorro de memoria.
- La model card no documenta longitudes de contexto maximas ni sesgos conocidos del modelo base; conviene consultar su ficha para esos datos.
- Riesgo de alucinacion no cuantificado en la documentacion; sin benchmark de fidelidad factual disponible.
- La licencia Apache-2.0 permite uso comercial y modificaciones siempre que se conserve el aviso de licencia; el modelo borrador EAGLE-3 es tambien Apache-2.0, pero el autor no indica restricciones adicionales.

## Enlaces

- Ficha del modelo en Hugging Face: https://huggingface.co/ryugyosoft/llm-jp-4.1-8b-thinking-onw
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking
- Modelo borrador EAGLE-3: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking-eagle3
- Motor onw: https://huggingface.co/ryugyosoft/onw
- Variante INT8: https://huggingface.co/ryugyosoft/llm-jp-4.1-8b-thinking-int8-onw
- Documentacion tecnica de onw: https://huggingface.co/ryugyosoft/onw/blob/main/TECHNICAL.md
- Script de instalacion en Windows: https://huggingface.co/ryugyosoft/onw/resolve/main/install.ps1
