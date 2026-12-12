# shiqianyan/WebNovel-JEV-35B-GGUF

## Resumen

WebNovel-JEV-35B-GGUF es la versión cuantizada en formato GGUF Q4_K_M de WebNovel-JEV-35B, un modelo especializado en la evaluación y selección automática de continuaciones de novelas web en chino. Lo desarrolla el usuario shiqianyan y se construye sobre Qwen3.5-35B-A3B (arquitectura MoE) y autotrust/JEV-35B. No es un modelo generativo conversacional: está diseñado para emitir decisiones de un solo paso (System-1) sobre borradores de texto, como adoptar, revisar o rechazar una continuación, detectar texto degenerado o puntuar 12 dimensiones literarias.

El modelo resuelve un problema concreto de los pipelines de generación de novelas web: filtrar automáticamente entre cientos de continuaciones candidatas cuáles merecen publicarse. Para ello expone una interfaz `/v1/decide` con tres tipos de petición (choice, noul y score) sobre una cabeza de decisión de 264 slots. Esta versión GGUF pesa aproximadamente 21,7 GB y está pensada para despliegue local con llama.cpp en GPU de consumo o estaciones de trabajo.

La relevancia de esta ficha radica en que documenta una release muy específica de nicho, con un pipeline de cuantización cuidadoso (imatrix de dominio y protección en bf16 de la cabeza de decisión) y unos resultados de evaluación parciales. La model card advierte de que las métricas de la versión GGUF aún están pendientes de medición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen3.5-35B-A3B) con cabeza de decisión de 264 slots |
| Parametros totales | 35B (según denominación del modelo base) |
| Parametros activos | no disponible (MoE, número exacto no especificado en la información) |
| Longitud de contexto | 16.384 tokens (valor de `-c` en el script de ejemplo; no se confirma el máximo nativo) |
| Tipos de cuantizacion | GGUF Q4_K_M con imatrix de dominio y `--output-tensor-type bf16` para la cabeza de decisión |
| Idiomas soportados | Chino (principal) e inglés (mezcla de instrucciones) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`WebNovel-JEV-35B-Q4_K_M.gguf`, ~21,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura transformer con mezcla de expertos (MoE), heredada de Qwen3.5-35B-A3B, y añade una cabeza de decisión de 264 slots que actúa como clasificador sobre opciones verbales. El entrenamiento se organiza en dos etapas de ajuste consciente del estado: la Stage 1 y la Stage 2 supervisan conjuntamente la decisión de tres niveles (pass, revise, reject), la detección de texto degenerado, la puntuación en 12 dimensiones y la comparación por pares, con contexto de novela china (extracto previo, resumen de estado de personajes y trama, y borrador a evaluar). Se introducen opciones desordenadas dinámicamente, dropout de estado y negativos degenerados de longitud emparejada para reducir el sesgo posicional y el atajo por longitud.

Sobre esa base se aplica una cirugía espectral de pesos para desacoplar el subespacio de la compuerta de seguridad y calibración de las capas sobreajustadas, seguida de un entrenamiento con cuantización consciente (QAT) de doble precisión: BF16 más STE asimétrico de 4 bits en bloques de 32, cubriendo 250 capas lineales objetivo y los 40 niveles de expertos MoE, con destilación de objetivos suaves de doble profesor. Tras el QAT se congelan los LoRA y se recalibra la cabeza de 264 slots con borrado ortogonal L1 y validación cruzada de 5 pliegues. Finalmente, los 250 LoRA se fusionan en FP32 sobre el BF16 y se exportan las versiones BF16, NVFP4 y GGUF Q4_K_M con imatrix de dominio para esta última.

## Capacidades

- Decisión de tres niveles sobre continuaciones de novela: pass, revise o reject.
- Compuerta de seguridad `noul` para detectar y bloquear borradores degenerados, repetitivos o de relleno.
- Puntuación continua en 12 dimensiones literarias (0–5): consistencia de personajes, carisma, distinción de diálogos, coherencia argumental, consistencia del mundo, ritmo, ganchos de suspense, recompensa emocional, densidad informativa, detalle visual, naturalidad del lenguaje y adecuación al género.
- Ranking por pares de continuaciones candidatas (pairwise ranking).
- Selección múltiple de 2 a 256 opciones mediante el tipo de petición `choice`.
- Interfaz HTTP `/v1/decide` compatible con el esquema de vLLM, servida mediante `decide_gguf.py`.
- No soporta tool calling, agentes multi-paso, visión ni audio según la información disponible.
- Capacidad multilingüe limitada: chino principal e inglés solo para instrucciones mezcladas.

## Casos de uso

- Filtrado automático en pipelines de generación de novelas web: el modelo recibe el extracto previo, el resumen de estado y el borrador generado por otro modelo, y devuelve pass/revise/reject para decidir si se publica o se regenera. Es adecuado por su decisión de un solo paso y su entrenamiento específico en este dominio.
- Detección de texto degenerado: la compuerta `noul` bloquea borradores con repeticiones, relleno o incoherencias antes de que lleguen a revisión humana, reduciendo costes de moderación.
- Puntuación editorial asistida: los 12 ejes literarios permiten priorizar candidatos por calidad y generar informes internos de evaluación sin intervención manual.
- Ranking de candidatos en generación multi-muestra: dadas varias continuaciones de la misma escena, el modelo las ordena por pares para elegir la mejor, útil en sistemas de best-of-N.
- Control de calidad en plataformas de contenido serializado: integrado en un servicio HTTP local, permite auditar lotes de capítulos de forma automatizada antes de su publicación.
- Investigación en evaluación literaria automática: sirve como juez de referencia para comparar modelos generadores de ficción china y medir su calidad narrativa de forma reproducible.
- Despliegue en estaciones de trabajo sin GPU de datacenter: al ser GGUF Q4_K_M de ~21,7 GB, puede ejecutarse con llama.cpp en una GPU de consumo de gama alta, lo que facilita prototipos y pruebas locales.

## Benchmarks y rendimiento

Los resultados publicados corresponden a etapas de entrenamiento previas y no a la versión GGUF final, cuyas métricas figuran como pendientes de medición en la model card.

| Versión | Macro-F1 decisión | ECE decisión | Consistencia de orden | Recall degenerado | Falsos rechazos | MAE 12 dim. | Pearson 12 dim. | Precisión pairwise |
|---|---|---|---|---|---|---|---|---|
| Stage 1 baseline | 0,6838 | 0,0871 | 0,9310 | 16/16 | 0/100 | 0,5192 | 0,6132 | 12/21 (57,1 %) |
| Stage 2 pre-QAT | 0,6860 | 0,0441 | 0,9224 | 16/16 | 0/100 | 0,4334 | 0,7033 | 15/21 (71,4 %) |
| WebNovel-JEV-35B BF16 | pendiente | — | — | — | — | — | — | — |
| WebNovel-JEV-35B NVFP4 | pendiente | — | — | — | — | — | — | — |
| WebNovel-JEV-35B-GGUF Q4_K_M | pendiente | — | — | — | — | — | — | — |

Protocolo de evaluación: 22 libros no vistos en entrenamiento, 116 muestras individuales (100 continuaciones humanas normales y 16 degeneradas) y 21 pares de comparación; decisión promediada en orden directo e inverso.

## Requisitos de hardware

- VRAM estimada: unos 21,7 GB solo para los pesos en Q4_K_M; con contexto de 16.384 tokens y overhead de llama.cpp, se recomienda al menos 24 GB de VRAM.
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB (entorno de validación declarado), A100 40/80 GB, H100; en consumo, RTX 4090 (24 GB) o RTX 3090 (24 GB) como mínimo ajustado.
- Cabe en GPU de consumo de 24 GB, aunque con margen limitado para contextos largos y procesamiento paralelo.
- Opciones de despliegue: llama.cpp (`llama-server`) más el puente `decide_gguf.py` incluido; también es posible usar el script `serve_gguf.sh`. No se documenta soporte para vLLM en esta versión (la variante NVFP4 es la recomendada para vLLM).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| WebNovel-JEV-35B-GGUF | 35B (MoE) | 16.384 (config. de ejemplo) | GGUF Q4_K_M | Apache 2.0 | Juez de continuaciones de novela china |
| WebNovel-JEV-35B (BF16) | 35B (MoE) | no disponible | BF16 (~67 GB) | Apache 2.0 | Misma tarea, precisión completa |
| WebNovel-JEV-35B-NVFP4 | 35B (MoE) | no disponible | NVFP4 (~25 GB) | Apache 2.0 | Misma tarea, orientado a vLLM en GPU |
| Qwen3.5-35B-A3B | 35B (MoE) | no disponible | no disponible | no disponible | Modelo base generalista |

No se dispone de datos de benchmarks comparativos entre estas variantes más allá de las etapas de entrenamiento mostradas en la sección anterior.

## Limitaciones y advertencias

- Modelo de nicho: optimizado para evaluación de continuaciones de novela web china; su generalización a inglés u otros géneros no está validada sistemáticamente.
- No es un modelo conversacional: no debe usarse para chat, preguntas abiertas, generación de código ni revisión en lenguaje natural extenso.
- Las métricas de la versión GGUF aún no se han publicado; los resultados mostrados corresponden a etapas previas y pueden no reflejar el rendimiento real de esta cuantización.
- Riesgo de alucinación y de sesgo posicional mitigado con entrenamiento específico, pero no eliminado; se recomienda validar con datos propios.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-35B-A3B y de autotrust/JEV-35B por si imponen restricciones adicionales.
- El contexto de ejemplo es de 16.384 tokens; textos más largos requerirán truncado o resumen previo.
- Requiere el puente `decide_gguf.py` para exponer `/v1/decide`; no es un servidor OpenAI estándar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shiqianyan/WebNovel-JEV-35B-GGUF
- Modelo base BF16: https://huggingface.co/shiqianyan/WebNovel-JEV-35B
- Versión NVFP4 para vLLM: https://huggingface.co/shiqianyan/WebNovel-JEV-35B-NVFP4
- Modelo base Qwen3.5-35B-A3B: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Modelo base autotrust/JEV-35B: https://huggingface.co/autotrust/JEV-35B
