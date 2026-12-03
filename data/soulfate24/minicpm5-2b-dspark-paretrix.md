# Soulfate24/MiniCPM5-2B-DSpark-Paretrix

## Resumen

MiniCPM5-2B-DSpark-Paretrix es una colección de cuantizaciones GGUF del modelo MiniCPM5-2B de OpenBMB, generada mediante la suite de cuantización Paretrix y publicada por el usuario Soulfate24. No se trata de un modelo entrenado desde cero, sino de una reempaquetación cuantizada del modelo base openbmb/MiniCPM5-2B (2.516.756.480 parámetros) que incorpora además el módulo de decodificación especulativa DSpark (openbmb/MiniCPM5-2B-DSpark) como draft para acelerar la inferencia.

El interés de esta publicación reside en su enfoque de cuantización no uniforme: en lugar de aplicar una única familia de anchos de bits a toda la red, Paretrix mide la respuesta de cada clase de tensor a cada tipo de cuantización y planifica cada nivel mediante una mochila exacta, buscando el punto de Pareto entre tamaño, perplejidad y divergencia KL respecto a los logits en BF16. El resultado son ocho variantes con nombres propios (Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc y Femto-21pc) que cubren desde 2.309 MiB hasta 1.071 MiB.

El modelo está orientado a despliegue en dispositivo (edge-ai), con soporte declarado de contexto largo y tool calling, y licencia Apache 2.0. Los idiomas soportados según la model card son inglés y chino. Es relevante para desarrolladores que necesitan ejecutar un modelo de ~2.500 millones de parámetros en hardware consumer o en el borde, eligiendo el compromiso calidad/tamaño que mejor encaje con su presupuesto de memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (MiniCPM5); no se detalla la variante interna en la información disponible |
| Parámetros totales | 2.516.756.480 |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | Etiquetado como "long-context"; valor numérico no disponible |
| Tipos de cuantización | GGUF: Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx (stock) y variantes Paretrix Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo en transformers con pesos safetensors del base; tamaño del repo 44,3 GB) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base MiniCPM5-2B más allá de su naturaleza transformer y su pertenencia a la familia MiniCPM de OpenBMB. Los datos de entrenamiento citados en la model card corresponden al modelo base y provienen de los conjuntos de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609, lo que sugiere un pipeline con pretraining sobre web filtrada, datos matemáticos y de código, seguido de SFT y RL. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset.

La innovación técnica destacable de esta publicación no está en el entrenamiento sino en la cuantización. Paretrix parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), mueve cada clase de tensor de forma aislada a cada tipo y la mide contra los logits en BF16; a partir de esas celdas, una mochila exacta planifica cada nivel y un duelo en el régimen de veredicto (contexto 4096, build 12420 de llama.cpp) decide si el plan sustituye al campeón. La model card reporta 25 dominaciones estrictas de Pareto. Además, el paquete incorpora el módulo DSpark como draft para decodificación especulativa.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y respuesta multi-turno, con pipeline de text-generation y etiqueta conversational.
- Tool calling / function calling, según las etiquetas del modelo.
- Soporte de contexto largo (long-context), aunque la longitud exacta no está especificada.
- Orientación a agentes y razonamiento multi-paso, respaldada por el dataset UltraData-SFT-Agent-2609 del base.
- Decodificación especulativa mediante el módulo DSpark incluido como draft.
- Despliegue en dispositivo y edge computing (on-device, edge-ai).
- Compatibilidad con endpoints (endpoints_compatible) y con llama.cpp.

## Casos de uso

- Asistentes locales en dispositivo: las variantes Mini-30pc (1.484 MiB) y Nano-27pc (1.348 MiB) permiten ejecutar un modelo de 2.500 millones de parámetros en equipos con memoria limitada, manteniendo una divergencia KL de 0,0342 y 0,0521 respectivamente frente a BF16.
- Aceleración de inferencia con decodificación especulativa: el módulo DSpark actúa como draft para reducir la latencia en despliegues con llama.cpp, útil en aplicaciones interactivas donde el tiempo por token es crítico.
- Atención al cliente automatizada: el soporte de conversación multi-turno y tool calling permite gestionar diálogos con integración de funciones externas (consultas de pedidos, estado de cuenta) en inglés y chino.
- Generación de código asistida en entornos con recursos limitados: la inclusión de UltraData-Code en el entrenamiento del base y la disponibilidad de variantes de ~1,5 GB facilitan su uso en IDE o CLI locales.
- Pipelines de agentes: el modelo puede encadenar pasos con llamadas a herramientas, adecuado para automatizaciones de bajo coste en el borde.
- Prototipado e investigación en cuantización: las ocho variantes Paretrix con métricas de PPL, KLD y RMS Δp publicadas sirven como banco de pruebas para estudiar el compromiso calidad/tamaño en modelos pequeños.
- Despliegue en hardware consumer: la variante Fidelity-48pc (2.309 MiB) ofrece una pérdida de perplejidad de solo +0,0213 respecto a Q8_0, apta para estaciones de trabajo sin GPU dedicada de gran memoria.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Sí incluye métricas de fidelidad de cuantización medidas contra los logits en BF16 en el régimen de veredicto (contexto 4096, llama.cpp build 12420):

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 2556 | 11,9747 | +0,0145 | 0,0015 | 1,02% | 97,8% |
| Fidelity-48pc | 2309 | 11,9815 | +0,0213 | 0,0025 | 1,29% | 97,3% |
| Precision-42pc | 2032 | 11,9826 | +0,0224 | 0,0043 | 1,70% | 96,5% |
| Q6_K-imx (stock) | 1974 | 12,0129 | +0,0526 | 0,0059 | 1,92% | 95,8% |
| Quality-36pc | 1758 | 12,0520 | +0,0918 | 0,0106 | 2,61% | 94,5% |
| Q5_K_M-imx (stock) | 1724 | 12,1174 | +0,1571 | 0,0171 | 3,41% | 93,3% |
| Compact-33pc | 1621 | 12,1503 | +0,1901 | 0,0169 | 3,38% | 93,2% |
| Mini-30pc | 1484 | 12,3077 | +0,3474 | 0,0342 | 4,77% | 90,9% |
| IQ4_XS-imx (stock) | 1358 | 12,4567 | +0,4965 | 0,0712 | 6,72% | 87,0% |
| Nano-27pc | 1348 | 12,4412 | +0,4810 | 0,0521 | 5,88% | 88,9% |
| Pico-24pc | 1210 | 12,7422 | +0,7820 | 0,0957 | 7,82% | 84,7% |
| IQ3_M-imx (stock) | 1169 | 13,9382 | +1,9779 | 0,2027 | 11,87% | 78,5% |
| Femto-21pc | 1071 | 14,1412 | +2,1810 | 0,2043 | 11,80% | 77,0% |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~1,1 GB (Femto-21pc, 1.071 MiB) y ~2,5 GB (Q8_0, 2.556 MiB) para los pesos, más el espacio del contexto y del módulo DSpark.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cualquier GPU consumer con 4 GB o más de VRAM debería alojar las variantes más pequeñas.
- Cabe en GPU consumer: sí, todas las variantes caben en GPUs de gama media y baja; las variantes Mini-30pc, Nano-27pc, Pico-24pc y Femto-21pc son las más adecuadas para equipos con 2-4 GB de VRAM.
- Opciones de despliegue: llama.cpp (build 12420 usado en las mediciones), GGUF compatible con Ollama y otros runners de llama.cpp; el repo también declara compatibilidad con transformers y endpoints.
- Latencia y throughput: no disponibles; la inclusión del draft DSpark está orientada a reducir la latencia mediante decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| MiniCPM5-2B-DSpark-Paretrix | 2.516.756.480 | long-context (valor no disponible) | Apache 2.0 | GGUF | Cuantizaciones Paretrix con draft DSpark |
| openbmb/MiniCPM5-2B (base) | 2.516.756.480 | long-context (valor no disponible) | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| openbmb/MiniCPM5-2B-DSpark | 2.516.756.480 | long-context (valor no disponible) | Apache 2.0 | safetensors | Base con módulo de decodificación especulativa |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de la misma categoría; la comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Solo se declaran inglés y chino como idiomas soportados; el rendimiento en castellano no está garantizado ni documentado.
- No se han publicado benchmarks de tareas, por lo que la calidad real en razonamiento, código o matemáticas no puede verificarse con los datos disponibles.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño; no hay evaluaciones de fidelidad factual publicadas.
- Las variantes de menor tamaño (Pico-24pc y Femto-21pc) presentan degradaciones notables: ΔPPL de +0,7820 y +2,1810 y KLD de 0,0957 y 0,2043, lo que puede afectar a tareas sensibles a la precisión.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base de OpenBMB deben verificarse por separado.
- La model card está redactada por un tercero (Soulfate24) y no por el equipo de OpenBMB; la reproducibilidad de las métricas Paretrix depende del build 12420 de llama.cpp y del régimen de veredicto indicado.
- El tamaño del repo (44,3 GB) incluye múltiples variantes; conviene descargar solo el archivo GGUF necesario.
- El contexto largo está etiquetado pero no cuantificado; no se especifica la longitud máxima efectiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Soulfate24/MiniCPM5-2B-DSpark-Paretrix
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Módulo draft DSpark: https://huggingface.co/openbmb/MiniCPM5-2B-DSpark
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
