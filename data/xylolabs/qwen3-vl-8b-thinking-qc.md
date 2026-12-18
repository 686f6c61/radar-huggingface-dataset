# Xylolabs/Qwen3-VL-8B-Thinking-QC

## Resumen

Qwen3-VL-8B-Thinking-QC es una versión cuantizada del modelo multimodal Qwen/Qwen3-VL-8B-Thinking de Alibaba, empaquetada por Xylolabs en forma de context binaries QNN para su ejecución en las NPU Hexagon de Qualcomm. El paquete incluye dos componentes separados: un codificador de visión en precisión W8A16 a resolución 384x384 y un decodificador de texto en W4A16 con KV cache en UINT8 y una longitud de contexto de 1024 tokens.

La relevancia de esta ficha radica en que permite ejecutar un modelo visión-lenguaje de 8B parámetros sobre hardware de borde con NPU Qualcomm (concretamente la plataforma QCS6490 DragonWing, HTP v68), algo que no es posible con los pesos originales en safetensors. El modelo base hereda la capacidad de razonamiento del modo thinking de la familia Qwen3-VL y soporta inglés, chino y coreano.

El proyecto es una iniciativa comunitaria independiente, no afiliada a Qualcomm, y se distribuye bajo licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision encoder + text decoder), base Qwen3-VL-8B-Thinking |
| Parametros totales | 8B (denominacion del modelo base; no se detalla el desglose exacto) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (ctx_len configurado en los binaries QNN) |
| Tipos de cuantizacion | Vision encoder W8A16; text decoder W4A16 con KV cache UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | QNN context binaries (onnxruntime-qnn); el repo ocupa 10.0 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-8B-Thinking, un modelo visión-lenguaje de la familia Qwen3-VL con modo de razonamiento (etiquetas think). La arquitectura combina un codificador de visión y un decodificador de texto de tipo transformer; la versión QC mantiene ambos componentes pero los compila a context binaries QNN para la NPU Hexagon.

La cuantización aplicada por Xylolabs es mixta: el vision tower usa W8A16 (pesos de 8 bits, activaciones de 16 bits) con un binario de 760.7 MB, mientras que el text decoder usa W4A16 con KV cache en UINT8 y un binario de 4,293.5 MB con `AR=1`. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text).
- Modo thinking (etiquetas think) heredado de Qwen3-VL-8B-Thinking.
- Comprensión de imágenes a resolución 384x384 en el codificador de visión.
- Soporte multilingüe limitado a inglés, chino y coreano.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni agentes multi-paso.
- No se documenta soporte de audio.

## Casos de uso

- Descripción y análisis de imágenes en dispositivos de borde: el modelo puede ejecutarse en la NPU Hexagon de un QCS6490 para tareas de captioning o VQA local sin depender de la nube, con latencia de 924.3 ms por imagen en el vision tower.
- Asistencia visual en aplicaciones embebidas: integrable en dispositivos con NPU Qualcomm para responder preguntas sobre una imagen capturada por cámara, dentro del límite de 1024 tokens de contexto.
- Clasificación y extracción de información de documentos escaneados en inglés, chino o coreano, aprovechando el soporte multilingüe del modelo base.
- Prototipado de pipelines de visión-lenguaje sobre hardware Qualcomm: el paquete QNN permite validar el rendimiento real (61.41 tokens/s en prefill pp128 y 2.61 tokens/s en generación tg32) antes de portar a producción.
- Evaluación comparativa de cuantización W4A16/W8A16 en NPU: útil para investigadores que miden el impacto de la cuantización en calidad frente al modelo base en safetensors.
- Aplicaciones de accesibilidad en dispositivos móviles o industriales con NPU Hexagon que requieran descripción de escenas en tiempo casi real.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, visión 384x384 y contexto 1024):

| Componente | Hardware | Precision | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 760.7 MB | 924.3 ms | 639 MB / 52.0 °C |
| Text decoder | QCS6490 DragonWing | W4A16 + UINT8 KV | 4,293.5 MB (AR=1) | pp128 61.41 tokens/s / tg32 2.61 tokens/s | 604 MB / 52.0 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing); no se documenta compatibilidad con otras NPU.
- Memoria: los binaries QNN ocupan aproximadamente 760.7 MB (visión) y 4,293.5 MB (texto), con un RSS observado de 639 MB y 604 MB respectivamente durante la inferencia.
- No cabe en GPU consumer estándar (RTX 4090, etc.) en este formato: los context binaries QNN están compilados específicamente para la NPU Hexagon.
- Despliegue mediante `onnxruntime` y `onnxruntime-qnn`, con el script `run_qwen3_vl_qc.py` incluido en el repo.
- Latencia observada: 924.3 ms para el vision tower; 61.41 tokens/s en prefill (pp128) y 2.61 tokens/s en generación (tg32) en el decodificador de texto.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Thinking-QC | 8B | 1024 | QNN context binaries | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-8B-Thinking | 8B | no disponible en la información | safetensors (base) | Apache-2.0 | Hugging Face |
| Otros modelos cuantizados para NPU Hexagon | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es frente al modelo base Qwen3-VL-8B-Thinking: la versión QC sacrifica longitud de contexto (1024 tokens) y portabilidad a GPU para ganar ejecución en NPU Hexagon con cuantización W4A16/W8A16.

## Limitaciones y advertencias

- Contexto muy limitado (1024 tokens), insuficiente para conversaciones multi-turno largas o documentos extensos.
- Resolución de visión fija a 384x384, lo que limita tareas que requieran detalle fino.
- Idiomas restringidos a inglés, chino y coreano; no hay soporte documentado de castellano.
- Los binaries QNN están compilados para Hexagon HTP v68 (QCS6490); no son portables a otros aceleradores.
- Rendimiento de generación bajo (2.61 tokens/s en tg32), lo que limita su uso interactivo.
- Riesgo de alucinación inherente a modelos de 8B cuantizados a W4A16; la cuantización puede degradar la calidad respecto al modelo base.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm.
- Licencia Apache-2.0 permite uso comercial, pero debe revisarse el NOTICE del repo para atribuciones.
- No se documentan benchmarks de calidad que permitan estimar la degradación por cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Thinking-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Thinking
- Repositorio de assets/scripts (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y NOTICE incluidos en el repositorio de Hugging Face del modelo.
