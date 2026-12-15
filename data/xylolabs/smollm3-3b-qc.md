# Xylolabs/SmolLM3-3B-QC

## Resumen

SmolLM3-3B-QC es una cuantización del modelo SmolLM3-3B de HuggingFaceTB, publicada por Xylolabs y empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El modelo base es un decoder de 3.000 millones de parámetros con arquitectura híbrida RoPE/NoPE y atención GQA de 36 capas, orientado a generación de texto multilingüe (inglés, francés, español, alemán, italiano y portugués).

La relevancia de esta versión concreta radica en su formato de despliegue: pesos en W4A16 con caché KV en UINT8 y una longitud de contexto configurada en 1024 tokens, ejecutables mediante `onnxruntime-qnn` sobre hardware Qualcomm (plataforma QCS6490 DragonWing, Hexagon HTP v68). Esto permite inferencia local en dispositivos con NPU, sin GPU dedicada, con un consumo de memoria residente de 243 MB y temperaturas medidas de 54,6 °C.

El repositorio ocupa 3,7 GB y se distribuye bajo licencia Apache-2.0, heredada del modelo base. Es un proyecto comunitario independiente, sin afiliación ni respaldo de Qualcomm Incorporated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder híbrido RoPE/NoPE con GQA, 36 capas |
| Parametros totales | 3B (modelo base SmolLM3-3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (configurada en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits); caché KV en UINT8 |
| Idiomas soportados | en, fr, es, de, it, pt |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (`onnxruntime-qnn`) |

## Arquitectura y entrenamiento

El modelo base SmolLM3-3B emplea un decoder transformer de 36 capas con atención por grupos de consultas (GQA) y una combinación híbrida de posiciones RoPE y NoPE, lo que reduce el coste de atención en secuencias largas. Esta versión QC no reentrena el modelo: aplica cuantización de pesos a 4 bits con activaciones en 16 bits (W4A16) y almacena la caché KV en UINT8, compilando el grafo a binarios de contexto QNN ejecutables en la NPU Hexagon.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base dentro de la información proporcionada. Tampoco se detallan innovaciones de decodificación especulativa ni mecanismos de atención lineal específicos de esta cuantización.

## Capacidades

- Generación de texto autoregresiva en seis idiomas europeos (en, fr, es, de, it, pt).
- Razonamiento y respuesta a instrucciones heredadas del modelo base SmolLM3-3B.
- Generación de código y tareas de matemáticas básicas, según las capacidades del modelo base.
- Ejecución en NPU Hexagon mediante `onnxruntime-qnn`, con dos modos de binario: `AR=1` (autoregresivo token a token) y `AR=64` (bloques de 64 tokens).
- Soporte de prompts de hasta 1024 tokens de contexto.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistentes de texto en dispositivos móviles y embebidos: el modelo cabe en 243 MB de RSS y se ejecuta en NPU Hexagon, lo que permite integrar generación de texto en smartphones, tablets o equipos industriales con Qualcomm QCS6490 sin GPU dedicada.
- Traducción y resumen multilingüe en el borde: con soporte para seis idiomas europeos y contexto de 1024 tokens, es adecuado para resumir correos, notas o documentos breves localmente, sin enviar datos a la nube.
- Autocompletado y asistencia de escritura offline: el modo `AR=64` con 179,60 tokens/s en prefill permite procesar prompts rápidamente y generar continuaciones a 8,48 tokens/s, suficiente para sugerencias de texto en aplicaciones de productividad.
- Clasificación y extracción de información en pipelines locales: el modelo puede etiquetar o extraer campos de textos cortos en flujos de procesamiento documental ejecutados en hardware Qualcomm.
- Prototipado de aplicaciones de IA en el borde: desarrolladores que validan ideas de inferencia local pueden usar los binarios QNN con `onnxruntime-qnn` sin necesidad de infraestructura cloud.
- Chatbot de atención al cliente de alcance limitado: para conversaciones cortas (hasta 1024 tokens de contexto) en entornos con requisitos de privacidad o conectividad intermitente.
- Evaluación de cuantización W4A16 en NPU: útil como referencia para medir latencia, throughput y consumo térmico en plataformas DragonWing antes de desplegar modelos mayores.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1,70 GB / 1,44 GB | 179,60 | 8,48 | 243 MB / 54,6 °C |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: 243 MB de RSS en ejecución según la medición del autor; los binarios ocupan 1,70 GB (AR=1) y 1,44 GB (AR=64) en almacenamiento.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68, plataforma QCS6490 DragonWing.
- GPU dedicadas: no aplica; el despliegue está orientado a NPU Qualcomm, no a CUDA.
- Compatibilidad con GPU de consumo: no disponible para este formato QNN.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn`, con el script `run_qnn_llm.py` incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill `pp128` de 179,60 tokens/s y generación `tg32` de 8,48 tokens/s en el hardware medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM3-3B-QC (este) | 3B | 1024 (configurado) | Binarios QNN W4A16 | Apache-2.0 | Hugging Face (Xylolabs) |
| SmolLM3-3B (base) | 3B | no disponible en la información | safetensors (modelo original) | Apache-2.0 | Hugging Face (HuggingFaceTB) |
| Otras cuantizaciones de SmolLM3-3B | 3B | depende del formato | GGUF, ONNX u otros | Apache-2.0 | no disponible en la información |

No se dispone de datos de rendimiento de alternativas en el mismo hardware para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens en esta configuración QNN, muy inferior al contexto nativo del modelo base; no apta para tareas que requieran ventanas largas.
- Throughput de generación bajo (8,48 tokens/s en tg32), adecuado para aplicaciones interactivas ligeras pero no para cargas de alta concurrencia.
- Dependencia estricta de hardware Qualcomm Hexagon; no es portable a GPU NVIDIA/AMD ni a CPU convencional en este formato.
- Riesgo de alucinación inherente a modelos de 3B parámetros; requiere validación en aplicaciones sensibles.
- La cuantización W4A16 puede degradar la calidad respecto al modelo base en tareas de razonamiento y código; no se han publicado evaluaciones comparativas en la información disponible.
- Sesgos conocidos del modelo base no documentados en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero es un proyecto comunitario sin soporte oficial de Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/SmolLM3-3B-QC
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Repositorio de assets y referencia de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa en la información disponible)
- Aviso legal: NOTICE (referenciado en la model card, sin URL directa en la información disponible)
