# oaica/qwen4-35b-a3b-uncensored-oqm-enc

## Resumen

`oaica/qwen4-35b-a3b-uncensored-oqm-enc` es una conversion del modelo Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos) a un contenedor propietario `.oqm` cifrado, distribuido por el usuario `oaica`. El modelo parte del GGUF Q8_0 publicado por AtomicChat, que a su vez es una version "abliterated" del Qwen4-35B-A3B original: se han eliminado los mecanismos de rechazo del modelo base para que responda a peticiones que el original declina.

El repo ocupa 66,8 GB e incluye dos ficheros `.oqm` de 33,4 GB cada uno (variantes k4p y k4r, con distinto empaquetado de los bloques de expertos enrutados). Los pesos estan cuantizados en Q4_K para los expertos MoE, Q8_0 para proyecciones densas, hyper-connection, PLE e indexer, Q6_K para el LM head e IQ4_NL para la tabla n-gram (PLE) de 11,5 GB residente en host. Incluye el bloque MTP del modelo base para decodificacion especulativa y el tokenizer embebido.

La relevancia practica es limitada fuera del ecosistema OAICA: los ficheros estan cifrados con ChaCha20 por extension y solo se cargan en el motor OAICA con una licencia valida emitida por su servidor de claves. No son utilizables con llama.cpp, vLLM ni Transformers. Para esos entornos debe usarse el GGUF o los safetensors originales de AtomicChat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con bloque MTP para decodificacion especulativa |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos MoE Q4_K (repack k4p/k4r); proyecciones densas, hyper-connection, PLE e indexer Q8_0; LM head Q6_K; embeddings Q8_0; tabla PLE n-gram IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del repositorio upstream) |
| Formato de pesos | `.oqm` cifrado (ChaCha20 por extension, key id 8); no compatible con GGUF/safetensors |

## Arquitectura y entrenamiento

El modelo es una conversion de `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF` (Q8_0), que a su vez deriva de `Qwen/Qwen4-35B-A3B`. La arquitectura subyacente es un transformer MoE con 35B parametros totales y 3B activos por token, con bloques adicionales de hyper-connection, PLE (probabilistic/lookup embeddings, con una tabla n-gram de 11,5 GB residente en host) e indexer, ademas de una capa MTP (multi-token prediction) que se usa como draft block para decodificacion especulativa. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica principal de esta distribucion es el empaquetado k4p de los bloques de expertos enrutados: reagrupa los bits de escala de Q4_K para que el kernel de decode los lea sin una segunda pasada, lo que segun el autor aporta entre un 2 y un 6 % de mejora en decode sobre modelos GPU-resident, con salida greedy byte-identica a la variante k4r. El bloque MTP solo afecta a velocidad, nunca a la salida. La "abliteracion" aplicada upstream elimina el comportamiento de rechazo del modelo base; el autor no detalla la tecnica exacta empleada.

## Capacidades

- Generacion de texto en modo conversacional y de continuacion, con salida greedy determinista entre variantes k4p y k4r.
- Razonamiento y generacion de codigo: el autor reporta 330 tok/s en edicion de codigo y 141 tok/s en prosa sobre una RTX 3090, lo que indica uso previsto para tareas de codigo.
- Decodificacion especulativa mediante el bloque MTP incluido en el contenedor (mejora de latencia, no de calidad).
- Comportamiento "uncensored": responde a peticiones que el Qwen4 base rechaza, por la abliteracion aplicada upstream.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Edicion de codigo asistida en local: el autor mide 330 tok/s en tareas de edicion de codigo sobre una RTX 3090, lo que lo hace adecuado para autocompletado y refactorizacion interactiva en estaciones de trabajo con GPU consumer de 24 GB.
- Generacion de prosa y redaccion tecnica en local: 141 tok/s en prosa sobre la misma GPU, suficiente para asistentes de escritura con baja latencia percibida.
- Investigacion sobre alineacion y seguridad: al ser una version abliterated, sirve para estudiar el efecto de eliminar los mecanismos de rechazo y comparar comportamientos frente al Qwen4 base.
- Evaluacion de decodificacion especulativa: el bloque MTP incluido permite medir el impacto de draft blocks en throughput sin cambiar la salida greedy.
- Despliegue en GPU pequenas con offload: el motor OAICA puede mantener expertos y la tabla n-gram en RAM de CPU, lo que permite ejecutar el modelo en GPUs con menos de 24 GB.
- Pipelines internos con requisitos de confidencialidad: el cifrado del contenedor y la liberacion de clave por servidor de licencias encajan en entornos donde los pesos no deben salir del perimetro controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta cifras de rendimiento de inferencia medidas en una RTX 3090 (24 GB), modo greedy, arranque por defecto:

| Metrica | Valor | Entorno |
|---|---|---|
| Throughput en edicion de codigo | 330 tok/s | RTX 3090 24 GB, greedy |
| Throughput en prosa | 141 tok/s | RTX 3090 24 GB, greedy |
| Mejora k4p vs k4r | +2 a +6 % en decode | GPU-resident, salida greedy identica |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el fichero pesa 33,4 GB y la tabla n-gram (11,5 GB) es residente en host, por lo que el modelo completo no cabe en una GPU de 24 GB sin offload.
- GPU recomendadas: RTX 3090 (24 GB) es la unica GPU con mediciones reportadas por el autor; el motor soporta mantener expertos y tabla n-gram en RAM de CPU para GPUs mas pequenas.
- Cabe en GPU consumer: si, en RTX 3090 (24 GB) con el motor OAICA y posible offload; no hay datos para otras consumer.
- Opciones de despliegue: exclusivamente el motor OAICA con licencia valida (requiere build del 2026-12-14 o posterior para leer k4p, con flag `OAICA_MOE_K4P`). No es cargable en llama.cpp, vLLM ni Transformers; para esos entornos debe usarse el GGUF o safetensors de AtomicChat.
- Latencia y throughput: 330 tok/s en codigo y 141 tok/s en prosa sobre RTX 3090 (greedy).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oaica/qwen4-35b-a3b-uncensored-oqm-enc | 35B totales / 3B activos | no disponible | 330 tok/s codigo, 141 tok/s prosa (RTX 3090) | Apache-2.0 | Solo motor OAICA con licencia |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B / 3B activos | no disponible | no disponible | Apache-2.0 | GGUF abierto (llama.cpp, vLLM) |
| Qwen/Qwen4-35B-A3B | 35B / 3B activos | no disponible | no disponible | Apache-2.0 | Safetensors abierto (Transformers, vLLM) |

La diferencia clave frente a los dos modelos de referencia no es de arquitectura ni de rendimiento, sino de formato y licenciamiento de uso: el `.oqm` es un contenedor cifrado y atado al motor OAICA, mientras que el GGUF de AtomicChat y los safetensors de Qwen son abiertos y compatibles con el ecosistema estandar.

## Limitaciones y advertencias

- Modelo abliterated: el comportamiento de rechazo se ha eliminado upstream, por lo que respondera a peticiones que el Qwen4 base declina. La responsabilidad de uso y el cumplimiento legal recaen en el usuario.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad ni de tasas de alucinacion en la informacion disponible.
- Bloqueo de formato: los ficheros estan cifrados con ChaCha20 y solo se cargan en el motor OAICA con una licencia valida; la clave se libera desde el servidor de licencias y no se almacena con el fichero. No son utilizables en llama.cpp, vLLM ni Transformers.
- Dependencia de version del motor: la variante k4p requiere un build de OAICA del 2026-12-14 o posterior con `OAICA_MOE_K4P`; motores anteriores no pueden leerla.
- Contexto e idiomas: no se dispone de datos sobre longitud de contexto ni idiomas soportados.
- Licencia: Apache-2.0 heredada del repositorio upstream; el uso comercial esta permitido por la licencia, pero el cifrado y la dependencia del servidor de licencias de OAICA condicionan el despliegue.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas listados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oaica/qwen4-35b-a3b-uncensored-oqm-enc
- Modelo base GGUF (AtomicChat): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
