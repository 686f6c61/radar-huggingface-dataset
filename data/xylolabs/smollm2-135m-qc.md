# Xylolabs/SmolLM2-135M-QC

## Resumen

SmolLM2-135M-QC es una versión cuantizada del modelo SmolLM2-135M de HuggingFaceTB, distribuida por Xylolabs como binarios de contexto QNN (Qualcomm Neural Network) preparados para ejecutarse sobre la NPU Hexagon de Qualcomm. No es un modelo nuevo: es un artefacto de despliegue que empaqueta los pesos del modelo base en un formato optimizado para aceleración hardware en plataformas Qualcomm, con cuantización W8A16 y caché KV en UINT8.

El objetivo es permitir la inferencia local de un modelo de lenguaje de 135 millones de parámetros en dispositivos con NPU Hexagon (por ejemplo, el SoC QCS6490 DragonWing), sin necesidad de GPU dedicada. El repositorio ocupa 0,3 GB e incluye scripts de ejecución basados en `onnxruntime-qnn`.

Es relevante para desarrolladores que trabajan en edge computing, IoT o dispositivos embebidos con hardware Qualcomm que necesitan generación de texto de baja latencia y bajo consumo, con una ventana de contexto de 1024 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M) |
| Parámetros totales | 135 millones (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantización | W8A16 (pesos 8 bits, activaciones 16 bits) + KV cache UINT8 |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios QNN context (ONNX Runtime QNN EP); no safetensors ni GGUF |
| Librería | onnxruntime / onnxruntime-qnn |
| Tamaño del repositorio | 0,3 GB |
| Modelo base | HuggingFaceTB/SmolLM2-135M (commit `93efa2f097d5`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-135M, un transformer decoder-only de 135 millones de parámetros entrenado por HuggingFaceTB. Esta ficha no dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO en el modelo base; esa información corresponde a la model card original de SmolLM2-135M y no se incluye en el repositorio QC.

La contribución específica de este repositorio es la cuantización y empaquetado para la NPU Hexagon de Qualcomm mediante QNN. Los pesos se almacenan en precisión W8A16 (pesos de 8 bits, activaciones de 16 bits) y la caché KV en UINT8, con una longitud de contexto fijada en 1024 tokens. Se generan dos variantes de binario: una para `AR=1` (autoregresivo token a token, 138,0 MB con head) y otra para `AR=64` (110,8 MB), orientadas a distintos modos de ejecución en el acelerador HTP v68.

## Capacidades

- Generación de texto autoregresiva en inglés.
- Inferencia acelerada en NPU Hexagon (HTP v68) mediante ONNX Runtime con el execution provider QNN.
- Ejecución en modo `burst` sobre hardware Qualcomm (QCS6490 DragonWing).
- Ventana de contexto de 1024 tokens, adecuada para tareas cortas y conversacionales de un solo turno o pocos turnos.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés según la metadata del repositorio.

## Casos de uso

- Asistentes de voz o texto en dispositivos embebidos con SoC Qualcomm: el modelo cabe en 138 MB de binario y se ejecuta en la NPU Hexagon con un consumo térmico medido de 45,7 °C, lo que lo hace apto para dispositivos sin refrigeración activa.
- Clasificación y enrutamiento de intenciones en edge: con 1024 tokens de contexto y 50,98 tokens/s de generación en QCS6490, puede procesar consultas cortas de usuario y decidir acciones locales en tiempo real.
- Autocompletado y sugerencias en aplicaciones de campo o industriales: la latencia de prefill (522,14 tokens/s en `pp128`) permite responder a entradas de hasta 128 tokens en menos de 0,25 segundos.
- Generación de respuestas predefinidas en kioscos o terminales: el modelo puede producir texto breve en inglés para interfaces de atención sin conexión a la nube.
- Prototipado de pipelines de IA en edge con ONNX Runtime: sirve como banco de pruebas para validar el flujo `onnxruntime-qnn` antes de escalar a modelos mayores.
- Extracción de información estructurada de textos cortos: con contexto de 1024 tokens puede resumir o etiquetar fragmentos de documentos en dispositivos con recursos limitados.
- Educación y demos de inferencia en NPU: útil para mostrar el rendimiento de Hexagon HTP v68 con un modelo pequeño y de licencia permisiva.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precisión | Binario (`AR=1` / `AR=64`) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 + UINT8 KV | 138,0 MB (`AR=1` + head) / 110,8 MB (`AR=64`) | 522,14 | 50,98 | 132 MB / 45,7 °C |

No se han publicado en la información disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para esta versión cuantizada.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing).
- Memoria: 132 MB de RSS en el benchmark de referencia; el binario ocupa 138,0 MB (`AR=1` + head) o 110,8 MB (`AR=64`).
- No está pensado para GPU convencional (A100, H100, RTX 4090); el formato QNN es específico de Qualcomm.
- Despliegue mediante `onnxruntime` y `onnxruntime-qnn`, con el script `run_qnn_llm.py` incluido en el repositorio.
- Throughput medido: 522,14 tokens/s en prefill de 128 tokens (`pp128`) y 50,98 tokens/s en generación de 32 tokens (`tg32`).
- Temperatura medida durante la ejecución: 45,7 °C.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Plataforma objetivo |
|---|---|---|---|---|---|
| SmolLM2-135M-QC (este) | 135 M | 1024 | QNN context (W8A16 + UINT8 KV) | Apache-2.0 | NPU Hexagon (Qualcomm) |
| SmolLM2-135M (base) | 135 M | 2048 (según model card original) | safetensors | Apache-2.0 | CPU/GPU genérica |
| SmolLM2-360M | 360 M | 2048 (según model card original) | safetensors | Apache-2.0 | CPU/GPU genérica |

No se dispone de comparativas publicadas frente a otras cuantizaciones QNN de modelos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no hay capacidades multilingües documentadas.
- La ventana de contexto está limitada a 1024 tokens, inferior a la del modelo base original.
- Al ser un modelo de 135 millones de parámetros, la calidad de generación y el razonamiento son limitados en comparación con modelos de mayor tamaño; riesgo elevado de alucinación en tareas factuales complejas.
- La cuantización W8A16 y la caché KV en UINT8 pueden introducir degradación adicional respecto al modelo base en precisión.
- El artefacto está ligado a hardware Qualcomm Hexagon HTP v68; no es portable a GPU o CPU sin reconversión.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso NOTICE y las atribuciones correspondientes.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Qualcomm Incorporated; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm.
- No se documentan mecanismos de seguridad, filtrado de contenido ni alineación específicos en esta versión cuantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/SmolLM2-135M-QC
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Commit del modelo base referenciado: https://huggingface.co/HuggingFaceTB/SmolLM2-135M/tree/93efa2f097d58c2a74874c7e644dbc9b0cee75a2
- Repositorio de assets y herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (referenciado en la model card): BENCHMARKS.md dentro del repositorio de Hugging Face
- Aviso de licencia (referenciado en la model card): NOTICE dentro del repositorio de Hugging Face
