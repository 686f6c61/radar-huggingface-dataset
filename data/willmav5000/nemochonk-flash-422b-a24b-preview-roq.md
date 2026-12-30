# willmav5000/NemoChonk-Flash-422B-A24B-Preview-ROQ

## Resumen

NemoChonk-Flash-422B-A24B-Preview-ROQ es una cuantización nativa para AMD ROCm/HIP (gfx1201, RDNA 4 Wave32) del modelo mixto de expertos multimodal mistralai/NemoChonk-Flash-422B-A24B-Preview, realizada por el autor willmav5000 con el motor ROQ (ROCm-Optimal Quantization & Inference Engine). El modelo base es un transformer híbrido de 422,1B parámetros totales con 24,1B activos por token, 52 bloques (40 GDP Householder-3 y 12 NoPE DSA), 36 capas MoE de 512 expertos con top-10 más 4 capas densas, y una ventana de contexto de 1.048.576 tokens.

La relevancia de esta ficha reside en que permite ejecutar un modelo de frontera de 422B en hardware AMD de consumo profesional (dos Radeon AI PRO R9700 de 32 GB) gracias a una compresión de 258,26 GB (MXFP4/BF16) a 87,92 GB, un factor de 2,94×. El contenedor `.roq` empaqueta además el drafter nativo de Multi-Token Prediction (mtp_layers.0, 2,64 GB) y el codificador de visión Pixtral de 30 capas (1,75 GB), lo que habilita decodificación especulativa y entrada image-text-to-text sin pesos adicionales.

Es un formato propietario del ecosistema ROQ: no es GGUF, EXL2 ni CUDA, y requiere el motor ROQ (roq-cli / roq-serve). El checkpoint se publicó el 30 de diciembre de 2026 y, en el momento de la consulta, registra 0 descargas y 0 likes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE multimodal: 52 bloques (40 GDP Householder-3 + 12 NoPE DSA), 36 capas MoE de 512 expertos top-10 + 4 capas densas, Wide Residual de 3 flujos, ReLU² en expertos enrutados |
| Parámetros totales | 422,1B (modelo base); checkpoint comprimido con compactación lossless de neuronas muertas del 16,22% |
| Parámetros activos | 24,1B |
| Longitud de contexto | 1.048.576 tokens (contexto dinámico de 16K a 1M vía NoPE DSA, topk = 2048, caché KV en FP8) |
| Tipos de cuantización | ROQ-QT20 v2 (2,00 bpw, W1) y ROQ-QT15 v2 (1,50 bpw, W2) en expertos enrutados; ROQ-FT40 (4,01 bpw); ROQ-FP8M (8,26 bpw); ROQ-FT50 (5,01 bpw); ROQ-L4-NF4 (4,26 bpw); BF16/FP32 para normas y routers. Media de 1,62 bpw (1,48 bpw en MoE enrutado) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en el repo; enlace a LICENSE.md del modelo base) |
| Formato de pesos | `.roq` (contenedor nativo ROCm/HIP, 87,92 GB / 81,89 GiB, 1.730 tensores en el desglose del codec) |

Otros datos del contenedor: vocabulario Tekken v15 de 262.144 tokens, LM head de 262.144 entradas. Tamaño del repo en Hugging Face: 88,0 GB. Pipeline declarado: image-text-to-text.

## Arquitectura y entrenamiento

El modelo base combina dos mecanismos de atención en 52 bloques: 40 bloques GDP Householder-3 y 12 bloques NoPE DSA (Deep Sparse Attention con topk = 2048 y caché KV cuantizada en FP8), lo que le permite escalar el contexto hasta 1.048.576 tokens sin codificación posicional explícita en los bloques DSA. El bloque de mezcla de expertos utiliza 512 expertos con enrutamiento top-10 en 36 capas, más 4 capas densas, un residual ancho de 3 flujos y activaciones ReLU² en los expertos enrutados. El pipeline declara entrada image-text-to-text mediante un codificador de visión Pixtral de 30 capas cuantizado en ROQ-FP8M (1,75 GB) y empaquetado en el propio contenedor.

La cuantización de willmav5000 aplica un esquema híbrido ROQ v4 + ROQ-QT v2 con GPTQ Step-128 sobre la Cholesky completa de H_z, un trellis tail-biting de 1.024 estados con Viterbi-EM de 20 iteraciones (WAVA) para los expertos enrutados, y rotaciones Rademacher FWHT-128 bilaterales en las proyecciones densas, GDP, DSA, expertos compartidos y LM head. Además se realiza una compactación lossless de neuronas muertas del 16,22%: de 135.790.592 neuronas ReLU² en las 37 capas MoE (36 principales más MTP) se eliminan 22.029.568 neuronas con valor exactamente cero sin error matemático, conservando el 100% de las 113.761.024 neuronas vivas. No se dispone de información sobre el dataset de preentrenamiento, el número de tokens vistos, la composición de datos ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento nativo (etiquetas think) según la model card.
- Tool calling y function calling nativo mediante el marcador [TOOL_CALLS].
- Uso agéntico y razonamiento multi-paso, con soporte declarado en las etiquetas del modelo (agentic).
- Generación de código (etiqueta coding) como capacidad destacada del modelo base.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante el codificador Pixtral de 30 capas incluido.
- Multilingüismo en 12 idiomas: inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso, chino, árabe e hindi.
- Contexto largo de hasta 1.048.576 tokens con atención dispersa NoPE DSA.
- Decodificación especulativa nativa mediante el drafter MTP (mtp_layers.0) incluido en el contenedor; el informe cita decodificación MTP-3 a 33,5 tok/s.

## Casos de uso

- Atención al cliente automatizada multi-turno: con 1M tokens de contexto y 12 idiomas, el modelo puede mantener conversaciones muy largas con historial completo e integrar herramientas de consulta de pedidos o CRM mediante tool calling.
- Agente de programación en producción: la combinación de etiqueta coding, tool calling y MTP-3 con 33,5 tok/s permite ciclos editar-ejecutar-verificar sobre repositorios grandes, donde el contexto de 1M tokens reduce la fragmentación de ficheros.
- Análisis de documentación técnica extensa con imágenes: al aceptar image-text-to-text, puede revisar diagramas de arquitectura, capturas de paneles de monitorización y manuales de cientos de miles de tokens en una sola pasada.
- Asistente de investigación multilingüe: cobertura de 12 idiomas para resumir y cruzar literatura técnica (inglés, chino, japonés, alemán) con citas y comparativas estructurales.
- Despliegue on-premise con hardware AMD: el formato `.roq` y el motor ROQ permiten ejecutar en dos Radeon AI PRO R9700 de 32 GB sin depender de CUDA, relevante para entornos con requisitos de soberanía de datos.
- Procesamiento por lotes de alto contexto (prefill 1.077,3 tok/s a 1K con grafos HIP estáticos) para clasificación, extracción y resumen masivo de documentos largos en servidores ROCm.
- Prototipado de agentes con razonamiento explícito: las etiquetas think permiten trazar el razonamiento interno en tareas de planificación o depuración antes de emitir la respuesta final.

## Benchmarks y rendimiento

La información disponible incluye únicamente métricas de inferencia del motor ROQ sobre 2× Radeon AI PRO R9700 de 32 GB, no resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.). No se han publicado resultados de benchmarks de calidad en la información disponible.

| Métrica | Valor | Condiciones |
|---|---|---|
| Prefill 1K | 1.077,3 tok/s | 2× R9700 32 GB, 24/36 capas MoE en VRAM (54,34 GB) y 12/36 en slab GTT zero-copy (~28,5 GB RAM), static HIP graphs |
| Decodificación | 33,5 tok/s | MTP-3, static HIP graphs activos |
| Ancho de banda PCIe | 26,7–27,4 GB/s | 95–98% de saturación de PCIe Gen4 x16 en capas GTT |
| Reducción de tamaño | 2,94× | De 258,26 GB (MXFP4/BF16) a 87,92 GB; 13,3 GiB menos que EXL3 1,75 bpw (95,2 GiB) |

## Requisitos de hardware

- Checkpoint de 87,92 GB (81,89 GiB); requiere al menos esa capacidad entre VRAM y RAM fijada (GTT) para cargar todos los pesos.
- Configuración de referencia: 2× AMD Radeon AI PRO R9700 de 32 GB; 24/36 capas MoE y todos los pesos densos, GDP, DSA, visión y MTP en VRAM (54,34 GB), y 12/36 capas MoE en RAM del sistema con slab GTT zero-copy (~28,5 GB), 0/36 capas en host-staged.
- Recomendación de memoria del sistema: al menos ~32 GB de RAM disponibles para el slab GTT, además del subsistema de grafos HIP.
- Hardware AMD gfx1201 (RDNA 4 Wave32) es el objetivo nativo; no es un formato ejecutable en CUDA ni en GPUs NVIDIA con el motor ROQ según la información disponible.
- Inferencia en una única GPU de consumo de 32 GB: no cabe el peso completo; exigiría offload GTT con menos dominio VRAM y menor rendimiento que el caso de referencia.
- Motores de despliegue: ROQ (roq-cli / roq-serve, C++20/HIP); no es compatible con GGUF, EXL2/EXL3, vLLM, llama.cpp, Ollama ni TGI según la nota de formato.
- Latencia y throughput: prefill 1K de 1.077,3 tok/s y decodificación MTP-3 de 33,5 tok/s en la configuración de referencia; no se publica latencia por token individual ni TTFT.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Observaciones |
|---|---|---|---|---|---|
| willmav5000/NemoChonk-Flash-422B-A24B-Preview-ROQ | 422,1B totales / 24,1B activos | 1.048.576 | `.roq`, 1,62 bpw (87,92 GB) | mistral-5-ecosystem-open-weight-license | Cuantización AMD ROCm/HIP; ejecuta en 2× R9700 32 GB; incluye visión y MTP |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1B totales / 24,1B activos | 1.048.576 | MXFP4/BF16 (258,26 GB) | mistral-5-ecosystem-open-weight-license | Modelo base original; mismas capacidades, 2,94× más pesado |
| Cuantización EXL3 a 1,75 bpw del mismo modelo base | 422,1B totales / 24,1B activos | 1.048.576 | EXL3, 1,75 bpw (95,2 GiB) | no disponible en la información | 13,3 GiB mayor que el `.roq`; ecosistema GPU NVIDIA/ExLlama |
| Otros modelos MoE de ~400B con contexto largo | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Formato propietario: `.roq` no es compatible con GGUF, EXL2/EXL3 ni CUDA; solo se ejecuta con el motor ROQ, lo que condiciona el soporte y la integración en producción.
- Dependencia de hardware AMD gfx1201 (RDNA 4 Wave32); no hay evidencia en la información disponible de funcionamiento en GPUs NVIDIA, Intel o AMD de generaciones anteriores.
- Licencia mistral-5-ecosystem-open-weight-license etiquetada como "other": es necesario revisar las condiciones de uso comercial del modelo base antes de desplegar.
- Cuantización agresiva a 1,48 bpw en los expertos enrutados (ROQ-QT20/QT15 con trellis WAVA y GPTQ Step-128): no se han publicado evaluaciones de calidad (perplejidad o benchmarks) para cuantificar la degradación frente a MXFP4/BF16.
- Compactación de neuronas muertas del 16,22%: aunque se declara bitwise lossless en el checkpoint, la eliminación de expertos y neuronas reduce el número de caminos disponibles y puede afectar a casos límite no cubiertos por la validación.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala; el modo think y el tool calling no eliminan el error factual.
- Sin datos de sesgos conocidos ni de robustez en los 12 idiomas listados; los idiomas de menor presencia (ar, hi, ko) podrían mostrar menor calidad que en/fr/de.
- Cero descargas y cero likes en el repositorio en el momento de la consulta: el checkpoint es muy reciente (publicado el 30-12-2026) y carece de validación comunitaria.
- El rendimiento publicado (33,5 tok/s con MTP-3) depende de la configuración concreta de 2× R9700 y del slab GTT de 28,5 GB; en configuraciones con menos RAM disponible o menos VRAM el throughput puede degradarse sustancialmente.
- No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni las fases de alineación (RLHF/DPO) del modelo base.

## Enlaces

- Repositorio Hugging Face del cuantizado: https://huggingface.co/willmav5000/NemoChonk-Flash-422B-A24B-Preview-ROQ
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/main/LICENSE.md
- Motor ROQ (ROCm-Optimal Quantization & Inference Engine): https://github.com/willmav5000/ROQ
- Informe de benchmarks: https://github.com/willmav5000/ROQ/blob/main/benchmarks/mistral5_flash_422b_results.md
- Archivo de checkpoint: `nemochonk-flash-422b-v4-turbo.roq` (87,92 GB / 81,89 GiB)
