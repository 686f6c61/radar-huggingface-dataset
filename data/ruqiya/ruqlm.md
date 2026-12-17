# Ruqiya/ruqlm

## Resumen

RuqLM es una familia de 16 modelos de lenguaje Transformer en arabe estandar moderno (MSA) entrenados desde cero por el autor Ruqiya, con tamanos que van de 0,74M a 29,89M de parametros. El objetivo del proyecto no es competir en capacidad generalista, sino servir como suite controlada de scaling laws: todos los modelos se entrenan con el mismo presupuesto fijo de 76,8M de tokens (6 epocas) sobre un corpus filtrado de 50.003 historias en arabe, lo que permite aislar que propiedades mejoran al aumentar parametros y cuales se saturan.

El hallazgo principal del paper asociado (arXiv:2612.19103) es una disociacion clara: la diversidad lexica (MATTR-50) y los errores ortograficos y de concordancia se saturan ya a 0,74M de parametros, mientras que la persistencia de entidades a lo largo del discurso (medida como porcentaje de abandono de personaje) escala de forma monotona hasta 29,89M. El modelo mas grande, ruq-30m, alcanza una perdida de validacion de 2,46-2,48 en tres semillas y dos backends de hardware (Apple MPS y TPU v5e).

Es relevante ahora porque demuestra que incluso modelos por debajo de 30M de parametros pueden ejecutarse integramente en el navegador via ONNX (hay una demo publica en ruqlm.web.app) y porque ofrece artefactos de medicion reproducibles (evaluaciones, scripts de entrenamiento y generacion de semillas) para estudiar scaling en lenguas de bajos recursos como el arabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con pre-RMSNorm, RoPE (theta = 10.000), SwiGLU y embeddings de entrada/salida atados |
| Parametros totales | 0,74M / 1,90M / 5,31M / 13,77M / 29,89M (escalera de 5 peldaños por semilla) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (los ONNX se exportan en precision completa; no se documentan variantes cuantizadas) |
| Idiomas soportados | Arabe (ar), concretamente arabe estandar moderno |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (float32) |

## Arquitectura y entrenamiento

Todos los checkpoints comparten la misma arquitectura decoder-only con pre-RMSNorm, RoPE con theta = 10.000, activacion SwiGLU de dimension aproximada 8/3 * d, embeddings de entrada y salida atados, dropout cero y ventana de 512 tokens. La escalera varia d_model, capas y cabezas: ruq-0.7m usa d=64, 4 capas y 4 cabezas; ruq-2m usa d=128, 4 capas y 4 cabezas; ruq-5m usa d=256, 4 capas y 4 cabezas; ruq-15m usa d=384, 6 capas y 6 cabezas; y ruq-30m usa d=512, 8 capas y 8 cabezas.

El entrenamiento se realizo desde cero sobre 50.003 historias en arabe estandar moderno (12,8M de tokens unicos) con un presupuesto fijo de 76,8M de tokens (6 epocas) y un tokenizador BPE especifico de dominio con 8.192 tipos (fertilidad en held-out de 1,411 tokens por palabra). Se replico la escalera completa con tres semillas (42, 1337 y 2026) y en dos backends: Apple M2 Max con MPS en float32 y Google Cloud TPU v5e (v5litepod-1) via PyTorch/XLA. Existe ademas un control de learning rate alto (lr = 2e-3 frente al estandar 6e-4) para el modelo de 0,74M. No se menciona RLHF, DPO ni ajuste por instrucciones: el entrenamiento es puramente de modelado de lenguaje autoregresivo.

## Capacidades

- Generacion de texto en arabe estandar moderno, orientada a la continuacion y generacion de historias.
- Modelado autoregresivo de secuencias con contexto de 512 tokens.
- Capacidad de mantener coherencia de entidades a lo largo del discurso, que es precisamente la dimension que escala con el numero de parametros.
- Generacion de texto en el navegador mediante ONNX Runtime Web (demo publica en ruqlm.web.app).
- Ejecucion en Python con ONNX Runtime o PyTorch (safetensors).
- No dispone de tool calling, function calling, modo de razonamiento extendido, vision, audio ni capacidades de agente multi-paso.
- Capacidad multilingue limitada al arabe; no se documenta soporte para otros idiomas.

## Casos de uso

- Investigacion de scaling laws en lenguas de bajos recursos: la suite permite estudiar, con presupuesto de datos fijo, que propiedades linguisticas escalan y cuales se saturan, usando los scripts de evaluacion determinista incluidos en el repositorio.
- Experimentos reproducibles de entrenamiento en hardware modesto: el modelo mas grande (29,89M) se entrena en un Apple M2 Max con MPS y se replica en una TPU v5e, lo que lo hace adecuado para validar pipelines de entrenamiento (MPS, CUDA, XLA) sin infraestructura de gran escala.
- Generacion de historias cortas en arabe: con 512 tokens de contexto y el tokenizador BPE entrenado en el dominio, puede continuar prompts narrativos en arabe estandar moderno; ruq-30m es el checkpoint recomendado por su menor tasa de abandono de entidades (8,3% frente a 26,8% en ruq-0.7m).
- Demos educativas y aplicaciones web sin servidor: la exportacion ONNX permite ejecutar inferencia integramente en el navegador, util para talleres, articulos divulgativos o demos de NLP en arabe sin coste de servidor.
- Linea base para comparativas de modelos pequenos: al incluir tokens de 5-grama como referencia y metricas deterministas (MATTR-50, errores ortograficos y de concordancia, abandono de caracteres), sirve como baseline cuantitativo en estudios de generacion de texto en arabe.
- Estudio de tokenizacion para arabe: el tokenizador BPE de 8.192 tipos con fertilidad de 1,411 tokens por palabra puede reutilizarse para analizar el impacto de la segmentacion en modelos arabes mas grandes.
- Pruebas de inferencia en dispositivos con recursos muy limitados: ruq-0.7m (2,8 MB en safetensors, 3,2 MB en ONNX) y ruq-2m (7,3 MB) caben en cualquier dispositivo y permiten validar pipelines de despliegue ONNX con latencia minima.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). En su lugar reporta diagnosticos deterministas sobre 300 historias por sistema (4.800 generaciones neuronales) y perdidas de validacion:

| Metrica | 5-grama | ruq-0.7m (media 3 semillas) | ruq-0.7m (lr=2e-3) | ruq-30m (media 3 semillas) | Corpus |
|---|---|---|---|---|---|
| MATTR-50 (diversidad lexica) | 0,949 | 0,841 ± 0,004 | 0,838 | 0,839 ± 0,001 | 0,865 |
| Errores ortograficos + concordancia (/100 palabras) | 0,001 | 0,044 | 0,052 | 0,023 | 0,010 |
| Abandono de personaje (%) | 58,3% | 26,8% ± 5,9% | 19,9% | 8,3% ± 1,5% | 2,1% |
| Solapamiento literal de 12-gramas con el corpus | no disponible | no disponible | no disponible | 0,03%-0,09% | no disponible |

Perdidas de validacion por peldaño y semilla:

| Peldaño | Parametros | Perdida (semilla 42, MPS) | Perdida (semilla 1337, MPS) | Perdida (semilla 2026, TPU v5e) |
|---|---|---|---|---|
| ruq-30m | 29,89M | 2,46 | 2,48 | 2,47 |
| ruq-15m | 13,77M | 2,53 | 2,56 | 2,54 |
| ruq-5m | 5,31M | 2,74 | 2,74 | 2,73 |
| ruq-2m | 1,90M | 3,10 | 3,12 | 3,14 |
| ruq-0.7m | 0,74M | 3,67 | 3,67 | 3,67 |
| ruq-0.7m (lr=2e-3) | 0,74M | 3,47 | no disponible | no disponible |

Otros datos reportados: la reduccion del abandono de personaje es de 4,5x en la semilla 42 (p = 0,0001), 2,0x en la semilla 1337 (p = 0,0089) y monotona en los cinco peldaños en la semilla 2026 (3,6x, p = 0,0001). En una evaluacion con juez LLM de 70B sobre 50 historias valoradas por humanos, el juez asigna 5,00 ± 0,00 en gramatica y consistencia (correlacion rho = 0,000) e infla la creatividad en +1,48 puntos.

## Requisitos de hardware

- VRAM estimada: el checkpoint mayor (ruq-30m) ocupa 114,0 MB en safetensors y 114,8 MB en ONNX en float32; ruq-15m ocupa 52,5 MB; ruq-5m, 20,3 MB; ruq-2m, 7,3 MB; ruq-0.7m, 2,8 MB. Cualquier GPU consumer actual puede alojarlos con holgura.
- GPU recomendadas: no se especifican requisitos minimos; el entrenamiento se realizo en Apple M2 Max (MPS) y en Google Cloud TPU v5e. La inferencia funciona en CPU con ONNX Runtime y en cualquier GPU con PyTorch.
- Cabe en GPU consumer: si, en todas las tarjetas actuales, incluida cualquier GPU integrada, dado el tamano inferior a 115 MB del modelo mas grande.
- Opciones de despliegue: ONNX Runtime (Python y navegador via ONNX Runtime Web), PyTorch con safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia de categoria, los modelos arabes pequenos de proposito general suelen tener ordenes de magnitud mas parametros (miles de millones), mientras que RuqLM se posiciona como suite de investigacion de scaling por debajo de 30M de parametros; no se dispone de datos de rendimiento de terceros para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| RuqLM (ruq-30m) | 29,89M | 512 | Apache-2.0 | safetensors, ONNX | Suite de scaling en arabe, 16 checkpoints |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- Capacidad linguistica muy limitada: el modelo mas grande tiene 29,89M de parametros y se entreno con solo 76,8M de tokens; no es apto para tareas generales de NLP, razonamiento ni codigo.
- Contexto corto de 512 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Sesgos: entrenado exclusivamente con 50.003 historias en arabe estandar moderno, por lo que hereda los sesgos de ese corpus y no cubre dialectos arabes ni otros idiomas.
- Riesgo de alucinacion y de incoherencia narrativa: incluso ruq-30m abandona el personaje en un 8,3% de los casos medidos, frente al 2,1% del corpus original.
- Calidad de superficie limitada: la tasa de errores ortograficos y de concordancia es de 0,023 por 100 palabras en ruq-30m (0,010 en el corpus), y la diversidad lexica (MATTR-50 de 0,839) es inferior a la del corpus (0,865).
- El juez LLM de 70B empleado en la evaluacion muestra correlacion nula con las valoraciones humanas en gramatica y consistencia e infla la creatividad; no debe usarse como unica senal de calidad.
- Licencia Apache-2.0: permite uso comercial con atribucion, pero el modelo no esta disenado ni validado para produccion.
- No hay soporte documentado de tool calling, agentes ni modo de razonamiento; no debe asumirse ninguna de estas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/Ruqiya/ruqlm
- Demo en navegador: https://ruqlm.web.app
- Paper (arXiv): https://arxiv.org/abs/2612.19103
