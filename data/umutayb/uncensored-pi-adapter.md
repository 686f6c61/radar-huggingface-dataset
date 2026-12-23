# umutayb/uncensored-pi-adapter

## Resumen

`umutayb/uncensored-pi-adapter` es un adaptador LoRA (PEFT) publicado por el usuario umutayb que fusiona en un unico fichero dos adaptadores previos sobre el modelo base `thinkingmachines/Inkling-2-Mini`: el adaptador de agente de programacion `harness-hub/Inkling-2-Mini-pi-adapted` (rango 32 sobre las proyecciones de atencion, entrenado con trazas del agente de codigo pi) y el adaptador de eliminacion de rechazos `OpenUncensored/Inkling-2-Mini-Uncensored-LoRA` (rango 2 sobre `attn.wo_ud` de las capas 4 a 23, una ablacion de la direccion de rechazo).

El problema que resuelve es operativo: vLLM aplica un unico LoRA por peticion, de modo que no se pueden apilar dos adaptadores en tiempo de servicio. Este repositorio combina ambos offline mediante concatenacion de matrices A y B con sus escalados respectivos (`lora_alpha / r`), produciendo un unico LoRA de rango 34 sobre 96 modulos. No se ha entrenado nada nuevo: es una composicion algebraica verificada numericamente (error relativo maximo de 2e-16 frente a la suma de los dos adaptadores).

Es relevante para quienes despliegan agentes de codigo con Inkling 2 Mini y necesitan, en una sola carga de LoRA, tanto el comportamiento de agente como la ausencia de rechazos. El repositorio ocupa 0,1 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `thinkingmachines/Inkling-2-Mini`; rango 34 en 96 modulos |
| Parametros totales | no disponible (adaptador de 0,1 GB; el modelo base no se detalla en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 KV cache (usado en las mediciones); cuantizacion de pesos no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador resultante es una suma de dos LoRA sobre los mismos pesos del modelo base. Un LoRA anade `scaling * B @ A` a un peso; dos LoRA sobre el mismo peso se suman y la suma sigue siendo de bajo rango: las matrices `A` se concatenan por filas y las `B` por columnas, multiplicando cada escalado (`lora_alpha / r`, 2.0 para el adaptador pi y 1.0 para la eliminacion de rechazos) en su matriz `B`. Los modulos que solo toca el adaptador pi se rellenan con ceros, de forma que todos los modulos quedan con rango 34 y la configuracion usa `lora_alpha = r = 34`. El script `combine.py` del repositorio realiza la combinacion y verifica, para cada uno de los 96 modulos, que el resultado coincide con la suma de los dos adaptadores (error relativo maximo 2e-16).

El adaptador pi original es de rango 32 sobre las proyecciones de atencion y se entreno con trazas del agente de codigo pi. El adaptador de eliminacion de rechazos es de rango 2 sobre `attn.wo_ud` de las capas 4 a 23 y aplica una ablacion de la direccion de rechazo. Segun las mediciones del autor sobre los pesos base, el adaptador pi anade entre 0,1 y 0,2 % de la componente del base en el subespacio de rechazo, por lo que no deshace la eliminacion. No se ha entrenado ningun parametro nuevo en este repositorio.

## Capacidades

- Generacion de texto en ingles sobre el modelo base Inkling 2 Mini.
- Comportamiento de agente de programacion (pi coding-agent): uso de herramientas de shell, escritura de ficheros y tareas de varios pasos, segun el adaptador pi de origen.
- Eliminacion de rechazos: en 5 prompts en los que el adaptador pi solo declinaba o suavizaba la respuesta, este adaptador respondio a los 5.
- Soporte de tool calling y tareas de agente: una tarea de herramienta del agente pi (contar lineas con un comando de shell y escribir un fichero) siguio funcionando.
- Compatible con vLLM mediante `--enable-lora`, con `--max-lora-rank 64` y `--max-loras 1`.
- Capacidades multilingues: solo ingles declarado.
- No disponible: modo thinking, vision, audio u otras capacidades especiales no constan en la informacion.

## Casos de uso

- Agente de codigo en produccion: cargar el modelo base con este LoRA en vLLM permite disponer en una sola peticion del comportamiento de agente pi (trazas de shell y edicion de ficheros) sin necesidad de apilar dos adaptadores, algo que vLLM no soporta.
- Pipelines de automatizacion de tareas de shell: el adaptador conserva la capacidad de ejecutar comandos y escribir ficheros medida por el autor (tarea de contar lineas y crear un fichero), adecuada para agentes que operan sobre repositorios.
- Evaluacion de robustez y red-teaming: al eliminar los rechazos, el adaptador sirve para estudiar el comportamiento del modelo base ante peticiones que normalmente declina, en entornos controlados de investigacion.
- Servicio de generacion de codigo con requisitos de latencia: las mediciones del autor en una RTX 5090 con vLLM nightly, FP8 KV cache y decodificacion especulativa DSpark dan 306 tokens/s en codigo y 430 tokens/s con 4 peticiones simultaneas, cifras adecuadas para servicios interactivos.
- Razonamiento y prosa en un unico despliegue: 241 tokens/s en razonamiento y 165 tokens/s en prosa con el mismo adaptador, lo que permite cubrir varios tipos de carga sin cambiar de modelo.
- Integracion en harness de agentes propios: el repositorio incluye `combine.py` para reproducir la fusion con otros adaptadores, util para equipos que quieran componer sus propios LoRA sobre Inkling 2 Mini.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU u otros) en la informacion disponible. El autor indica explicitamente que no se midio la calidad de codigo o de agente frente al adaptador pi solo. Las unicas cifras publicadas son de rendimiento en inferencia:

| Escenario | Adaptador pi | Este adaptador |
|---|---|---|
| Prosa (tokens/s) | 167 | 165 |
| Codigo (tokens/s) | 313 | 306 |
| Razonamiento (tokens/s) | 265 | 241 |
| 4 peticiones simultaneas, total (tokens/s) | 425 | 430 |

Medido en una RTX 5090, vLLM nightly, FP8 KV cache, decodificacion especulativa DSpark, mediana de 3 ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion (depende del modelo base Inkling 2 Mini y de la cuantizacion; el adaptador en si ocupa 0,1 GB).
- GPU recomendadas: el autor midio en una RTX 5090; no se indican otras GPU.
- Cabe en GPU de consumo: si, segun la medicion del autor en RTX 5090.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 64 --max-loras 1 --lora-modules inkling-pi-uncensored=<ruta>`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 165 tokens/s en prosa, 306 en codigo, 241 en razonamiento y 430 tokens/s agregados con 4 peticiones concurrentes en RTX 5090 con FP8 KV cache y decodificacion especulativa DSpark.

## Comparativa con modelos similares

| Adaptador | Base | Rango | Funcion | Licencia |
|---|---|---|---|---|
| umutayb/uncensored-pi-adapter | Inkling-2-Mini | 34 (96 modulos) | Agente pi + eliminacion de rechazos fusionados | Apache 2.0 |
| harness-hub/Inkling-2-Mini-pi-adapted | Inkling-2-Mini | 32 en proyecciones de atencion | Agente de codigo pi | no disponible |
| OpenUncensored/Inkling-2-Mini-Uncensored-LoRA | Inkling-2-Mini | 2 en `attn.wo_ud` capas 4-23 | Eliminacion de rechazos | no disponible |

La ventaja del adaptador fusionado es que permite servir ambas funciones en una sola carga de LoRA en vLLM, a costa de un rango ligeramente mayor (34 frente a 32 y 2 por separado) y de una ligera caida de throughput en razonamiento (241 frente a 265 tokens/s). No se dispone de datos de calidad comparativa frente a los adaptadores de origen.

## Limitaciones y advertencias

- Eliminacion de rechazos deliberada: el modelo responde a instrucciones que de otro modo declinaria y puede oponer menos resistencia a pasos daninos dentro de una tarea de agente; el autor declara que la responsabilidad de uso recae en el usuario.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de calidad de codigo o agente frente al adaptador pi solo.
- Idioma: solo ingles declarado.
- Contexto: la longitud de contexto del modelo base no se detalla en la informacion.
- Licencia: Apache 2.0, compatible con uso comercial, pero el comportamiento sin rechazos puede incumplir politicas de uso aceptable en productos orientados al publico.
- Despliegue: requiere `--max-lora-rank 64` en vLLM porque el rango 34 supera el limite habitual de 32.
- Se trata de un adaptador, no de un modelo completo: necesita cargar `thinkingmachines/Inkling-2-Mini` como base.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/umutayb/uncensored-pi-adapter
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador pi de origen: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Adaptador de eliminacion de rechazos de origen: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored-LoRA
