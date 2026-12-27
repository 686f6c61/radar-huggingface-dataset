# Tassels-zcx/MemDelta

## Resumen

MemDelta es un sistema de memoria paramétrica de largo plazo para agentes LLM, publicado por Chenxu Zhang y colaboradores (repositorio de usuario Tassels-zcx) junto al artículo arXiv:2612.32931. En lugar de ampliar el contexto con texto histórico, MemDelta mantiene un estado de memoria de tamaño fijo de 352 KiB entre sesiones, que los LLM lectores congelados consumen sin reentrenarse. El sistema separa qué revisar (resta de proyección de rango 2 no expansiva) de cuánto escribir (una puerta de escritura selectiva en dos etapas).

El repositorio distribuye dos tipos de artefactos: compiladores de sesión única y decoders adaptadores (etapa 0 congelada) para Qwen3-8B, Qwen3-4B y Ministral-3-8B-Instruct-2512, y escritores MemDelta en formato `memdelta-v1` con 889.956 parámetros activos (3,56 MB) o 822.018 en la variante sin puerta. Los escritores están entrenados con reglas delta sobre el backbone congelado, con tres semillas (42, 73 y 101) por configuración y verificación de equivalencia bit a bit frente a los resultados del artículo.

La relevancia práctica está en que permite memoria persistente entre sesiones con un coste de almacenamiento de cientos de KiB y sin modificar los pesos del modelo base, algo útil para agentes que deben recordar preferencias o datos de usuario a lo largo de muchas interacciones. El repo ocupa 7,6 GB, es de diciembre de 2026 y cuenta con licencia Apache-2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Escritores de memoria paramétrica con regla delta selectiva sobre backbone transformer congelado; compilador de sesión única con decoder de 34-36 capas y encoder ModernBERT-base |
| Parametros totales | 657,3 M (compilador Qwen3-8B), 580,7 M (compilador Qwen3-4B), 659,7 M (compilador Ministral-3-8B); escritores: 889.956 activos (con puerta) / 822.018 (sin puerta) |
| Parametros activos | 889.956 (escritor `memdelta-v1` con puerta selectiva); 822.018 en `w/o Gate` |
| Longitud de contexto | No disponible (el estado de memoria es de tamaño fijo: 352 KiB) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | `.safetensors` (`memdelta-v1`) para escritores; `pytorch_model.bin` para compiladores; librería PyTorch |

## Arquitectura y entrenamiento

MemDelta desacopla dos operaciones sobre el estado de memoria paramétrico: la corrección de contenido mediante una sustracción de proyección de rango 2 no expansiva (qué revisar) y la intensidad de la actualización mediante una puerta de escritura selectiva en dos etapas (cuánto escribir). El estado resultante tiene un tamaño fijo de 352 KiB por agente, independiente del número de sesiones acumuladas, y se inyecta en un lector LLM congelado.

Los compiladores de sesión única se entrenaron como etapa 0 congelada: el de Qwen3-8B durante 51.885 pasos, y los de Qwen3-4B y Ministral-3-8B durante 10.377 pasos cada uno, todos con 34-36 capas y ModernBERT-base como encoder de contexto. Los escritores se entrenaron con reglas delta sobre el backbone congelado: 51K pasos en la configuración compartida multitarea de Qwen3-8B y 36K pasos en la variante sin puerta, con tres semillas por configuración. La verificación reportada alcanza una equivalencia bit a bit exacta (`max_abs_diff = 0.0`) frente a las ejecuciones del paper, y cada escritor incluye el digest SHA-256 de su compilador correspondiente. No se detalla en la información disponible la composición del dataset de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Memoria paramétrica de largo plazo entre sesiones con estado fijo de 352 KiB.
- Actualización selectiva de memoria mediante regla delta y puerta de escritura en dos etapas.
- Compilación de sesiones de conversación a un espacio de memoria consumible por un LLM lector congelado.
- Compatibilidad con varios backbones: Qwen3-8B, Qwen3-4B y Ministral-3-8B-Instruct-2512, con ModernBERT-base como encoder de contexto.
- Escritores multitarea compartidos y específicos de tarea (PersonaMem-v2, PrefEval).
- Inferencia multipropósito mediante el comando `memdelta predict` del repositorio de código.
- Formato portable `memdelta-v1` con metadatos y verificación SHA-256.

## Casos de uso

- Asistentes conversacionales con memoria de usuario: el escritor almacena preferencias y correcciones entre sesiones en 352 KiB, de modo que el lector congelado puede responder consultas sobre sesiones anteriores sin ampliar el contexto.
- Agentes de atención al cliente multisesión: el estado de memoria persistente permite recordar cambios solicitados por el usuario (por ejemplo, ajustes de configuración) y aplicarlos en interacciones futuras.
- Personalización de recomendaciones: los escritores entrenados sobre PersonaMem-v2 permiten mantener perfiles de usuario actualizados de forma incremental con un coste de almacenamiento mínimo.
- Gestión de preferencias en sistemas de evaluación: los escritores de PrefEval mantienen preferencias a lo largo de hasta 300 turnos, adecuados para evaluar consistencia de un asistente en conversaciones largas.
- Integración con backbones existentes sin reentrenamiento: al operar sobre Qwen3-8B, Qwen3-4B o Ministral-3-8B congelados, se puede añadir memoria persistente a pipelines ya desplegados sin tocar los pesos del lector.
- Investigación en memoria de agentes: el formato `memdelta-v1` con digest SHA-256 y equivalencia bit a bit facilita reproducir los experimentos del artículo y comparar variantes con y sin puerta de escritura.
- Despliegue en entornos con almacenamiento restringido: el estado de 352 KiB por agente permite almacenar memoria persistente para muchos usuarios en disco, sin crecer con el historial.

## Benchmarks y rendimiento

| Configuración | Backbone | Métrica | Resultado |
|---|---|---|---|
| Shared multi-task MemDelta (51K pasos) | Qwen3-8B | Macro de 3 benchmarks; interferencia | 68,67 %; 24/24 |
| Shared multi-task `w/o Gate` (36K pasos) | Qwen3-8B | Macro de 3 benchmarks | 67,38 % |
| PersonaMem-v2 task-specific | Qwen3-8B | Overall (media de 3 semillas) | 44,15 % |
| PrefEval task-specific | Qwen3-8B | Avg.; a 300 turnos | 77,12 %; 78,39 % |
| Cross-family PrefEval | Ministral-3-8B-Instruct-2512 | Avg. (vs. RPMem) | 73,27 % (+6,11 pp) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Los escritores `memdelta-v1` ocupan 3,56 MB (con puerta) o 3,29 MB (sin puerta), por lo que la memoria persistente por agente es despreciable en comparación con el lector.
- Los compiladores ocupan 2,32-2,64 GB en disco y tienen 580,7-659,7 M de parámetros; la VRAM necesaria para inferencia depende además del backbone lector (Qwen3-8B, Qwen3-4B o Ministral-3-8B).
- Para Qwen3-4B se estima que la inferencia completa cabe en GPU de consumo de 24 GB (por ejemplo, RTX 4090) si el lector se cuantiza; para Qwen3-8B y Ministral-3-8B se recomienda al menos 24 GB en cuantización y 40-80 GB (A100, H100) en precisión completa. Estas cifras son estimaciones basadas en el tamaño de los parámetros, no datos publicados en la información disponible.
- No se especifican opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) en la información disponible; el quickstart utiliza `transformers==4.57.6` y el paquete `memdelta` con extra `[hub,experiments]`.
- No se informa de latencia ni throughput estimados.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MemDelta (este repo) | Memoria paramétrica de largo plazo | 889.956 activos (escritor); 580-660 M (compilador) | Estado fijo de 352 KiB | 68,67 % macro 3-bench; 77,12 % PrefEval | Apache-2.0 | Hugging Face (repo Tassels-zcx/MemDelta) |
| RPMem | Memoria paramétrica de referencia | No disponible | No disponible | Base de comparación en PrefEval (-6,11 pp frente a MemDelta en Ministral) | No disponible | No disponible en la información proporcionada |
| Memoria por contexto extendido (p. ej. ventanas largas del backbone) | Contexto textual | Depende del backbone | Depende del backbone | No comparable directamente | Depende del backbone | Depende del backbone |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa más amplia.

## Limitaciones y advertencias

- Los backbones base (Qwen3-8B, Qwen3-4B, Ministral-3-8B, ModernBERT-base) y los datasets de evaluación (RPMem-data, PERMA, PersonaMem-v2, PrefEval, MINTEval) no se redistribuyen en el repositorio; deben descargarse de sus fuentes oficiales.
- Para Qwen3-4B solo se proporciona el compilador; es necesario entrenar un escritor compatible con ese lector.
- El quickstart está verificado con `transformers==4.57.6` para Qwen3-8B; Ministral-3-8B requiere una versión de Transformers que soporte la configuración `ministral3`.
- No se detallan sesgos, idiomas soportados ni evaluación de alucinación en la información disponible.
- El proyecto es muy reciente (diciembre de 2026) y con 0 descargas y 1 like en el momento de la consulta; no hay evidencia pública de uso en producción.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de las licencias de los backbones y datasets de terceros utilizados en el entrenamiento y la evaluación.
- No se especifican requisitos de cuantización ni formatos de despliegue alternativos, lo que limita las opciones de optimización en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tassels-zcx/MemDelta
- Artículo arXiv: https://arxiv.org/abs/2612.32931
- Repositorio de código: https://github.com/Tasselszcx/MemDelta
- Página del proyecto: https://tasselszcx.github.io/MemDelta/
- Manifest con metadatos y digests: https://huggingface.co/Tassels-zcx/MemDelta/blob/main/manifest.json
