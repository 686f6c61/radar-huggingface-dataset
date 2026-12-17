# Xylolabs/kanana-2-o-1.3b-QCS6490

## Resumen

kanana-2-o-1.3b-QCS6490 es una distribución cuantizada del modelo multimodal kakaocorp/kanana-2-o-1.3b, publicada por Xylolabs en formato ONNX Runtime con el backend QNN para acelerar la inferencia en la NPU Hexagon de Qualcomm. El paquete incluye tres componentes empaquetados como context binaries: un tower de visión de 384x384 en W8A16, un tower de audio en W8A16 y un decodificador de texto en W4A16 con ventana de contexto de 1024 tokens y KV cache en UINT8.

Se trata de una release orientada a despliegue en dispositivos con el SoC QCS6490 (Hexagon HTP v68), no a entrenamiento ni a investigación. Su relevancia radica en que demuestra cómo un modelo omni (texto, imagen y audio) de 1.3B de parámetros puede ejecutarse en hardware embebido de Qualcomm con paridad numérica verificada frente al modelo original en coreano e inglés.

El modelo base pertenece a la familia Kanana 2 de Kakao Corp., con licencia Kanana Open License, y está pensado para aplicaciones conversacionales en coreano e inglés con entrada de imagen y audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión + audio); detalles de capas y atención no disponibles |
| Parametros totales | 1.3B (según nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens en la build cuantizada (ctx_len=1024) |
| Tipos de cuantizacion | Decodificador de texto W4A16 con KV cache UINT8; vision tower W8A16; audio tower W8A16 |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Kanana Open License (licencia "other" en HF) |
| Formato de pesos | ONNX Runtime QNN context binaries (no safetensors ni GGUF) |
| Tamano del repo | 1.9 GB |
| Pipeline | image-text-to-text |
| Libreria | onnxruntime / onnxruntime-qnn |
| Hardware objetivo | Qualcomm QCS6490 (Hexagon HTP v68) |

## Arquitectura y entrenamiento

El modelo base kanana-2-o-1.3b es un modelo multimodal de 1.3B parámetros de Kakao Corp. que procesa texto, imagen y audio, con soporte declarado para coreano e inglés. La información disponible no detalla el número de capas, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicó RLHF o DPO; esos datos deben consultarse en la model card del modelo base.

La contribución de esta release es la cuantización y empaquetado para NPU: tres context binaries QNN independientes (decodificador de texto, vision tower y audio tower) con precisiones mixtas W4A16 y W8A16, más una KV cache en UINT8. La build del decodificador usa AR=1 (una secuencia autorregresiva) y un binario de 740 MB. La paridad numérica frente al modelo original se reporta como "exact KO/EN" en el decodificador de texto y como similitud coseno de 0.9860 (visión) y 0.9907 (audio) en los towers.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Comprensión de imagen (pipeline image-text-to-text) con vision tower de 384x384.
- Comprensión de audio mediante audio tower dedicado.
- Razonamiento multimodal: descripción de imágenes, preguntas sobre contenido visual o auditivo.
- Inferencia en dispositivo (on-device) sobre NPU Hexagon de Qualcomm.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido (etiquetas think) en la información disponible.
- No se documenta soporte de agentes multi-paso en la información disponible.

## Casos de uso

- Asistente visual en dispositivos móviles o embebidos: el modelo puede describir imágenes o responder preguntas sobre ellas ejecutándose íntegramente en la NPU de un QCS6490, sin depender de la nube, gracias al vision tower W8A16 de 129.2 MB y 748.3 ms de latencia.
- Transcripción y comprensión de audio en local: el audio tower W8A16 (121.8 MB, 63.9 ms) permite integrar entrada de voz en asistentes de dispositivos con recursos limitados.
- Atención al cliente en coreano e inglés: conversaciones multi-turno acotadas a 1024 tokens de contexto, adecuadas para consultas breves y respuestas rápidas en kioscos o terminales.
- Descripción de imágenes para accesibilidad: generación de descripciones en coreano o inglés de fotos capturadas por la cámara del dispositivo, ejecutándose en local.
- Prototipado de aplicaciones omni en edge computing: base para validar pipelines image-text-to-text y audio-text en hardware Qualcomm antes de escalar a modelos mayores.
- Evaluación de cuantización W4A16/W8A16 en producción: útil para ingenieros que quieran medir el impacto de la cuantización en paridad numérica y latencia sobre NPU real.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Precision | Binario | Velocidad / latencia | Paridad |
|---|---|---|---|---|
| Decodificador de texto | W4A16 + UINT8 KV | 740 MB (AR=1) | pp128 130.54 / tg32 6.95 | exacta KO/EN |
| Vision tower | W8A16 | 129.2 MB | 748.3 ms | 0.9860 cos |
| Audio tower | W8A16 | 121.8 MB | 63.9 ms | 0.9907 cos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm QCS6490 con NPU Hexagon HTP v68; no está pensado para GPU convencional.
- VRAM/RAM estimada: el repo ocupa 1.9 GB; el decodificador de texto son 740 MB, el vision tower 129.2 MB y el audio tower 121.8 MB.
- GPU recomendadas: no aplica; la ejecución se realiza sobre la NPU Hexagon. No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en hardware embebido (QCS6490), no requiere GPU de consumo.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn; script `run_kanana_omni.py` incluido en el repo.
- Throughput/latencia: pp128 de 130.54 y tg32 de 6.95 en el decodificador; 748.3 ms para el vision tower y 63.9 ms para el audio tower, en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-QCS6490 (esta release) | 1.3B | 1024 | ONNX QNN | Kanana Open License | QCS6490 / Hexagon NPU |
| kakaocorp/kanana-2-o-1.3b (base) | 1.3B | no disponible | safetensors (presumible) | Kanana Open License | GPU / CPU |
| Otros modelos omni de ~1-2B en edge | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas equivalentes en NPU Qualcomm no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens en esta build cuantizada, insuficiente para documentos largos o conversaciones extensas.
- Solo coreano e inglés; no se documenta soporte multilingüe adicional.
- La cuantización W4A16 introduce aproximación numérica; la paridad reportada es exacta solo en el decodificador de texto, y aproximada (coseno ~0.99) en visión y audio.
- Licencia Kanana Open License: revisar términos antes de uso comercial; no es una licencia permisiva estándar.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Dependencia fuerte de hardware específico (QCS6490, HTP v68); no es portable a GPU sin reexportar el modelo.
- Riesgo de alucinación inherente a modelos de 1.3B, especialmente en tareas de razonamiento complejo o con contexto largo.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- No se documenta soporte de tool calling ni agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-QCS6490
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (en el repo de Hugging Face)
- Licencia: LICENSE y NOTICE (en el repo de Hugging Face)
