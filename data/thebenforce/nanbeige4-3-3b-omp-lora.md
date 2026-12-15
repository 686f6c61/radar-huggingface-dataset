# theBenForce/Nanbeige4.3-3B-omp-lora

## Resumen

Nanbeige4.3-3B-omp-lora es un adaptador LoRA de PEFT entrenado sobre el modelo base Nanbeige/Nanbeige4.3-3B, un transformer de 3.000 millones de parametros con 22 capas de decodificador compartidas. El adaptador lo publica el usuario theBenForce bajo licencia Apache 2.0 y esta especializado en el bucle de tool calling de OMP (`@oh-my-pi/pi-coding-agent`), un agente de programacion que utiliza herramientas como `bash`, `read`, `edit`, `write`, `grep`, `glob` y `todo`.

El problema que resuelve es el ajuste fino de un modelo pequeno para que siga de forma fiable el protocolo de herramientas de un agente de codigo concreto, preservando las trazas de razonamiento (etiquetas think) entre turnos. El adaptador se entreno con 235 ventanas multirrurno de trayectorias de ingenieria de software anonimizadas y 32 ventanas de validacion, con una perdida de evaluacion que bajo de 2,3018 en la linea base a 1,9225 tras dos epocas.

Es relevante porque demuestra un patron de bajo coste (adaptador de 0,1 GB, rango 16) para especializar modelos de 3B en agentes de codigo, desplegable en entornos con recursos limitados mediante oMLX y cuantizacion de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Nanbeige4.3-3B, 22 capas de decodificador compartidas) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 3.000 millones (segun el nombre del ID) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con `max_seq_len=2048`) |
| Tipos de cuantizacion | No disponible en el adaptador; el modelo base dispone de variante GGUF y cuantizacion `oQ8e` con KV cache `affine8` (8 bits) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de PEFT con rango `r=16`, `lora_alpha=32`, `lora_dropout=0.05` y `bias="none"`, aplicado sobre los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` de las 22 capas de decodificador compartidas del modelo base Nanbeige4.3-3B. El entrenamiento se realizo sobre 235 ventanas multirrurno de trayectorias de ingenieria de software anonimizadas (32 ventanas de validacion), con perdida de entropia cruzada calculada solo sobre los tokens del asistente y `max_seq_len=2048`.

La innovacion principal es la preservacion de las trazas de razonamiento (etiquetas think) durante el ajuste, de modo que el modelo mantiene su modo de pensamiento mientras emite llamadas a herramientas. La perdida de evaluacion paso de 2,3018 (linea base) a 1,9525 en la epoca 1 y a 1,9225 en la epoca 2 (final). Todos los identificadores personales, rutas de fichero y repositorios fueron anonimizados. No se especifica el numero total de tokens de entrenamiento ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con trazas de pensamiento preservadas (etiquetas think).
- Tool calling especifico para el agente OMP: `bash`, `read`, `edit` (con `old_string`/`new_string`), `write`, `grep`, `glob` y `todo`.
- Razonamiento multi-paso orientado a agentes de programacion.
- Generacion y edicion de codigo en el contexto de trayectorias de ingenieria de software.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Agente de codigo autonomo en terminal: el adaptador esta entrenado para emitir llamadas a `bash`, `read`, `edit`, `write`, `grep`, `glob` y `todo` en el protocolo de OMP, por lo que puede integrarse directamente en `@oh-my-pi/pi-coding-agent` para tareas de refactorizacion o correccion de errores.
- Edicion estructurada de ficheros: el uso de `old_string`/`new_string` en la herramienta `edit` permite aplicar parches precisos sin reescribir el fichero completo, reduciendo tokens y errores de formato.
- Busqueda y navegacion de repositorios: las herramientas `grep` y `glob` habilitan localizacion de simbolos y ficheros antes de editar, un patron habitual en agentes de programacion.
- Despliegue en hardware modesto: al ser un adaptador de 0,1 GB sobre un modelo de 3B, puede servirse en GPUs de consumo con cuantizacion de 8 bits (`oQ8e`) y KV cache `affine8`.
- Asistente de mantenimiento en CI/CD: el modelo puede ejecutar tareas de lectura, diagnostico y parcheo dentro de pipelines automatizados, con el bucle de herramientas de OMP como interfaz.
- Evaluacion de tecnicas de ajuste fino: sirve como referencia reproducible de LoRA sobre trayectorias de agentes, con perdida de validacion documentada (2,3018 a 1,9225).
- Prototipado de agentes con razonamiento visible: la preservacion de las etiquetas think permite auditar el razonamiento del modelo antes de cada llamada a herramienta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la perdida de evaluacion del entrenamiento:

| Metrica | Linea base | Epoca 1 | Epoca 2 (final) |
|---|---|---|---|
| Perdida de evaluacion | 2,3018 | 1,9525 | 1,9225 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo base de 3B en 8 bits se situa en torno a 3-4 GB de pesos, mas la KV cache.
- GPU recomendadas: no disponibles; por tamano, el modelo base de 3B es apto para GPUs de consumo.
- Cabe en GPU de consumo: si, previsiblemente en GPUs con 8 GB o mas de VRAM usando cuantizacion de 8 bits (`oQ8e`).
- Opciones de despliegue: oMLX (`omlx_ctl.py adapter-download` y `profile-upsert`), con soporte de cuantizacion `oQ8e` y KV cache `affine8`. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para este adaptador.
- Parametros de muestreo recomendados: `temperature=1.0`, `top_p=0.95`, `top_k=20`, `preserve_thinking=true`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La comparativa se limita al modelo base frente al adaptador:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B (base) | 3.000 millones (segun ID) | No disponible | No disponible | GGUF, safetensors (no confirmado) | Hugging Face |
| Nanbeige4.3-3B-omp-lora | Adaptador LoRA r=16 sobre 3B | No disponible | Apache 2.0 | Safetensors (PEFT) | Hugging Face |

## Limitaciones y advertencias

- El adaptador esta especializado en el protocolo de herramientas de OMP; su rendimiento fuera de ese esquema de tool calling no esta documentado.
- El conjunto de entrenamiento es pequeno (235 ventanas de entrenamiento y 32 de validacion), lo que limita la generalizacion y aumenta el riesgo de sobreajuste a los patrones de esas trayectorias.
- Las trayectorias fueron anonimizadas, pero no se detalla el metodo de anonimizacion ni se garantiza la ausencia de sesgos heredados del modelo base.
- Riesgo de alucinacion en llamadas a herramientas y rutas de fichero: no hay evaluacion publicada de fiabilidad en produccion.
- La longitud de contexto del modelo base no esta disponible; el entrenamiento se limito a `max_seq_len=2048`.
- Idiomas soportados no disponibles; el entrenamiento se realizo sobre trayectorias de codigo, presumiblemente en ingles.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones del modelo base Nanbeige4.3-3B deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del adaptador.
- No se documentan resultados de benchmarks ni pruebas de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/theBenForce/Nanbeige4.3-3B-omp-lora
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Variante GGUF del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
