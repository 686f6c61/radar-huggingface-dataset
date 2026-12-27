# uditsdw/Inkling-2-Small-Power-Systems-LoRA-v2

## Resumen

Inkling-2-Small-Power-Systems-LoRA-v2 es un adaptador LoRA desarrollado por uditsdw sobre el modelo base thinkingmachines/Inkling-2-Small (Thinking Machines Lab). Su objetivo es especializar un modelo general de generacion de texto para escribir scripts de pandapower que respondan a preguntas de analisis de sistemas electricos de potencia, como evaluar si la perdida de una linea sobrecarga otra.

El modelo base es un mixture-of-experts de 594.000 millones de parametros (unos 500 GB de VRAM en su version principal). El adaptador se ha entrenado en dos rondas de supervised fine-tuning con Tinker, con rango LoRA 32 y alpha 32, y se distribuye en formato PEFT. Segun la model card, mejora el porcentaje de problemas resueltos en PowerCodeBench del 31,4% al 52,0%, aunque con un coste medible en conocimiento general (MMLU-Pro baja de 88,0% a 83,7%).

Es relevante porque muestra un caso concreto de especializacion vertical sobre un modelo de razonamiento grande: un adaptador de bajo coste relativo puede duplicar la tasa de exito en una tarea tecnica de dominio acotado, manteniendo competencias generales de codigo e instrucciones. El repo ocupa 16,7 GB y acumula 2 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base mixture-of-experts; adapta capas MoE y atencion |
| Parametros totales | 594.000 millones (modelo base); adaptador LoRA de rango 32 no cuantificado en la informacion disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card advierte que el servidor debe soportar adaptadores sobre capas de expertos cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (mas politica de uso aceptable de Thinking Machines Lab) |
| Formato de pesos | Safetensors en formato PEFT/LoRA (rango 32, alpha 32) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre thinkingmachines/Inkling-2-Small, un modelo base de arquitectura mixture-of-experts con 594.000 millones de parametros. El LoRA, con rango 32 y alpha 32, modifica tanto las capas de atencion como las capas de expertos del MoE. Los pesos se exportaron desde Tinker en formato PEFT y, segun el autor, no se han cargado fuera de Tinker.

El entrenamiento fue supervised fine-tuning en dos rondas con Tinker. La primera ronda uso 12.087 ejemplos de sistemas electricos y alcanzo el 48% en PowerCodeBench. La segunda ronda partio de ese punto y uso 16.837 ejemplos en un solo pase (132 pasos, batch size 128, learning rate maximo 3e-5). De estos, 1.700 ejemplos son generales, provenientes de Tulu 3 personas (Ai2, ODC-BY), OpenScience (NVIDIA, CC BY 4.0) y OASST2 (OpenAssistant, Apache 2.0). El dataset publicado es uditsdw/pandapower-power-systems-sft.

Segun la model card, el entrenamiento y la evaluacion del adaptador se hicieron con el modo de razonamiento desactivado (effort 0). No se describe el uso de RLHF ni DPO en la informacion disponible. El autor advierte que el proceso no fue ciego: los ejemplos nuevos se eligieron tras observar los tipos de problema fallados por una version anterior, y se eliminaron 12 ejemplos de la primera ronda con codigo equivalente a respuestas del benchmark.

## Capacidades

- Generacion de codigo Python especializado en pandapower para analisis de sistemas electricos de potencia: flujo de carga AC, flujo de carga DC, contingencias, flujo de carga optimo y cambios secuenciales.
- Resolucion de tareas de dominio como comparar flujos de carga optimos, series temporales de estados de red, estimacion de estado y diagnostico y reparacion de scripts.
- Seguimiento de instrucciones de formato estricto: la model card recomienda mensajes de sistema que piden devolver solo codigo pandapower ejecutable sin explicaciones.
- Generacion de texto y codigo general, con competencias mantenidas en HumanEval (95,1%) e IFEval (83,4%) tras el ajuste.
- Razonamiento matematico de nivel escolar conservado en GSM8K (96,2%).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: el modelo declara solo ingles; no disponible para otros idiomas.
- Capacidades de vision o audio: no disponibles; la model card indica que solo se probo con texto y no se verifico la entrada de imagenes.

## Casos de uso

- Evaluacion de contingencias N-1: el modelo genera scripts que ponen una linea fuera de servicio y ejecutan un flujo de carga AC para comprobar si otra linea queda sobrecargada, con una tasa de exito del 84% en este tipo de problemas segun PowerCodeBench.
- Flujo de carga DC y AC en pipelines de analisis: genera codigo ejecutable para calcular estados de red sobre casos estandar (por ejemplo IEEE 14-bus), util como borrador revisable por un ingeniero.
- Flujo de carga optimo (OPF): produce scripts de OPF con un 82% de acierto en PowerCodeBench, adecuado para generar prototipos de despacho economico antes de validacion humana.
- Analisis de series temporales de red: con un 75% de exito en problemas de series temporales, sirve para generar codigo que simule perfiles de carga o generacion a lo largo del tiempo.
- Diagnostico y reparacion de scripts pandapower: con un 81% de acierto en problemas de diagnostico, puede asistir a un ingeniero proponiendo correcciones a codigo que falla, siempre en sandbox.
- Comparativa de casos de red y estimacion de estado: con tasas de 49% y 35% respectivamente, es util como generador de borradores exploratorios en entornos de investigacion, no como fuente fiable sin revision.
- Generacion asistida de codigo general: mantiene HumanEval al 95,1%, por lo que puede usarse como asistente de codigo Python fuera del dominio, aunque el adaptador no se diseno para ello.

## Benchmarks y rendimiento

PowerCodeBench (un intento por problema, diciembre de 2026; 2.000 problemas):

| Metrica | Inkling 2 Small | Este adaptador |
|---|---:|---:|
| Problemas resueltos | 31,4% (627 de 2.000) | 52,0% (1.039 de 2.000) |

Desglose por tipo de problema en PowerCodeBench:

| Tipo de problema | Antes | Despues |
|---|---:|---:|
| Cambios secuenciales | 61% | 90% |
| Flujo de carga DC | 53% | 88% |
| Contingencia | 55% | 84% |
| Flujo de carga | 61% | 82% |
| Flujo de carga optimo | 47% | 82% |
| Diagnosticar y corregir | 58% | 81% |
| Comparar flujos de carga optimos | 52% | 75% |
| Series temporales | 28% | 75% |
| Comparar casos | 41% | 49% |
| Estimacion de estado | 4% | 35% |
| Correccion tras contingencia | 2% | 23% |
| Paralelo | 2% | 9% |
| Flujo de carga y despues cortocircuito | 3% | 6% |
| Cortocircuito trifasico | 4% | 6% |
| Cortocircuito bifasico | 2% | 6% |

Habilidades generales (modo de razonamiento desactivado en ambas ejecuciones):

| Test | Antes | Despues |
|---|---:|---:|
| IFEval (seguimiento de instrucciones) | 84,7% | 83,4% |
| HumanEval (codigo general) | 95,7% | 95,1% |
| GSM8K (matematicas escolares) | 97,6% | 96,2% |
| MMLU-Pro (2.000 preguntas) | 88,0% | 83,7% |

Notas de interpretacion de la model card: las dos ejecuciones no usaron los mismos ajustes (el original con razonamiento activado y 221 respuestas cortadas por limite de longitud; este adaptador con razonamiento desactivado y effort 0). Al ejecutar de nuevo los scripts guardados en otro equipo se obtuvieron 1.040 aciertos. El autor tambien reporta una caida en PowerGridBench, su proprio examen, cuyos resultados no se publican hasta que expertos revisen las preguntas. PowerCodeBench es obra de Hui Wu, Xiaoyang Wang y Zhong Fan (CC BY 4.0).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; el modelo base tiene 594.000 millones de parametros y su version principal necesita aproximadamente 500 GB de GPU.
- GPU recomendadas: no disponible de forma especifica; el requisito de unos 500 GB excluye GPUs consumer y exige nodos multi-GPU de clase A100/H100 con memoria agregada suficiente.
- Cabe en GPU consumer: no, salvo mediante tecnicas de offloading o cuantizacion no documentadas en la informacion disponible.
- Opciones de despliegue: Tinker (unico entorno en el que se ha cargado segun el autor); el software de servicio debe soportar adaptadores LoRA sobre este modelo, incluido soporte de adaptadores sobre capas de expertos cuantizadas. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en PowerCodeBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Small-Power-Systems-LoRA-v2 | 594.000 millones (base MoE) + adaptador LoRA rango 32 | No disponible | 52,0% (1.039/2.000) | Apache 2.0 | Hugging Face (2 descargas) |
| Inkling 2 Small (base) | 594.000 millones | No disponible | 31,4% (627/2.000) | Apache 2.0 | Hugging Face (thinkingmachines/Inkling-2-Small) |
| Alternativas especializadas en pandapower de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada. La comparativa mas directa es con el modelo base, sobre el que el adaptador gana 20,6 puntos en PowerCodeBench pero pierde 4,3 puntos en MMLU-Pro, 1,4 en GSM8K y 0,6 en HumanEval.

## Limitaciones y advertencias

- Evaluacion no ciega: los ejemplos de entrenamiento nuevos se seleccionaron a partir de los fallos de una version anterior, lo que puede inflar las mejoras reportadas.
- 12 ejemplos de la primera ronda tenian codigo equivalente a respuestas del benchmark y se eliminaron antes de la segunda; la primera ronda tambien incluyo 116 preguntas y respuestas de ingenieria cuyos terminos de reutilizacion no se verificaron y no estan en el dataset publicado.
- Alucinacion de funciones: el modelo a veces llama a funciones de pandapower que no existen, sobre todo al construir una red a partir de una descripcion.
- Fallos de cortocircuito: los scripts de cortocircuito suelen fallar cuando la red carece de datos de falta; las tasas de exito en problemas de cortocircuito se quedan en el 6%.
- Solo entrenado y probado con razonamiento desactivado; el comportamiento con razonamiento activado no esta probado.
- Solo probado con texto; la entrada de imagenes no se verifico.
- Las respuestas estan orientadas a pandapower 3.4.0 y pueden no funcionar con otras versiones.
- No se ha cargado fuera de Tinker; antes de planificar un despliegue hay que comprobar que el software de servicio soporta adaptadores sobre las capas de expertos cuantizadas.
- Requisitos de memoria elevados derivados del modelo base: unos 500 GB de GPU para la version principal.
- Uso en produccion: el autor recomienda ejecutar los scripts en sandbox y no usar los resultados para decisiones de operacion o proteccion sin revision de un ingeniero.
- Licencia Apache 2.0, la misma que el modelo base, pero el adaptador cambia el comportamiento del modelo original de Thinking Machines Lab, que publica ademas una politica de uso aceptable que debe respetarse.
- Solo idioma ingles declarado; no disponible para otros idiomas.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/uditsdw/Inkling-2-Small-Power-Systems-LoRA-v2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Dataset de entrenamiento: https://huggingface.co/datasets/uditsdw/pandapower-power-systems-sft
- Tinker (plataforma de entrenamiento): https://thinkingmachines.ai/tinker/
- Pandapower: https://www.pandapower.org/
- Politica de uso aceptable de Thinking Machines Lab: https://thinkingmachines.ai/model-acceptable-use-policy
- Dataset Tulu 3 personas: https://huggingface.co/datasets/allenai/tulu-3-sft-personas-instruction-following
- Dataset OpenScience de NVIDIA: https://huggingface.co/datasets/nvidia/OpenScience
- Dataset OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2
