# ray0rf1re/hyperNix.4.0.2-nano-hf

## Resumen

hyperNix.4.0.2-nano-hf es un modelo de lenguaje conversacional de 3,48 millones de parametros, entrenado desde cero por el autor ray0rf1re (Blaze Industries) sobre su arquitectura propietaria HyperNix0xV3. Se trata de una copia en formato Transformers del checkpoint nativo ray0rf1re/hyperNix.4.0.2-nano, obtenida por afinamiento (fine-tuning) supervisado adicional a partir del modelo base ray0rf1re/hyperNix.4.0.2-nano-core. La ficha se publica bajo la libreria `hypernix` y requiere cargar codigo remoto (`trust_remote_code=True`).

El modelo esta orientado a generacion de texto y conversacion en un unico idioma (ingles), con una ventana de contexto de 1.664 tokens y un formato de chat ChatML. Su etapa de entrenamiento mas reciente consumio aproximadamente 36 millones de tokens en 169 pasos sobre una unica NVIDIA GeForce GTX 1080 de 8 GB, lo que lo situa en la categoria de "small language model" de investigacion reproducible en hardware de consumo.

Su relevancia radica en el ejercicio de trazabilidad: proporciona curvas de perdida, registros de TensorBoard, desglose de datos por conjunto y comparativas con versiones anteriores del mismo linaje. No obstante, los propios ejemplos sin editar de la model card muestran fallos graves de aritmetica (responde que 12 + 30 = 66), codigo roto y mezcla de caracteres de otros alfabetos, por lo que debe considerarse un artefacto de investigacion y no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HyperNix0xV3 (implementacion propia de la libreria `hypernix`; no se detalla si es transformer, SSM o hibrida) |
| Parametros totales | 3.481.172 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.664 tokens |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia de referencia en fp32) |
| Idiomas soportados | ingles (en) |
| Licencia | other / mitnc-1.0 (MITNC-1.0, enlace a LICENSE en el repo) |
| Formato de pesos | safetensors (copia Transformers; existe checkpoint nativo en el repo original) |

## Arquitectura y entrenamiento

La arquitectura se identifica unicamente como HyperNix0xV3, definida en la libreria `hypernix` (version 0.73.3) y con soporte para carga mediante `hypernix.wrap`. La model card no especifica si se trata de un transformer clasico, un hibrido o una variante de espacio de estados, ni detalla el numero de capas, dimensiones ocultas o mecanismos de atencion. El entrenamiento se realizo desde cero, en precision fp32, sobre una sola GPU NVIDIA GeForce GTX 1080 (8 GB) con un Intel Core i7-7700 y 32 GB de RAM, bajo PyTorch 2.14.1+cu126 y CUDA 12.6.

La etapa de afinamiento recogida en esta ficha consumio 35.995.648 tokens en 169 pasos, con un tamaño de contexto de 1664 y 212.992 tokens por paso, durante 1,6 horas. El optimizador fue PressureCookerV7 en modo balanced, con momento en fp32 y pico de learning rate de 0.0004. La perdida en validacion evoluciono de 3,707 a 3,386. El calculo de la perdida se restringio a los tokens del asistente. Los datos se transmitieron en streaming y se reparten asi: datos personalizados de aritmetica, hechos numericos, identidad y pequenas funciones Python (4.000.256 tokens), 1.500 citas de Abirate/english_quotes convertidas en turnos de chat (401.024 tokens), HuggingFaceTB/smoltalk2 (31.239.936 tokens) y scryptiam/anime-waifu-personality-chat (354.432 tokens). El modelo base original se entreno ademas con fineweb-edu, AO3-2020, Stack v3 y Nemotron-Pretraining-SFT-v1.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles con formato ChatML.
- Ajuste conversacional mediante SFT sobre datos de dialogo (smoltalk2) y personalidad (waifu_chat).
- Prompt de sistema y plantilla de chat: `apply_chat_template` y `generate` ya aplican el formato ChatML y los tokens de parada (IDs 2 y 0).
- Capacidades aritmeticas y de hechos numericos muy limitadas: la model card advierte explicitamente de errores en aritmetica, hechos y codigo.
- Generacion de fragmentos de Python de funciones pequenas: calidad baja, con ejemplos publicados que contienen sintaxis invalida.
- Identidad del modelo: puede responder preguntas sobre su propia naturaleza, aunque con respuestas inestables.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles; los ejemplos publicados muestran contaminacion con caracteres no latinos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion reproducible de arquitecturas propias: el modelo permite ejecutar de principio a fin el pipeline `hypernix` sobre hardware de consumo (una GTX 1080) y comparar curvas de perdida con versiones anteriores del linaje.
- Pruebas de juguete para validar infraestructura de inferencia: sirve como modelo de humo para verificar integraciones de `generate`, `apply_chat_template` y tokens de parada antes de pasar a modelos mayores.
- Experimentos docentes sobre SFT con perdida restringida a tokens del asistente: la model card documenta el detalle (loss on assistant tokens only), util para cursos o talleres.
- Evaluacion de estrategias de muestreo: el ejemplo recomienda repetition_penalty 1.15, temperature 0.7 y top_p 0.9; util para demostrar el efecto del colapso en modelos muy pequenos.
- Reproduccion de benchmarks zero-shot con lm-evaluation-harness y ArithMark: los resultados comparativos entre versiones (HellaSwag 27,05, ARC-E 31,44, ARC-C 20,82, PIQA 54,95, AM-3 30,00) permiten comparar configuraciones de entrenamiento.
- Chat con personalidad de investigacion: con los prompts de personalidad incluidos en CHAT_FORMAT.md se pueden desplegar demos de conversacion, siempre con expectativas muy reducidas y sin uso en produccion.

## Benchmarks y rendimiento

Datos publicados en la model card (zero-shot, fp32, lm-evaluation-harness con acc_norm y scripts de ArithMark de AxiomicLabs, ejecutados localmente mediante `hypernix.wrap`):

| Modelo | Int Index | HellaSwag | ARC-E | ARC-C | PIQA | ArithMark-4 | AM-3 |
|---|---|---|---|---|---|---|---|
| hyperNix.4.0.1-nano | n/a | 26,99 | 33,46 | 22,10 | 53,70 | n/a | 28,70 |
| hyperNix.4.0.1-nano-core | n/a | 26,83 | 31,36 | 21,42 | 53,70 | n/a | 27,80 |
| hyperNix.4-nano | n/a | 26,41 | 31,99 | 22,10 | 55,06 | n/a | 29,20 |
| hyperNix.4.0.2-nano-core | 3,69 | 26,81 | 32,45 | 20,90 | 53,21 | n/a | 28,80 |
| hyperNix.4.0.2-nano | 4,71 | 27,05 | 31,44 | 20,82 | 54,95 | n/a | 30,00 |

Los valores de HellaSwag, ARC-E, ARC-C y PIQA se sitúan cerca del azar o ligeramente por encima, en linea con lo esperable en un modelo de 3,5 millones de parametros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; con 3,48 millones de parametros en fp32 el peso ocupa del orden de 14 MB, por lo que la huella practica vendra dominada por el framework.
- GPU recomendadas: el propio entrenamiento se realizo en una NVIDIA GeForce GTX 1080 (8 GB), lo que demuestra que cualquier GPU de gama media o alta es suficiente.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna; el entrenamiento se hizo en una GTX 1080.
- Opciones de despliegue: `hypernix[wrap]==0.73.3` con `hypernix.wrap.from_pretrained`; transformadores con `trust_remote_code=True`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Resultado destacado |
|---|---|---|---|---|
| hyperNix.4.0.2-nano (este) | 3.481.172 | 1.664 tokens | mitnc-1.0 | HellaSwag 27,05; PIQA 54,95; AM-3 30,00 |
| hyperNix.4.0.2-nano-core | no disponible | 1.664 tokens (segun la ficha del linaje) | mitnc-1.0 | HellaSwag 26,81; PIQA 53,21; AM-3 28,80 |
| hyperNix.4.0.1-nano | no disponible | no disponible | mitnc-1.0 (segun linaje) | HellaSwag 26,99; PIQA 53,70; AM-3 28,70 |
| hyperNix.4-nano | no disponible | no disponible | no disponible | HellaSwag 26,41; PIQA 55,06; AM-3 29,20 |

No se han identificado en la informacion proporcionada modelos comparables de terceros con parametros y contexto similares.

## Limitaciones y advertencias

- Modelo de investigacion muy pequeno: la propia model card advierte de hechos erroneos, codigo roto y aritmetica incorrecta; en los ejemplos sin editar responde que 12 + 30 = 66 y genera funciones Python con sintaxis invalida.
- Riesgo alto de alucinacion y de repeticion: el autor recomienda usar repetition_penalty alrededor de 1.15 porque, sin ella, el modelo entra en bucles.
- Contaminacion linguistica: aparecen caracteres no latinos en algunas salidas, pese a estar etiquetado solo como ingles.
- Contexto muy corto (1.664 tokens) y ausencia de token BOS.
- Sin ajuste de seguridad: no hay alineamiento de seguridad documentado.
- Licencia MITNC-1.0: es una licencia "other" no estandar; deben revisarse los terminos del fichero LICENSE antes de cualquier uso comercial o redistribucion.
- Requiere codigo remoto (`trust_remote_code=True`) y la libreria `hypernix` version 0.73.3, lo que anade una dependencia poco comun y no auditada de forma independiente.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en la comunidad.

## Enlaces

- Hugging Face (copia Transformers): https://huggingface.co/ray0rf1re/hyperNix.4.0.2-nano-hf
- Checkpoint nativo asociado: https://huggingface.co/ray0rf1re/hyperNix.4.0.2-nano
- Modelo base: https://huggingface.co/ray0rf1re/hyperNix.4.0.2-nano-core
- Modelo precursor del linaje: https://huggingface.co/ray0rf1re/hyperNix.4-nano-core
- Licencia MITNC-1.0: https://github.com/the-shop/mitnc/blob/main/LICENSE
- Fichero de formato de chat: CHAT_FORMAT.md (en el repositorio de Hugging Face)
- Ejemplos de chat: examples/ (en el repositorio de Hugging Face)
- Dataset smoltalk2: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
- Dataset anime-waifu-personality-chat: https://huggingface.co/datasets/scryptiam/anime-waifu-personality-chat
- Dataset english_quotes: https://huggingface.co/datasets/Abirate/english_quotes
