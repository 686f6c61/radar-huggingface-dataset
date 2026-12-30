# RockTheBoat/DataDecide-300M-OPRD-D50-v04-200

## Resumen

DataDecide-300M-OPRD-D50-v04-200 es un modelo experimental de tipo checkpoint, publicado por el usuario RockTheBoat en Hugging Face y derivado de allenai/DataDecide-dolma1_7-300M. Se trata de un modelo base de pequeno tamano (371 millones de parametros en los pesos completos segun los metadatos del Hub) obtenido mediante un proceso de destilacion de conocimiento y ajuste con OPRD, partiendo de un punto de control del modelo base (step42500-seed-default) y usando como profesor otro punto de control del mismo linaje (step45787-seed-default).

La relevancia del modelo es acotada y de caracter investigador: forma parte de un experimento sobre estrategias de optimizacion de datos y destilacion en la familia DataDecide, que busca entender como afecta la seleccion y el orden de los datos a los modelos base pequenos. El autor reporta un NLL final en el conjunto retenido de Dolma de 2,3604914 frente a 2,3606719 del modelo de partida, lo que supone una mejora marginal de aproximadamente 0,00018 en esa metrica.

Los pesos se han convertido a la arquitectura Llama, lo que permite cargarlos con las herramientas habituales de inferencia para modelos Llama. No es un modelo instruct ni un asistente: no dispone de plantilla de conversacion ni de datos de alineacion publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cosmetica tipo Llama (pesos convertidos de un checkpoint DataDecide a arquitectura Llama); el modelo base es allenai/DataDecide-dolma1_7-300M |
| Parametros totales | 371.491.840 (~371,5 M) segun metadatos del Hub |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizaciones derivadas) |
| Idiomas soportados | no disponible (el modelo base se entrena sobre Dolma, corpus principalmente en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamano del repo 0,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de allenai/DataDecide-dolma1_7-300M, un miembro de la suite DataDecide que entrena modelos de distintos tamanos sobre Dolma 1.7 para estudiar la relacion entre datos y rendimiento. Sobre ese checkpoint (step42500-seed-default) se aplica un proceso experimental de destilacion de conocimiento con OPRD, usando como profesor el checkpoint step45787-seed-default del mismo linaje. El entrenamiento se realizo con batch de 64 y un pico de learning rate de 2e-05, y corresponde a la ejecucion etiquetada como `datadecide_white_v04_head_norm` en el repositorio de codigo OPRD-Link.

Los pesos resultantes se convierten a la arquitectura Llama, lo que facilita su carga con implementaciones compatibles con Llama de Hugging Face. La unica metrica publicada es el NLL en el conjunto retenido de Dolma: 2,3604914 para este modelo frente a 2,3606719 del checkpoint inicial, es decir, una diferencia de ~1,8e-4. No se detallan la composicion exacta del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion (en coherencia con un modelo base experimental, no se documentan).

## Capacidades

- Generacion autoregresiva de texto en modo modelo base; no hay indicios de ajuste instructivo ni de plantilla de chat.
- Capacidad de modelado de lenguaje de un transformer de ~300-370 M de parametros, orientada a investigacion sobre datos y destilacion.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponibles; el entrenamiento del modelo base se asocia a Dolma, de predominio ingles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre destilacion de conocimiento: el modelo sirve como punto de comparacion frente al checkpoint de partida (NLL 2,3604914 vs 2,3606719 en Dolma retenido) para medir el efecto de OPRD en modelos pequenos.
- Estudios de anomalias de rendimiento en modelos pequenos: al haberse ejecutado con la variante `white_v04_head_norm`, se puede usar para reproducir o analizar el impacto de la normalizacion de la cabeza de atencion o de salida en la familia DataDecide.
- Baseline para experimentos de scaling a escala baja: con ~371,5 M de parametros, es adecuado para iterar rapidamente en pipelines de entrenamiento de modelos pequenos sobre Dolma sin requerir grandes presupuestos de computo.
- Pruebas de conversion de checkpoints a arquitectura Llama: los pesos se publican ya convertidos, de modo que se pueden validar conversiones o paridades de carga frente a las herramientas estandar de Hugging Face.
- Inferencia de modelado de lenguaje en entornos de laboratorio: al ser un modelo base pequeno, puede emplearse para medir perplejidad en distintos subconjuntos de texto y comparar la calidad relativa tras el proceso de destilacion.
- Reproduccion academica: el codigo de entrenamiento esta publicado en el repositorio OPRD-Link (rama 5ed524e, carpeta olmicro), lo que permite reproducir la ejecucion con los mismos hiperparametros (batch 64, LR 2e-05) y revisar el resultado.

## Benchmarks y rendimiento

Unica metrica reportada en la informacion proporcionada:

| Modelo | Metrica | Valor |
|---|---|---|
| DataDecide-300M-OPRD-D50-v04-200 | NLL en conjunto retenido de Dolma | 2,3604914 |
| allenai/DataDecide-dolma1_7-300M (checkpoint de partida, step42500-seed-default) | NLL en conjunto retenido de Dolma | 2,3606719 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 371.491.840 parametros en safetensors, en precision completa (fp32) serian ~1,5 GB de pesos; en fp16/bf16 ~0,75 GB; en int8 ~0,37 GB. No se publican cuantizaciones (GGUF, AWQ, etc.) para este modelo.
- GPU recomendadas: cabe con holgura en cualquier GPU de consumo moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) e incluso en GPU con 4-8 GB de VRAM en precision reducida. Para lotes grandes tambien puede ejecutarse en A100, H100 o L4.
- Cabe en consumer GPU: si, en practicamente cualquier GPU de consumo con al menos ~2 GB de VRAM disponible en fp16 (o CPU para uso de inspeccion).
- Opciones de despliegue: al estar los pesos en formato safetensors y en arquitectura Llama, se puede cargar con transformers, vLLM, TGI o llama.cpp (este ultimo requiere conversion previa a GGUF). No hay cuantizaciones publicadas, por lo que para llama.cpp/Ollama habria que generarlas.
- Latencia y throughput estimados: no disponibles. Al ser un modelo de ~300-370 M de parametros se espera una alta velocidad de decodificacion en GPU de consumo, pero no hay datos medidos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RockTheBoat/DataDecide-300M-OPRD-D50-v04-200 | 371,5 M | no disponible | NLL Dolma held-out 2,3604914 | no disponible | Hugging Face (repo 0,7 GB) |
| allenai/DataDecide-dolma1_7-300M | ~300 M (segun nombre) | no disponible | no disponible en esta ficha; es el modelo base | no disponible en esta ficha | Hugging Face |
| Otros checkpoints DataDecide (p. ej. variantes de 300 M) | ~300 M | no disponible | no disponible | no disponible en esta ficha | Hugging Face |

No hay datos suficientes en la informacion proporcionada para comparar con modelos fuera de la familia DataDecide; los datos de contexto, licencia y benchmarks de los modelos comparables no se han facilitado.

## Limitaciones y advertencias

- Modelo experimental, no instruct ni chat: no debe esperarse seguimiento de instrucciones, formato de conversacion ni comportamiento de asistente.
- Mejora marginal: la diferencia de NLL reportada frente al checkpoint de partida es de ~1,8e-4, por lo que la utilidad practica del ajuste puede ser limitada fuera del contexto experimental.
- Riesgo de alucinacion: al ser un modelo base de ~300-370 M sin datos de alineacion publicados, la generacion es propensa a contenidos incoherentes o factualmente incorrectos en tareas abiertas.
- Idiomas y contexto: no se documentan. El modelo base se asocia a Dolma, con predominio de ingles, y no se especifica la ventana de contexto.
- Licencia no disponible: debe consultarse la licencia del modelo base (allenai/DataDecide-dolma1_7-300M) y la del modelo publicado antes de cualquier uso comercial.
- Ausencia de benchmarks: no hay resultados de MMLU, HumanEval, GSM8K ni similares, por lo que no se puede caracterizar su calidad fuera de la metrica de NLL en Dolma.
- Uso en produccion: no recomendado sin validacion adicional; el propio autor lo etiqueta como experimental y el modelo no ha sido evaluado en tareas de produccion.
- Trazabilidad: hay muy poca documentacion (README breve, sin ficha de datos ni detalles de cuantizacion), lo que dificulta auditorias de reproducibilidad o seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D50-v04-200
- Codigo de entrenamiento: https://github.com/adamo1139/OPRD-Link/tree/5ed524e/olmicro
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
