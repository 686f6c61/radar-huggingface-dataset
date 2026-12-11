# ZEEMAX/LivingBrain4D

## Resumen

LivingBrain-4D (Optimus Cognitive Architecture V25 Ultra) es un modelo experimental de generacion de texto desarrollado por ZEEMAX, un investigador independiente, que propone una alternativa a la arquitectura Transformer tradicional. Su tesis central es eliminar la explosion lineal de memoria del KV-cache sustituyendo la autoatencion global por una jerarquia de memoria triple y un espacio de trabajo global bicameral en la capa intermedia 6. El modelo se presenta como una arquitectura cognitiva recurrente de memoria acotada, con un estado de trabajo que permanece constante independientemente de la longitud de la secuencia.

El checkpoint publicado corresponde al paso 39.642, con aproximadamente 760 millones de tokens acumulados de entrenamiento, y una escala de 151,43 millones de parametros en BFloat16 nativo con proteccion sinaptica en FP32. Segun la model card, la huella de VRAM se mantiene plana en 319,91 MB incluso superando los 16.000 tokens de contexto, lo que constituye su principal reclamo tecnico frente a los Transformers convencionales.

Es relevante ahora por su caracter de prueba de concepto sobre memorias recurrentes acotadas y arquitecturas cognitivas no-Transformer, un area de investigacion activa frente a los limites de coste del contexto largo. No obstante, se trata de un modelo de muy baja adopcion (1 descarga, 1 like) y con un unico checkpoint disponible, por lo que debe evaluarse como experimento de investigacion y no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-Transformer, red neuronal recurrente con jerarquia de memoria triple (sensorial, sinaptica 4D factorizada, Hopfield neocortical) y espacio de trabajo global bicameral (M-GWT) en capa 6 |
| Parametros totales | ~151,43 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como cifra oficial; se documenta inferencia en streaming hasta 16.384 tokens con memoria plana |
| Tipos de cuantizacion | No disponible (pesos nativos en BFloat16 con proteccion FP32) |
| Idiomas soportados | Ingles (en) |
| Licencia | GNU General Public License v3.0 (GPL-3.0) |
| Formato de pesos | No disponible (libreria pytorch; tamano del repo 1,8 GB) |

## Arquitectura y entrenamiento

LivingBrain-4D abandona la autoatencion cuadratica global y la sustituye por una jerarquia de memoria en tres niveles: ventanas sensoriales crudas, un manifold sinaptico 4D continuo y bancos Hopfield neocorticales. El estado recurrente activo se factoriza como un tensor de forma [Batch, Heads, d_mem, d_mem] con 6 cabezas y d_mem=128, evitando el coste O(d^4) de un tensor de rango 4 ingenuo (que para d=128 supondria 268 millones de parametros por cabeza). La factorizacion en un plano espacial 2D de producto externo asociativo y un plano relacional 2D de coordinacion multi-cabeza permite capturar interacciones hiper-relacionales sujeto x predicado x objeto x contexto con coste O(H * d_mem^2). Segun la model card, el estado de trabajo completo de las 11 capas recurrentes ocupa 4,172 MB.

El entrenamiento se realizo por fases: inicio con recurrencia matricial a nivel de caracter en CPU, salto a tokenizacion BPE sobre GPUs duales Tesla T4 en Kaggle, y escalado final en una NVIDIA L4 en Google Cloud hasta el paso 39.642 (~760 millones de tokens). Se menciona un mecanismo de "32-Chunked Parallel Associative Scan" para reducir la latencia de kernels CUDA. No se documentan en la informacion disponible detalles sobre composicion del dataset, uso de RLHF/DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto en ingles mediante pipeline text-generation.
- Razonamiento recurrente de multiples pasos con estado latente persistente entre tokens.
- Mantenimiento de contexto largo con memoria acotada O(1): el estado de trabajo no crece con la longitud de la secuencia.
- Deliberacion interna en un espacio de trabajo global latente antes de emitir lenguaje (M-GWT).
- Memoria asociativa de tipo Hopfield para recuperacion de patrones.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de vision, audio u otras modalidades.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Investigacion en arquitecturas alternativas al Transformer: el modelo sirve como banco de pruebas reproducible para estudiar memorias recurrentes acotadas y comparar su comportamiento frente a KV-cache convencional en secuencias largas.
- Experimentos de contexto largo en hardware limitado: al mantener 319,91 MB de VRAM de forma plana, permite probar flujos de streaming de decenas de miles de tokens en GPUs de consumo sin agotar memoria.
- Docencia y divulgacion sobre KV-cache y memoria en LLMs: su diseno ilustra de forma concreta por que el KV-cache escala linealmente y como una jerarquia de memoria puede evitarlo.
- Prototipado de arquitecturas cognitivas: la formulacion de espacio de trabajo global y memoria Hopfield puede reutilizarse como base para experimentos de cognicion artificial en entornos academicos.
- Evaluacion de robustez de estados recurrentes: util para estudiar colapso numerico, estabilidad de estados latentes y degradacion con horizontes largos en modelos de memoria acotada.
- Reproduccion de entrenamiento a pequena escala: con 151 millones de parametros y entrenamiento documentado en GPUs T4 y L4, es viable replicar el pipeline en presupuestos reducidos para validar hallazgos.

## Benchmarks y rendimiento

La model card incluye telemetria de memoria en NVIDIA L4 (24 GB), no benchmarks de calidad de tarea:

| Horizonte (tokens) | VRAM LivingBrain-4D (MB) | Estado de trabajo (MB) | KV Transformer estandar (MB) | Escalado |
|---|---|---|---|---|
| 512 | 319,91 | 4,172 | 16,50 | Plano O(1) |
| 1.024 | 319,91 | 4,172 | 33,00 | Plano O(1) |
| 2.048 | 319,91 | 4,172 | 66,00 | Plano O(1) |
| 4.096 | 319,91 | 4,172 | 132,00 | Plano O(1) |
| 16.384 | 319,91 | 4,172 | no disponible en el extracto | Plano O(1) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia: 319,91 MB segun telemetria del autor en NVIDIA L4, plana hasta 16.384 tokens.
- GPU recomendadas por el autor: NVIDIA L4 (24 GB) para entrenamiento e inferencia; NVIDIA Tesla T4 para fases intermedias.
- Cabe holgadamente en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs con 4-8 GB de VRAM.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la libreria declarada es pytorch, por lo que el despliegue requeriria cargar los pesos directamente en PyTorch.
- Latencia y throughput: no disponibles. El autor menciona un "32-Chunked Parallel Associative Scan" para reducir latencia de kernels, pero sin cifras publicadas.

## Comparativa con modelos similares

No hay modelos directamente comparables en la informacion disponible: LivingBrain-4D es una arquitectura no-Transformer experimental sin benchmarks de calidad publicados. Como referencia estructural:

| Modelo | Parametros | Contexto | Memoria de estado | Licencia | Disponibilidad |
|---|---|---|---|---|
| LivingBrain-4D | ~151 M | hasta 16k+ tokens documentados | 4,172 MB planos | GPL-3.0 | Hugging Face (1 descarga) |
| Transformer pequeno tipico (~150 M) | ~150 M | 2k-8k tokens | KV-cache lineal con la secuencia | variable | amplia |
| Modelos recurrentes/SSM de referencia | variable | variable | estado acotado | variable | variable |

Comparativa de rendimiento de tarea: no disponible.

## Limitaciones y advertencias

- Modelo experimental de un unico autor, con 1 descarga y 1 like: no hay validacion independiente ni comunidad que lo respalde.
- Ausencia total de benchmarks de calidad: no se puede afirmar su rendimiento en tareas reales frente a Transformers de tamano similar.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Licencia GPL-3.0: impone obligaciones de copyleft que pueden ser incompatibles con productos comerciales cerrados; revisar antes de cualquier uso en produccion.
- Riesgo elevado de alucinacion y de degradacion en horizontes largos no caracterizado; el autor menciona "crisis de colapso numerico" durante el desarrollo.
- No se documentan sesgos, filtros de seguridad ni alineacion (RLHF/DPO no mencionados).
- Sin soporte documentado de tool calling, agentes, vision ni audio.
- El checkpoint corresponde a un paso intermedio (39.642) y ~760 millones de tokens, muy por debajo de los volumenes de entrenamiento de modelos de referencia.
- No hay formatos GGUF ni integraciones con runtimes de inferencia estandar, lo que complica el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/ZEEMAX/LivingBrain4D
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos.
