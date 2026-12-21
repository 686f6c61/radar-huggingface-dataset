# Xylolabs/MiniCPM-V-4.7-1B-QC

## Resumen

MiniCPM-V-4.7-1B-QC es una cuantización lista para ejecución de `openbmb/MiniCPM-V-4.7-1B`, un modelo de lenguaje y visión (VLM) de 1B de parámetros desarrollado por OpenBMB, empaquetada en forma de binarios de contexto QNN para la NPU Hexagon de Qualcomm. La conversión la publica Xylolabs, un proyecto comunitario independiente sin afiliación con Qualcomm, y su objetivo es desplegar un modelo multimodal en dispositivos con recursos limitados (móviles, placas embebidas, PCs Arm) con aceleración NPU nativa.

El paquete combina un codificador visual de 448x448 en precisión W8A16 que genera 64 tokens visuales por imagen, aislado en un dominio de protección FastRPC, con un decodificador híbrido de 24 capas: 18 capas de Gated DeltaNet y 6 capas de atención GQA con RoPE parcial. El decodificador se particiona en dos binarios de contexto W8A16 con pesos compartidos (AR=8 y AR=1), con estado recurrente en UINT16 y caché KV en UINT8, más una cabeza LM W8A16 con `ctx_len=1024`.

Su relevancia actual radica en que demuestra que un VLM de 1B puede ejecutarse íntegramente en la NPU de un SoC de gama media (QCS6490 DragonWing, Hexagon HTP v68) con un consumo de memoria RSS de 379 MB y temperaturas de 48,1 °C, abriendo la puerta a inferencia multimodal local sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador híbrido: 18 capas Gated DeltaNet + 6 capas GQA con RoPE parcial; codificador visual ViT con compresión temprana intra-ViT (LLaVA-UHD v4) |
| Parametros totales | 1B (variante 1B de MiniCPM-V 4.7) |
| Parametros activos | No es MoE |
| Longitud de contexto | 1024 tokens (`ctx_len=1024` en los binarios QNN) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits); el modelo base ofrece GGUF, BNB, AWQ, GPTQ y FP8 |
| Idiomas soportados | Inglés (en), chino (zh), coreano (ko), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN EP); el modelo base en safetensors/GGUF |

## Arquitectura y entrenamiento

El decodificador sigue un diseño híbrido que combina capas de Gated DeltaNet (una atención lineal recurrente con estado) con capas de atención GQA de RoPE parcial. Esta mezcla reduce el coste de atención cuadrático en secuencias largas y permite mantener un estado recurrente compacto (UINT16) junto a una caché KV cuantizada a UINT8, lo que explica el bajo consumo de memoria (379 MB RSS en el dispositivo de referencia). El codificador visual aplica compresión temprana de tokens dentro del ViT, inspirada en LLaVA-UHD v4, y admite compresión mixta 4x/16x para equilibrar detalle visual y coste de inferencia; en esta cuantización concreta se fija en 448x448 y 64 tokens visuales por imagen.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card del modelo base menciona Self-Replay Fine-Tuning (SRFT) como método de ajuste fino para desarrolladores, pero no detalla el proceso de entrenamiento original.

## Capacidades

- Comprensión de imagen individual, múltiples imágenes y vídeo (capacidades heredadas de la familia MiniCPM-V).
- Generación de texto y razonamiento multimodal en inglés, chino y coreano.
- Compresión de tokens visuales configurable (4x/16x en el modelo base) para ajustar coste y detalle.
- Ejecución en dispositivos móviles y embebidos mediante NPU Hexagon (QNN) y FastRPC.
- Soporte de despliegue en iOS, Android y HarmonyOS según la documentación del modelo base.
- Compatibilidad con frameworks de inferencia SGLang, vLLM, llama.cpp y Ollama en el modelo base (no en esta cuantización QNN concreta).
- No se menciona soporte explícito de tool calling, function calling ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Asistencia visual en movilidad: integración en aplicaciones Android/iOS que describan imágenes capturadas por la cámara del dispositivo, aprovechando la NPU Hexagon para inferencia local sin conexión y con 379 MB de memoria.
- Lectura de documentos y OCR ligero en placas embebidas: el codificador visual de 64 tokens por imagen permite procesar capturas de formularios o etiquetas en dispositivos con 1 GB de RAM o menos, con latencia de visión de 676 ms en QCS6490.
- Accesibilidad para personas con discapacidad visual: descripción de escenas en tiempo real en gafas o wearables con SoC Qualcomm, donde el modelo cabe en memoria y no requiere GPU.
- Automatización industrial en el borde: inspección visual de componentes en líneas de producción con placas Rockchip, Houmo, Intel, AMD o Arm (soporte day-0 del modelo base), usando prompts cortos dentro del contexto de 1024 tokens.
- Kioscos y terminales de autoservicio: clasificación y respuesta a consultas sobre productos mostrados en pantalla, con prefill de 11-48 tok/s según el modo AR y decodificación de 9,5 tok/s.
- Prototipado de agentes multimodales en local: uso como modelo pequeño de percepción en pipelines que combinen un LLM mayor en la nube con un VLM local para filtrar o resumir imágenes antes de enviarlas.
- Investigación en eficiencia de VLMs: banco de pruebas reproducible para estudiar arquitecturas híbridas DeltaNet/GQA y cuantización W8A16 en NPU, con binarios y script de ejecución públicos.

## Benchmarks y rendimiento

Resultados medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, visión 448x448 + `pp128`/`tg32`, `ctx_len=1024`, 2-PD con pesos compartidos AR=8/AR=1):

| Hardware | Precision | Binarios (vision+shards+head) | Vision (448x448) | Prefill (pp128) | Decode (tg32) | RSS / Temp |
|---|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 1.450,8 MB | 676,0 ms | 11,05 tok/s (AR=1) / 48,33 tok/s (AR=8) | 9,50 tok/s | 379 MB / 48,1 °C |

La model card del modelo base afirma que la variante 1B supera sustancialmente a Qwen3.5 0.8B en puntuación global y eficiencia de inferencia en modo Instruct, pero no se incluyen cifras concretas de benchmarks (MMLU, OCRBench, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: los binarios QNN suman 1.450,8 MB en disco; el RSS en ejecución medido es de 379 MB.
- GPU/NPU recomendadas: NPU Hexagon HTP v68 (Qualcomm QCS6490 DragonWing) como plataforma de referencia; el modelo base declara soporte day-0 para Rockchip, Houmo, Intel, AMD y Arm.
- GPU de consumo: no aplica a esta cuantización, que está orientada a NPU Qualcomm; el modelo base puede ejecutarse en GPU consumer mediante GGUF/llama.cpp o cuantizaciones AWQ/GPTQ.
- Opciones de despliegue: ONNX Runtime con el execution provider QNN (`onnxruntime-qnn`), script `run_minicpm_v47_qcs6490.py` incluido en el repositorio; el modelo base soporta vLLM, SGLang, llama.cpp y Ollama.
- Latencia y throughput: visión 676 ms por imagen 448x448; prefill 11,05 tok/s con AR=1 y 48,33 tok/s con AR=8; decodificación 9,50 tok/s; temperatura 48,1 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-1B-QC | 1B | 1024 tokens (QNN) | 9,50 tok/s decode en QCS6490; 48,33 tok/s prefill AR=8 | Apache 2.0 | Hugging Face (ONNX/QNN) |
| MiniCPM-V-4.7-1B (base) | 1B | No disponible | Declara superar a Qwen3.5 0.8B en score global y eficiencia | Apache 2.0 | Hugging Face (safetensors, GGUF, AWQ, GPTQ) |
| Qwen3.5 0.8B | 0,8B | No disponible | Referencia de comparación citada por OpenBMB, sin cifras en la información disponible | No disponible | No disponible |

No se dispone de datos de benchmarks numéricos para establecer una comparación cuantitativa con alternativas como Qwen3.5 0.8B o modelos VLM de tamaño similar.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens en esta cuantización QNN, insuficiente para conversaciones multi-turno largas o documentos extensos.
- El rendimiento de decodificación (9,50 tok/s) es bajo para aplicaciones interactivas exigentes; el prefill con AR=1 cae a 11,05 tok/s.
- La cuantización W8A16 puede degradar la precisión respecto al modelo base en tareas de OCR fino o razonamiento complejo; no se publican evaluaciones de calidad tras cuantizar.
- Riesgo de alucinación inherente a modelos de 1B, especialmente en descripciones de imágenes con detalles pequeños o texto denso.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es comunitario e independiente: no está afiliado, respaldado ni patrocinado por Qualcomm, y las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.
- La ejecución está atada al ecosistema ONNX Runtime QNN y a NPU Hexagon; no es portable directamente a GPU sin reconvertir el modelo base.
- No se documentan sesgos específicos ni evaluación de seguridad en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM-V-4.7-1B-QC
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/minicpm-v-4-7-1b-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del proyecto Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- GitHub de MiniCPM-V: https://github.com/openbmb/MiniCPM-V
- Documentación de despliegue de MiniCPM: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/deployment_en.md
- Blog de Self-Replay Fine-Tuning: https://openbmb.cn/en/blog/self-replay-fine-tuning
- Variante DSpark: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-DSpark
- Suite MiniCPM-OCR: https://github.com/OpenBMB/MiniCPM-OCR
- LLaVA-UHD v4: https://github.com/THUMAI-Lab/LLaVA-UHD-v4
