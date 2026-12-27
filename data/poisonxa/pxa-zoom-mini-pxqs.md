# poisonxa/PXA-Zoom-Mini-PXQS

## Resumen

PXA Zoom Mini PXQS es una cuantizacion GGUF de 22,2 GB del modelo base `ukisai/Swift-Qwen4-35B-A3B` (derivado a su vez de `Qwen/Qwen4-35B-A3B`), publicada por poisonxa (PXA Labs) y centrada en generacion de codigo, invocacion de herramientas y uso como modelo para agentes en ingles. La arquitectura del modelo base es del tipo Mixture-of-Experts (MoE), con metadatos declarados de 56.376.690.560 parametros de pesos completos y un total de 35B en el nombre del modelo.

El repositorio se publica el 26 de diciembre de 2026 y se actualiza el 27 de diciembre de 2026, con un tamano de 22,2 GB en 3 particiones GGUF. La cuantizacion emplea el formato propietario PXQS de PXA Labs, que exige PXA 6.0.1 o superior: otros motores de inferencia (llama.cpp, vLLM, Ollama, TGI) no abren estos ficheros. Incluye un componente de drafting y decodificacion especulativa dentro del propio archivo, lo que permite inferir con 11 GB de VRAM y alcanzar hasta 162 tokens/s en una Tesla V100 16 GB.

Es relevante porque comprime el modelo de referencia de 59 GB (Qwen4 35B en 8 bits) a 22,2 GB manteniendo un rendimiento casi equivalente en HumanEval+/MBPP+ (429 frente a 436 en tareas de codigo) y en Berkeley Function Calling Leaderboard (87 frente a 87 en tool calls), a costa de perder capacidades multilingues: la model card advierte de mezcla de palabras inglesas en respuestas en otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), heredada de Qwen4 35B A3B; incluye capa de decodificacion especulativa (drafting) embebida |
| Parametros totales | 56.376.690.560 (metadatos del Hub); denominacion comercial "35B" |
| Parametros activos | no disponible (el nombre A3B sugiere aproximadamente 3B, sin confirmar en la informacion) |
| Longitud de contexto | hasta 1.048.576 tokens en Linux con GPU de 16 GB; 32.768 tokens por defecto en GTX 1080 Ti; 32.768 en RTX 3080 Ti 12 GB |
| Tipos de cuantizacion | PXQS (formato propietario de PXA Labs); no compatible con GGUF estandar |
| Idiomas soportados | ingles como idioma principal; pruebas parciales en otros idiomas con mezcla de palabras inglesas (ruso, polaco, turco, arabe casi siempre; portugues 4/6; aleman, frances y espanol 1-2/6) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (variante propietaria PXQS), 3 particiones `00001-of-00003` a `00003-of-00003` |
| Modelo base | ukisai/Swift-Qwen4-35B-A3B (Apache-2.0), derivado de Qwen/Qwen4-35B-A3B (Apache-2.0) |
| Componente de drafting | incluido en el fichero (origen: unsloth/Qwen4-35B-A3B-GGUF, Apache-2.0) |
| Motor de inferencia | PXA 6.0.1 o superior (unico compatible) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de `ukisai/Swift-Qwen4-35B-A3B`, que a su vez deriva de `Qwen/Qwen4-35B-A3B`. La arquitectura es Mixture-of-Experts con el esquema A3B habitual en la familia Qwen: una nomenclatura que en la familia indica parametros totales y activos, aunque la informacion publicada no detalla el numero exacto de expertos ni la cifra de parametros activos. La cuantizacion PXQS reduce el peso a 22,2 GB, un 62 % menos que los 59 GB del Qwen4 35B en 8 bits, con una tabla de vocabulario que ocupa aproximadamente 12 GB en RAM del PC (y se puede leer desde SSD si hay menos memoria libre).

La innovacion tecnica destacada es la decodificacion especulativa con un modulo de drafting embebido dentro del propio fichero GGUF, lo que acelera la escritura sin necesidad de un fichero adicional de borrador. En cuanto a entrenamiento y ajuste: el repo no documenta el uso de RLHF, DPO, RLVR ni composicion del dataset del modelo base. La model card indica que Zoom Mini "piensa menos" que el fichero normal de 35B del mismo tamano (la longitud de respuesta con thinking es de 533 tokens frente a 729 del normal), lo que sugiere un ajuste orientado a concision en respuestas, pero no se especifica metodologia. La evaluacion incluida (HumanEval+, MBPP+, Berkeley Function Calling Leaderboard y ejercicios de Exercism) se realizo con las pruebas ejecutadas contra los tests del propio modelo, aunque no se detalla el protocolo de evaluacion ni el numero de muestras por tarea.

## Capacidades

- Generacion de codigo en ingles: 429 tareas resueltas de un total de 539 en HumanEval+ y MBPP+, sin modo thinking, y 436 en el modelo completo en 8 bits.
- Razonamiento con thinking: version con razonamiento interno que logra 158 tareas de 192 en las pruebas duras de codigo y tool calling, con respuestas mas cortas (533 tokens frente a 729).
- Tool calling y function calling: 87 de 100 llamadas ejecutadas correctamente en Berkeley Function Calling Leaderboard, sin drift frente al modelo de referencia en 8 bits.
- Uso como agente multi-paso: resuelve los 52 de 52 puestos de trabajo de programacion (ejercicios de Exercism con escritura de ficheros, ejecucion de tests y reparacion de errores) que se probaron con ambos ficheros, y 69 de 72 en total de los 72 puestos disponibles.
- Memoria larga: hasta 1.048.576 tokens de contexto en Linux con GPU de 16 GB, y 32.768 por defecto en GTX 1080 Ti y RTX 3080 Ti 12 GB.
- Capacidad de respuesta concisa: reduce el numero de tokens por respuesta frente al fichero estandar del mismo tamano, lo que mejora el tiempo total con thinking activado.
- Multilingue limitado: pruebas con 51 comprobaciones pasadas en 8 idiomas, pero la model card advierte que en casi todas las respuestas en ruso, polaco, turco y arabe intercala palabras en ingles, y en portugues en 4 de 6.
- Chat interactivo y multi-sesion: soporta 4 chats concurrentes segun la bateria de 51 comprobaciones.
- Arranque y parada de ejecucion: los tests de stop/restart pasan (51 de 51).

## Casos de uso

- Generacion de codigo en produccion para repositorios en Python: integrar el modelo en un bucle agentico que escribe ficheros, ejecuta los tests del repositorio y repara los fallos hasta que pasan, tal como se valida en la evaluacion de Exercism (69 de 72 puestos resueltos de forma autonoma).
- Asistentes de tool calling en pipelines de agentes: el modelo llama correctamente a 87 de 100 funciones en el Berkeley Function Calling Leaderboard sin deriva frente a la version en 8 bits, por lo que es util en entornos donde la fiabilidad de la llamada a la herramienta es critica (JSON, argumentos correctos).
- Analisis de ficheros y corpus muy extensos en ingles: la ventana de hasta 1.048.576 tokens en una sola GPU de 16 GB permite pasar documentos completos (codigo fuente, actas, contratos, logs) sin resumir en varios pasos.
- Despliegue de bajo coste en hardware antiguo: una unica Tesla V100 16 GB (reutilizable de centros de datos) obtiene 162 tokens/s y 4.300 tokens/s de lectura de prompts; una P100 16 GB alcanza 98 tokens/s y 1.240 de lectura, suficiente para entornos de prototipado sin GPU consumer modernas.
- Inference en RTX 3080 Ti 12 GB bajo Windows: los datos del autor indican aproximadamente 150 tokens/s de escritura y 900 de lectura con 32.768 tokens de contexto, encajando en el rango de estaciones de trabajo individuales.
- Asistencia a operaciones y CI/CD en ingles: la capacidad de resolver tareas de varios pasos en una ventana de contexto de hasta 1M tokens permite automatizar la generacion de ficheros, ejecucion de tests y aplicacion de parches sobre un monorepo de gran tamano.
- Evaluacion y prototipado de arquitecturas MoE con decodificacion especulativa embebida: util como referencia para estudiar el impacto del drafting integrado en la latencia de un modelo Qwen4 35B sin tener que descargar los 59 GB completos.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor (mismas preguntas y ajustes para los tres ficheros):

| Prueba | 35B normal del mismo tamano | PXA Zoom Mini | Qwen4 35B en 8 bits (59 GB) |
|---|---|---|---|
| 539 tareas de codigo, sin thinking | 419 | 429 | 436 |
| 100 llamadas de herramienta, sin thinking | 68 | 87 | 87 |
| 192 tareas duras, mezcla de codigo y tools, con thinking | 152 | 158 | no medido |
| Longitud media de respuesta con thinking | 729 tokens | 533 tokens | no medido |
| 52 puestos de programacion de varios pasos | 42 | 50 | no medido |
| 72 puestos de programacion (total) | no disponible | 69 | no disponible |

Frente a su modelo origen `ukisai/Swift-Qwen4-35B-A3B` en 8 bits: 429 frente a 425 en tareas de codigo y 87 frente a 86 en tool calls (equiparable).

Rendimiento de velocidad de escritura (tokens/s, inicio por defecto en Linux, 8 textos habituales, con drafting):

| GPU | 35B normal del mismo tamano | PXA Zoom Mini |
|---|---|---|
| Tesla V100 16 GB | 178 | 162 |
| Tesla P100 16 GB | 106 | 98 |
| GTX 1080 Ti 11 GB | 76 | 77 |
| RTX 3080 Ti 12 GB (Windows) | no disponible | aproximadamente 150 (escritura) / 900 (lectura) |

Lectura de prompts de aproximadamente 3.000 tokens: 4.300 tokens/s en V100, 1.240 en P100, 980 en GTX 1080 Ti. En las dos Tesla, Zoom Mini escribe entre un 7 % y un 9 % mas lento que el fichero normal, pero al generar respuestas mas cortas con thinking la respuesta completa finaliza aproximadamente un 20 % antes.

Pruebas de calidad adicionales del autor: 51 de 51 comprobaciones (textos largos, codigo, herramientas, JSON, preguntas cortas en 8 idiomas, 4 chats simultaneos, stop/restart), 80 de 80 respuestas cortas con respuesta unica conocida y 20 de 20 numeros ocultos en textos largos.

## Requisitos de hardware

- VRAM estimada para inferencia: 10,2 GB con el modulo de drafting incluido segun la model card, por lo que una GPU de 11 GB o mas es suficiente. Con 16 GB se obtiene un contexto amplio; con 12 GB (RTX 3080 Ti) se recomienda ventana de 32.768 tokens.
- Memorizacion auxiliar: aproximadamente 12 GB de RAM del PC para la tabla de vocabulario; si no hay memoria libre, se lee desde SSD.
- GPU recomendadas y compatibles: Tesla V100 16 GB (162 tok/s), Tesla P100 16 GB (98 tok/s), GTX 1080 Ti 11 GB (77 tok/s), RTX 3080 Ti 12 GB bajo Windows (aproximadamente 150 tok/s). No probado en RTX 20 ni RTX 40.
- Cabe en GPU consumer: si, en GTX 1080 Ti 11 GB y RTX 3080 Ti 12 GB (los dos unicos consumer mencionados).
- Opciones de despliegue: exclusivamente PXA 6.0.1 o superior (repositorio github.com/poisonxa16/pxa). No compatible con llama.cpp, vLLM, Ollama ni TGI, porque el formato PXQS es propietario.
- Latencia y throughput: 162 tokens/s en V100, 98 en P100, 77 en GTX 1080 Ti, aproximadamente 150 en RTX 3080 Ti bajo Windows; lectura de prompts: 4.300, 1.240 y 980 tokens/s respectivamente (los primeros prompts tras el arranque son mas lentos hasta cargar la tabla de vocabulario desde disco).
- Descarga: 22,2 GB en 3 particiones; requiere colocar todas en una carpeta y seleccionar la que acaba en `00001-of-00003.gguf`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PXA Zoom Mini (este repo) | 56.376.690.560 totales, MoE (A3B) | hasta 1.048.576 tokens en 16 GB | 429/539 codigo; 87/100 tools; 69/72 puestos de programacion | Apache-2.0 | GGUF PXQS, solo con PXA 6.0.1+ |
| Qwen4 35B A3B en 8 bits (referencia) | 35B clase MoE | no disponible en la informacion | 436/539 codigo; 87/100 tools | Apache-2.0 | GGUF/8 bits, 59 GB |
| 35B normal del mismo tamano (PXA, fichero 22,2 GB) | igual | no disponible | 419/539 codigo; 68/100 tools; 42/52 puestos | Apache-2.0 | GGUF PXQS |
| ukisai/Swift-Qwen4-35B-A3B en 8 bits | 35B clase MoE | no disponible | 425/539 codigo; 86/100 tools | Apache-2.0 | GGUF/8 bits |

## Limitaciones y advertencias

- El modelo esta disenado y optimizado para ingles; en ruso, polaco, turco y arabe intercala palabras en ingles en practicamente todas las respuestas, en portugues en 4 de 6 y en aleman, frances y espanol en 1 o 2 de 6. Ocasionalmente una respuesta en otro idioma se reinicia o no termina sola. Para uso multilingue no ingles, la model card del propio autor recomienda el fichero `PXA-Qwen4-35B-A3B-PXQS`.
- Licencia: Apache-2.0 (permite uso comercial) tanto para el cuantizado como para el modelo base, pero el fichero PXQS puede estar sujeto a condiciones adicionales descritas en el fichero `NOTICE`, que no se ha podido revisar directamente.
- Formato propietario y dependencia de PXA: no abre con llama.cpp, vLLM, Ollama ni TGI. Un PXA inferior a 6.0.1 falla con el error `this file uses a quant type this pxa build does not support`. Esto limita el despliegue en entornos con stacks estandar.
- Riesgo de alucinacion no cuantificado: la model card no reporta metricas de factualidad ni de tasa de alucinacion, solo pruebas de respuesta corta conocida (80/80) y numeros ocultos en textos largos (20/20). En tareas generativas abiertas el riesgo es desconocido.
- Sesgos: no hay informacion publicada sobre sesgos de genero, etnicos ni culturales del modelo base ni de la cuantizacion.
- Calidad de evaluacion: los benchmarks provienen del autor del repo (PXA Labs) y no han sido verificados de forma independiente; las cifras son comparativas internas contra el propio fichero normal de 35 B y el Qwen4 35B en 8 bits.
- Limitacion de contexto en hardware pequeno: la ventana de 1.048.576 tokens solo aplica en Linux con GPU de 16 GB; en GTX 1080 Ti y RTX 3080 Ti 12 GB la ventana practica queda en 32.768 tokens.
- Despliegue en entornos sin GPU suficiente: por debajo de 11 GB no hay datos de VRAM minima; la model card no documenta ejecucion en CPU ni en RAM del sistema.
- No hay datos de evaluacion en benchmarks estandar de razonamiento general (MMLU, GSM8K, BBH, etc.) publicados en la informacion disponible; la evaluacion se limita a codigo, tool calling y ejercicios de programacion.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; la version consultada se publico el 26 de diciembre de 2026 y se actualizo el 27 de diciembre de 2026, por lo que la madurez y estabilidad del formato aun estan por verificar.

## Enlaces

- Hugging Face: https://huggingface.co/poisonxa/PXA-Zoom-Mini-PXQS
- MotorPXA (GitHub): https://github.com/poisonxa16/pxa
- Modelo base Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo origen Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio PXQS de la familia Qwen4-35B-A3B: https://huggingface.co/poisonxa/PXA-Qwen4-35B-A3B-PXQS
- Drafting (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
