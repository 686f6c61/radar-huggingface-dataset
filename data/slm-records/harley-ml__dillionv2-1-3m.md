# SLM-Records/Harley-ml__Dillionv2-1.3M

## Resumen

Dillionv2 es un modelo de lenguaje de tipo small language model (SLM) de 1,3 millones de parametros, desarrollado por Paul Courneya (Harley-ml) y distribuido bajo el identificador SLM-Records/Harley-ml__Dillionv2-1.3M. Se trata de la segunda generacion de la familia Dillion, orientada a investigacion educativa, experimentacion con arquitecturas transformer muy compactas y despliegue en dispositivos con recursos minimos.

El modelo emplea la arquitectura Qwen3.5 y fue entrenado sobre 24 000 millones de tokens procedentes de un corpus de nueve fuentes (FineWeb-edu, DCLM-Edu, The Pile Deduplicated, FineMath, Cosmopedia-v2, Wikipedia, codigo Python educativo, LessWrong y configuraciones/cards de Hugging Face), con una perdida final de 3,078 (perplejidad 21,417) tras 35 horas de entrenamiento en una RTX 2060 y dos T4 de Kaggle.

Su relevancia es fundamentalmente metodologica: permite estudiar el efecto de cambios de diseno (tamano oculto, vocabulario, optimizador, scheduler) en modelos de escala minima, y sirve como base para fine-tuning experimental. No esta pensado para produccion ni para tareas de chat, codigo o razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura Qwen3.5) |
| Parametros totales | ~1,3M (1.285.200 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card indica "contexto corto" sin cifra) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican variantes GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (framework PyTorch / transformers) |

Detalles adicionales de configuracion: hidden size 96, 9 capas, intermediate size 288, 3 cabezas de atencion, vocabulario de 2564 tokens.

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only basado en la arquitectura Qwen3.5, sin mecanismos de mezcla de expertos ni atencion lineal. Respecto a Dillion v1, el hidden size paso de 72 a 96, las capas se redujeron de 12 a 9 para mantenerse dentro del presupuesto de parametros, y el vocabulario se recorto de 3076 a 2564 tokens para liberar parametros. El optimizador cambio de SGD a AdamW y el scheduler de coseno a WSD (warmup-stable-decay), lo que segun el autor mejoro la perdida final.

El entrenamiento consistio en una epoca sobre 24 000 millones de tokens (de un corpus total de 34 000 millones, 146 GB) con batch size 384 y acumulacion de gradientes 2, durante 35 horas en una RTX 2060 y dos T4 de Kaggle. Las nueve fuentes del dataset son: FineWeb-edu (35 GB), DCLM-Edu (20 GB), The Pile Deduplicated (20 GB), FineWeb-HQ (20 GB), FineMath (13 GB), Cosmopedia-v2 (7 GB), Wikipedia (5 GB), NpSetPython-Edu (3,5 GB) y un bloque miscelaneo de 600 MB con LessWrong, configuraciones de Hugging Face y model/dataset cards. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles, entrenada para modelado de lenguaje puro.
- Produccion de texto con estilo y semantica basicas derivadas de corpus web, educativos y matematicos.
- No dispone de modo de razonamiento, vision, audio ni etiquetas think.
- No soporta tool calling ni function calling de forma nativa.
- No esta capacitado para tareas de agente ni razonamiento multi-paso.
- Soporte multilingue limitado al ingles.
- Capacidad practica de continuacion de texto y fine-tuning como base para tareas especificas.

## Casos de uso

- Investigacion sobre escalado en SLMs: permite medir el impacto de cambios concretos de arquitectura (hidden size, vocabulario, profundidad) con un presupuesto de computo de 35 horas en GPUs de gama baja y media.
- Experimentos reproducibles de preentrenamiento: el autor publica el corpus (34 000 millones de tokens, 146 GB) y la receta, lo que facilita replicar o variar el entrenamiento en entornos academicos.
- Fine-tuning educativo de demostracion: util como modelo base para ejercicios practicos de ajuste supervisado (SFT) en asignaturas de IA, por su baja huella de parametros y su licencia MIT permisiva.
- Despliegue en dispositivos edge: con 1,3M de parametros cabe en microcontroladores, Raspberry Pi y telefonos, usando PyTorch/transformers en CPU o exportando a otros runtimes.
- Pruebas de tokenizacion y compresion: un vocabulario de 2564 tokens y un modelo pequeno permiten validar pipelines de tokenizacion, medicion de perplejidad y analisis de perdida.
- Evaluacion comparativa en leaderboards de SLMs: sirve como punto de referencia en tablas como el Open SLM Leaderboard de AxiomicLabs para modelos por debajo de 10M de parametros.
- Generacion de datos sinteticos de baja calidad para pruebas unitarias: util para poblar pipelines de evaluacion con texto rudimentario sin coste de inferencia.

## Benchmarks y rendimiento

| Benchmark | Dillion (v1) | Dillionv2 |
|---|---:|---:|
| BLiMP | 62,94% | 64,96% |
| ARC Easy (Norm) | 31,36% | 29,63% |
| PiQA (Norm) | 53,10% | 53,16% |
| SWAG (Norm) | 30,36% | 32,07% |
| HellaSwag (Norm) | 26,65% | 27,37% |
| ArithMark | 24,80% | 27,00% |
| Promedio (AVG) | 38,20% | 39,03% |

Notese que la model card reporta HellaSwag 27,27% en el resumen y 27,37% en la tabla; se ofrecen ambos datos tal cual. El modelo mejora a v1 en todos los benchmarks salvo ARC Easy. Perdida final 3,078; perplejidad 21,417.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 (1,3M de parametros, ~5 MB de pesos) y aun menor en FP16/BF16.
- GPU recomendadas: cualquier GPU consumer sirve; el autor entreno con una RTX 2060 y dos T4 de Kaggle. No requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU consumer, incluso integradas, y en CPU, Apple Silicon (MPS) y moviles.
- Opciones de despliegue: PyTorch con transformers (script de inferencia publicado en la model card). No se publican integraciones para vLLM, llama.cpp, Ollama ni TGI; al estar solo en safetensors habria que convertir a GGUF u otros formatos.
- Latencia y throughput: no disponible. Dado el tamano, la latencia dominada por el coste fijo de arranque y el overhead de Python/transformers; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dillionv2 (este modelo) | ~1,3M | no disponible | AVG 39,03% (tabla del autor) | MIT | Hugging Face |
| Dillion v1 | ~1,2M | no disponible | AVG 38,20% | MIT | Hugging Face |
| Otros SLMs del Open SLM Leaderboard | no disponible | no disponible | no disponible | variable | Hugging Face Spaces (AxiomicLabs) |

El unico comparable directo con datos publicados por el autor es Dillion v1. La model card remite al Open SLM Leaderboard de AxiomicLabs para comparaciones detalladas con modelos de la misma escala, pero no se incluyen cifras en la informacion proporcionada.

## Limitaciones y advertencias

- El autor indica explicitamente que el modelo no puede mantener una conversacion (chat), escribir codigo, razonar ni responder de forma factual.
- Contexto corto: la model card senala la limitacion pero no publica el valor exacto.
- Riesgo elevado de generacion no factual y de texto incoherente dado el tamano de 1,3M de parametros.
- Sesgos heredados de corpus web masivos (Common Crawl, The Pile, Wikipedia, LessWrong), con posible presencia de contenido sesgado o no filtrado, especialmente en la fuente de LessWrong y en las configuraciones/cards de Hugging Face incluidas en "Misc".
- Rendimiento por debajo de un modelo de lenguaje util en la practica: los propios benchmarks (AVG 39%) reflejan un desempeno cercano al azar en varias tareas.
- Licencia MIT: permisiva para uso comercial, pero la baja calidad limita su aplicacion real; exige evaluacion propia antes de cualquier despliegue.
- No hay cuantizaciones publicadas ni formatos GGUF/ONNX en el repositorio, lo que obliga a exportar manualmente para runtimes distintos de transformers.
- El modelo solo cubre ingles; cualquier uso en castellano u otros idiomas carece de soporte.
- Numero de descargas y likes: 0 en la fecha de consulta; no hay evidencia de una comunidad activa ni de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/Harley-ml__Dillionv2-1.3M
- Modelo v1: https://huggingface.co/Harley-ml/Dillion-1.2M
- Open SLM Leaderboard (AxiomicLabs): https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Datasets citados: HuggingFaceFW/fineweb-edu, EleutherAI/the_pile_deduplicated, HuggingFaceTB/dclm-edu, HuggingFaceTB/finemath, HuggingFaceTB/smollm-corpus, wikimedia/wikipedia, Harley-ml/lesswrong, Harley-ml/HFMC, AxiomicLabs/NPset-2-Python-Edu (en https://huggingface.co/datasets/)
