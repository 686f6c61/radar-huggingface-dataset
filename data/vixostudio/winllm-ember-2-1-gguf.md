# VixoStudio/WinLLM-Ember-2.1-GGUF

## Resumen

WinLLM-Ember-2.1-GGUF es la distribucion cuantizada en formato GGUF de WinLLM Ember 2.1, un ajuste fino QLoRA de huihui-ai/Qwen2.5-0.5B-Instruct-abliterated-v3 desarrollado por VixoStudio. El modelo forma parte de la linea WinLLM/WinAi y esta pensado como motor de generacion de texto para la aplicacion Android WinAi, orientada a entornos con 2-3 GB de RAM. Su objetivo es resolver tareas matematicas elementales, escribir formulas en LaTeX y explicar los pasos de solucion, ademas de mantener conversacion general.

El ajuste se realizo con QLoRA de 4 bits (NF4 con doble cuantizacion) sobre un conjunto de 3.300 ejemplos con soluciones paso a paso y 900 muestras de dialogo general, con validacion en 96 ejemplos. El modelo parte de una base Qwen2.5 de 0,5B con 494 millones de parametros, una ventana de contexto practica de entre 1.024 y 2.048 tokens segun la model card y plantilla de chat ChatML. El unico archivo publicado es una cuantizacion Q4_K_M de unos 398 MB.

Su relevancia es limitada pero real: demuestra un flujo completo de ajuste fino, fusion de adaptadores, conversion a GGUF y cuantizacion para un modelo de bolsillo que cabe en un movil de gama media y funciona totalmente en local sin conexion. El propio autor advierte de que la variante de 0,5B es inestable en problemas compuestos y recomienda otros modelos de la linea (Spark o Pulse) para tareas complejas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decodificador-only (familia Qwen2.5), ajuste fino QLoRA 4-bit NF4 con LoRA r=16 y alpha=32 |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024-2.048 tokens (segun model card) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Ruso y ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo WinLLM-Ember-2.1-Q4_K_M.gguf, 397.813.024 bytes) |

Metadatos adicionales: SHA-256 del archivo `b75292ffe32b66a2ef92028215731b3f74ac56ee4c0c260dffe93a1959e16a7d`; tamano del repositorio 0,4 GB; plantilla de prompt ChatML; pipeline text-generation; compatibilidad declarada con endpoints; region us.

## Arquitectura y entrenamiento

El modelo base es `huihui-ai/Qwen2.5-0.5B-Instruct-abliterated-v3`, un Qwen2.5-Instruct de 0,5B en el que se ha aplicado un proceso de "abliteration" para eliminar comportamientos de rechazo. Sobre esa base se entreno un adaptador LoRA de rango 16 y alpha 32 durante 220 pasos (1,063 epocas) con secuencia de 512 tokens, batch de 2 y acumulacion de gradiente de 8, tasa de aprendizaje 0,0001 con planificador cosine. El entrenamiento completo costo 1.088,9 segundos y alcanzo un pico de 2,86 GiB de VRAM. El modelo final se obtuvo fusionando el adaptador con la base, convirtiendo a GGUF y cuantizando a Q4_K_M.

El dataset de ajuste se compone de 3.300 ejemplos de tareas con razonamiento paso a paso y 900 muestras de conversacion general, con 96 ejemplos reservados para validacion. Las metricas reportadas son `train_loss` 1,0461 y `eval_loss` 0,8575. No se documenta el numero de tokens totales de entrenamiento, ni la composicion detallada del dataset, ni el uso de RLHF o DPO. No hay innovaciones de atencion, decodificacion especulativa ni mecanismos MoE: es un transformer denso convencional ejecutado mediante llama.cpp.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Resolucion de problemas matematicos elementales: fracciones, porcentajes, ecuaciones lineales y cuadraticas, geometria y simplificacion de expresiones.
- Explicacion de pasos intermedios de solucion en respuestas breves.
- Escritura de formulas en LaTeX.
- Idiomas: ruso e ingles; el ruso es el idioma dominante de la model card y del ajuste.
- Inferencia totalmente offline en dispositivos moviles y equipos modestos.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de vision, audio ni razonamiento intensivo multi-paso (no hay modo think documentado).
- Compatibilidad con llama.cpp, llama-server, llama-cli y Ollama.

## Casos de uso

- Resolucion de deberes basicos en movil: la aplicacion puede recibir una ecuacion o un ejercicio de fracciones y devolver la solucion paso a paso; el modelo ocupa unos 398 MB en Q4_K_M y cabe en 2-3 GB de RAM, lo que permite ejecutarlo sin red.
- Asistente matematico de calculo rapido en campo: con 1.024-2.048 tokens de contexto puede mantener una sesion corta de preguntas y respuestas numericas donde no hay conectividad.
- Generacion de formulas LaTeX en editores ligeros: util para insertar expresiones simples en documentos tecnicos desde un telefono o un portatil antiguo mediante llama-server expuesto en localhost.
- Tutor de repaso para geometria y aritmetica elemental: el modelo explica los pasos de calculos de angulos, perimetros y simplificaciones algebraicas, siempre que las preguntas sean simples y aisladas.
- Prototipado offline de asistentes con la API compatible de llama.cpp: permite probar pipelines de chat y trazas de prompt sin coste de GPU, usando CPU y unos pocos cientos de megabytes.
- Demo educativa de fine-tuning y despliegue local: sirve para estudiar un caso real end-to-end de QLoRA 4-bit, fusion de adaptadores, conversion a GGUF y cuantizacion Q4_K_M.
- Clasificacion o etiquetado ligero de textos breves en ruso e ingles: con respuestas cortas y controladas por prompt, el modelo puede emitir etiquetas o resumenes muy breves en entornos de bajo recurso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor unicamente reporta una evaluacion manual sobre 11 problemas de comprobacion: 5 respuestas completamente correctas (fracciones 5/6, porcentajes 680 rublos, tercer angulo 70 grados, ecuacion cuadratica x = 2 o x = 3 y simplificacion -2a + 6) y 1 parcialmente correcta (en Pitagoras la formula y el valor 10 son correctos pero el texto aparece distorsionado). Los cuatro fallos documentados son: ecuacion lineal (x = 0 en lugar de 5), perimetro (17 en lugar de 34), probabilidad (0,8 en lugar de 5/8) y un problema de enunciado (18 en lugar de 21).

| Evaluacion | Resultado |
|---|---|
| Problemas de comprobacion (n=11) | 5 completamente correctos, 1 parcial, 4 incorrectos |
| `train_loss` | 1,0461 |
| `eval_loss` | 0,8575 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB con la cuantizacion Q4_K_M (archivo de 398 MB) mas la ventana KV cache; el pico de VRAM durante el entrenamiento fue de 2,86 GiB, dato que no aplica a la inferencia.
- Cabe en cualquier GPU de consumo actual (RTX 3060, RTX 4060, RTX 4090, iGPU modernas) y en CPU sin GPU dedicada.
- Dispositivos objetivo segun el autor: Android con 2-3 GB de RAM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama y cualquier runtime compatible con GGUF; la model card incluye comandos de ejemplo con `--jinja` y el archivo `WinLLM-Ember-2.1-Q4_K_M.gguf`.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por tamano de modelo (0,5B en Q4_K_M), la generacion en CPU moderna sera del orden de decenas de tokens por segundo, aunque es una estimacion no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| WinLLM-Ember-2.1-GGUF | 494 M (0,5B) | 1.024-2.048 tokens | Apache-2.0 | Ajuste QLoRA en ruso e ingles, orientado a matematicas basicas y uso en movil |
| huihui-ai/Qwen2.5-0.5B-Instruct-abliterated-v3 | 494 M | 32.768 tokens nativos (segun Qwen2.5) | Apache-2.0 | Modelo base sin ajuste por pasos; la model card del derivado no documenta evaluacion comparativa |
| Qwen2.5-0.5B-Instruct (original) | 494 M | 32.768 tokens | Apache-2.0 | Referencia generalista de la misma familia; sin ajuste especifico en matematicas en ruso |
| Otros modelos de la linea WinLLM (Spark, Pulse) | No disponible | No disponible | No disponible | El autor los recomienda para tareas por encima de la dificultad de Ember |

Los datos de rendimiento comparativo entre estos modelos no estan disponibles en la informacion proporcionada; no se han consultado benchmarks publicados de los modelos dragados de esta comparativa.

## Limitaciones y advertencias

- Fiabilidad limitada: en la evaluacion manual del autor, 4 de 11 tareas simples fallaron, con errores de magnitud relevante (perimetro 17 frente a 34, probabilidad 0,8 frente a 5/8, resultado 18 frente a 21). No es adecuado para calculos cuyo resultado se apoye sin verificacion.
- Distorsion de texto: el autor menciona palabras y enunciados distorsionados incluso en respuestas parcialmente correctas.
- Ventana de contexto corta: 1.024-2.048 tokens, muy por debajo de los 32.768 tokens nativos de la familia Qwen2.5. Descarta conversaciones largas, documentos o contextos multi-ventana.
- Idiomas: solo ruso e ingles. El castellano no esta declarado ni evaluado; no debe usarse para produccion en castellano sin una evaluacion propia.
- Abliteration heredada: la base ha sido sometida a ablitation para eliminar rechazos, por lo que la probabilidad de respuestas no filtradas o inapropiadas aumenta; no hay evaluaciones de seguridad documentadas.
- Riesgo de alucinacion: en un modelo de 0,5B con entrenamiento breve (220 pasos, 1,063 epocas), la generacion de datos factuales, formulas complejas o conclusiones numericas puede ser incorrecta; no hay RLHF/DPO documentado que refuerce la veracidad.
- Datos de entrenamiento y evaluacion autonomos: el unico informe de calidad proviene del propio autor, sobre 11 tareas, sin conjunto publico ni protocolo reproducible.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias; conviene revisar los terminos heredados del modelo base aliterado original.
- Estado del repositorio: creado y actualizado el 2026-12-30, con 0 descargas y 0 likes; ausencia de validacion de la comunidad y de resultados de benchmarks estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VixoStudio/WinLLM-Ember-2.1-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Qwen2.5-0.5B-Instruct-abliterated-v3
- Modelo original de la familia: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
