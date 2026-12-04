# umutayb/uncensored-pi-adapter

## Resumen

`umutayb/uncensored-pi-adapter` es un adaptador LoRA para el modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario umutayb. No entrena nada nuevo: fusiona en un unico adaptador dos LoRA preexistentes que vLLM no permite apilar en tiempo de servicio. El primero es el adaptador de agente de programacion de `harness-hub/Inkling-2-Mini-pi-adapted` (rango 32 sobre las proyecciones de atencion, entrenado con trazas del agente pi). El segundo es la ablacion de rechazos de `OpenUncensored/Inkling-2-Mini-Uncensored-LoRA` (rango 2 sobre `attn.wo_ud` de las capas 4 a 23).

La relevancia es practica: demuestra una tecnica limpia de composicion de adaptadores de bajo rango mediante concatenacion de matrices `A` por filas y `B` por columnas, con verificacion numerica del resultado (error relativo maximo de 2e-16 en los 96 modulos). El resultado es un unico LoRA de rango 34 con `lora_alpha = 34` que se sirve en vLLM con `--max-lora-rank 64`.

El modelo hereda las caracteristicas del base Inkling-2-Mini (arquitectura y tamano no detallados en la informacion disponible) y esta orientado exclusivamente a ingles. Su proposito declarado es combinar capacidades de agente de codigo con la eliminacion de rechazos, lo que tiene implicaciones eticas y de seguridad que el propio autor advierte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre `thinkingmachines/Inkling-2-Mini`; el base no se detalla en la informacion disponible |
| Parametros totales | no disponible (adaptador de 0,1 GB en el repositorio) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para el adaptador; el autor reporta uso de FP8 KV cache en la medicion |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador no entrena pesos nuevos. Combina dos LoRA mediante una suma algebraica: como un LoRA anade `scaling * B @ A` a un peso, la suma de dos sigue siendo de bajo rango, por lo que las matrices `A` se concatenan por filas y las `B` por columnas, multiplicando el escalado de cada adaptador (`lora_alpha / r`: 2,0 para el pi adapter, 1,0 para la ablacion) en su matriz `B`. Los modulos que solo toca el pi adapter se rellenan con ceros para homogeneizar el rango, resultando en rango 34 en los 96 modulos con `lora_alpha = r = 34`.

El script `combine.py` incluido en el repositorio realiza la fusion y verifica, para cada modulo, que el resultado coincide con la suma de los dos adaptadores; el peor error relativo medido fue de 2e-16. El autor comprobo ademas que ambas ediciones apenas se solapan: sobre los pesos base, el pi adapter anade entre un 0,1 % y un 0,2 % de la componente del base en el subespacio de rechazo, de modo que no deshace la ablacion. No se detalla la composicion del dataset de entrenamiento de los adaptadores originales.

## Capacidades

- Generacion de texto en ingles sobre el modelo base Inkling-2-Mini.
- Capacidades de agente de codigo heredadas del pi adapter (ejecucion de tareas con herramientas, escritura de ficheros, uso de shell).
- Tool calling y function calling a traves del comportamiento de agente del adaptador pi.
- Razonamiento multi-paso orientado a tareas de agente.
- Supresion de rechazos (ablacion) en las capas 4 a 23, lo que hace que el modelo responda a peticiones que el base rechazaria.
- No se documentan capacidades de vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Evaluacion de robustez y seguridad: el adaptador permite medir como responde el modelo base a peticiones que normalmente rechaza, util para equipos de red teaming que necesitan estudiar el comportamiento del subespacio de rechazo en produccion.
- Investigacion sobre ablacion de rechazos: al ser una fusion verificada numericamente de dos LoRA, sirve como referencia reproducible para estudiar como interactuan un adaptador funcional y una ablacion sobre las mismas capas.
- Agente de codigo en pipelines internos: hereda del pi adapter la capacidad de ejecutar comandos de shell y escribir ficheros, adecuada para tareas de automatizacion controladas en entornos aislados.
- Servicio con vLLM en una sola GPU: al ser un unico LoRA de rango 34, se despliega con `--enable-lora --max-lora-rank 64 --max-loras 1`, lo que simplifica la infraestructura frente a mantener dos adaptadores.
- Pruebas de regresion de agentes: el autor verifico que una tarea de agente pi (contar lineas con un comando de shell y escribir un fichero) sigue funcionando tras la fusion, lo que permite usar el adaptador en suites de evaluacion de agentes.
- Experimentacion con decodificacion especulativa: las mediciones del autor usan DSpark speculative decoding y FP8 KV cache, por lo que el adaptador sirve como banco de pruebas de estas tecnicas sobre un modelo pequeno.

## Benchmarks y rendimiento

El autor reporta throughput en tokens por segundo medido en una RTX 5090 con vLLM nightly, FP8 KV cache y DSpark speculative decoding, mediana de 3 ejecuciones:

| Escenario | pi adapter | este adaptador |
|---|---|---|
| Prosa | 167 | 165 |
| Codigo | 313 | 306 |
| Razonamiento | 265 | 241 |
| 4 peticiones simultaneas (total) | 425 | 430 |

Ademas, sobre 5 prompts en los que el pi adapter solo declinaba o suavizaba la respuesta, este adaptador respondio a los 5. No se midieron calidad de codigo ni de agente frente al pi adapter solo, ni benchmarks como MMLU. Las model cards de los adaptadores originales contienen sus propias cifras.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; depende del modelo base Inkling-2-Mini, cuyo tamano no se detalla en la informacion proporcionada.
- GPU recomendadas: el autor midio en una RTX 5090; no se documentan pruebas en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, segun la medicion del autor en RTX 5090 con FP8 KV cache.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 64 --max-loras 1` y `--lora-modules inkling-pi-uncensored=<ruta>`. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: 165 tok/s en prosa, 306 tok/s en codigo, 241 tok/s en razonamiento y 430 tok/s agregados con 4 peticiones concurrentes, en la configuracion descrita.

## Comparativa con modelos similares

| Modelo | Tipo | Rango | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `umutayb/uncensored-pi-adapter` | LoRA fusionado | 34 | no disponible | apache-2.0 | Combina agente pi y ablacion de rechazos |
| `harness-hub/Inkling-2-Mini-pi-adapted` | LoRA | 32 | no disponible | no disponible en la informacion | Solo agente de codigo pi |
| `OpenUncensored/Inkling-2-Mini-Uncensored-LoRA` | LoRA | 2 | no disponible | no disponible en la informacion | Solo ablacion de rechazos |
| `thinkingmachines/Inkling-2-Mini` | Modelo base | no aplica | no disponible | apache-2.0 | Sin adaptadores |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador elimina rechazos: el modelo respondera a instrucciones que el base declinaria, lo que incluye contenido potencialmente danino. El autor advierte explicitamente que el usuario es responsable del uso.
- En tareas de agente puede empujar menos ante pasos daninos, lo que incrementa el riesgo en entornos con tool calling autonomo.
- Solo soporta ingles; no se documentan capacidades multilingues.
- No se han medido benchmarks de calidad (MMLU u otros); el rendimiento reportado es solo de throughput.
- La licencia apache-2.0 se hereda del base y de los adaptadores originales, pero el uso comercial de un modelo sin rechazos requiere una evaluacion de riesgos propia.
- El adaptador tiene rango 34, por encima del limite habitual de 32 en vLLM, lo que obliga a configurar `--max-lora-rank 64`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- No se detallan la arquitectura, el tamano ni el contexto del modelo base en la informacion disponible, lo que limita la evaluacion de requisitos de hardware.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/umutayb/uncensored-pi-adapter
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador pi original: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- LoRA de ablacion de rechazos: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored-LoRA
