# SLM-Records/GODELEV__Rose-Pro

## Resumen

Rose Pro es un modelo de lenguaje de 151,3 millones de parametros desarrollado por SLM-Records (bajo el identificador GODELEV/Rose-Pro en Hugging Face), tercera iteracion de la familia Rose X1 tras Rose-Mini y Rose-Medium. Se trata de un modelo preentrenado desde cero sobre aproximadamente 80.000 millones de tokens en ingles, con una arquitectura propia denominada Rose X1 que incorpora mecanismos de "refresh gates" y reinieccion de embeddings del token original.

El modelo esta pensado para generacion de texto y evaluacion de tecnicas de arquitectura a escala reducida: sus resultados en benchmarks de conocimiento y razonamiento son modestos (MMLU 26,13%, HellaSwag 38,24%, PIQA 65,18%), lo que lo situa como un modelo de investigacion y no como un asistente de proposito general. Su interes radica en la trazabilidad completa del preentrenamiento (80B tokens, perplexidad de validacion 5,08 en WikiText-2 Word PPL 25,05) y en la publicacion abierta de resultados comparativos frente a sus predecesores.

Con 24 capas, dimension oculta de 640, 10 cabezas de atencion y 10 cabezas KV, ventana de contexto nativa de 2048 tokens y licencia Apache 2.0, Rose Pro es relevante ahora como referencia reproducible para experimentos de arquitectura a escala 150M, no como alternativa competitiva a modelos frontera o a modelos pequenos modernos bien alineados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Rose X1 (transformer propio, con refresh gates en capas 9 y 18, QK norm y reinieccion de embeddings del token original) |
| Parametros totales | 151.274.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (ventana nativa) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision completa) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere custom_code; tamano de repo 0,6 GB) |

Datos adicionales: 24 capas, hidden size 640, 10 cabezas de atencion y 10 cabezas KV, optimizador muon_adamw, 79.967.283.200 tokens de entrenamiento, perplexidad de validacion 5,08.

## Arquitectura y entrenamiento

Rose Pro pertenece a la familia Rose X1, una arquitectura transformer propia con 24 capas y dimension oculta de 640, 10 cabezas de atencion y 10 cabezas KV (atencion multi-cabeza sin GQA). Incluye QK norm, dos modulos denominados "refresh gates" situados en las capas 9 y 18, y una tecnica de reinieccion de los embeddings del token original durante el calculo. El autor no detalla en la model card el funcionamiento interno de estas innovaciones, que son precisamente el objeto de estudio del modelo. La carga de pesos requiere codigo personalizado (`custom_code`), por lo que no es compatible con implementaciones estandar sin el repositorio auxiliar.

El preentrenamiento se realizo desde cero sobre 79.967.283.200 tokens en ingles, con el optimizador muon_adamw. No se documentan fases de RLHF, DPO, SFT ni instruccion especificas: es un modelo base preentrenado. El autor publica resultados comparativos frente a Rose-Mini y Rose-Medium, mostrando mejoras consistentes en tareas de sentido comun y lenguaje, pero estancamiento o retrocesos en tareas aritmeticas (ArithMark 3: 38,30% en Medium frente a 38,20% en Pro) y de veracidad (TruthfulQA MC2 baja de 44,28% en Mini a 39,82% en Pro).

## Capacidades

- Generacion de texto en continuacion de secuencia (modelo base, no instruido).
- Razonamiento basico de sentido comun y comprension lectora limitada (HellaSwag 38,24%, ARC-Easy 48,65%).
- Conocimiento general enciclopedico reducido (MMLU 26,13%).
- Aritmetica debil (ArithMark 3: 38,20%).
- Modelado de lenguaje con perplexidad de 25,05 palabras en WikiText-2.
- Capacidad multilingue: no disponible; unicamente entrenado y evaluado en ingles.
- Soporte de tool calling / function calling: no disponible (no es un modelo instruido).
- Capacidades de agente o razonamiento multi-paso: no disponibles.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento (thinking): no disponible.

## Casos de uso

- Investigacion de arquitecturas a escala 150M: Rose Pro permite reproducir y comparar tecnicas basandose en un entrenamiento documentado de 80B tokens en ingles; su valor es la trazabilidad total del proceso y la publicacion de resultados frente a sus predecesores.
- Estudio de mecanismos de "refresh gates": los modulos situados en las capas 9 y 18 son un objetivo concreto de analisis experimental para investigadores que estudian gateado en transformers pequenos.
- Experimentos de reinieccion de embeddings: la reinieccion de los embeddings del token original es una tecnica poco comun que puede servir de base en estudios de anclaje de representaciones.
- Evaluacion comparativa de preentrenamiento desde cero: con 80B tokens y verificacion de perplexidad, es util como linea base en proyectos que comparan tokenizadores, optimizadores (muon_adamw) o curriculos.
- Generacion de texto sin instrucciones en tareas de continuacion: con ventana de 2048 tokens, puede usarse para completar parrafos o documentos cortos en ingles, siempre revisando la salida por la alta tasa de error.
- Docencia universitaria y divulgacion: su tamano (0,6 GB, 151M parametros) permite ejecutar inferencia en hardware modesto, sirviendo como ejemplo didactico de un transformer propio entrenado a escala pequena.
- Reproducibilidad de benchmarks: el autor publica resultados 0-shot frente a Rose-Mini y Rose-Medium, lo cual enclava al modelo como punto de referencia para validar harness de evaluacion propios.

## Benchmarks y rendimiento

Resultados 0-shot publicados por el autor, comparando con Rose-Mini y Rose-Medium:

| Benchmark | Rose-Mini | Rose-Medium | Rose Pro |
|---|---:|---:|---:|
| HellaSwag | 28,95% | 35,29% | 38,24% |
| PIQA | 58,54% | 62,95% | 65,18% |
| ARC-Easy | 36,62% | 44,19% | 48,65% |
| ARC-Challenge | 24,32% | 26,19% | 26,96% |
| WinoGrande | 51,54% | 49,80% | 50,43% |
| BoolQ | 61,90% | 55,66% | 60,40% |
| OpenBookQA | 29,40% | 32,60% | 33,60% |
| CommonsenseQA | 19,74% | 21,21% | 19,49% |
| LAMBADA | 22,03% | 31,71% | 32,99% |
| BLiMP | 76,72% | 79,30% | 79,26% |
| MMLU | 23,24% | 23,98% | 26,13% |
| SciQ | 55,90% | 67,10% | 68,80% |
| COPA | 59,00% | 69,00% | 69,00% |
| RACE | 27,18% | 29,09% | 30,24% |
| SWAG | 44,32% | 52,79% | 55,39% |
| TruthfulQA MC2 | 44,28% | 41,83% | 39,82% |
| WikiText-2 Word PPL | 46,05 | 27,67 | 25,05 |
| WikiText-2 Byte PPL | 2,047 | 1,861 | 1,826 |

| Modelo | ArithMark 3 | BananaMind Bench 1.1 |
|---|---:|---:|
| Rose-Mini | 36,50% | 1037,37 Elo |
| Rose-Medium | 38,30% | 1098,7 Elo |
| Rose Pro | 38,20% | 1105 Elo |

No se publican resultados de HumanEval, GSM8K ni MMLU-Pro; HumanEval y GSM8K no figuran en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en precision completa (FP32) los 151M parametros ocupan aproximadamente 0,6 GB de pesos mas el estado de activaciones y KV cache (2048 tokens con 24 capas y 10 cabezas KV es despreciable), por lo que cabe en cualquier GPU de consumo con 4 GB o mas; en BF16 en torno a 0,3-0,4 GB de pesos.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4060, RTX 4090) es sobrada; tambien CPU.
- Cabe en consumer GPU: si, en practicamente cualquier modelo con >=4 GB de VRAM. Tamano del repo: 0,6 GB.
- Opciones de despliegue: no disponible de forma estandar; requiere `custom_code` (trust_remote_code) en `transformers`. No se confirma soporte en vLLM, llama.cpp, Ollama, TGI ni GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rose Pro | 151M | 2048 | MMLU 26,13%; HellaSwag 38,24%; WikiText-2 PPL 25,05 | Apache 2.0 | Hugging Face, requiere custom_code |
| Rose-Medium | no disponible | no disponible | MMLU 23,98%; HellaSwag 35,29%; ArithMark 38,30% | no disponible | Hugging Face (familia Rose) |
| Rose-Mini | no disponible | no disponible | MMLU 23,24%; HellaSwag 28,95%; ArithMark 36,50% | no disponible | Hugging Face (familia Rose) |
| Alternativas de escala 150M (referencia: GPT-2 124M) | 124M | 1024 | MMLU ~26%; HellaSwag ~29% | MIT (pesos publicos) | Hugging Face, amplio soporte en llama.cpp, vLLM, etc. |

Nota: la comparativa con otros modelos de la misma escala solo se apoia en datos publicados por el propio autor para la familia Rose; no se dispone en la informacion proporcionada de evaluaciones normalizadas frente a modelos equivalentes modernos.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones ni alineamiento: seguira texto en vez de obedecer ordenes, y no soporta chat, tool calling ni agentes.
- Rendimiento bajo en conocimiento enciclopedico (MMLU 26,13%) y aritmetica (ArithMark 38,20%), con alta probabilidad de respuestas incorrectas y alucinadas en tareas factuales.
- Retroceso en tareas de veracidad: TruthfulQA MC2 cae de 44,28% (Mini) a 39,82% (Pro), lo que anticipa sesgos y afirmaciones falsas sin filtro.
- Contexto limitado a 2048 tokens, insuficiente para tareas de contexto largo.
- Solo ingles: no hay soporte multilingue disponible.
- Requiere cargar `custom_code` del autor (trust_remote_code), lo cual implica ejecutar codigo de terceros en el entorno de inferencia; revisar el codigo antes de uso productivo.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de RLHF/DPO y la baja calidad sugieren que no es apto para productos orientados a usuario sin post-entrenamiento adicional.
- La arquitectura Rose X1 no esta detallada en la model card; los "refresh gates" y la reinieccion de embeddings requieren estudios adicionales para garantizar estabilidad en produccion.
- Riesgo de reproducibilidad: no se documentan estrategias de cuantizacion ni scripts de conversion a GGUF, lo que limita opciones de despliegue optimizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/GODELEV__Rose-Pro
- Grafo de arquitectura (hfviewer): https://hfviewer.com/GODELEV/Rose-Pro
- Repositorio de la familia Rose (referencia en la model card): https://huggingface.co/GODELEV/Rose-Pro
