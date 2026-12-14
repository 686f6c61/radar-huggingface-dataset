# Xylolabs/Qwen3-VL-2B-Instruct-QCS6490

## Resumen

Qwen3-VL-2B-Instruct-QCS6490 es una compilación y cuantización precompilada del modelo multimodal Qwen/Qwen3-VL-2B-Instruct, empaquetada por Xylolabs Inc. en forma de context binaries de Qualcomm QNN para ejecutarse íntegramente sobre la NPU Hexagon HTP v68 del SoC Qualcomm QCS6490. El paquete incluye tanto la torre de visión como todos los shards del decodificador de texto, y se distribuye junto a un runner en Python puro que utiliza ONNX Runtime con el execution provider QNN (`onnxruntime-qnn`) y sin fallback a CPU (`session.disable_cpu_ep_fallback=1`).

El modelo resuelve el problema de desplegar un VLM de 2B parámetros en hardware de borde con recursos limitados (12 GB de RAM en la placa de referencia Radxa Dragon Q6A), manteniendo la inferencia completamente en la NPU. La torre de visión procesa imágenes de 384x384 con inyección de características DeepStack en tres niveles, y el decodificador de texto es un transformer de 28 capas con GQA (16 cabezas de consulta, 8 KV, head_dim 128, hidden_size 2048) y M-RoPE 3D entrelazado. La cuantización combina Vision W8A16 con QuaRot + W4A16 + capas L2/L21..27 en W8, KV en UINT8 y cabeza en W8.

Es relevante ahora porque demuestra que un VLM de última generación puede ejecutarse en NPUs de borde con latencias medibles (710 ms por imagen, 7,19 tokens/s en decodificación) y paridad funcional frente a PyTorch BF16 en pruebas de top-1 en inglés, matemáticas y coreano.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer 384x384 con DeepStack de 3 niveles + decodificador de texto transformer de 28 capas con GQA y M-RoPE 3D entrelazado |
| Parámetros totales | 2B (modelo base Qwen3-VL-2B-Instruct) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens en la configuración medida (`ctx_len=1024`) |
| Tipos de cuantización | Vision W8A16; texto QuaRot + W4A16 + L2/L21..27 en W8 + KV UINT8 + cabeza W8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | QNN context binaries (ONNX Runtime QNN); repo de 3,0 GB |

## Arquitectura y entrenamiento

El modelo es una cuantización y compilación del base Qwen/Qwen3-VL-2B-Instruct (revisión `89644892e4d8`), no un entrenamiento nuevo. La torre de visión procesa entradas de 384x384 y produce 144 tokens fusionados más tres mapas DeepStack; el decodificador de texto tiene 28 capas, 16 cabezas de consulta y 8 cabezas KV (head_dim 128, hidden_size 2048) con M-RoPE 3D entrelazado. Tanto la torre de visión como todos los shards del decodificador se ejecutan al 100% sobre Hexagon HTP v68 mediante ONNX Runtime QNN (`onnxruntime==1.27.0`, `onnxruntime-qnn==2.9.0`).

La cuantización aplicada por Xylolabs combina Vision W8A16 con QuaRot + W4A16 para el decodificador, capas L2 y L21..27 en W8, KV cache en UINT8 y la cabeza de salida en W8. El paquete incluye context binaries separados para el decodificador con `AR=1` + `lm_head` (1.076,4 MB) y `AR=64` (769,2 MB). Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text) con pipeline `image-text-to-text`.
- Comprensión de imágenes: descripción de escenas, VQA y OCR (se cita como ejemplo de paridad el reconocimiento de texto "Okanana" en silicio real).
- Razonamiento matemático y en inglés y coreano con paridad top-1 frente a PyTorch BF16 (3/3 en pruebas CPU QDQ).
- Soporte multilingüe limitado a inglés, chino y coreano según los metadatos del modelo.
- Inferencia conversacional multi-turno dentro de la ventana de contexto configurada (1024 tokens).
- Ejecución íntegra en NPU Hexagon HTP v68 sin fallback a CPU.
- No se documenta soporte de tool calling, function calling, agentes o modo thinking en la información proporcionada.

## Casos de uso

- **VQA en dispositivos de borde**: el modelo responde preguntas sobre imágenes capturadas por cámaras locales en placas QCS6490, con 710 ms de latencia por imagen y sin salir de la NPU, adecuado para kioscos, wearables o cámaras inteligentes.
- **OCR en tiempo real en hardware embebido**: la paridad demostrada en reconocimiento de texto permite extraer texto de etiquetas, tickets o carteles en dispositivos con 12 GB de RAM, integrándose en flujos de inventario o control de acceso.
- **Asistente visual offline**: conversaciones multi-turno sobre una imagen con contexto de 1024 tokens, útil en entornos sin conectividad donde no se puede recurrir a APIs en la nube.
- **Descripción automática de escenas para accesibilidad**: generación de descripciones de una frase por imagen (el ejemplo del quickstart) para dispositivos de asistencia a personas con discapacidad visual.
- **Clasificación y moderación de contenido visual**: análisis de imágenes en el propio dispositivo para filtrar contenido antes de subirlo a un servidor, reduciendo ancho de banda y preservando privacidad.
- **Prototipado de pipelines multimodales en NPU**: el runner de Python puro y los benchmarks incluidos permiten evaluar el rendimiento real de HTP v68 antes de portar la aplicación a C++ o a un producto final.
- **Benchmarking comparativo entre NPUs**: el repositorio de datos cross-NPU de Xylolabs permite usar este paquete como referencia para medir otras NPUs de borde con la misma carga de trabajo.

## Benchmarks y rendimiento

Medidos en una Radxa Dragon Q6A (Qualcomm QCS6490, Hexagon HTP v68, 12 GB RAM, Radxa OS R2, kernel `6.18.2-3-qcom`) en modo QNN `burst` con cero fallback a CPU y `ctx_len=1024` (2026-12-14):

| Métrica | Valor |
|---|---|
| Precisión | Vision W8A16 + QuaRot + W4A16 + L2/L21..27-W8 + UINT8 KV + W8 head |
| Torre de visión (384x384 -> 144 tokens fusionados + 3 mapas DeepStack) | 710,2 ms (551,65 MB); coseno 0,9977 / 0,9905 / 0,9910 (DeepStack) y 0,9326 (pooler) frente a FP32 |
| Huella del context binary de texto | 1.076,4 MB (`AR=1` + `lm_head`) / 769,2 MB (`AR=64`) |
| Prefill (`pp128`) | 186,58 tokens/s (686,0 ms) |
| Decode (`tg32`) | 7,19 tokens/s (139,16 ms por token) |
| RSS del host / temperatura pico | 245-265 MB / 48,4 °C |
| Paridad frente a PyTorch BF16 | 3/3 top-1 match en CPU QDQ (EN/matemáticas/KO); texto exacto en EN/matemáticas/KO, OCR ("Okanana") y VQA de escena en silicio real |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **Hardware objetivo**: Qualcomm QCS6490 con Hexagon HTP v68; probado en Radxa Dragon Q6A con 12 GB de RAM.
- **VRAM/RAM**: el context binary de texto ocupa 1.076,4 MB (`AR=1`) o 769,2 MB (`AR=64`); la torre de visión 551,65 MB; el RSS del host medido es de 245-265 MB.
- **GPU/NPU recomendadas**: exclusivamente Hexagon HTP v68 vía QNN; no está pensado para GPU de consumo ni para ejecución en CPU (el runner fuerza `session.disable_cpu_ep_fallback=1`).
- **Cabe en consumer GPU**: no aplica; el paquete está compilado para NPU Qualcomm, no para CUDA ni ROCm.
- **Opciones de despliegue**: ONNX Runtime 1.27.0 con `onnxruntime-qnn` 2.9.0 y el runner `run_qwen3_vl_qcs6490.py` incluido; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: prefill 186,58 tokens/s; decode 7,19 tokens/s (139,16 ms/token); torre de visión 710,2 ms por imagen de 384x384.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Ejecución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-2B-Instruct-QCS6490 (este) | 2B | 1024 tokens (config. medida) | NPU Hexagon HTP v68 (QNN) | Apache 2.0 | Hugging Face, repo de 3,0 GB |
| Qwen/Qwen3-VL-2B-Instruct (base) | 2B | no disponible en la información | GPU/CPU (PyTorch) | Apache 2.0 | Hugging Face |
| Otros VLM de borde para QCS6490 | no disponible | no disponible | NPU Hexagon | no disponible | no disponible |

La comparativa con alternativas de la misma categoría (VLM de 2B para NPU de borde) no está disponible en la información proporcionada; el único punto de referencia directo es el modelo base sin cuantizar.

## Limitaciones y advertencias

- **Idiomas**: solo inglés, chino y coreano según los metadatos; no se declara soporte de español.
- **Contexto corto**: la configuración medida usa `ctx_len=1024`, insuficiente para documentos largos o conversaciones extensas.
- **Rendimiento de decodificación bajo**: 7,19 tokens/s limita el uso interactivo en tiempo real para respuestas largas.
- **Dependencia de hardware**: los context binaries están compilados específicamente para Hexagon HTP v68 (QCS6490); no son portables a otras NPUs ni a GPU sin recompilación.
- **Riesgo de alucinación**: inherente a los VLM de 2B; la paridad top-1 demostrada es en un conjunto reducido de pruebas (EN/matemáticas/KO, OCR y VQA de escena), no una garantía general.
- **Licencia**: Apache 2.0 permite uso comercial, pero deben respetarse los avisos del modelo base Qwen y el fichero NOTICE de Xylolabs.
- **Madurez del paquete**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el soporte de la comunidad es inexistente.
- **Sin datos de entrenamiento**: no se documenta composición del dataset ni proceso de alineación del modelo base en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-QCS6490
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct/tree/89644892e4d85e24eaac8bacfd4f463576704203
- Benchmarks del paquete: BENCHMARKS.md (en el repositorio de Hugging Face)
- Manifest: MANIFEST (en el repositorio de Hugging Face)
- Datos cross-NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets/notices: https://github.com/XylolabsInc/tensix-bfp-gptq
