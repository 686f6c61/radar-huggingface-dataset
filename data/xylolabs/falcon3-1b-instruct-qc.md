# Xylolabs/Falcon3-1B-Instruct-QC

## Resumen

Falcon3-1B-Instruct-QC es una versión cuantizada y empaquetada para el NPU Hexagon de Qualcomm del modelo tiiuae/Falcon3-1B-Instruct, publicada por Xylolabs. Se distribuye como binarios de contexto QNN (QNN context binaries) listos para ejecutarse con ONNX Runtime y el execution provider `onnxruntime-qnn`, lo que permite desplegar el modelo sobre hardware Qualcomm sin recompilación previa.

El modelo subyacente es un decoder estilo Llama de 18 capas con atención GQA, orientado a generación de texto y conversación instructiva. La versión QC aplica cuantización W4A16 con caché KV en UINT8 y una ventana de contexto de 1024 tokens, reduciendo el peso de los binarios a 858 MB (AR=1) o 591 MB (AR=64).

Su relevancia actual radica en que facilita la inferencia local en dispositivos con NPU Qualcomm (por ejemplo, la plataforma QCS6490 DragonWing) con un consumo de memoria RSS de 195 MB y temperaturas de 55,1 °C, abriendo la puerta a asistentes de texto en edge computing sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama, 18 capas, GQA |
| Parametros totales | 1B (modelo base Falcon3-1B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | en, fr, es, pt |
| Licencia | TII Falcon-LLM License 2.0 (falcon-llm-license) |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (`onnxruntime-qnn`) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base tiiuae/Falcon3-1B-Instruct: un decoder transformer de 18 capas con atención de consultas agrupadas (GQA), entrenado por el Technology Innovation Institute (TII). La versión QC no reentrena el modelo, sino que lo cuantiza a W4A16 y lo compila en binarios de contexto QNN específicos para el NPU Hexagon de Qualcomm, con caché KV en UINT8 y contexto fijado a 1024 tokens.

No se dispone en la información proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovación destacable de esta ficha es el empaquetado QNN: los binarios están optimizados para el Hexagon HTP v68 en modo `burst`, con dos variantes (AR=1 y AR=64) que ajustan el uso de memoria según el escenario de inferencia.

## Capacidades

- Generación de texto en inglés, francés, español y portugués.
- Modelo instructivo, orientado a seguir instrucciones y mantener conversaciones.
- Razonamiento básico y respuesta a preguntas (por ejemplo, "What is the capital of France?").
- Ejecución local sobre NPU Qualcomm Hexagon mediante ONNX Runtime.
- Soporte de dos modos de binario (AR=1 y AR=64) para equilibrar memoria y rendimiento.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Asistentes de texto en dispositivos edge con NPU Qualcomm: el modelo se ejecuta con 195 MB de RSS sobre QCS6490 DragonWing, lo que permite integrar un chatbot local en dispositivos embebidos con presupuesto de memoria reducido.
- Atención al cliente en kioscos o terminales industriales: con contexto de 1024 tokens y soporte de cuatro idiomas, puede gestionar interacciones breves multilingües sin depender de la nube.
- Generación de respuestas en aplicaciones IoT: al ejecutarse en el NPU Hexagon con 55,1 °C de temperatura medida, es apto para entornos con restricciones térmicas y sin GPU.
- Prototipado de pipelines de inferencia QNN: los binarios AR=1 (858 MB) y AR=64 (591 MB) sirven para validar flujos de `onnxruntime-qnn` antes de escalar a modelos mayores.
- Traducción y resumen breve entre inglés, francés, español y portugués en dispositivos móviles o embebidos.
- Automatización de tareas de texto en robótica o vehículos industriales donde se requiere inferencia local de baja latencia y sin conexión.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 858 MB / 591 MB | 346,48 | 11,04 | 195 MB / 55,1 °C |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta versión cuantizada.

## Requisitos de hardware

- VRAM/RAM: 195 MB de RSS medidos en QCS6490 DragonWing; tamaño de binario 858 MB (AR=1) o 591 MB (AR=64).
- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68 probado en QCS6490 DragonWing).
- No está pensado para GPU consumer (RTX 4090, etc.) ni para A100/H100: los binarios QNN son específicos del NPU Hexagon.
- Despliegue: ONNX Runtime con `onnxruntime-qnn`, más `numpy`, `tokenizers` y `huggingface-hub`; script de ejemplo `run_qnn_llm.py`.
- Rendimiento medido: 346,48 tokens/s en prefill (pp128) y 11,04 tokens/s en generación (tg32).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Falcon3-1B-Instruct-QC (este) | 1B | 1024 | Binarios QNN (W4A16, KV UINT8) | Falcon-LLM License 2.0 | Hugging Face (Xylolabs) |
| tiiuae/Falcon3-1B-Instruct | 1B | no disponible en esta ficha | safetensors (modelo base) | Falcon-LLM License 2.0 | Hugging Face (TII) |
| Alternativas de 1B en formato GGUF/ONNX | no disponible | no disponible | GGUF/ONNX | variable | no disponible |

La comparativa se limita al modelo base del que deriva; no se dispone de datos de otros modelos cuantizados para NPU Qualcomm en la información proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, insuficiente para tareas de contexto largo.
- Cuantización W4A16 y KV en UINT8 pueden degradar la calidad respecto al modelo base en FP16/BF16.
- Binarios específicos para NPU Qualcomm Hexagon (HTP v68); no son portables a GPU ni a CPU genérica sin conversión.
- Licencia TII Falcon-LLM License 2.0: revisar términos y condiciones antes de uso comercial.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Riesgo de alucinación inherente a modelos de 1B parámetros; no se documentan evaluaciones de sesgo ni de seguridad.
- Solo se ha validado en un dispositivo concreto (QCS6490 DragonWing); el rendimiento en otras plataformas Hexagon no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Falcon3-1B-Instruct-QC
- Modelo base: https://huggingface.co/tiiuae/Falcon3-1B-Instruct
- Licencia Falcon-LLM: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Repositorio del proyecto (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
