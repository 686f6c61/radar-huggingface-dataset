# TomDaCat/qwen3-vl-2b-event-posters

## Resumen

El modelo `TomDaCat/qwen3-vl-2b-event-posters` es un ajuste fino supervisado de Qwen/Qwen3-VL-2B-Instruct especializado en una tarea muy concreta: leer una fotografía de un cartel de evento y devolver un unico objeto JSON con seis campos (`title`, `date`, `start_time`, `venue`, `address`, `price`), usando `null` para aquello que el cartel no muestra. Lo desarrolla TomDaCat (equipo liderado por @tomdacatto en GitHub) para la competicion White Circle Halo, pista `ft-hf`, y se entrena con el framework Halo 1.3.0.

Se trata de un modelo vision-lenguaje de 2.127.532.032 parametros (aproximadamente 2B) con el adaptador LoRA fusionado en los pesos, de modo que se distribuye como un checkpoint completo cargable con `transformers` mediante `AutoModelForImageTextToText`. La relevancia practica esta en la extraccion estructurada de informacion a partir de imagenes ruidosas del mundo real: el ajuste reduce drasticamente la invencion de campos ausentes (de 0.9167 a 0.0833 de tasa de valores inventados) y eleva la precision por campo de 0.5351 a 0.9298 sobre carteles reales.

El modelo conserva razonablemente las capacidades generales del base en tareas de VQA y matematicas, con una perdida acotada en GSM8K (2,86 puntos sobre 1.119 preguntas), y esta publicado bajo licencia Apache 2.0. Su idioma declarado es exclusivamente ingles y esta pensado para carteles con precios en EUR, USD o GBP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL), ajuste fino con LoRA fusionado |
| Parametros totales | 2.127.532.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-2B-Instruct, una arquitectura transformer multimodal con torre de vision y capas de lenguaje. Sobre ella se aplica un ajuste fino supervisado (SFT) con Halo 1.3.0 (`scripts/training/sft.py`, imagen publica `halo:hopper-1.3.0`) ejecutado en una unica GPU H100 en Modal, con la receta `examples/sft/qwen3/qwen3-vl-2b-event-posters-varied-lora.yaml`. El LoRA tiene rango 32 y alpha 64, aplicado a las proyecciones de atencion y MLP de las capas de lenguaje; la torre de vision permanece congelada. El entrenamiento usa lote de 16, 1.500 pasos, tasa de aprendizaje 1e-4 con schedule coseno, semilla 42 y filas de hasta 2.048 tokens.

Los datos de entrenamiento son 42.000 filas renderizadas: 20.000 carteles de evento, 2.000 avisos que no son eventos y 20.000 carteles variados, todas generadas por el split de entrenamiento de `generate.py` y publicadas en el dataset `TomDaCat/event-posters-train`. La innovacion tecnica principal no esta en la arquitectura sino en el diseno de la tarea: un prompt fijo, muy detallado, que define el esquema JSON y las reglas de normalizacion (formato de fecha `YYYY-MM-DD` o `MM-DD`, hora en `HH:MM` de 24 horas, precio como `<amount> <EUR|USD|GBP>` o `free`), y un entrenamiento que penaliza implicitamente la invencion de campos ausentes. La inferencia recomendada es decodificacion greedy (`do_sample=False`) con `min_pixels=262144` y `max_pixels=1310720`.

## Capacidades

- Extraccion de informacion estructurada desde imagenes de carteles de evento en un unico objeto JSON con seis claves fijas.
- Manejo explicito de campos ausentes mediante `null`, con una tasa de invencion muy baja (0.0833 frente a 0.9167 del base sobre 36 campos ausentes en carteles reales).
- Normalizacion de fechas, horas y precios segun reglas predefinidas en el prompt.
- Comprension de texto en imagen (OCR funcional) orientada a carteles, avisos y posters con arte de fondo.
- Capacidades generales heredadas del base: VQA (TextVQA 0.8053, VQAv2 0.7967), razonamiento matematico (GSM8K 0.845) y conocimiento general (MMLU 0.51).
- Soporte de conversacion multimodal mediante `apply_chat_template` con mensajes que combinan imagen y texto.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Digitalizacion de carteles culturales en ayuntamientos y agendas municipales: se fotografia el cartel y el modelo devuelve un JSON listo para insertar en una base de datos de eventos, con `null` en los campos que el cartel no muestra para evitar datos falsos.
- Agregadores de eventos y carteleras: procesamiento por lotes de imagenes subidas por organizadores usando `code/score.py` como referencia, con validacion posterior del JSON antes de publicar.
- Extraccion de precios y horarios para comparadores de ocio: el modelo normaliza el precio a `<amount> <EUR|USD|GBP>` o `free` y la hora de inicio en formato de 24 horas, lo que facilita el filtrado y la ordenacion.
- Enriquecimiento de archivos historicos y colecciones digitales: el conjunto de prueba real incluye carteles de la Federal Theatre Project y la WPA, por lo que encaja en proyectos de catalogacion de material de los anos 30.
- Automatizacion de altas en CRM o calendarios internos: a partir de la foto de un cartel en un movil, generar un borrador de evento con titulo, fecha, lugar y direccion para revision humana.
- Moderacion y clasificacion de imagenes: el modelo distingue avisos que no son eventos (tasa de invencion de 0.0043 en avisos renderizados), util para descartar imagenes que no corresponden a carteles validos.
- Prototipado rapido en entornos con GPU modesta: al ser un modelo de 2B, puede ejecutarse en una sola GPU consumer para pruebas de concepto de extraccion documental.

## Benchmarks y rendimiento

Resultados publicados por el autor (una pasada greedy por metrica; la precision por campo es la proporcion de los seis campos que coinciden exactamente tras la normalizacion del scorer):

| Conjunto | Qwen3-VL-2B-Instruct | Este modelo |
|---|---|---|
| 19 carteles reales de test, precision por campo | 0.5351 | 0.9298 |
| 19 carteles reales de test, todos los campos correctos | 0 de 19 | 14 de 19 |
| 19 carteles reales de test, campos ausentes con valor inventado (36 ausentes) | 0.9167 | 0.0833 |
| Carteles renderizados, seeds de eval 0 / 1 / 2 (500 cada uno) | 0.856 / 0.8437 / 0.8607 | 0.9987 / 0.9947 / 0.996 |
| Carteles renderizados variados, media de seeds 0-2 | 0.7558 | 0.9922 |
| Avisos renderizados que no son eventos, campos ausentes inventados, media de seeds 0-2 | 0.818 | 0.0043 |
| TextVQA, 500 preguntas de validacion | 0.8127 | 0.8053 |
| VQAv2, 500 preguntas de validacion | 0.7967 | 0.7967 |
| MMLU, 500 preguntas de test | 0.498 | 0.51 |
| GSM8K, 200 preguntas de test | 0.85 | 0.845 |
| GSM8K, otras 1.119 preguntas de test | 0.8159 | 0.7873 |

En una semilla nueva no usada para ninguna decision (seed 300, 500 carteles por conjunto), la precision por campo fue de 0.996 en carteles de evento, 0.9913 en carteles variados, 0.995 en avisos y 0.9917 en carteles sobre arte pintado. La perdida en GSM8K sobre 1.119 preguntas fue de 2,86 puntos, por debajo del limite de 3 puntos fijado antes del entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 4,3 GB solo para pesos, mas el coste del procesador de vision y las activaciones; en la practica se recomienda reservar 8-12 GB para imagenes grandes.
- GPU recomendadas: H100 o A100 para entrenamiento y evaluacion por lotes; para inferencia, cualquier GPU con al menos 8-12 GB de VRAM.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070, RTX 4080 y RTX 4090. En tarjetas de 8 GB puede requerir cuantizacion o resoluciones de imagen mas bajas.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `AutoProcessor` (metodo documentado); el autor no documenta recetas para vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput: no disponibles. El modelo se evalua con `max_new_tokens=200` y decodificacion greedy, lo que da una idea del orden de magnitud de la salida, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision por campo en carteles reales | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TomDaCat/qwen3-vl-2b-event-posters | 2,13B | no disponible | 0.9298 (14/19 completos) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-2B-Instruct | 2B (aprox.) | no disponible | 0.5351 (0/19 completos) | Apache 2.0 | Hugging Face |
| Modelos de extraccion documental genericos de 2B-3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa disponible es con el modelo base: el ajuste multiplica por 1,74 la precision por campo en carteles reales y elimina practicamente la invencion de campos ausentes, a costa de una perdida pequena en GSM8K (2,86 puntos) y en TextVQA (0,74 puntos). No se dispone de datos publicados de otros ajustes equivalentes para esta tarea concreta.

## Limitaciones y advertencias

- Entrenado solo con carteles en ingles y precios en EUR, USD o GBP; no se garantiza su comportamiento con otros idiomas o monedas.
- El conjunto de prueba real es pequeno (19 carteles) y antiguo, mayoritariamente de la Federal Theatre Project y la WPA, por lo que la generalizacion a carteles modernos no esta medida.
- En carteles reales sigue fallando sobre todo en titulos y direcciones: 2 titulos y 3 direcciones incorrectos de 19.
- Es un modelo de 2B: el propio autor recomienda verificar el JSON antes de fiarse de una fecha o un precio.
- Depende de un prompt fijo muy especifico; usarlo con otras instrucciones puede degradar la calidad de la extraccion.
- Requiere respetar los limites de imagen del entrenamiento (`min_pixels=262144`, `max_pixels=1310720`); otros valores pueden alterar los resultados.
- Riesgo de alucinacion en campos que el cartel no muestra si se modifica el prompt o se usa decodificacion con muestreo; el modo greedy es el validado.
- Licencia Apache 2.0: permite uso comercial, pero no se ofrece garantia alguna por parte del autor.
- No se documentan sesgos especificos, pero al derivar de un modelo base general puede heredar sesgos de este.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TomDaCat/qwen3-vl-2b-event-posters
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/TomDaCat/event-posters-train
- Dataset de carteles reales de test: https://huggingface.co/datasets/TomDaCat/event-posters-real
- Framework Halo: https://github.com/whitecircle/halo
- Perfil del autor en GitHub: https://github.com/tomdacatto
