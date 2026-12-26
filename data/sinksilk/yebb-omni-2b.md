# sinksilk/Yebb-Omni-2B

## Resumen

Yebb-Omni-2B es un modelo fundacional multimodales de código abierto publicado por Si Chen (sinksilk) bajo licencia Apache 2.0, desarrollado íntegramente desde cero en aproximadamente dos meses sobre 48 NPU Huawei Ascend 910B3 (sin GPU NVIDIA). Se trata de un modelo de 2.009 millones de parámetros con arquitectura híbrida local/global de 26 bloques Transformer, entrenado sobre unos 140B tokens y con una ventana de contexto nativa de 131K tokens.

El modelo destaca por su eficiencia de entrenamiento (menos del 2% del presupuesto de tokens respecto a la industria) y por un diseño modular denominado OmniBridge (21,9M de parámetros) que añade proyectores visual, de audio y de predicción de clics GUI a un backbone puramente textual. Incluye torres de percepción opcionales y "stripped" (visión 331,4M y audio 186,4M) que se cargan por separado.

Su relevancia actual reside en que ofrece capacidades de razonamiento matemático, generación de código y grounding GUI con un modelo de 2B, superando a referencias como Qwen1.5-4B-Chat, UI-TARS-2B-SFT, Qwen2-VL-2B y Qwen2.5-Omni-3B en varios benchmarks de matemáticas y código pese a entrenarse con dos órdenes de magnitud menos de tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido local/global (18 capas de atención local de chunk 4K + 8 capas de atención global completa), QK-Norm, head-wise sigmoid output gating, L1 V-Anchor residual mixing |
| Parámetros totales | 2.009.500.160 (backbone) + 21.905.408 (OmniBridge); torres de percepción opcionales: 331,4M visión + 186,4M audio |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 131K tokens (base 32K con YaRN 4×, θ=1e6); recall needle-in-a-haystack 119/120 |
| Tipos de cuantización | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), código personalizado (`modeling_yebb_omni.py`, `trust_remote_code=True`) |

Otros datos técnicos relevantes: atención GQA 20Q/4KV con `head_dim=128`, 26 capas, `D=2560`, `FF=7168`, sin bias, vocabulario BPE bilingüe de 65.536 tokens con embeddings atados (eficiencia china de 0,41 tok/char), codificación posicional 3D M-RoPE (pares 24/20/20 para t/h/w).

## Arquitectura y entrenamiento

El backbone es un Transformer de 26 bloques con un patrón híbrido que combina 18 capas de atención local con chunk de 4.096 tokens y 8 capas de atención global completa en las posiciones 0, 3, 7, 11, 15, 19, 23 y 25. Incluye QK-Norm, una compuerta de salida sigmoidea por cabeza y una mezcla residual "Layer-1 V-Anchor" en las capas globales que preserva la recuperación a largo contexto durante el ajuste por refuerzo. La codificación posicional es 3D M-RoPE con extensión YaRN 4× y θ=1e6.

El entrenamiento se realizó desde cero en 48 NPUs Ascend 910B3 (6 nodos × 8) con aproximadamente 140B tokens, partiendo de un dataset bilingüe curado de código abierto (`open-source-bilingual-curated`). Posteriormente se aplicaron extensión de contexto a 128K, SFT multimodal y RL verificable con GRPO en "zona activa". No se menciona RLHF ni DPO. Sobre este backbone se añade el OmniBridge (21,9M), que comprende un proyector visual (9,4M), un proyector de audio (7,3M) y una cabeza de clic GUI (5,1M, con pérdida de caja en intervalo `0..1000`). La ingeniería de entrenamiento reporta 53,05% MFU sostenido, 602,7K tok/s activos sostenidos (623,7K con empaquetado compacto varlen), 36,3 GB de HBM pico y reanudación atómica en 48 shards.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Matemáticas: evaluación específica en GSM8K y MATH-500 con respuestas razonadas paso a paso y formato `\boxed{}`.
- Generación y evaluación de código: HumanEval, MBPP, BigCodeBench y un proxy de SWE-bench Lite (estructura de archivos/símbolos/diff).
- Contexto largo nativo hasta 131K tokens con recuperación fiable (119/120 en needle-in-a-haystack).
- Multimodalidad opcional mediante torres de percepción "stripped" separadas: visión (331,4M) y audio (186,4M), inyectadas mediante `inject_media_embeds`.
- GUI grounding: predicción de clics con `predict_click_from_hidden` en coordenadas `0..1000`.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- RL verificable con GRPO en entrenamiento, orientado a matemáticas y código.
- No se menciona soporte explícito de tool calling ni de modo "thinking" con etiquetas think; no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático interactivo: el modelo resuelve problemas paso a paso con 131K tokens de contexto, adecuado para tutores o asistentes de problemas extensos con enunciados largos.
- Generación de código asistida con verificación: con resultados de 42,7 en HumanEval y 48,3 en MBPP, puede integrarse en flujos de autocompletado o generación de funciones y tests, con un proxy de SWE-bench Lite de 20,7 para tareas de edición de repositorio.
- Análisis de documentos largos bilingües: gracias al recall 119/120 a 130K tokens, es adecuado para resumir o responder preguntas sobre contratos, informes o documentación técnica en inglés o chino.
- Agente de automatización GUI: la cabeza de clic GUI (`0..1000`) permite construir agentes que localicen elementos de interfaz a partir de capturas, combinando la torre visual opcional con la cabeza de grounding.
- Procesamiento multimodal ligero: transcripción o resumen de audio con la torre de audio (186,4M) en entornos con recursos limitados, al cargarse dichas torres solo cuando se necesitan.
- Despliegue en hardware no NVIDIA: al haber sido entrenado y optimizado en Ascend NPU, es una opción para clústeres con Ascend 910B3 en lugar de GPUs NVIDIA, con 36,3 GB de HBM pico durante entrenamiento.
- Investigación en eficiencia de entrenamiento: reproduce un pipeline completo (curaduría, pretraining, extensión de contexto, SFT multimodal y RLVR) con ~140B tokens, útil como referencia metodológica.

## Benchmarks y rendimiento

| Modelo | Params | Tokens pretrain | GSM8K | MATH-500 | HumanEval | MBPP | BigCodeBench | SWE Proxy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen1.5-1.8B-Chat | 1,8B | ~3T | 22,0 | 4,8 | 17,1 | 19,8 | 1,7 | 3,3 |
| Qwen1.5-4B-Chat | 4,0B | ~3T | 41,6 | 7,6 | 34,1 | 39,7 | 10,0 | 15,0 |
| UI-TARS-2B-SFT | 2,0B | ~7T | 43,3 | 13,0 | 27,4 | 32,3 | 4,0 | 4,0 |
| Qwen2-VL-2B | 2,2B | ~7T | 62,3 | 18,6 | 36,0 | 45,5 | 8,7 | 12,3 |
| Qwen2.5-Omni-3B | 3,0B | ~18T | 45,6 | 24,4 | 64,6 | 65,4 | 22,7 | 34,0 |
| **Yebb-Omni-2B** | **2,0B** | **~0,14T** | **46,3** | **36,6** | **42,7** | **48,3** | **13,7** | **20,7** |

Notas del autor: los tokens de pretrain de los modelos comparados son aproximaciones publicadas; BigCodeBench se midió en sandbox local offline con algunos paquetes de terceros no disponibles; el SWE Proxy es una métrica estructurada de archivo/símbolo/diff sobre SWE-bench Lite, no una tasa de ejecución Docker.

Adicionalmente, llama de recuperación needle-in-a-haystack con doble test de 120 agujas: 119/120 total (`standard_chat`: 59/60, `novel_heldout`: 60/60, 20/20 a 130K).

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, el backbone de ~2,01B parámetros ocupa aproximadamente 4 GB de pesos, más estados de atención; la torre visual opcional (331,4M) añade ~0,7 GB y la de audio (186,4M) ~0,4 GB.
- GPU recomendadas: no se especifican GPU concretas en la información; el entrenamiento se realizó en 48 NPU Huawei Ascend 910B3 con 36,3 GB de HBM pico por dispositivo.
- Cabe en GPU de consumo: por el tamaño de parámetros (2B) es viable en GPUs consumer de 8-16 GB en BF16 o menor precisión, aunque no se confirma oficialmente en la información proporcionada.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta 602,7K tok/s activos sostenidos en entrenamiento con 48 NPUs y 349,9 s para una evaluación completa de 17 benchmarks en 48 NPUs; no hay datos de inferencia en GPU individual.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento relativo |
|---|---:|---|---|---|---|
| Yebb-Omni-2B | 2,0B | 131K | Apache 2.0 | Hugging Face | MATH-500 36,6; HumanEval 42,7; GSM8K 46,3 |
| Qwen2-VL-2B | 2,2B | ~32K | Apache 2.0 | Hugging Face | MATH-500 18,6; HumanEval 36,0; GSM8K 62,3 (superior en GSM8K) |
| Qwen2.5-Omni-3B | 3,0B | No disponible | No disponible | Hugging Face | HumanEval 64,6; MBPP 65,4; superior en código; inferior en MATH-500 (24,4) |
| UI-TARS-2B-SFT | 2,0B | No disponible | No disponible | Hugging Face | GSM8K 43,3; MATH-500 13,0; orientado a GUI |

Resumen comparativo: frente a Qwen2-VL-2B, Yebb-Omni-2B gana en todos los benchmarks de código y en MATH-500 (+18,0 pp) pero queda por debajo en GSM8K. Frente a Qwen2.5-Omni-3B supera en MATH-500 (+12,2 pp) y GSM8K (+0,7 pp) pero pierde en código. Frente a UI-TARS-2B-SFT, supera en todas las métricas reportadas.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se reporta soporte para castellano ni otros idiomas, por lo que su uso en español no está evaluado.
- Sesgos: no se han publicado análisis de sesgo; un modelo entrenado desde cero con ~140B tokens y un dataset bilingüe curado puede heredar sesgos de la fuente.
- Riesgo de alucinación: método no documentado en la información disponible; como modelo de generación textual, cabe esperar alucinaciones en contextos fuera de distribución.
- Evaluación limitada: 98 descargas y 0 likes, publicación reciente (diciembre de 2026); el propio autor indica que BigCodeBench se midió offline y que el SWE Proxy no es una tasa de ejecución real.
- Torres de percepción opcionales y "stripped": no se incluyen en el modelo base; el usuario debe cargarlas por separado con `load_vision_tower`/`load_audio_tower`. Debe revisarse el fichero `NOTICE` por posibles condiciones de terceros.
- Requiere código personalizado (`custom_code`, `trust_remote_code=True`), lo que implica ejecutar código del repositorio en el entorno de inferencia.
- No se reporta soporte oficial de servidores de inferencia estándar (vLLM, TGI, Ollama), lo que limita el despliegue en producción.
- El contexto máximo efectivo depende de la extensión YaRN; fuera de longitud de entrenamiento puede degradar caso a caso.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de las torres de percepción (visión y audio) por si tuvieran licencias distintas.

## Enlaces

- Hugging Face: https://huggingface.co/sinksilk/Yebb-Omni-2B
- Perfil del autor en GitHub: https://github.com/cs-fisha
- No se han encontrado en la información proporcionada papers, blogs, repos adicionales ni demos.
