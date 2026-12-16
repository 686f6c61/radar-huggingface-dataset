# Xylolabs/LFM2.5-VL-450M-QC

## Resumen

LFM2.5-VL-450M-QC es una cuantización en formato QNN (Qualcomm Neural Network) del modelo multimodal LiquidAI/LFM2.5-VL-450M, publicada por Xylolabs. Se distribuye como binarios de contexto QNN pensados para ejecutarse en la NPU Hexagon de Qualcomm, con un codificador de visión de 512x512 cuantizado en W8A16 y un decodificador de texto también en W8A16 con `ctx_len=1024`. El objetivo es habilitar inferencia imagen-texto en hardware de borde (edge) con aceleración NPU, algo que el formato ONNX estándar no cubre de forma nativa en plataformas Qualcomm.

El modelo base tiene 450M de parámetros, una ventana de contexto de 1024 tokens en esta configuración cuantizada y soporte de inglés, coreano y otros idiomas. Al ser una cuantización derivada, hereda la licencia LFM Open License v1.0 del modelo original. Es relevante para desarrolladores que despliegan modelos de visión-lenguaje en dispositivos con SoC Qualcomm (por ejemplo, DragonWing QCS6490) y necesitan latencias de decenas de milisegundos por imagen sin depender de la nube.

La ficha se centra en los datos disponibles en la información proporcionada; los detalles no documentados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal imagen-texto; codificador de visión + decodificador de texto) |
| Parametros totales | 450M (según nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (configuración cuantizada `ctx_len=1024`) |
| Tipos de cuantizacion | W8A16 (visión y texto), KV cache UINT8 |
| Idiomas soportados | en, ko, multilingual |
| Licencia | LFM Open License v1.0 (`lfm1.0`) |
| Formato de pesos | Binarios QNN (Qualcomm Hexagon NPU), librería `onnxruntime-qnn`; tamaño del repo 0.9 GB |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM2.5-VL-450M, un modelo multimodal de 450M de parámetros que combina un codificador de visión y un decodificador de texto. La versión QC no aporta detalles sobre la arquitectura interna (tipo de transformer, mecanismos de atención, datos de entrenamiento, tokens vistos o proceso de alineación como RLHF/DPO): esa información no está disponible en la model card proporcionada.

La innovación técnica de esta publicación es la cuantización y empaquetado para Qualcomm Hexagon NPU: binarios QNN de contexto con codificador de visión 512x512 en W8A16 (162.0 MB) y decodificador de texto en W8A16 con KV cache UINT8 (358.3 MB, `AR=1`). El objetivo es ejecutar inferencia multimodal en NPU de bajo consumo, con métricas medidas en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`).

## Capacidades

- Generación de texto a partir de imágenes (pipeline `image-text-to-text`).
- Descripción de imágenes y respuesta a preguntas visuales (VQA) en inglés y coreano, con soporte multilingüe adicional.
- Inferencia acelerada en NPU Qualcomm Hexagon mediante `onnxruntime-qnn`.
- Contexto de 1024 tokens, adecuado para prompts cortos y descripciones de imagen.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Descripción automática de imágenes en dispositivos de borde: el modelo procesa una imagen 512x512 y genera una descripción en inglés o coreano con latencia de ~478 ms para el codificador de visión en QCS6490, sin conexión a la nube.
- Asistencia visual en aplicaciones móviles o embebidas: integración en apps Android/Qualcomm para responder preguntas sobre fotos del usuario usando la NPU Hexagon y bajo consumo (RSS ~119 MB).
- Clasificación y etiquetado visual en cámaras inteligentes: el modelo puede generar etiquetas o resúmenes textuales de frames capturados, aprovechando el throughput de prefill (`pp128` 891.11 tokens/s) para procesar prompts cortos.
- Accesibilidad: generación de descripciones de escenas para personas con discapacidad visual en dispositivos de bajo coste con SoC Qualcomm.
- Indexación de imágenes en local: generación de descripciones textuales para alimentar un índice de búsqueda semántica en dispositivos sin GPU dedicada.
- Prototipado de asistentes multimodales en entornos de desarrollo con `onnxruntime-qnn`, usando el script `run_lfm2_vl_qc.py` incluido en el repositorio.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, visión 512x512 + texto `ctx_len=1024`):

| Componente | Hardware | Precisión | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 162.0 MB | 478.0 ms | 119 MB / 48.9 °C |
| Text decoder | QCS6490 DragonWing | W8A16 + KV UINT8 | 358.3 MB (`AR=1`) | `pp128` 891.11 tok/s / `tg32` 33.57 tok/s | 119 MB / 48.9 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon (HTP v68 o compatible), probado en QCS6490 DragonWing.
- Tamaño de binarios: 162.0 MB (visión) + 358.3 MB (texto) ≈ 520 MB; repositorio completo 0.9 GB.
- Memoria residente medida: ~119 MB RSS durante la inferencia.
- No cabe en GPU consumer estándar (RTX 4090, etc.) porque los binarios son específicos de QNN/Hexagon, no de CUDA.
- Despliegue mediante `onnxruntime` + `onnxruntime-qnn`, con el script `run_lfm2_vl_qc.py` y dependencias `numpy`, `tokenizers`, `pillow`, `huggingface-hub`.
- Latencia y throughput medidos: 478 ms por imagen (visión), 891.11 tok/s en prefill (`pp128`) y 33.57 tok/s en generación (`tg32`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / Plataforma | Licencia |
|---|---|---|---|---|
| Xylolabs/LFM2.5-VL-450M-QC | 450M | 1024 | QNN / Hexagon NPU | LFM Open License v1.0 |
| LiquidAI/LFM2.5-VL-450M (base) | 450M | no disponible | safetensors / GPU-CPU | LFM Open License v1.0 |
| Otros VLM de borde (p. ej. SmolVLM, Qwen2-VL-2B) | no disponible en esta búsqueda | no disponible | ONNX / GGUF / safetensors | no disponible |

No se dispone de datos comparativos de rendimiento con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens en esta configuración cuantizada; no apta para conversaciones largas ni documentos extensos.
- La cuantización W8A16 puede degradar la calidad respecto al modelo base en tareas de razonamiento visual finas.
- Dependencia exclusiva de hardware Qualcomm Hexagon; no ejecutable en GPU NVIDIA/AMD ni CPU estándar sin reexportar.
- Riesgo de alucinación inherente a modelos de 450M; supervisión humana recomendada en producción.
- Licencia LFM Open License v1.0: revisar condiciones de uso comercial en el archivo LICENSE/NOTICE antes de desplegar.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son de Qualcomm Incorporated.
- Idiomas principales inglés y coreano; el rendimiento en español no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-VL-450M-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-450M
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card)
- Licencia: LICENSE / NOTICE en el repositorio de Hugging Face
