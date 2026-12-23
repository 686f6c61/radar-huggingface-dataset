# Xylolabs/Llama-3.2-3B-Instruct-QC

## Resumen

Llama-3.2-3B-Instruct-QC es una cuantización de Llama 3.2 3B Instruct de Meta empaquetada como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse en la NPU Hexagon de Qualcomm. El modelo original es un decoder de 28 capas con Grouped Query Attention (GQA) y 3.200 millones de parámetros, orientado a generación de texto e instrucciones en ocho idiomas. Xylolabs publica esta variante con cuantización W4A16 (pesos en 4 bits, activaciones en 16 bits) y caché KV en UINT8, con una longitud de contexto fijada en 1.024 tokens.

La relevancia de esta ficha reside en que permite ejecutar un modelo de 3B en hardware de borde con NPU dedicada (por ejemplo, QCS6490 DragonWing con Hexagon HTP v68), algo poco habitual en el ecosistema open source, dominado por despliegues en GPU o CPU. El repositorio ocupa 4,1 GB e incluye scripts de inferencia (`run_qnn_llm.py`) y binarios precompilados para el runtime `onnxruntime-qnn`.

Es un proyecto comunitario independiente, no afiliado a Qualcomm, y hereda la licencia Llama 3.2 Community License del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder con GQA, 28 capas (Llama 3.2 3B Instruct) |
| Parámetros totales | 3.200 millones (aproximado, heredado del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (`ctx_len=1024` en los binarios QNN) |
| Tipos de cuantización | W4A16 (pesos 4 bits, activaciones 16 bits), caché KV en UINT8 |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | Binarios de contexto QNN (formato propietario de Qualcomm) para `onnxruntime-qnn`; el repo también incluye pesos ONNX |
| Librería | onnxruntime |
| Tamaño del repo | 4,1 GB |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68 en QCS6490 DragonWing) |
| Descargas / likes | 153 descargas, 1 like |
| Fecha de creación / actualización | 2026-12-15 / 2026-12-22 |

## Arquitectura y entrenamiento

El modelo base es Llama 3.2 3B Instruct de Meta: un transformer decoder de 28 capas con Grouped Query Attention, entrenado por Meta con datos multilingües y ajustado con instrucciones (SFT) y preferencias (RLHF/DPO). La model card de esta variante no documenta el proceso de entrenamiento, que se hereda del modelo original.

La innovación de esta publicación es el pipeline de cuantización y empaquetado: Xylolabs convierte el modelo a W4A16 con caché KV en UINT8 y genera binarios de contexto QNN compilados para el Hexagon HTP (v68 en el caso del QCS6490 DragonWing). Los binarios tienen dos variantes según el factor de autoregresión (`AR=1` con 1,83 GB y `AR=64` con 1,44 GB), lo que permite elegir entre menor latencia por token o mayor throughput por lote. El contexto se fija en 1.024 tokens, muy por debajo de los 128K del modelo base, una limitación típica de las compilaciones estáticas para NPU. El script de inferencia `run_qnn_llm.py` gestiona la carga de binarios, tokenización y decodificación sobre `onnxruntime-qnn`.

## Capacidades

- Generación de texto e instrucciones en ocho idiomas (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés).
- Razonamiento de nivel 3B: adecuado para tareas de complejidad media, no para razonamiento profundo.
- Generación de código y matemáticas básicas, heredadas del modelo base.
- Soporte de tool calling / function calling: heredado del modelo base Llama 3.2 Instruct, aunque la model card no lo documenta explícitamente para esta variante.
- Capacidades de agentes y razonamiento multi-paso: limitadas por la ventana de 1.024 tokens.
- Multilingüismo: ocho idiomas declarados en la model card.
- No incluye visión, audio, modo thinking ni capacidades multimodales.
- Ejecución en NPU Hexagon mediante `onnxruntime-qnn`, con inferencia local y sin GPU.

## Casos de uso

- **Asistentes en dispositivos de borde (edge AI)**: el modelo está pensado para ejecutarse en NPU Hexagon de Qualcomm (por ejemplo, QCS6490 DragonWing), lo que permite asistentes de voz o texto en dispositivos embebidos con 263 MB de RSS y 52 °C de temperatura, sin depender de la nube.
- **Procesamiento de texto en kioscos y terminales industriales**: con 1.024 tokens de contexto y ~140 tokens/s en prefill (`pp128`) y ~5,7 tokens/s en generación (`tg32`), es adecuado para consultas cortas y respuestas de menos de 100 tokens en entornos con conectividad limitada.
- **Clasificación y extracción de información local**: tareas de resumen corto, extracción de entidades o etiquetado en pipelines de datos en el borde, aprovechando la ventana de 1.024 tokens y la licencia Llama 3.2.
- **Traducción y atención multilingüe en dispositivos**: cubre los ocho idiomas declarados, útil para terminales de atención al público o dispositivos personales con requisitos de privacidad.
- **Prototipado de aplicaciones con NPU Qualcomm**: el repo incluye `run_qnn_llm.py` y binarios listos para `onnxruntime-qnn`, lo que facilita validar pipelines de inferencia en NPU antes de portar a producción.
- **Chatbots de soporte de baja latencia en hardware embebido**: la variante `AR=1` (1,83 GB) prioriza latencia por token, adecuada para conversaciones cortas en dispositivos con memoria limitada.
- **Generación de código asistida en entornos sin GPU**: aunque limitada por el contexto de 1.024 tokens, puede resolver autocompletado y snippets cortos en dispositivos de borde.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precisión | Binario (`AR=1` / `AR=64`) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1,83 GB / 1,44 GB | 139,48 | 5,73 | 263 MB / 52,0 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- **VRAM/RAM**: los binarios ocupan 1,83 GB (`AR=1`) o 1,44 GB (`AR=64`); el RSS medido en inferencia es de 263 MB en QCS6490 DragonWing.
- **GPU recomendadas**: no aplica; el modelo está compilado para NPU Hexagon de Qualcomm (HTP v68 en QCS6490 DragonWing). No se ha validado en GPU NVIDIA o AMD en la información disponible.
- **Consumer GPU**: no aplica; no hay binarios para CUDA, ROCm ni Metal.
- **Opciones de despliegue**: `onnxruntime-qnn` con Python (`pip install onnxruntime onnxruntime-qnn numpy "tokenizers<1" huggingface-hub`) y el script `run_qnn_llm.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 139,48 tokens/s en prefill (`pp128`) y 5,73 tokens/s en generación (`tg32`) en QCS6490 DragonWing; temperatura de 52,0 °C en el benchmark.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.2-3B-Instruct-QC | 3,2B (W4A16) | 1.024 tokens | NPU Hexagon (QNN) | Llama 3.2 Community | Hugging Face (153 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B (BF16/FP16) | 128K tokens | GPU/CPU | Llama 3.2 Community | Hugging Face (oficial) |
| Llama-3.2-3B-Instruct en GGUF (comunidad) | 3,2B (Q4/Q5/Q8) | 128K tokens | CPU/GPU (llama.cpp) | Llama 3.2 Community | Hugging Face (múltiples repos) |
| Phi-3.5-mini-instruct (3,8B) | 3,8B | 128K tokens | GPU/CPU | MIT | Hugging Face (oficial) |

La comparativa se basa en datos públicos de los modelos base y variantes comunitarias; no se dispone de benchmarks de calidad comparativos para esta variante QNN en la información proporcionada.

## Limitaciones y advertencias

- **Contexto muy reducido**: 1.024 tokens frente a los 128K del modelo base; no apto para documentos largos ni conversaciones multi-turno extensas.
- **Hardware específico**: solo funciona en NPU Hexagon de Qualcomm con `onnxruntime-qnn`; no hay binarios para GPU, CPU genérica ni Apple Silicon.
- **Calidad de cuantización**: W4A16 con caché KV en UINT8 puede degradar la precisión respecto al modelo base en tareas de razonamiento y matemáticas; no se han publicado evaluaciones de calidad.
- **Riesgo de alucinación**: inherente a modelos de 3B; mayor en contextos largos o dominios especializados.
- **Sesgos**: heredados de Llama 3.2 de Meta; no se documenta análisis de sesgos específico para esta cuantización.
- **Licencia**: Llama 3.2 Community License con Acceptable Use Policy; el uso comercial está permitido con condiciones (incluida la atribución "Built with Llama" y restricciones de la AUP).
- **Proyecto comunitario**: no afiliado a Qualcomm ni a Meta; sin garantías de soporte ni mantenimiento continuo (última actualización 2026-12-22).
- **Idiomas**: ocho idiomas declarados; el rendimiento en hindi y tailandés en un modelo de 3B cuantizado puede ser limitado y no está evaluado.
- **Formato propietario**: los binarios QNN no son portables a otros runtimes; la reproducibilidad depende de la versión de `onnxruntime-qnn` y del firmware del dispositivo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-QC
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.2: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-QC/blob/main/LICENSE.txt
- Política de uso aceptable: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-QC/blob/main/USE_POLICY.md
- Nota de cambios: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-QC/blob/main/NOTICE
