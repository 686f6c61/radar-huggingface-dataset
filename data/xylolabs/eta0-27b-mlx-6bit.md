# Xylolabs/ETA0-27B-MLX-6bit

## Resumen

ETA0-27B-MLX-6bit es una cuantizacion en 6 bits (formato MLX, `group_size=64`) del modelo OpenMOSS-Team/ETA0-27B, un modelo de 27.000 millones de parametros orientado a agentes encarnados (embodied agents) desarrollado por el equipo OpenETA del Shanghai Innovation Institute. El modelo base es un derivado afinado de Qwen3.8-27B y su proposito es leer multiples vistas de camara junto con el estado del robot, razonar sobre el siguiente paso y emitir llamadas a herramientas estructuradas que el framework OpenETA ejecuta y devuelve como observaciones para cerrar el bucle de control.

La relevancia de esta ficha concreta reside en que permite ejecutar un modelo de 27B con capacidades de vision y agenticas en entornos Apple Silicon (MLX) con un peso de 23,42 GB, manteniendo los pesos de vision, embeddings, normalizaciones y `lm_head` en BF16 para preservar la precision. La cuantizacion emplea OBS (group_size=64) y los pesos MTP (multi-token prediction) del modelo original se omiten por estar inicializados a cero.

El contexto maximo declarado en la configuracion del modelo base es de 262.144 tokens, aunque el contexto usable dependera del runtime de servicio y de la memoria disponible. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-lenguaje) |
| Parametros totales | 27B (segun denominacion del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens (maximo en configuracion; uso real sujeto a runtime y memoria) |
| Tipos de cuantizacion | 6-bit MLX con OBS, `group_size=64`; vision, embeddings, norms y `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 23,42 GB en repo de 23,4 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo vision-lenguaje (`Qwen3_5ForConditionalGeneration`) afinado a partir de Qwen3.8-27B. Procesa entradas de imagen (multiples vistas de camara) y texto (estado del robot, instrucciones, observaciones) y genera llamadas a herramientas estructuradas. El checkpoint original se corresponde con el paso JSON 2279 e incluye pesos de prediccion multi-token (MTP) entrenados en un fichero `model-mtp.safetensors` adicional; en esta cuantizacion MLX esos pesos MTP se omiten porque estaban inicializados a cero.

La cuantizacion se realizo con el metodo OBS con `group_size=64` sobre los pesos del transformer, dejando en BF16 los pesos de vision (`model.visual.*`), los embeddings, las normalizaciones y la cabeza `lm_head`. El autor reporta que la evaluacion de precision se midio en una NVIDIA H200 con MLX CUDA (`mlx-lm`) frente a BF16 sobre WikiText-2, chat y texto reservado. No se dispone de informacion detallada sobre la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal: interpreta multiples vistas de camara junto con estado del robot y texto.
- Emision de llamadas a herramientas estructuradas (tool calling) que el framework OpenETA ejecuta y devuelve como observaciones.
- Razonamiento multi-paso y control de bucle cerrado: el modelo comprueba el resultado de cada accion y ajusta la siguiente.
- Capacidades agenticas orientadas a manipulacion robotica de horizonte corto y medio.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de pensamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Soporte de audio: no disponible.

## Casos de uso

- Control de brazos robotico en simulacion: el modelo recibe vistas de camara y estado articular, emite llamadas a herramientas (mover, agarrar, soltar) y OpenETA ejecuta y devuelve observaciones. Adecuado por su entrenamiento especifico en tareas LIBERO y RoboCasa.
- Evaluacion de politicas de manipulacion en entornos LIBERO: sirve como politica de referencia para comparar checkpoints propios; el modelo base reporta 89,75% de exito en LIBERO y 82,38% en LIBERO-Pro.
- Prototipado en Apple Silicon: al estar cuantizado en MLX 6-bit (23,42 GB), permite ejecutar el modelo en Mac con memoria unificada suficiente sin GPU NVIDIA, util para desarrollo e iteracion rapida.
- Generacion de trayectorias de pick-and-place en entornos simulados: el modelo razona sobre la siguiente accion a partir de multiples vistas y emite la llamada correspondiente, con validacion posterior en simulacion.
- Investigacion en agentes encarnados: base para experimentos de razonamiento multi-paso con retroalimentacion de observaciones, gracias al contexto de hasta 262.144 tokens.
- Integracion en pipelines de evaluacion automatizada: el modelo puede ejecutarse dentro de bucles de evaluacion con `mlx-lm` o `mlx-vlm` para medir tasas de exito por tarea (Spatial, Object, Goal, LIBERO-10).
- Asistencia en tareas de inspeccion visual con estado: combinacion de imagenes y texto estructurado para decidir acciones, aunque fuera del dominio robotico el rendimiento no esta documentado.

## Benchmarks y rendimiento

Precision de la cuantizacion frente a BF16 (medido en NVIDIA H200 con MLX CUDA, `mlx-lm`):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 6-bit | 23,42 GB | 0,001730 | 97,81% | 0,050398 | 97,08% | 0,002776 | 98,05% | 0,018302 | 38/40 |
| MLX 3-bit | 14,573 GB | 0,063745 | 89,20% | 0,332308 | 88,61% | 0,108564 | 88,83% | 0,168206 | 38/40 |
| MLX 4-bit | 17,382 GB | 0,016921 | 94,48% | 0,165136 | 93,16% | 0,034248 | 93,95% | 0,072102 | 38/40 |
| MLX 8-bit | 29,704 GB | 0,000693 | 98,39% | 0,031664 | 98,08% | 0,000685 | 98,81% | 0,011014 | 39/40 |

Resultados de simulacion del modelo base ETA0-27B (BF16, TP2 con DFlash2 K=7, simulacion en CPU, 1.640 episodios):

| Benchmark | Exitos / episodios validos | Tasa de exito | Tiempo medio por episodio exitoso |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75% | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38% | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30% | 19 min 20 s |
| Overall | 1.307 / 1.638 | 79,79% | — |

Desglose en LIBERO: 100/100 en Spatial, 98/100 en Object, 96/100 en Goal y 65/100 en LIBERO-10. Los tiempos incluyen simulacion y esperas de inferencia. Los timeouts cuentan como fallos. El autor advierte que estos resultados describen el checkpoint base bajo su configuracion de evaluacion y no establecen tasas de exito para robots fisicos ni para variantes cuantizadas.

## Requisitos de hardware

- VRAM/memoria estimada: el fichero de pesos ocupa 23,42 GB; para inferencia en MLX se necesita memoria unificada o VRAM por encima de ese tamano mas margen para KV cache y activaciones (el autor no publica cifra exacta).
- GPU recomendadas: el autor midio la precision en NVIDIA H200 con MLX CUDA; el modelo esta pensado para Apple Silicon (MLX) y para `mlx-lm`/`mlx-vlm`.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; por tamano (23,42 GB) no cabe en GPUs consumer de 16 GB ni en RTX 4090 de 24 GB sin margen para KV cache.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (segun la model card); el modelo base usa Transformers 5.12.1 para el runtime de referencia.
- Latencia y throughput: no disponible para la variante cuantizada; el autor reporta tiempos por episodio en simulacion para el modelo base (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/ETA0-27B-MLX-6bit | 27B | 262.144 | MLX 6-bit, 23,42 GB | Apache 2.0 | Foco en agentes encarnados |
| OpenMOSS-Team/ETA0-27B | 27B | 262.144 | BF16, 19 shards safetensors | Apache 2.0 | Modelo base, incluye pesos MTP |
| Xylolabs/ETA0-27B-MLX-4bit | 27B | 262.144 | MLX 4-bit, 17,382 GB | Apache 2.0 | Mayor compresion, Mean KL 0,072102 |
| Xylolabs/ETA0-27B-MLX-8bit | 27B | 262.144 | MLX 8-bit, 29,704 GB | Apache 2.0 | Mayor fidelidad, Mean KL 0,011014 |

No se dispone en la informacion proporcionada de comparativas frente a otros modelos de agentes encarnados de la misma categoria.

## Limitaciones y advertencias

- La manipulacion de horizonte largo sigue siendo dificil, especialmente en LIBERO-10 (65/100 en el modelo base).
- Los resultados de simulacion no garantizan tasas de exito en robots fisicos; el autor recomienda validar llamadas a herramientas y comportamiento en simulacion antes de usar hardware, y mantener limites de movimiento independientes y supervision humana en pruebas fisicas.
- El rendimiento de esta variante cuantizada no esta medido en simulacion; solo se reporta la divergencia KL frente a BF16.
- La cuantizacion 6-bit introduce divergencia respecto a BF16 (Mean KL 0,018302, top-1 97,08% en chat); para tareas sensibles a precision puede ser preferible 8-bit.
- Los pesos MTP del modelo base se omiten en esta cuantizacion, por lo que no se dispone de decodificacion especulativa con esos pesos.
- El contexto usable depende del runtime y de la memoria disponible; 262.144 tokens es el maximo en configuracion, no una garantia practica.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible de forma especifica; aplican las advertencias generales de modelos generativos.
- Idiomas soportados: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y avisos; los pesos han sido modificados mediante entrenamiento y cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-MLX-6bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Variante 3-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-8bit
- Proyecto y demos OpenETA: https://openmoss.ai/OpenETA/
- Codigo OpenETA: https://github.com/OpenMOSS/OpenETA
- Coleccion OpenETA: https://huggingface.co/collections/OpenMOSS-Team/openeta
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
