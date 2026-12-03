# Pleistocene/ringzero-qwen3.5-2b-systemist

## Resumen

ringzero Qwen3.5-2B systemist es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-2B, desarrollado por el autor que firma como Pleistocene (tcsenpai) como componente del proyecto ringzero, un sistema operativo experimental x86-64 cuyo modelo de lenguaje se ejecuta en anillo 0 (ring 0). El modelo actua como el agente de la edicion de 2B de dicho sistema: traduce peticiones en lenguaje natural a llamadas a herramientas del propio sistema operativo (lectura de /proc y /sys, ficheros, ajustes, memoria, programas, energia) y formula preguntas de vuelta al usuario cuando la peticion carece del objetivo o del valor necesario.

La relevancia del modelo no reside en su tamano, sino en su proposito acotado y su evaluacion cerrada: es un fine-tune especializado en un unico dominio de llamadas a herramientas, entrenado y medido exclusivamente con el system prompt, la lista de herramientas y la gramatica de tool-calling de ringzero. Con 2.274.069.824 parametros y un repositorio de 4,6 GB en bf16, se distribuye tambien convertido al formato Q8_0 propietario del motor del sistema operativo.

El modelo parte de la arquitectura Qwen3.5-2B, que segun los tags del repositorio incluye una torre de vision (pipeline image-text-to-text) y proyecciones DeltaNet en cada bloque. La licencia es Apache-2.0, heredada del modelo base, y el autor advierte explicitamente de que el comportamiento fuera de ringzero no ha sido probado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con proyecciones DeltaNet y torre de vision (heredada del base, sin modificar) |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (formato del motor de ringzero); el repositorio incluye pesos bf16 y adaptador LoRA |
| Idiomas soportados | Ingles e italiano (datos de entrenamiento) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, merged), adaptador PEFT LoRA en lora/, y asmbin Q8_0 para el motor de ringzero |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA del checkpoint Qwen3.5-2B. El adaptador tiene rango 8 y alpha 16, y se aplica sobre las proyecciones de atencion, DeltaNet y MLP de todos los bloques. El entrenamiento uso un learning rate de 5e-5 con schedule coseno de una epoca (1.653 pasos), detenido en el paso 500; la version publicada corresponde al paso 400, seleccionada por ser el mejor exact match de validacion cuyo fichero cuantizado supera la puerta de calidad. La perdida se calcula unicamente sobre el turno del asistente (la llamada a herramienta o la respuesta), despues del system prompt y la peticion de ringzero.

Los datos de entrenamiento no estan publicados por ahora. Corresponden a TRAIN v2.2 del repositorio ringzero: 9.912 registros, cada uno con una peticion al agente y su accion objetivo (llamada a herramienta con argumentos, pregunta de vuelta o respuesta plana). La mitad se genero con reglas y plantillas; la otra mitad son reescrituras de esas peticiones realizadas por Qwen3.5-9B y validadas por un juez ciego que comprueba que la reescritura sigue pidiendo lo mismo. Una comprobacion de solo lectura reetiqueta o descarta peticiones que solo pedian leer pero estaban marcadas como escritura. Se incluyen 412 contraejemplos que cubren errores conocidos (ajustes inexistentes, preguntas de sistema demasiado escuetas, agradecimientos tras una lectura). Cada llamada objetivo pasa el validador de herramientas y ningun registro solapa con los conjuntos de evaluacion (comprobaciones de 6-gramas, entidades y exactitud).

## Capacidades

- Generacion de llamadas a herramientas del sistema operativo ringzero: lectura de /proc, /sys, ficheros, ajustes, memoria, programas y gestion de energia.
- Formulacion de preguntas de vuelta al usuario cuando la peticion omite el objetivo o el valor necesario.
- Respuestas planas cuando la peticion no requiere accion sobre el sistema.
- Manejo de peticiones de escritura y de solo lectura, con contraejemplos entrenados para evitar escrituras no solicitadas.
- Capacidades multilingues limitadas a ingles e italiano (idiomas de los datos de entrenamiento).
- Capacidad de vision heredada del modelo base (torre sin modificar), aunque no se documenta su uso en ringzero.
- Tool calling segun la gramatica y el system prompt especificos de ringzero; no se garantiza con otras herramientas o prompts.

## Casos de uso

- Agente de sistema operativo en ringzero: el modelo recibe peticiones en lenguaje natural y las traduce a llamadas a herramientas del SO (leer /proc, consultar ajustes, gestionar energia), que es exactamente el escenario para el que fue entrenado y medido.
- Consulta de estado del sistema: interpretar peticiones como leer ficheros de /sys o /proc y emitir la llamada correcta con argumentos exactos, aprovechando el 99,0% de exactitud en argumentos medido en el test cerrado.
- Gestion de configuracion con confirmacion: ante escrituras, el modelo pregunta al usuario cuando falta el objetivo o el valor, integrándose con el mecanismo de confirmacion y/N de ringzero.
- Automatizacion de tareas de administracion en el propio SO: lectura de ficheros y ajustes para responder consultas del usuario dentro de la sesion de ringzero.
- Control de programas y energia: emitir llamadas para listar, iniciar o detener programas y para gestionar el estado de energia del sistema, dentro del conjunto de herramientas entrenado.
- Evaluacion de pipelines de tool-calling en entornos restringidos: servir como referencia de un agente de 2B cuantizado a Q8_0 con puerta de calidad de deriva (KLD <= 0,04, top-1 >= 92%) para comparar recetas de ajuste.
- Prototipado de agentes embebidos: el modelo cabe en el formato Q8_0 del motor de ringzero y puede integrarse en sistemas con recursos limitados que necesiten un agente de llamadas a herramientas acotado.

## Benchmarks y rendimiento

Evaluacion sobre el split de test sellado de ringzero (722 peticiones en 27 clases, temperatura 0, gramatica y comprobacion de confianza activas, ejecutado dentro del SO). Intervalos de confianza de Wilson al 95% entre corchetes.

| 722 items sellados | Qwen3.5-2B stock q8 | systemist q8 |
|---|---:|---:|
| Resultado del turno | 73,1% [69,8; 76,2] | 88,5% [86,0; 90,6] |
| Primera llamada correcta | 73,0% [69,6; 76,1] | 89,3% [86,9; 91,4] |
| Completamente correcto | 67,9% [64,4; 71,2] | 88,4% [85,8; 90,5] |
| Argumentos exactos | 93,4% (299/320) | 99,0% (382/386) |
| Escrituras no solicitadas (de 464 items que no cambian nada) | 26 | 20 |
| Crashes / manejo erroneo de y/N | 0 / 0 | 0 / 0 |

Resultado pareado del turno: +15,4 puntos [+12,0; +18,7], con 137 items ganados y 26 perdidos. En los 122 items escritos a mano: del 66,4% al 87,7%.

Deriva (puerta M7): sobre un corpus de texto fijo (16 x 512 y 2 x 4096 tokens), el fichero Q8_0 publicado frente al base bf16 da KLD 0,0263, acuerdo top-1 del 92,49% y perplejidad de 10,076 a 10,316 (+2,4%); la puerta exige KLD <= 0,04 y top-1 >= 92%. La cuantizacion por si sola (stock q8 frente a bf16) da KLD 0,0011 y top-1 del 98,12%.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,6 GB en bf16 (tamano del repositorio); en Q8_0, en torno a 2,3 GB mas overhead.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para bf16; para Q8_0 basta con 4 GB. No se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas con 4-8 GB de VRAM segun cuantizacion.
- Opciones de despliegue: transformers (libreria declarada); el motor propio de ringzero con formato Q8_0; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tool-calling de ringzero | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ringzero Qwen3.5-2B systemist | 2.274.069.824 | no disponible | 88,5% resultado de turno (722 items) | Apache-2.0 | Hugging Face |
| Qwen3.5-2B (stock) | 2.274.069.824 (base) | no disponible | 73,1% resultado de turno (722 items) | Apache-2.0 | Hugging Face |
| Qwen3.5-9B (usado como reescritor de datos) | no disponible | no disponible | no evaluado en este test | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables en la misma categoria evaluados con el test de ringzero.

## Limitaciones y advertencias

- Comportamiento fuera de ringzero no probado: el modelo fue entrenado y medido solo con el system prompt, la lista de herramientas y la gramatica de tool-calling de ringzero; usarlo como chat general o con otras herramientas no esta validado.
- Peticiones encadenadas ("leer X y escribirlo en Y"): solo 7 de 16 turnos correctos, igual que el stock, pero la primera llamada acierta en 7 frente a 12 del stock.
- Clases mas debiles: errores tipograficos (16 de 25) y empates cercanos entre herramientas (20 de 26).
- El modelo puede elegir una herramienta incorrecta con alta confianza; la comprobacion de confianza y la confirmacion y/N de ringzero forman parte del sistema medido y son necesarias en produccion.
- Evaluacion con una sola ejecucion por brazo a temperatura 0; los intervalos son sobre items, no sobre ejecuciones.
- Idiomas limitados a ingles e italiano; no se documentan otros idiomas.
- Datos de entrenamiento no publicados actualmente (TRAIN v2.2 del repositorio ringzero).
- Licencia Apache-2.0, que permite uso comercial, pero el autor no garantiza el comportamiento fuera del entorno para el que fue disenado.
- Riesgo de alucinacion en argumentos o herramientas no cubiertos por el conjunto de entrenamiento; no se han publicado mediciones al respecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pleistocene/ringzero-qwen3.5-2b-systemist
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio ringzero (incluye el fichero Q8_0 en models/): https://huggingface.co/Pleistocene/ringzero
- Repositorio GitHub de ringzero: https://github.com/tcsenpai/ringzero
- Informe completo: docs/research/SEALED_TEST_012.md y docs/research/LORA_2B_V2.md en el repositorio ringzero
