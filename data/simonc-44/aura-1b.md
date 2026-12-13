# Simonc-44/aura-1b

## Resumen

Aura-1B es un sistema de IA local desarrollado por Simonc-44 que combina un modelo de lenguaje de 1.000 millones de parámetros (fine-tune de `meta-llama/Llama-3.2-1B-Instruct`) con una capa de orquestación compuesta por siete agentes cognitivos, expertos simbólicos exactos y módulos de verificación. El objetivo declarado es mitigar las dos limitaciones clásicas de un LLM pequeño en CPU: la lentitud de generación (el autor cita ~14 tok/s) y la tendencia a la alucinación. La premisa de diseño es que el modelo pequeño propone y el programa demuestra; cualquier resultado no verificado se contrasta con una fuente o se rechaza.

El sistema no es un modelo monolítico entrenado desde cero, sino un envoltorio de inferencia sobre el cerebro de 1B que enruta cada consulta hacia el módulo adecuado: respuestas instantáneas en caché, resolución simbólica de matemáticas, fechas y unidades, un grafo de hechos, recuperación web con verificación y un sandbox de código. El modelo se distribuye en formato GGUF cuantizado Q4_K_M (807 MB) y se ejecuta mediante llama.cpp, sin necesidad de GPU.

La relevancia actual reside en su enfoque de "sistema frente a modelo": en lugar de competir en tamaño, Aura-1B busca comportarse como un modelo de 7-8B en tareas verificables (matemáticas, hechos anclados, código testeable) manteniendo la huella y la velocidad de un 1B. La licencia del repositorio Hugging Face es MIT, aunque el README del proyecto en GitHub muestra una insignia GPLv3, una discrepancia que conviene verificar antes de un uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Llama-3.2-1B-Instruct) con orquestación multi-agente externa |
| Parámetros totales | 1.000 millones (aproximado, heredado del modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (807 MB) según la model card; otras no disponibles |
| Idiomas soportados | Francés (fr), inglés (en) |
| Licencia | MIT en Hugging Face; el README de GitHub muestra GPLv3 (discrepancia) |
| Formato de pesos | GGUF (inferencia vía llama.cpp); distribución empaquetada en formato propietario `.aef` |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Llama 3.2 con 1B parámetros, ajustado con instrucciones (`-Instruct`). Sobre ese cerebro, Aura-1B añade una arquitectura de sistema compuesta por: un orquestador de respuestas, un enrutador de preguntas, un módulo de respuestas instantáneas con caché, un experto simbólico, un resolvedor de fechas y unidades (PAL), un razonador de program-of-thoughts, un solver lógico, un sandbox de código, un módulo de recuperación web con verificación (DuckDuckGo), un grafo de hechos, siete agentes cognitivos y un servidor multi-LoRA. La inferencia se delega en llama.cpp.

No se especifican en la información disponible los detalles del entrenamiento del fine-tune: número de tokens, composición del dataset, uso de RLHF/DPO ni hiperparámetros. El sistema incorpora adaptadores LoRA y un servidor multi-LoRA, lo que sugiere una estrategia de especialización modular, pero no se detalla qué adaptadores se incluyen ni cómo se entrenaron. Tampoco se documenta una innovación de decodificación propia más allá de la orquestación y la verificación externa.

## Capacidades

- Generación de texto en francés e inglés con estilo ajustable mediante few-shot y edición de doble pasada.
- Razonamiento matemático exacto y verificable mediante módulos simbólicos (por ejemplo, cálculo de cuadrados, fórmulas).
- Resolución de fechas, unidades y conversiones con verificación programática.
- Program-of-thoughts y resolución de restricciones lógicas.
- Generación de código con verificación en sandbox (el autor la compara con un modelo de ~8B en código testeable).
- Recuperación web en tiempo real (DuckDuckGo) con comprobación de pruebas y grafo de hechos para anclar respuestas.
- Respuestas instantáneas en caché para preguntas frecuentes (0-5 ms según el autor).
- Memoria conversacional en modo chat.
- Soporte de adaptadores LoRA y servidor multi-LoRA.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo thinking explícito.

## Casos de uso

- Asistencia matemática y de unidades en local: el módulo simbólico resuelve operaciones y conversiones de forma exacta, lo que resulta adecuado para entornos educativos o de ingeniería donde no se toleran errores de cálculo.
- Consultas factuales con verificación: la recuperación web más el grafo de hechos permiten responder preguntas de actualidad sin depender del corte de entrenamiento, útil en asistentes de escritorio.
- Generación de código con validación en sandbox: el módulo de código ejecuta y comprueba las soluciones antes de devolverlas, lo que encaja en pipelines de prototipado rápido o scripts de automatización.
- Despliegue en hardware sin GPU: con 807 MB en Q4_K_M y ~1 GB de RAM, puede ejecutarse en portátiles modestos o mini-PC para asistentes personales offline.
- Atención al cliente de bajo coste en francés e inglés: la caché de respuestas instantáneas y el enrutador reducen la latencia en preguntas frecuentes, aunque el contexto y los idiomas están limitados.
- Automatización de tareas de razonamiento lógico y restricciones: el solver lógico permite resolver problemas de planificación sencilla o validación de reglas en scripts locales.
- Prototipado de sistemas multi-agente: la arquitectura de siete agentes y el servidor multi-LoRA sirven como base para experimentar con orquestación modular en investigación aplicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye comparaciones cualitativas y de latencia declaradas por el autor (0,0-2,3 s frente a 30-60 s de un 8B en la misma máquina; ~1 GB de RAM frente a ~4,5 GB), pero no tablas con MMLU, HumanEval, GSM8K ni métricas estandarizadas verificables.

## Requisitos de hardware

- VRAM: no requiere GPU; el cerebro Q4_K_M ocupa 807 MB y el sistema completo ~1 GB de RAM según el autor.
- GPU recomendadas: no aplica (CPU-native); puede ejecutarse en cualquier CPU compatible con llama.cpp.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos ~1 GB de VRAM libre si se desea acelerar, aunque el diseño es para CPU.
- Opciones de despliegue: llama.cpp (motor principal), instalador PowerShell en Windows, paquete Python con `uv`, y distribución en formato `.aef`.
- Latencia y throughput: ~14 tok/s en el cerebro 1B en CPU según el autor; respuestas en caché de 0-5 ms y respuestas cotidianas de 0,0-2,3 s declaradas. No hay mediciones independientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aura-1B | ~1B (base Llama-3.2-1B-Instruct) | No disponible | LLM + orquestación multi-agente y verificación | MIT en HF (GPLv3 en GitHub) | Hugging Face + GitHub |
| Llama-3.2-1B-Instruct | 1B | 128k (según Meta) | LLM puro | Llama 3.2 Community License | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32k (según Qwen) | LLM puro | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | 8k (según Hugging Face) | LLM puro | Apache 2.0 | Hugging Face |

La comparación directa es difícil porque Aura-1B es un sistema y no solo un modelo; los datos de contexto de los alternativos provienen de sus model cards públicas y no se han verificado en esta ficha. No hay benchmarks comparativos disponibles para Aura-1B.

## Limitaciones y advertencias

- El autor reconoce un límite honesto en análisis profundo no anclado: los pesos siguen siendo de 1B y el conocimiento de cola larga es limitado.
- Riesgo de alucinación en tareas no cubiertas por los módulos de verificación (análisis abierto, conocimiento no anclado).
- Idiomas limitados a francés e inglés; no se documenta soporte de castellano.
- Longitud de contexto no especificada, lo que impide evaluar conversaciones o documentos largos.
- Discrepancia de licencia entre Hugging Face (MIT) y GitHub (GPLv3); es imprescindible aclararla antes de un uso comercial.
- El formato de distribución `.aef` es propietario y "sellado", lo que puede limitar la auditabilidad y la portabilidad.
- Las afirmaciones de equivalencia con modelos de 7-8B son del autor y no están respaldadas por benchmarks públicos.
- Dependencia de servicios externos (DuckDuckGo) para hechos en tiempo real, con posibles fallos de disponibilidad o cambios de API.
- Proyecto con 0 descargas y 0 likes en Hugging Face en el momento de la consulta; madurez y mantenimiento no verificados.

## Enlaces

- Hugging Face: https://huggingface.co/Simonc-44/aura-1b
- Repositorio GitHub: https://github.com/Simonc44/aura-1b
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- README en francés: https://github.com/Simonc44/aura-1b/blob/main/README.fr.md
- Workflow de tests: https://github.com/Simonc44/aura-1b/actions/workflows/tests.yml
