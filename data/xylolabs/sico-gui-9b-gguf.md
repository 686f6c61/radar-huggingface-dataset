# Xylolabs/Sico-GUI-9B-GGUF

## Resumen

Sico-GUI-9B-GGUF es la version cuantizada para llama.cpp del modelo multimodal Sico-GUI-9B de Microsoft Sico, un agente de interfaz grafica orientado a Android que observa la pantalla del dispositivo mediante capturas y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. La cuantizacion la publica Xylolabs y esta generada con OBS/GPTQ sobre el checkpoint `39b3cf47132f` del modelo base, con 8.953.803.264 parametros declarados en los metadatos del Hub.

El modelo parte de Qwen3.5-9B y se fine-tunea a lo largo de siete rondas de co-evolucion datos-modelo, un enfoque en el que las interacciones del agente retroalimentan el siguiente conjunto de datos de entrenamiento. Su relevancia actual radica en que ofrece capacidades de agente GUI multimodal de 9B parametros en formato GGUF, con cuantizaciones desde 3,52 GB (IQ2_M) hasta 9,53 GB (Q8_0), lo que permite ejecutar inferencia local en hardware de consumo.

La ficha recoge los datos de la model card del repositorio cuantizado, que a su vez incorpora la descripcion del modelo base original de Microsoft. No se dispone de informacion sobre los idiomas soportados ni de resultados de benchmarks publicados de tareas GUI en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto a texto) |
| Parametros totales | 8.953.803.264 (9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ2_M, IQ3_XXS, IQ3_XS, Q3_K_M, IQ3_M, IQ4_XS, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyectores mmproj en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado para llama.cpp) |
| Modelo base | Qwen/Qwen3.5-9B (via microsoft/Sico-GUI-9B) |
| Entradas | Tarea del usuario (texto), captura de pantalla actual, resumen de pasos previos |
| Salidas | Bloque de razonamiento y resumen de paso, seguido de una llamada a herramienta con accion JSON etiquetada en XML |
| Tamano del repositorio | 63,7 GB |
| Descargas | 20.896 |

## Arquitectura y entrenamiento

Sico-GUI-9B es un modelo de lenguaje multimodal decoder-only que procesa imagen y texto y produce texto. Se fine-tunea desde Qwen3.5-9B en siete rondas de co-evolucion datos-modelo, un bucle cerrado en el que la experiencia de interaccion del agente se convierte en datos de entrenamiento que refinan el modelo para la siguiente ronda. El entrenamiento se realizo entre octubre y noviembre de 2026 con 8 GPU NVIDIA H20 durante 4,5 dias en total, y el modelo se publico el 4 de diciembre de 2026.

Las cuantizaciones GGUF las ha generado Xylolabs mediante OBS/GPTQ y se acompanan de los proyectores multimodales `mmproj-BF16.gguf` y `mmproj-Q8_0.gguf`. La model card no detalla la composicion del dataset de entrenamiento, ni si hubo RLHF o DPO, ni innovaciones tecnicas adicionales mas alla del esquema de co-evolucion.

La model card incluye una tabla de fidelidad de cuantizacion medida en NVIDIA H200 con llama.cpp (`-ngl 99`) frente a BF16 sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | Ans7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| IQ2_M | 3,52 GB | 0,199712 | 80,67 % | 0,160298 | 0,186978 | 81,41 % | 6/7 |
| IQ3_XXS | 4,14 GB | 0,094352 | 86,21 % | 0,074334 | 0,089381 | 86,96 % | 7/7 |
| IQ3_XS | 4,25 GB | 0,091607 | 86,22 % | 0,071783 | 0,086133 | 87,30 % | 7/7 |
| Q3_K_M | 4,43 GB | 0,084603 | 86,71 % | 0,067749 | 0,078424 | 87,58 % | 7/7 |
| IQ3_M | 4,83 GB | 0,054202 | 89,22 % | 0,044486 | 0,050598 | 90,08 % | 6/7 |
| IQ4_XS | 5,22 GB | 0,027081 | 93,05 % | 0,019904 | 0,022109 | 93,36 % | 7/7 |
| IQ4_NL | 5,79 GB | 0,019130 | 93,99 % | 0,014631 | 0,017040 | 94,43 % | 7/7 |
| Q4_K_M | 5,79 GB | 0,017789 | 94,66 % | 0,012566 | 0,015337 | 94,88 % | 6/7 |
| Q5_K_M | 6,87 GB | 0,007015 | 96,81 % | 0,004523 | 0,004830 | 96,91 % | 6/7 |
| Q6_K | 7,78 GB | 0,003916 | 97,52 % | 0,002961 | 0,002382 | 97,69 % | 6/7 |
| Q8_0 | 9,53 GB | 0,002765 | 98,32 % | 0,001541 | 0,001251 | 98,23 % | 6/7 |

## Capacidades

- Percepcion visual de capturas de pantalla de Android y toma de decisiones a partir de ellas.
- Generacion de acciones estructuradas para controlar la interfaz: tap, type, scroll, navigate y answer, emitidas como llamada a herramienta con JSON etiquetado en XML.
- Modo de razonamiento explicito por paso: la salida incluye un bloque de razonamiento y un resumen de paso antes de la accion.
- Ejecucion de tareas GUI de extremo a extremo con memoria de pasos previos (el modelo recibe resumenes de acciones anteriores).
- Soporte de tool calling segun el formato de accion documentado.
- Uso multi-turno en bucle de agente: observa, decide, actua y vuelve a observar.
- Capacidades multilingues: no disponible.
- Otras capacidades especiales (voz, vision general, generacion de codigo): no disponible.

## Casos de uso

- Automatizacion de flujos de Android en pruebas de calidad: el agente puede recorrer una aplicacion paso a paso a partir de capturas y ejecutar acciones para validar pantallas y transiciones en pipelines de CI.
- Asistentes de accesibilidad: interpretacion de la pantalla y ejecucion de acciones basicas (pulsar, escribir, desplazarse) a partir de una instruccion en lenguaje natural.
- RPA movil: ejecucion de tareas repetitivas en apps (formularios, busquedas, navegacion) sustituyendo scripts fragiles basados en coordenadas por decisiones sobre la captura actual.
- Agentes de navegacion web en Android: combinacion de scroll y tap para completar tareas de consulta o compra dentro de un navegador movil.
- Investigacion en agentes GUI: base practica para evaluar tecnicas de co-evolucion datos-modelo y comparar rondas de fine-tuning con un modelo de 9B ejecutable en local.
- Prototipado en estaciones de trabajo sin GPU de servidor: gracias a las cuantizaciones IQ4_XS (5,22 GB) y Q4_K_M (5,79 GB) puede ejecutarse con llama.cpp en GPU de consumo para demos interactivas.
- Generacion de datos sinteticos de interaccion: las trazas de razonamiento y acciones del modelo pueden servir como material de entrenamiento para el siguiente ciclo de datos.
- Despliegue de servidor compatible con endpoints: la libreria GGUF y llama-server permiten exponer el modelo como servicio para integrarlo en un orquestador de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica tabla disponible es la de fidelidad de cuantizacion frente a BF16 (KL y top-1 sobre WikiText-2, chat y texto reservado, mas un indicador Ans7), incluida en el apartado de arquitectura y entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: segun el tamano del archivo GGUF mas el proyector multimodal (mmproj-Q8_0). Rango aproximado de 3,5 GB (IQ2_M) a 9,5 GB (Q8_0) para los pesos, con margen adicional para el contexto KV (la ventana de 262.144 tokens incrementa la memoria necesaria de forma notable con contextos largos).
- Cabe en GPU de consumo: IQ2_M, IQ3_XXS, IQ3_XS, Q3_K_M, IQ3_M, IQ4_XS y IQ4_NL encajan teoricamente en tarjetas de 8 GB; Q4_K_M, Q5_K_M y Q8_0 requieren 12 GB o mas.
- GPU recomendadas: no se proporcionan recomendaciones especificas; la model card documenta mediciones en NVIDIA H200.
- Opciones de despliegue: llama.cpp (llama-server con `-hf Xylolabs/Sico-GUI-9B-GGUF:Q4_K_M --mmproj mmproj-Q8_0.gguf --jinja`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Sico-GUI-9B-GGUF (este) | 9B | 262.144 | MIT | GGUF en Hugging Face | Cuantizado con OBS/GPTQ, proyectores mmproj incluidos |
| microsoft/Sico-GUI-9B | 9B | 262.144 | MIT | Pesos completos en Hugging Face | Modelo base original, mismas capacidades sin cuantizar |
| microsoft/Sico-GUI-4B | 4B | no disponible | MIT | Hugging Face | Mismo framework de co-evolucion con menor tamano |
| microsoft/Sico-GUI-2B | 2B | no disponible | MIT | Hugging Face | Variante ligera de la familia |
| microsoft/Sico-GUI-0.8B | 0,8B | no disponible | MIT | Hugging Face | Variante minima de la familia |

No se dispone de datos comparativos de rendimiento frente a alternativas de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en control de interfaz Android; su comportamiento en otras plataformas o tareas generales no esta documentado.
- Riesgo de alucinacion en la interpretacion de pantallas y en la eleccion de acciones: la informacion de la model card no incluye tasas de exito ni evaluacion de seguridad de acciones.
- Idiomas soportados no disponibles: no puede garantizarse el comportamiento en castellano u otros idiomas sin evaluacion propia.
- El contexto de 262.144 tokens consume memoria KV considerable; en GPU de consumo habra que limitar el contexto efectivo.
- Licencia MIT declarada por el autor de la cuantizacion; conviene verificar los terminos del modelo base Qwen3.5-9B, dado que la model card no aclara condiciones adicionales.
- Las cuantizaciones con fidelidad baja (IQ2_M, 80,67 % de top-1 frente a BF16) pueden degradar la precision de decisiones de agente; la tabla Ans7 muestra 6/7 en varias cuantizaciones, lo que indica que conviene validar la cuantizacion elegida en la tarea concreta.
- No hay informacion sobre sesgos conocidos.
- El bloque de razonamiento se emite por defecto segun la descripcion de salidas; en aplicaciones sensibles a latencia puede ser necesario controlar su longitud.

## Enlaces

- Hugging Face (modelo cuantizado): https://huggingface.co/Xylolabs/Sico-GUI-9B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/microsoft/Sico-GUI-9B
- Variantes de la familia: https://huggingface.co/microsoft/Sico-GUI-0.8B , https://huggingface.co/microsoft/Sico-GUI-2B , https://huggingface.co/microsoft/Sico-GUI-4B
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-9b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Sico de Microsoft: https://github.com/microsoft/Sico
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Codigo del harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Publicacion de Microsoft Research sobre auto-mejora agentica: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
