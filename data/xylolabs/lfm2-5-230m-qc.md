# Xylolabs/LFM2.5-230M-QC

## Resumen

LFM2.5-230M-QC es una cuantización del modelo de lenguaje LiquidAI/LFM2.5-230M preparada por Xylolabs como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El paquete usa cuantización W8A16 con caché KV en UINT8 y una longitud de contexto de 1024 tokens, y se distribuye en formato ONNX/ONNX Runtime con el proveedor de ejecución QNN. Con 230 millones de parámetros nominales, el modelo está pensado para inferencia local en hardware de borde con aceleración NPU, no para servidores de propósito general.

La relevancia de esta ficha radica en que demuestra una ruta concreta de despliegue de un LLM pequeño sobre silicio Qualcomm: los binarios ocupan entre 166 MB y 232,6 MB según el modo de decodificación (AR=1 o AR=64), con un consumo de memoria RSS de 124 MB y una temperatura de 49,3 °C en una placa QCS6490 DragonWing. El modelo base es multilingüe (inglés, coreano y otros idiomas), aunque la model card no detalla el resto de idiomas soportados.

Es un artefacto de nicho, orientado a desarrolladores que integran generación de texto en dispositivos con Hexagon HTP v68 y quieren evitar el coste de portar manualmente el grafo a QNN. La licencia heredada es la LFM Open License v1.0 del modelo base, por lo que las condiciones de uso comercial dependen de ese texto y no de una licencia permisiva estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM2.5-230M; el artefacto distribuido es un grafo ONNX compilado para QNN) |
| Parámetros totales | 230M (según el nombre del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantización | W8A16 para pesos y activaciones; caché KV en UINT8 |
| Idiomas soportados | inglés (en), coreano (ko), multilingüe (lista completa no disponible) |
| Licencia | LFM Open License v1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | ONNX / binarios de contexto QNN (`onnxruntime-qnn`), con script de ejecución `run_lfm3_qc.py` |
| Tamaño del repositorio | 0,5 GB |
| Tamaño de binarios | 232,6 MB (AR=1 + head) y 166,0 MB (AR=64) |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68, modo `burst`), probado en QCS6490 DragonWing |
| Librería | onnxruntime |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base LFM2.5-230M: no se indica si es un transformer denso, un modelo híbrido con capas recurrentes o una mezcla de expertos, ni se detallan el número de capas, dimensiones de atención o vocabulario. Tampoco hay datos sobre el corpus de entrenamiento, el número de tokens vistos, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO.

Lo que sí documenta la model card es la transformación aplicada por Xylolabs: se parte del checkpoint `LiquidAI/LFM2.5-230M` en la revisión `40cb2ad3b304` y se generan binarios de contexto QNN para el Hexagon NPU. La cuantización es W8A16 (pesos en 8 bits, activaciones en 16 bits) con caché KV en UINT8, lo que reduce el espacio de memoria de la caché a costa de precisión en la atención. Se ofrecen dos variantes de decodificación: AR=1 (autoregresiva token a token, con la cabeza de salida incluida) y AR=64 (agrupación de 64 tokens), con tamaños de binario distintos y, presumiblemente, compromisos distintos entre latencia y throughput.

## Capacidades

- Generación de texto autoregresiva en inglés y coreano, con soporte multilingüe adicional no detallado.
- Inferencia acelerada en NPU Hexagon mediante ONNX Runtime con el proveedor QNN.
- Dos modos de decodificación (AR=1 y AR=64) para ajustar el equilibrio entre latencia por token y throughput agregado.
- Ejecución local en hardware de borde con huella de memoria reducida (124 MB de RSS medidos).
- Capacidad de tool calling, function calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito, visión, audio u otras modalidades: no disponible.

## Casos de uso

- Asistentes de texto en dispositivos de borde: el modelo cabe en 124 MB de RSS y se ejecuta sobre la NPU Hexagon de un QCS6490, lo que permite integrar generación de texto en equipos con restricciones térmicas y de memoria (49,3 °C medidos en carga).
- Clasificación y etiquetado de texto en el dispositivo: con 230M de parámetros y contexto de 1024 tokens, es adecuado para tareas cortas de categorización, extracción de entidades o resumen de fragmentos breves sin salir del dispositivo.
- Autocompletado y sugerencias en aplicaciones móviles o embebidas: el modo AR=1 con 43,39 tokens/s de generación permite respuestas interactivas en inglés y coreano para interfaces de usuario.
- Procesamiento por lotes en el borde: el modo AR=64 alcanza 993,72 tokens/s de prefill (`pp128`), útil para preprocesar lotes de prompts cortos en gateways o cámaras inteligentes con NPU Qualcomm.
- Prototipado de pipelines ONNX/QNN: el repositorio incluye `run_lfm3_qc.py` y binarios listos para usar, lo que sirve como referencia para portar otros modelos pequeños a Hexagon sin recompilar el grafo desde cero.
- Filtrado y moderación de contenido local: un modelo de 230M con contexto de 1024 tokens puede evaluar mensajes cortos en tiempo real en dispositivos sin conexión a la nube, siempre que el idioma esté dentro de los soportados.
- Evaluación comparativa de cuantizaciones: las dos variantes (W8A16 + UINT8 KV con AR=1 y AR=64) permiten medir el impacto de la cuantización de la caché KV en calidad y velocidad antes de adoptar el esquema en producción.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a la ejecución en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precisión | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 + UINT8 KV | 232,6 MB (AR=1 + head) / 166,0 MB (AR=64) | 993,72 | 43,39 | 124 MB / 49,3 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El desglose completo de precisión y el resto de mediciones se remiten a `BENCHMARKS.md` en el repositorio, cuyo contenido no está incluido en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 124 MB de RSS medidos en QCS6490 con `ctx_len=1024`; el binario en disco ocupa 232,6 MB (AR=1 + head) o 166,0 MB (AR=64).
- GPU recomendadas: no aplica; el artefacto está compilado para la NPU Hexagon de Qualcomm (HTP v68). No se documenta ejecución en GPU NVIDIA o AMD.
- Cabe en GPU de consumo: no disponible; el formato QNN no es portable a GPUs de consumo sin reconversión.
- Hardware de referencia: QCS6490 DragonWing con Hexagon HTP v68 en modo `burst`.
- Opciones de despliegue: ONNX Runtime con el proveedor `onnxruntime-qnn` (paquetes `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers`, `huggingface-hub`), mediante el script `run_lfm3_qc.py`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: 993,72 tokens/s en prefill de 128 tokens (`pp128`) y 43,39 tokens/s en generación de 32 tokens (`tg32`) sobre QCS6490. No se detalla la latencia por token en el modo AR=64.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de calidad del modelo base LFM2.5-230M ni de alternativas comparables en la información proporcionada, por lo que la comparativa se limita a características estructurales.

| Modelo | Parámetros | Contexto | Formato / objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM2.5-230M-QC | 230M | 1024 tokens | ONNX/QNN para Hexagon NPU | LFM Open License v1.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| LiquidAI/LFM2.5-230M | 230M | no disponible | Modelo base original | LFM Open License v1.0 | Hugging Face |
| Alternativas de 230M en formato GGUF | no disponible | no disponible | GGUF para CPU/GPU | variable | no disponible |

La diferencia principal frente al modelo base es el formato y el hardware objetivo: el artefacto de Xylolabs no es un checkpoint entrenable, sino un grafo compilado con cuantización W8A16 y caché KV UINT8 para ejecución en NPU. No se han encontrado en la información disponible otros paquetes QNN comparables del mismo modelo.

## Limitaciones y advertencias

- Contexto muy corto: 1024 tokens limitan el uso a prompts y conversaciones breves; no es adecuado para documentos largos ni para razonamiento multi-paso extenso.
- Cuantización agresiva: W8A16 con caché KV en UINT8 puede degradar la calidad respecto al modelo base en tareas sensibles a la precisión numérica; no se publican métricas de calidad que cuantifiquen esa pérdida.
- Cobertura lingüística limitada: la model card solo declara inglés y coreano de forma explícita, con una etiqueta genérica de multilingüe; el rendimiento en castellano no está documentado.
- Dependencia de hardware: el artefacto solo funciona en NPU Hexagon con el proveedor `onnxruntime-qnn`; no es portable a CPU, GPU o Apple Silicon sin reconversión.
- Licencia restrictiva: LFM Open License v1.0 es una licencia "other" con condiciones propias; el uso comercial requiere revisar el texto de la licencia y el archivo `NOTICE`, no se puede asumir permisividad.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación para este modelo.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 16 de diciembre de 2026; es un proyecto comunitario sin afiliación con Qualcomm, según la propia model card.
- Sesgos conocidos: no disponible; no se documenta ningún análisis de sesgo.
- Advertencia de producción: al ser un proyecto comunitario con una única medición en hardware concreto, conviene validar el rendimiento y la calidad en el dispositivo objetivo antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-230M-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M
- Revisión del modelo base referenciada: https://huggingface.co/LiquidAI/LFM2.5-230M/tree/40cb2ad3b3044d5a41eee083a6103c8b523afa45
- Repositorio de assets y código de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio de Hugging Face (no se incluye su contenido en la información disponible)
- Licencia: `LICENSE` y `NOTICE` en el repositorio de Hugging Face
