# VoidOSS/Cosmic-Transformer-1.7B

## Resumen

Cosmic Transformer 1.7B es un modelo de lenguaje desarrollado por Talmeez Ahmad (publicado bajo el perfil VoidOSS) que implementa una arquitectura transformer con mezcla de expertos dispersa (MoE) y atención latente multi-cabeza (MLA), entrenada completamente desde cero en una única GPU NVIDIA GeForce RTX 4060 Ti de 8 GB. El modelo combina 14 capas únicas con 3 bucles de repetición (looped transformer), lo que da lugar a 1.690 millones de parámetros únicos y 250 millones de parámetros activos por token mediante enrutamiento Top-2 sobre 18 expertos.

El checkpoint publicado corresponde al estado de entrenamiento tras 75 minutos (7,52 millones de tokens procesados, aproximadamente el 36 % de una época sobre un corpus de 20,91 millones de tokens), por lo que se trata de un modelo en fase temprana de desarrollo y no de un modelo listo para producción. Su relevancia radica en la propuesta técnica: un motor de inferencia y entrenamiento escrito íntegramente en Rust con CUDA nativo (sin PyTorch ni crates externos), con cuantización híbrida BF16/INT8-SR y un vocabulario BPE de 6.144 tokens, todo ello ejecutable en una GPU de consumo.

La licencia Apache 2.0 y la inclusión de capacidades de tool calling en formato JSON y razonamiento con etiquetas think lo orientan a experimentación en agentes y generación de código, aunque su estado de entrenamiento limita seriamente su fiabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Sparse MoE Transformer con Multi-Head Latent Attention (MLA) y RoPE |
| Parametros totales | 1.690 millones (1.686,90 M) únicos; 5.030 millones efectivos con K=3 bucles |
| Parametros activos | 250,08 M por token (18 expertos, enrutamiento Top-2) |
| Longitud de contexto | No disponible (la model card menciona empaquetado de documentos con token `<|eot|>` y un LM-Head de borrador fragmentado de 128 tokens, pero no especifica la ventana máxima) |
| Tipos de cuantizacion | Híbrida: columna vertebral en BF16 y expertos en Block-64 INT8-SR |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ctrans` (formato propietario CTR2), checkpoint reanudable de 1,93 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer con 14 capas únicas repetidas 3 veces (K=3 bucles), dimensión de modelo D=1152, 18 cabezas de atención, dimensión latente d_lat=288, dimensión RoPE d_rope=16 y dimensión de feed-forward F=1856. La atención es MLA completa T×T en BF16 sobre Tensor Cores, con RoPE y empaquetado de documentos mediante el token `<|eot|>`. El modelo usa un tokenizador BPE propio de 6.144 entradas (`cosmic_bpe_6144.cbpe`) con el ID 0 reservado para `<|eot|>`. El motor de entrenamiento e inferencia está escrito en Rust con CUDA/cuBLAS nativo, sin PyTorch ni crates externos, y el checkpoint completo ocupa 3,26 GB de VRAM activa en una RTX 4060 Ti de 8 GB sin memoria fijada (pinned RAM = 0 MB).

El entrenamiento se realizó desde cero sobre el corpus `cosmic_tf_sota_v1` (20,91 millones de tokens, 45.000 ejemplos) compuesto por código Three.js, razonamiento con etiquetas think, tool calling en JSON e identidad/chat, sin datos de FineWeb-Edu, DeepSeek ni destilación de otros modelos. El checkpoint publicado corresponde al paso 459 (7,52 millones de tokens acumulados, ~36 % de una época) con una tasa de aprendizaje de 6,0e-5 decreciente a 6,0e-6, alcanzando una pérdida de validación de 0,6173 y 0,4663 BPC. No se menciona uso de RLHF ni DPO. La verificación de causalidad y aislamiento de empaquetado reporta `past_diff = 0.00e0` y `doc_leak = 0.00e0`.

## Capacidades

- Generación de texto en inglés con formato de razonamiento mediante etiquetas think y terminación con `<|eot|>`.
- Tool calling en JSON: emite cargas `<tool_call>` válidas para `JSON.parse()`, con ejemplo de corrección de bugs en `edit_file`.
- Generación de código Three.js: planes de escena estructurados (geometría, altura, iluminación, sombras, redimensionado) y módulos ES (`import * as THREE from 'three'`).
- Razonamiento multi-paso en fase temprana: el formato está formado, pero la aritmética completa y el anclaje al prompt están pendientes en etapas posteriores.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de visión, audio ni modo de pensamiento extendido más allá de las etiquetas think.
- No se documenta soporte de agentes autónomos ni function calling con esquemas arbitrarios más allá del ejemplo de `edit_file`.

## Casos de uso

- Generación de escenas Three.js: el modelo produce planes de escena con geometría, iluminación y sombras seguidos de código ES module, útil como asistente de prototipado en proyectos de visualización web, aunque la calidad está limitada por el estado de entrenamiento.
- Edición de archivos mediante tool calling: emite payloads JSON válidos para `edit_file` con correcciones de bugs concretas (por ejemplo, cambiar `return min(nums)` por `return max(nums)`), integrable en pipelines experimentales de parcheo automático.
- Investigación sobre arquitecturas MoE dispersas y looped transformers: sirve como banco de pruebas reproducible para estudiar enrutamiento Top-2, MLA y cuantización híbrida BF16/INT8-SR en hardware de consumo.
- Evaluación de motores de inferencia en Rust: el checkpoint permite validar el motor `Cosmic` (Rust + CUDA/cuBLAS sin PyTorch) en tareas de generación y tool calling.
- Formación y docencia sobre entrenamiento desde cero: el repositorio documenta el progreso paso a paso (0m a 75m) con pérdida y BPC, útil como material didáctico sobre entrenamiento de LLM en una sola GPU.
- Experimentación con formatos de razonamiento estructurado: permite estudiar la formación de etiquetas think y terminación `<|eot|>` en modelos pequeños entrenados sin destilación.
- Prototipado de asistentes conversacionales en inglés: aunque el modelo responde en inglés y con identidad definida, su fiabilidad conversacional es baja en el estado actual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento:

| Etapa | Tiempo | Pasos acumulados | Tokens acumulados | val_loss | val_BPC |
|---|---|---|---|---|---|
| Inicio | 0m | 0 | 0,00 M | 8,9637 | 6,7706 |
| Stage 1A (LR 2,2e-4 → 2,2e-5) | 25m | 166 | 2,72 M | 2,5796 | 1,9485 |
| Stage 1B (LR 1,2e-4 → 1,2e-5) | 50m | 312 | 5,11 M | 1,1048 | 0,8345 |
| Stage 2A (LR 6,0e-5 → 6,0e-6) | 75m | 459 | 7,52 M (~36 % de 1 época) | 0,6173 | 0,4663 |

## Requisitos de hardware

- VRAM estimada para inferencia: 3,26 GB activos en el checkpoint de 75m con columna vertebral BF16 y expertos Block-64 INT8-SR (medido en RTX 4060 Ti de 8 GB).
- GPU recomendadas: NVIDIA GeForce RTX 4060 Ti de 8 GB (entorno de entrenamiento original); cualquier GPU NVIDIA con al menos 4 GB de VRAM y soporte CUDA/cuBLAS para Tensor Cores BF16.
- Cabe en GPU de consumo: sí, en RTX 4060 Ti 8 GB y tarjetas equivalentes o superiores con CUDA.
- Opciones de despliegue: motor propio `Cosmic` en Rust con CUDA/cuBLAS (no compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.ctrans` es propietario).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas con modelos de la misma categoría. Las alternativas comparables en tamaño y arquitectura MoE dispersa de código abierto (por ejemplo, modelos MoE de ~1-2B parámetros con licencia permisiva) no aparecen referenciadas en la información proporcionada, por lo que la comparativa no está disponible.

## Limitaciones y advertencias

- Estado de entrenamiento temprano: solo 7,52 millones de tokens vistos (~36 % de una época); la aritmética completa y el anclaje al prompt están pendientes según la propia model card.
- Riesgo alto de alucinación y deriva en campos de tool calling (el campo `path` puede desviarse, según el autor).
- Solo inglés: no hay soporte multilingüe documentado.
- Longitud de contexto no especificada, lo que impide planificar despliegues con ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero el formato propietario `.ctrans` y el motor exclusivo en Rust limitan la portabilidad y el ecosistema de herramientas.
- Repositorio "living": los checkpoints se sobrescriben en el mismo repositorio, por lo que la reproducibilidad de una versión concreta no está garantizada.
- Sin benchmarks públicos: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- El tokenizador BPE de 6.144 entradas es muy pequeño en comparación con los vocabularios habituales (32k-128k), lo que puede penalizar la cobertura léxica.

## Enlaces

- Hugging Face: https://huggingface.co/VoidOSS/Cosmic-Transformer-1.7B
- Código fuente (GitHub): https://github.com/TerminalDev-1/Cosmic
