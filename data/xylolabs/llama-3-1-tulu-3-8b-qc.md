# Xylolabs/Llama-3.1-Tulu-3-8B-QC

## Resumen

Llama-3.1-Tulu-3-8B-QC es una version cuantizada y empaquetada como binarios de contexto QNN del modelo allenai/Llama-3.1-Tulu-3-8B, publicada por Xylolabs para su ejecucion en la NPU Hexagon de Qualcomm. El paquete emplea cuantizacion W4A16 (pesos de 4 bits, activaciones de 16 bits) con KV cache en UINT8 y una longitud de contexto fija de 1024 tokens, orientado a despliegue en hardware movil y de borde con el runtime onnxruntime-qnn.

El modelo base es un decoder de 32 capas y 8.000 millones de parametros con atencion GQA, afinado por AI2 dentro de la familia Tulu 3. La relevancia de esta publicacion radica en que permite ejecutar un modelo de 8B en un SoC como el QCS6490 DragonWing (Hexagon HTP v68) con un consumo de memoria de aproximadamente 504 MB en RSS y una temperatura de 54,0 grados centigrados, algo inusual para modelos de esta escala en plataformas de borde.

El repositorio ocupa 8,7 GB e incluye los binarios de contexto QNN, un script de inferencia (`run_qnn_llm.py`) y documentacion de benchmarks. La licencia heredada es la Llama 3.1 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 32 capas con GQA (base: Llama 3.1 Tulu 3 8B) |
| Parametros totales | 8.000 millones (8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (fijada en el binario QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits); KV cache UINT8 |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | Binarios de contexto QNN (QNN context binaries) para Hexagon NPU; runtime onnxruntime-qnn |
| Tamano del repositorio | 8,7 GB |
| Binario (AR=1 / AR=64) | 4,06 GB / 3,55 GB |
| Estrategia de ejecucion | 3-PD Multi-PD |

## Arquitectura y entrenamiento

El modelo subyacente, allenai/Llama-3.1-Tulu-3-8B (revision `666943798adb`), es un transformer decoder de 32 capas con Grouped Query Attention (GQA) y 8.000 millones de parametros, afinado por el Allen Institute for AI sobre Llama 3.1. La model card de esta publicacion no detalla el dataset de entrenamiento, el numero de tokens ni si hubo etapas de RLHF o DPO en el afinado Tulu 3; esos datos corresponden a la documentacion del modelo base y no se reproducen aqui.

La innovacion tecnica de esta publicacion es el empaquetado para NPU: los pesos se cuantizan a W4A16 con una KV cache en UINT8 y se compilan como binarios de contexto QNN dirigidos al Hexagon Tensor Processor (HTP v68) con modo `burst`. El despliegue usa la estrategia 3-PD Multi-PD y una ventana de contexto fija de 1024 tokens. No se mencionan tecnicas como decodificacion especulativa ni atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en ingles y coreano.
- Razonamiento y respuesta a instrucciones heredados del afinado Tulu 3 del modelo base.
- Generacion de codigo y matematicas (capacidades del modelo base Llama 3.1 Tulu 3, no verificadas especificamente en esta cuantizacion).
- Ejecucion en NPU Hexagon mediante onnxruntime-qnn, con perfil de memoria reducido (aproximadamente 504 MB RSS en QCS6490).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta version cuantizada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es text-generation.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes en dispositivos de borde: el modelo puede ejecutarse localmente en un SoC Qualcomm QCS6490 con unos 504 MB de RSS, lo que permite asistentes de voz o texto sin conexion a la nube en equipos con recursos limitados.
- Generacion de texto en tiempo real en hardware embebido: con 2,51 tokens/s en generacion y 66,74 tokens/s en prefill (pp128), es adecuado para respuestas cortas en interfaces de usuario de dispositivos moviles o IoT.
- Procesamiento de prompts cortos en kioscos o terminales industriales: la ventana de 1024 tokens encaja en tareas de clasificacion, resumen breve o extraccion de campos sobre entradas acotadas.
- Prototipado de pipelines onnxruntime-qnn: el repositorio incluye `run_qnn_llm.py` y binarios listos para usar, lo que facilita validar flujos de inferencia en NPU antes de portar modelos propios.
- Evaluacion de cuantizacion W4A16 en produccion: util para medir el impacto de la cuantizacion de 4 bits en calidad y latencia sobre el modelo Tulu 3 8B antes de adoptar una estrategia similar.
- Despliegue en entornos con restricciones termicas: la temperatura medida de 54,0 grados centigrados en QCS6490 indica un perfil termico contenido, apto para dispositivos sin refrigeracion activa.
- Traduccion o generacion bilingue ingles-coreano en dispositivos locales, limitada a contextos de hasta 1024 tokens.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 4,06 GB / 3,55 GB | 66,74 | 2,51 | 504 MB / 54,0 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 504 MB de RSS en QCS6490 con los binarios QNN; el repositorio completo ocupa 8,7 GB en disco.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (plataforma QCS6490 DragonWing). No se indica compatibilidad con GPU NVIDIA, AMD ni CPU generica.
- GPU de consumo (RTX 4090, etc.): no disponible; los binarios QNN estan compilados para Hexagon y no para CUDA.
- Opciones de despliegue: onnxruntime con el proveedor onnxruntime-qnn; el repositorio incluye `run_qnn_llm.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta publicacion.
- Latencia y throughput: 66,74 tokens/s en prefill (pp128) y 2,51 tokens/s en generacion (tg32) en QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-Tulu-3-8B-QC | 8B | 1024 tokens | Binarios QNN para Hexagon NPU | Llama 3.1 Community License | Hugging Face (0 descargas, 1 like) |
| allenai/Llama-3.1-Tulu-3-8B | 8B | 128K tokens (segun Llama 3.1) | Safetensors, GPU/CPU | Llama 3.1 Community License | Hugging Face, ampliamente usado |
| Llama 3.1 8B Instruct | 8B | 128K tokens | Safetensors/GGUF, GPU/CPU | Llama 3.1 Community License | Hugging Face |

La diferencia principal frente al modelo base es la ventana de contexto reducida a 1024 tokens y el formato especifico para NPU Hexagon, a cambio de un consumo de memoria muy inferior y ejecucion en hardware de borde. No se dispone de datos de calidad comparativos para esta cuantizacion.

## Limitaciones y advertencias

- Ventana de contexto limitada a 1024 tokens, muy inferior a los 128K del modelo base; no apta para documentos largos ni conversaciones extensas.
- Cuantizacion W4A16: puede degradar la calidad respecto al modelo en precision completa; no se han publicado evaluaciones de calidad en la informacion disponible.
- Hardware altamente especifico: los binarios QNN solo funcionan en NPU Hexagon HTP v68 (QCS6490); no son portables a GPU o CPU sin reconversion.
- Idiomas limitados a ingles y coreano; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos de 8B, no cuantificado en esta publicacion.
- Sesgos conocidos del modelo base Llama 3.1 Tulu 3: no documentados en esta model card.
- Licencia Llama 3.1 Community License: impone restricciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta; revisar LICENSE, NOTICE y notice.txt del repositorio.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema y soporte limitados.
- Throughput de generacion bajo (2,51 tokens/s), adecuado solo para respuestas cortas en tiempo real.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-Tulu-3-8B-QC
- Modelo base: https://huggingface.co/allenai/Llama-3.1-Tulu-3-8B
- Repositorio de herramientas (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks del repositorio: BENCHMARKS.md (incluido en el repo de Hugging Face)
- Licencia: LICENSE, NOTICE y notice.txt (incluidos en el repo de Hugging Face)
