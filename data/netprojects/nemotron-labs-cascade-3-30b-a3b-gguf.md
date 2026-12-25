# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-GGUF es la cuantización en formato GGUF del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, publicada por NetProjects (Paris Michalas) para su uso con llama.cpp y aplicaciones derivadas. Se trata de un modelo de mezcla de expertos (MoE) de 30.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, diseñado específicamente por NVIDIA para programación agéntica, uso de herramientas y razonamiento, con una ventana de contexto de hasta 1 millón de tokens.

La relevancia de esta publicación reside en que permite ejecutar en hardware de consumo un modelo con arquitectura híbrida Mamba-2/MoE/atención: 52 capas compuestas por 23 bloques Mamba-2, 23 bloques MoE (128 expertos, 6 activos) y 6 capas de atención. NetProjects ofrece diez variantes de cuantización con distintos compromisos de tamaño y fidelidad, incluyendo la familia propietaria LayerFit, que reduce la divergencia KL manteniendo el mismo tamaño de archivo.

El repositorio acumula 74.354 descargas desde su publicación el 19 de diciembre de 2026, con una licencia OpenMDW 1.1 y soporte funcional de tool calling en llama.cpp. La variante recomendada por el autor es LayerFit-Q4_K_XL (22,8 GB), y la más ligera (LayerFit-Q2_0, 9,7 GB) está pensada para equipos Mac con 16 GB de memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 23 capas Mamba-2 + 23 capas MoE + 6 capas de atención (52 capas) |
| Parámetros totales | 30B |
| Parámetros activos | ~3B (128 expertos, 6 activos por token) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | Q8_0, Q5_K_M, Q4_K_M, Q4_K_XL, LayerFit-Q4_K_XL, IQ4_NL, LayerFit-IQ4_NL, LayerFit-Q2_0_L, LayerFit-Q2_0_M, LayerFit-Q2_0 |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida con 52 capas: 23 capas Mamba-2 (modelos de espacio de estados), 23 capas de mezcla de expertos con 128 expertos y 6 activos por token, y 6 capas de atención. Las anchuras de entrada de expertos y atención son 2688, 1856 y 3712, valores que no son múltiplos de 256 y que condicionan el formato de cuantización en llama.cpp. Este diseño busca combinar la eficiencia de inferencia de los SSM con la capacidad de recuperación de la atención y la escalabilidad de los MoE.

No se dispone de información detallada sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni sobre si hubo etapas de RLHF o DPO. Las cuantizaciones de NetProjects se generaron a partir de los pesos BF16 con una matriz de importancia (imatrix) calculada sobre las propias respuestas del modelo a consignas de programación, agentes, depuración y matemáticas. Las variantes LayerFit emplean además un conjunto de calibración con texto general, código y varios idiomas, incluyendo el conjunto de oMLX (Apache-2.0). El layout de tensores Q4_K_XL sigue el UD-Q4_K_XL de Unsloth para Nemotron 3 Nano, con pesos y matriz de importancia propios.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Programación agéntica: el modelo está diseñado específicamente para tareas de coding agéntico.
- Uso de herramientas y llamadas a funciones (tool calling); el autor confirma que funciona en llama.cpp.
- Razonamiento en tareas de matemáticas y depuración.
- Ventana de contexto de hasta 1M tokens, adecuada para repositorios completos o documentos muy extensos.
- Soporte multilingüe: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Asistentes de programación agéntica locales: con 1M tokens de contexto, el modelo puede mantener en memoria un repositorio completo y encadenar múltiples llamadas a herramientas para editar, compilar y depurar código sin salir del entorno local.
- Integración en pipelines de CI/CD: el soporte de tool calling y su naturaleza conversacional permiten invocar al modelo desde scripts que analizan errores de compilación, proponen parches o revisan pull requests.
- Automatización de depuración: entrenado con consignas de debugging, el modelo puede interpretar trazas y proponer correcciones en sesiones multi-turno.
- Análisis de documentos técnicos extensos: la ventana de 1M tokens permite resumir o interrogar manuales, especificaciones o bases de código de gran tamaño en una sola pasada.
- Despliegue en portátiles y equipos de consumo: las variantes Q2_0 y IQ4_NL permiten ejecutar un MoE de 30B en Mac de 16 GB o GPUs con 16-24 GB de VRAM, acercando el uso de un modelo de NVIDIA al desarrollo local sin dependencia de la nube.
- Evaluación de cuantizaciones para investigación: las diez variantes con métricas de KL y GSM8K publicadas sirven para estudiar el impacto de distintos esquemas de cuantización en un modelo MoE híbrido.
- Atención al cliente con contexto largo: aunque no es el foco del modelo, la ventana de 1M tokens y el formato conversacional permiten gestionar hilos multi-turno extensos con historial completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales del modelo base (MMLU, HumanEval, etc.) en la información disponible. El autor sí reporta métricas comparativas de las cuantizaciones LayerFit frente a su equivalente sin LayerFit:

| Variante | KL (respuestas propias) | KL (documentos) | Top token idéntico (propias / documentos) | GSM8K |
|---|---|---|---|---|
| LayerFit-Q4_K_XL | -39% | -41% | 96,7% / 92,2% (vs 95,4% / 90,3%) | 48/50 |
| LayerFit-IQ4_NL | -49% | -41% | 95,2% / 89,2% (vs 93,2% / 85,4%) | 48/50 |
| LayerFit-Q2_0_L | -77% | -71% | 94,0% / 86,1% (vs 88,1% / 74,4%) | 47/50 |
| LayerFit-Q2_0_M | -84% | -80% | 92,3% / 82,1% (vs 80,4% / 60,6%) | 46/50 |
| LayerFit-Q2_0 | -83% | -80% | 88,4% / 75,7% (vs 72,3% / 47,6%) | 46/50 |

## Requisitos de hardware

- VRAM estimada según archivo: entre 9,7 GB (LayerFit-Q2_0) y 33,6 GB (Q8_0); la recomendada LayerFit-Q4_K_XL ocupa 22,8 GB.
- GPU de servidor: A100, H100 o GPUs con 48-80 GB para las variantes Q8_0 y Q5_K_M con contexto largo.
- GPU de consumo: RTX 4090 (24 GB) puede alojar Q4_K_XL y Q4_K_M; GPUs de 16-18 GB admiten IQ4_NL y Variantes Q2_0_L; LayerFit-Q2_0 (9,7 GB) cabe en GPUs de 12 GB.
- Macs: el autor indica que LayerFit-Q2_0 está pensado para Macs con 16 GB de memoria; donde quepa LayerFit-Q2_0_M (13,8 GB) se recomienda esta.
- Despliegue: llama.cpp y aplicaciones construidas sobre él (por ejemplo Ollama). Las variantes Q2_0 requieren llama.cpp b11960 o superior (la release v1.2.0 funciona).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Arquitectura | Licencia |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (esta ficha, GGUF) | 30B | ~3B | 1M | Híbrida Mamba-2/MoE/atención | OpenMDW 1.1 |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (BF16) | 30B | ~3B | 1M | Híbrida Mamba-2/MoE/atención | No disponible en la ficha |
| Unsloth/Nemotron-3-Nano-30B-A3B-GGUF | 30B | ~3B | No disponible | MoE | No disponible |
| Alternativas MoE 30B en GGUF (Qwen, Mixtral) | 30B | Variable | No disponible | MoE | No disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Esta publicación no es oficial de NVIDIA: NetProjects no está afiliada a NVIDIA, por lo que conviene contrastar con el repositorio original nvidia/Nemotron-Labs-Cascade-3-30B-A3B.
- Las cuantizaciones Q2_0 reducen notablemente la fidelidad: el propio autor reporta un 88,4% de coincidencia en token top para LayerFit-Q2_0 frente al 96,7% de Q4_K_XL, con mayor riesgo de alucinación y errores en tareas de razonamiento.
- Las anchuras no múltiplos de 256 obligan a usar formatos de 32 elementos en llama.cpp, lo que degrada la eficiencia de algunas cuantizaciones.
- Idiomas soportados: no disponibles; la calidad multilingüe no puede garantizarse.
- Licencia OpenMDW 1.1: es necesario revisar sus términos para uso comercial, ya que se trata de una licencia "other" y los detalles no se incluyen en la información disponible.
- No hay datos publicados de sesgos, tasa de alucinación ni evaluación general del modelo base.
- Requiere llama.cpp b11960 o superior para los archivos Q2_0; versiones anteriores pueden fallar al cargarlos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- LayerFit (receta de cuantización): https://github.com/internet-projects/layerfit
- NetProjects: https://netprojects.com
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Conjunto de calibración oMLX: https://github.com/jundot/omlx
- Nemotron 3 Nano 30B-A3B GGUF de Unsloth: https://huggingface.co/unsloth/Nemotron-3-Nano-30B-A3B-GGUF
- Local LLM Leaderboard (solicitud de inclusión): https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard/discussions/5
