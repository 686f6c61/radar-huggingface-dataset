# zheqiushui/laya-omni

## Resumen

laya-omni es un modelo de decisión multimodal desarrollado por el usuario zheqiushui que extiende la familia Laya (de Convai Innovations) con entradas opcionales de imagen y audio. A diferencia de los modelos generativos convencionales, laya-omni no produce texto libre: responde a preguntas tipadas (elección entre opciones, puntuación o sí/no) devolviendo probabilidades calibradas. El repositorio aloja únicamente la capa de fusión entrenada (unos 7M de parámetros, 28 MB) y el codificador de audio extraído de Qwen3-ASR-0.6B, mientras que los modelos base (Laya multilingual, SigLIP 2 y el codificador de audio) se descargan por separado y permanecen congelados.

La relevancia del modelo reside en su enfoque: en lugar de competir en precisión con modelos generativos grandes, apuesta por latencias de 14-20 ms por pregunta en una RTX 4090 y por una interfaz de decisión estructurada que facilita la integración en pipelines de clasificación y enrutamiento. La versión `formal-v3` añade la fusión imagen/audio; sin estas entradas, la salida es idéntica bit a bit a la de Laya.

La licencia es de investigación y uso no comercial, y el modelo se distribuye con la librería `laya-omni` (código Apache-2.0), lo que condiciona su adopción en producción comercial sin reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusión multimodal sobre encoders congelados: Laya multilingual (mmBERT-base), SigLIP 2 base/16-256 y codificador de audio Qwen3-ASR |
| Parametros totales | Aproximadamente 7M en la fusión entrenada (28 MB); encoders congelados: Laya ~310M, SigLIP 2 ~93M, codificador de audio 186M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Multilingüe, con inglés y chino documentados explícitamente |
| Licencia | Research-non-commercial (`fusion.safetensors`); código Apache-2.0; codificador de audio Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

laya-omni no es un transformer generativo, sino un modelo de decisión que combina representaciones de tres encoders congelados. Laya multilingual (basado en mmBERT-base, ~310M de parámetros) procesa el texto y las instrucciones; SigLIP 2 base/16-256 (~93M) codifica las imágenes, usando 256 tokens por imagen por defecto (64 con `detail=False`); y el codificador de audio de Qwen3-ASR-0.6B (186M) procesa los clips de audio. Sobre estas representaciones se entrena una capa de fusión de aproximadamente 7M de parámetros que produce las probabilidades por opción.

En el momento de la carga, los deltas LoRA se pliegan en una copia del encoder de Laya para peticiones con imagen o audio (mismos resultados, alrededor de un 25% más rápido; se puede desactivar con `merge=False`). La calibración es específica por modalidad y tipo de pregunta, controlada mediante `temperature_by_modality` en `fusion_config.json`. Los datos de entrenamiento incluyen conjuntos públicos no redistribuidos, preguntas generadas a partir de cajas de COCO 2017 (CC BY 4.0) y probabilidades de opción generadas por Qwen3.8-27B (Apache-2.0); entre los conjuntos usados figuran ScienceQA (CC BY-NC-SA 4.0), ESC-50 (CC BY-NC 3.0) y Hateful Memes (licencia de investigación). No se detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Decisión tipada con probabilidades calibradas: elección entre opciones (`choice`), sí/no (`noul`) y puntuaciones.
- Entrada de imagen opcional mediante SigLIP 2, con soporte de varias imágenes en una misma petición (`image=[a, b]`).
- Entrada de audio opcional mediante el codificador de Qwen3-ASR-0.6B.
- Localización de objetos en imágenes (0.85 con 4 opciones en COCO), relaciones espaciales básicas como izquierda/derecha/arriba (0.85) y comparación de tamaños (0.94).
- Detección de presencia de objetos (0.96 en COCO).
- Comprensión de escenas y actividades en imagen (deporte, presencia de público).
- Clasificación de intención en audio (por ejemplo, motivo de una llamada).
- Capacidades multilingües en inglés y chino, con soporte multilingüe declarado.
- Sin soporte documentado de tool calling, function calling ni razonamiento agéntico multi-paso.
- Sin modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Enrutamiento de intenciones en centros de contacto: el modelo clasifica el motivo de una llamada de audio en opciones predefinidas (consultar saldo, bloquear tarjeta, pagar factura) con latencias de ~20 ms, adecuado para triaje en tiempo real antes de derivar a un agente humano o a un sistema de voz.
- Moderación de contenido visual: clasificación de imágenes o memes en categorías de política con probabilidades calibradas, útil para priorizar revisiones humanas según el nivel de confianza.
- Etiquetado automático de datasets de visión: generación de etiquetas de presencia de objetos, posición relativa y comparación de tamaños sobre imágenes de COCO, con un coste computacional mínimo.
- Verificación de accesibilidad en imágenes: responder preguntas de sí/no sobre si hay público, personas u objetos concretos en una fotografía, integrable en pipelines de control de calidad.
- Clasificación de clips de audio en entornos de investigación: detección de eventos o intenciones a partir de audio con el codificador de Qwen3-ASR, útil en estudios acústicos o de interacción.
- Sistemas de decisión de baja latencia en edge o servidor: al ocupar la fusión solo 28 MB y ejecutarse sobre encoders congelados, puede desplegarse en GPUs de consumo para tareas de clasificación de alto volumen.
- Adaptación rápida a dominios nuevos: con unos cientos de imágenes o clips etiquetados, un directorio por respuesta y un comando de fine-tuning, se puede especializar el modelo en escenarios verticales.

## Benchmarks y rendimiento

Resultados publicados en la model card, una RTX 4090, una pregunta a la vez desde el archivo de imagen o audio hasta la respuesta (precisión / latencia mediana):

| Benchmark | laya-omni | Qwen3.5-0.8B | Qwen3.5-2B | Valen-Preview-0923 | Qwen2.5-Omni-3B |
|---|---:|---:|---:|---:|---:|
| MMBench-EN dev | 0.66 / 14 ms | 0.75 / 42 ms | 0.84 / 46 ms | 0.73 / 70 ms | – |
| MMBench-CN dev | 0.60 / 14 ms | 0.75 / 42 ms | 0.82 / 45 ms | 0.73 / 70 ms | – |
| MMStar | 0.37 / 14 ms | 0.46 / 42 ms | 0.53 / 46 ms | 0.44 / 70 ms | – |
| MME (yes/no) | 0.68 / 17 ms | 0.76 / 48 ms | 0.82 / 62 ms | 0.61 / 105 ms | – |
| POPE | 0.84 / 16 ms | 0.88 / 44 ms | 0.90 / 51 ms | 0.82 / 88 ms | – |
| SEED-Bench (imagen) | 0.57 / 20 ms | 0.72 / 61 ms | 0.77 / 82 ms | 0.66 / 222 ms | – |
| OmniBench (imagen + audio) | 0.38 / 50 ms | – | – | – | 0.42 / 321 ms |
| MMAU test-mini (audio) | 0.45 / 20 ms | – | – | – | 0.67 / 91 ms |

Según el autor, laya-omni es unas tres veces más rápido que el Qwen3.5 más pequeño y entre 4 y 15 puntos menos preciso en los benchmarks de imagen; Qwen2.5-Omni-3B está claramente por delante en audio. En imágenes de COCO reservadas, el modelo localiza objetos (0.85 con 4 opciones), determina izquierda/derecha/arriba (0.85), cuál es más grande (0.94) y qué objetos están presentes (0.96).

## Requisitos de hardware

- VRAM estimada: la fusión entrenada ocupa 28 MB; sumando los encoders congelados (Laya ~310M, SigLIP 2 ~93M, codificador de audio 186M) el total ronda los 600M de parámetros, lo que en fp32 supone aproximadamente 2,4 GB y en fp16 unos 1,2 GB, sin contar overhead de activaciones.
- GPU recomendadas: RTX 4090 para las latencias publicadas (14-20 ms por pregunta con imagen, 50 ms en imagen + audio); GPUs de consumo de gama media deberían ser suficientes dado el tamaño, aunque no se han publicado cifras para ellas.
- Cabe en GPU de consumo: sí, por el reducido tamaño de los encoders y de la fusión.
- Opciones de despliegue: librería `laya-omni` (instalable vía pip desde el repositorio de GitHub) con descarga de pesos mediante `hf download`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, coherente con su naturaleza de modelo de decisión y no generativo.
- Latencia y throughput: 14-20 ms por pregunta con imagen en RTX 4090 (encoders incluidos), 50 ms en OmniBench (imagen + audio) y 20 ms en MMAU (audio). El plegado de LoRA reduce el tiempo en aproximadamente un 25%.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMBench-EN | Latencia (imagen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| laya-omni | ~7M fusión + ~590M encoders congelados | No disponible | 0.66 | 14 ms (RTX 4090) | Research-non-commercial | Hugging Face |
| Qwen3.5-0.8B | 0.8B | No disponible | 0.75 | 42 ms | No disponible en la información | No disponible |
| Qwen3.5-2B | 2B | No disponible | 0.84 | 46 ms | No disponible en la información | No disponible |
| Qwen2.5-Omni-3B | 3B | No disponible | – | – (0.67 en MMAU audio) | No disponible en la información | No disponible |

laya-omni se posiciona como la opción de menor latencia (3-5 veces más rápido que los Qwen3.5 comparados) a costa de 4-15 puntos de precisión en benchmarks de imagen. Frente a Qwen2.5-Omni-3B, queda por detrás en audio (0.45 frente a 0.67 en MMAU) aunque con una latencia muy inferior (20 ms frente a 91 ms).

## Limitaciones y advertencias

- Punto débil en diagramas científicos (AI2D, TQA), imágenes médicas, relaciones espaciales complejas y preguntas sobre lo que ocurrirá después (por ejemplo, movimientos de juego) en lugar de lo que hay.
- Se muestra confiado cuando se equivoca en preguntas sobre diagramas no familiares (TQA), lo que puede engañar a sistemas que confíen ciegamente en las probabilidades.
- Las probabilidades están calibradas por modalidad y tipo de pregunta; aplicar el modelo fuera de esos tipos puede degradar la calibración.
- Licencia `fusion.safetensors` de investigación y uso no comercial: algunos datasets de entrenamiento (ScienceQA CC BY-NC-SA 4.0, ESC-50 CC BY-NC 3.0, Hateful Memes) no permiten uso comercial. Para uso comercial es necesario reentrenar con las recetas del repositorio sobre datos con licencias compatibles.
- Riesgo de sesgos derivados de los datasets de entrenamiento (COCO, ScienceQA, Hateful Memes, ESC-50), no evaluados explícitamente en la información disponible.
- No es un modelo generativo: no produce texto libre ni admite tool calling ni razonamiento multi-paso, por lo que no sirve para tareas conversacionales abiertas.
- Idiomas documentados limitados a inglés y chino, con soporte multilingüe declarado pero sin evaluación detallada.
- Sin resultados publicados para cuantizaciones ni para GPUs distintas de la RTX 4090.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zheqiushui/laya-omni
- Repositorio de código, documentación y herramienta de fine-tuning: https://github.com/ZHEQIUSHUI/laya-omni
- Documentación de resultados y ablaciones: https://github.com/ZHEQIUSHUI/laya-omni/blob/main/docs/results.md
- Documentación de fine-tuning: https://github.com/ZHEQIUSHUI/laya-omni/blob/main/docs/finetune.md
- Repositorio de Laya (Convai Innovations): https://github.com/NandhaKishorM/laya
- Modelo base Laya multilingual: https://huggingface.co/convaiinnovations/laya-multilingual
- Codificador de imagen SigLIP 2: https://huggingface.co/google/siglip2-base-patch16-256
- Codificador de audio Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
