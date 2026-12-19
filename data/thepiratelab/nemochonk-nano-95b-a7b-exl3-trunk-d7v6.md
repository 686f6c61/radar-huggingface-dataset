# thepiratelab/NemoChonk-Nano-95B-A7B-EXL3-Trunk-d7v6

## Resumen

NemoChonk-Nano-95B-A7B-EXL3-Trunk-d7v6 es un paquete de pesos cuantizados en formato EXL3 MUL1, publicado por el usuario thepiratelab, que actúa como complemento (sidecar) del checkpoint base `mistralai/NemoChonk-Nano-95B-A7B-Preview`. No es un modelo entrenado desde cero, sino una recompresión calibrada con Hessians de las capas lineales densas del modelo original, pensada para ejecutarse con el motor vLLM-Moet sobre GPUs NVIDIA de arquitectura SM120 (RTX 5090).

El modelo base es un Mixture-of-Experts multimodal de 95,2B parámetros totales y 6,7B activos, con visión Pixtral, soporte de tool calling y modo de predicción multi-token (MTP). El paquete ocupa 4,39 GiB en 486 tensores y mantiene los expertos enrutados en su formato nativo MXFP4 (46,22 GiB), de modo que la cuantización solo afecta al tronco de texto, la torre de visión, el `lm_head` y el módulo MTP.

Su relevancia práctica es que permite servir el modelo completo en una única RTX 5090 (32 GB VRAM más al menos 64 GB de RAM con AVX-512) mediante un esquema híbrido GPU/RAM, o en dos RTX 5090 con paralelismo tensorial, con una pérdida de calidad medida muy baja frente al checkpoint BF16 oficial (divergencia KL de 0,00706 con KV en FP8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts multimodal (tronco de texto con GDP, DSA + indexador y shared_experts; torre de visión Pixtral de 30 capas con patch_merger y adaptador; módulo MTP) |
| Parametros totales | 95,2B en el modelo base; 2.356.419.584 parametros en los pesos del paquete cuantizado |
| Parametros activos | 6,7B |
| Longitud de contexto | Hasta 530K tokens en VRAM (4/4 NIAH PASS) y hasta ~1M tokens con UVA sobre RAM (1M NIAH PASS); 406K en VRAM con KV FP8 en configuración TP=2 |
| Tipos de cuantizacion | EXL3 MUL1 con K=7 bpw en el tronco de texto y K=6 bpw en visión, lm_head y MTP; expertos enrutados en MXFP4 nativo sin pérdida; capas BF16 sin cuantizar (moe.gate, routed_expert_down/up, normas, conv, beta/decay, tok_embeddings); KV cache en FP8 o 4-bit trellis-kv |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (paquete EXL3 de 486 tensores, 4,39 GiB), cargado por vLLM-Moet junto al checkpoint base |

## Arquitectura y entrenamiento

El paquete no implica entrenamiento nuevo: es una cuantización post-entrenamiento del checkpoint `mistralai/NemoChonk-Nano-95B-A7B-Preview`. La calibración se realizó con Hessians exactos `H = X^T X` sobre 282 grupos únicos de activaciones de entrada, capturados a partir de 150.375 tokens mixtos de texto y multimodal y 73.728 parches de visión Pixtral del checkpoint BF16 oficial.

La asignación de bits es diferenciada: 264 capas lineales del tronco de texto (GDP, DSA con indexador, shared_experts y FFN densas) se cuantizan a K=7 bpw con un error proxy medio de 0,000015; 222 capas lineales de Pixtral Vision (30 capas, patch_merger y adaptador), el `lm_head` y el módulo MTP se cuantizan a K=6 bpw con error proxy medio de 0,000024. Todas las lineales 2D están alineadas a 128×128, lo que permite usar el mismo paquete tanto en TP=1 como en TP=2. Los expertos enrutados se mantienen en MXFP4 nativo (46,22 GiB) sin recompresión, y las capas sensibles (gates, normas, embeddings, parámetros de decaimiento) permanecen en BF16.

Entre las innovaciones del motor destacan la decodificación MTP con k=2, el kernel `cubit` con SASS directo para SM120 y política de caché L2::evict_first (regcount=64), los embeddings en UVA sin ocupar VRAM y una caché KV `trellis-kv` de 4 bits con L=12.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de 95,2B totales con 6,7B activos.
- Razonamiento matemático: GSM8K-100 con 99/100 aciertos en modo greedy con C=2, idéntico al checkpoint BF16 oficial.
- Capacidad multimodal de visión mediante la torre Pixtral (30 capas, patch_merger y adaptador), con OCR verificado como PASS.
- Tool calling y function calling en el estilo de Mistral, verificado como PASS.
- Contexto largo extremo: NIAH superado en 4/4 pruebas hasta 490K en VRAM, y superado a 500K y 999.913 tokens (~1M) con UVA sobre RAM.
- Predicción multi-token (MTP k=2) para acelerar la decodificación.
- Cuantización de caché KV seleccionable entre FP8 y 4-bit trellis-kv.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 530K tokens en VRAM o ~1M con UVA sobre RAM, lo que permite mantener historiales largos y documentación de producto sin truncar.
- Generación de código en producción: el soporte verificado de tool calling permite integrarlo en pipelines de CI/CD para revisión de parches, generación de tests o consulta a herramientas externas.
- Análisis de documentos extensos con OCR: la torre Pixtral con OCR verificado permite extraer texto de facturas, contratos o informes escaneados y razonar sobre ellos en una sola pasada de contexto largo.
- Asistentes de investigación sobre corpus masivos: el NIAH superado a ~1M tokens con UVA sobre RAM permite hacer preguntas sobre libros completos o bases documentales sin recuperación previa.
- Despliegue en estación de trabajo con una sola RTX 5090: el esquema MoET Hybrid (32 GB VRAM más 64 GB de RAM AVX-512) ofrece 331,9 tok/s con overclock a 600 W, suficiente para uso interactivo individual.
- Servicio con concurrencia moderada en dos RTX 5090: con TP=2 y 100% en GPU se alcanzan 540,6 tok/s a C=1, 1.056,6 tok/s a C=8 y 14,7K tok/s de prefill en frío, adecuado para un equipo pequeño o una API interna.
- Evaluación de modelos MoE de gran tamaño en hardware consumer: sirve como banco de pruebas para medir el impacto de la cuantización EXL3 frente al BF16 oficial con métricas de divergencia KL y acuerdo top-1.

## Benchmarks y rendimiento

| Metrica | BF16 oficial (4x 5090) | Este paquete (1x 5090 + trellis-kv) |
|---|---:|---:|
| Divergencia KL (4.782 tokens held-out) | 0,00000 (referencia) | 0,00706 (KV FP8) / 0,00837 (trellis-kv 4-bit) |
| Acuerdo top-1 | 100,0% | 97,28% (KV FP8) / 96,97% (trellis-kv) |
| GSM8K-100 (C=2 greedy) | 99/100 (99,0%) | 99/100 (99,0%), mismo fallo #12 |
| NIAH en VRAM (hasta 530K) | PASS | 4/4 PASS hasta 490K; 500K PASS |
| NIAH en RAM (1M) | PASS | 999.913 tokens PASS |
| OCR Pixtral y tool calling Mistral | PASS | PASS |

Rendimiento de inferencia declarado por el autor:

| Configuracion | Tokens/s (C=1) | Tokens/s (C=8) | Prefill en frio |
|---|---:|---:|---:|
| 1x RTX 5090, 600 W OC | 331,9 | no disponible | no disponible |
| 1x RTX 5090, 400 W stock | 304,7 | no disponible | no disponible |
| Simulacion 14 hilos Ryzen 9950X | 294,9 | no disponible | no disponible |
| 2x RTX 5090, TP=2, 600 W OC | 540,6 | 1.056,6 | 14,7K tok/s |
| 2x RTX 5090, TP=2, 400 W stock | 492,9 | no disponible | no disponible |

El índice de inteligencia AA Intelligence Index v5.0.2 del modelo base es 35,7.

## Requisitos de hardware

- VRAM estimada: el paquete EXL3 ocupa 4,39 GiB, pero el modelo completo requiere cargar los expertos MXFP4 (46,22 GiB) más capas BF16. En configuración de una GPU se usa un esquema híbrido con 32 GB de VRAM y al menos 64 GB de RAM con AVX-512. En dos GPU, 64 GB de VRAM en total con TP=2 y 100% en GPU.
- GPU recomendadas: RTX 5090 (SM120) es el objetivo declarado; el kernel `cubit` está compilado para SM120. El autor reporta el BF16 oficial sobre 4x RTX 5090. No se mencionan A100, H100 ni otras arquitecturas como soportadas.
- Cabe en GPU consumer: sí, en una RTX 5090 con el esquema híbrido GPU/RAM, o en dos RTX 5090 en modo totalmente GPU.
- Opciones de despliegue: vLLM-Moet, con la imagen de contenedor `ghcr.io/kacper-daftcode/vllm-moet:nemochonk-nano-r5`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 331,9 tok/s a C=1 en una RTX 5090 a 600 W OC; 540,6 tok/s a C=1 y 1.056,6 tok/s a C=8 en dos RTX 5090 con TP=2; prefill en frío de 14,7K tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-EXL3-Trunk-d7v6 (este paquete) | 95,2B totales / 6,7B activos | Hasta 530K en VRAM, ~1M con UVA | GSM8K 99/100, KL 0,00706 frente a BF16 | Apache 2.0 | Hugging Face, requiere vLLM-Moet |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (BF16 oficial) | 95,2B totales / 6,7B activos | No disponible | Referencia de calidad; AA Intelligence Index 35,7 | Apache 2.0 | Hugging Face; el autor lo ejecuta en 4x RTX 5090 |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada solo permite comparar con el checkpoint BF16 del que deriva; no se aportan datos de otros modelos MoE multimodales de tamaño comparable.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al heredar el comportamiento del modelo base, los sesgos de este se trasladan al paquete cuantizado.
- Riesgo de alucinación: no se aportan métricas específicas de fidelidad factual; la divergencia KL de 0,00706 y el acuerdo top-1 del 97,28% indican una desviación pequeña pero no nula respecto al BF16.
- Limitaciones de contexto e idioma: el contexto máximo de 530K en VRAM o ~1M con UVA depende del motor y de la RAM disponible; los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar que el checkpoint base mantiene la misma licencia y que los pesos MXFP4 redistribuidos cumplen sus términos.
- Dependencia de hardware y software: el paquete está diseñado para vLLM-Moet y SM120 (RTX 5090); no hay evidencia de funcionamiento en otras GPUs o motores de inferencia.
- Requisito de memoria del sistema: el modo de una GPU exige al menos 64 GB de RAM con AVX-512, lo que descarta muchas configuraciones de escritorio convencionales.
- Madurez del proyecto: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la versión del paquete (d7v6) sugiere iteraciones recientes; no hay pipeline declarado en el Hub.
- Dependencia de la caché KV: el uso de trellis-kv de 4 bits reduce el acuerdo top-1 del 97,28% al 96,97% y aumenta la divergencia KL de 0,00706 a 0,00837 frente a FP8.

## Enlaces

- Hugging Face: https://huggingface.co/thepiratelab/NemoChonk-Nano-95B-A7B-EXL3-Trunk-d7v6
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor vLLM-Moet: https://github.com/kacper-daftcode/vLLM-Moet
- Receta para 1x RTX 5090: https://github.com/kacper-daftcode/vLLM-Moet/blob/main/recipes/nemochonk-nano-1x5090.md
- Receta para 2x RTX 5090: https://github.com/kacper-daftcode/vLLM-Moet/blob/main/recipes/nemochonk-nano-2x5090.md
- Imagen de contenedor: ghcr.io/kacper-daftcode/vllm-moet:nemochonk-nano-r5
