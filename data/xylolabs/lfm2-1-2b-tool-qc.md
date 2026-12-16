# Xylolabs/LFM2-1.2B-Tool-QC

## Resumen

LFM2-1.2B-Tool-QC es una cuantizacion del modelo LiquidAI/LFM2-1.2B-Tool preparada por Xylolabs para ejecutarse en la NPU Hexagon de Qualcomm. El paquete contiene binarios de contexto QNN (QNN context binaries) generados con onnxruntime-qnn, con pesos en precision W4A16 y cache KV en UINT8 con una longitud de contexto de 1024 tokens. El modelo base es un transformer de 1.2B parametros orientado a generacion de texto y uso de herramientas (tool calling), con soporte para ingles, coreano y multilingue.

La relevancia de esta ficha radica en que permite desplegar un modelo de 1.2B en hardware movil o embebido con aceleracion NPU, algo poco habitual en el ecosistema open source. El repositorio ocupa 1.5 GB e incluye scripts de ejecucion para onnxruntime-qnn. La licencia es la LFM Open License v1.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM2-1.2B-Tool; detalles internos no disponibles) |
| Parametros totales | 1.2B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (ctx_len configurado en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) + KV cache UINT8 |
| Idiomas soportados | en, ko, multilingual |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | Binarios de contexto QNN para Qualcomm Hexagon NPU (via onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM2-1.2B-Tool, un transformer de 1.2B parametros disenado por LiquidAI con capacidades de tool calling. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones tecnicas del modelo base en la model card proporcionada.

La contribucion de Xylolabs es la cuantizacion y empaquetado para la NPU Hexagon (HTP v68) de Qualcomm: pesos W4A16 con KV cache UINT8 y contexto de 1024 tokens, exportados como binarios QNN consumibles mediante onnxruntime-qnn. El repositorio incluye un script `run_lfm3_qc.py` para inferencia local.

## Capacidades

- Generacion de texto en ingles, coreano y otros idiomas (multilingual).
- Soporte de tool calling / function calling (heredado del modelo base LFM2-1.2B-Tool).
- Ejecucion en NPU Qualcomm Hexagon mediante onnxruntime-qnn.
- Inferencia local en hardware embebido o movil con QCS6490 DragonWing.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido en la informacion disponible.
- No se detalla soporte de agentes multi-paso en la model card.

## Casos de uso

- Asistentes locales en dispositivos moviles o embebidos: el modelo se ejecuta en la NPU Hexagon con 658 MB de memoria (AR=1) o 526 MB (AR=64), lo que permite integrarlo en dispositivos con recursos limitados sin depender de la nube.
- Tool calling en aplicaciones de borde: al heredar las capacidades de function calling del modelo base, puede invocar APIs o funciones locales en un dispositivo Qualcomm.
- Automatizacion de tareas en ingles y coreano: soporte multilingue para interfaces de usuario en esos idiomas.
- Prototipado de inferencia en NPU: util para desarrolladores que quieran validar pipelines onnxruntime-qnn con un modelo de 1.2B antes de escalar.
- Procesamiento de texto en tiempo real con latencia baja: el benchmark reporta 19.51 tokens/s en generacion (tg32) y 466.04 tokens/s en prefill (pp128) sobre QCS6490, adecuado para respuestas cortas.
- Educacion e investigacion en cuantizacion: ejemplo practico de W4A16 + UINT8 KV en binarios QNN para estudiar tecnicas de compresion y despliegue en NPU.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, ctx_len=1024):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 658 MB / 526 MB | 466.04 | 19.51 | 128 MB / 51.5 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: 658 MB (AR=1) o 526 MB (AR=64) de memoria para los binarios; RSS de 128 MB en el benchmark.
- GPU/NPU recomendada: NPU Qualcomm Hexagon HTP v68 (QCS6490 DragonWing). No se documenta soporte en GPU convencionales (A100, H100, RTX 4090) ni en CPU.
- No cabe en GPU consumer estandar porque el formato es especifico para QNN/Hexagon.
- Opciones de despliegue: onnxruntime + onnxruntime-qnn, con el script `run_lfm3_qc.py` incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 466.04 tokens/s en prefill (pp128) y 19.51 tokens/s en generacion (tg32) en QCS6490; temperatura de 51.5 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2-1.2B-Tool-QC | 1.2B | 1024 | QNN (Hexagon) | LFM Open License v1.0 | Hugging Face (Xylolabs) |
| LiquidAI/LFM2-1.2B-Tool | 1.2B | no disponible | safetensors (presumible) | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| Otros modelos de 1.2B para NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de otras alternativas cuantizadas para NPU Hexagon en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, insuficiente para tareas que requieran ventanas largas.
- Solo ejecutable en NPU Qualcomm Hexagon via onnxruntime-qnn; no es portable a GPU o CPU sin reconversion.
- Riesgo de alucinacion inherente a modelos de 1.2B; no se han publicado evaluaciones de calidad.
- Sesgos conocidos no documentados en la informacion disponible.
- Licencia LFM Open License v1.0: revisar restricciones de uso comercial en el archivo LICENSE y NOTICE del repositorio.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion comunitaria.
- No se documenta soporte de agentes multi-paso ni de razonamiento extendido.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2-1.2B-Tool-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2-1.2B-Tool
- Repositorio de assets (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa disponible)
- Licencia: LICENSE y NOTICE en el repositorio de Hugging Face
