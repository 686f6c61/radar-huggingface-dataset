# Xylolabs/Qwen3-14B-QC

## Resumen

Qwen3-14B-QC es una cuantización del modelo Qwen3-14B de Alibaba Qwen, publicada por Xylolabs y empaquetada como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse sobre la NPU Hexagon de Qualcomm. No es un modelo nuevo: es una conversión orientada a despliegue en hardware edge con acelerador Hexagon HTP, usando cuantización W4A16 (pesos de 4 bits, activaciones de 16 bits) y caché KV en UINT8.

El modelo base es un decoder GQA de 40 capas y 14.800 millones de parámetros, con ventana de contexto configurada a 1024 tokens en esta conversión. El repositorio ocupa 16,3 GB e incluye los binarios QNN y un script de inferencia (`run_qnn_llm.py`) que se ejecuta con `onnxruntime-qnn`.

Su relevancia radica en que permite ejecutar un modelo de 14B en una NPU de bajo consumo (plataforma QCS6490 DragonWing) con un consumo de memoria RSS de 256 MB y temperaturas de 52 °C, algo poco habitual en modelos de este tamaño. La licencia Apache-2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder GQA, 40 capas (modelo base Qwen3-14B) |
| Parametros totales | 14.800 millones (14.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (configurada en esta conversión QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), caché KV UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (Qualcomm), con soporte onnxruntime-qnn |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-14B: un transformer decoder con Grouped Query Attention (GQA) de 40 capas y 14.800 millones de parámetros. Xylolabs no ha entrenado el modelo; ha realizado una conversión y cuantización para el backend QNN de Qualcomm, con cuantización W4A16 y caché KV en UINT8, y una configuración de contexto de 1024 tokens con esquema Multi-PD (6-PD).

No se dispone de información sobre los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que la model card se centra exclusivamente en el proceso de cuantización y despliegue. La innovación técnica destacable de esta publicación es el empaquetado en binarios QNN optimizados para Hexagon HTP v68 y el modo `burst`, que permite ejecutar el modelo en NPU con un consumo de memoria muy reducido.

## Capacidades

- Generación de texto en inglés, chino y coreano.
- Razonamiento y resolución de problemas de propósito general (heredadas del modelo base Qwen3-14B).
- Generación de código y matemáticas (capacidades del modelo base, no verificadas específicamente en esta conversión).
- Ejecución en NPU Qualcomm Hexagon mediante `onnxruntime-qnn`.
- Modo de contexto corto (1024 tokens) adecuado para tareas puntuales, no para conversaciones largas.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido en esta conversión.
- No se documenta soporte multilingüe más allá de los tres idiomas indicados.

## Casos de uso

- Asistente de texto en dispositivos edge con NPU Qualcomm: el modelo puede ejecutarse en plataformas como QCS6490 DragonWing con 256 MB de RSS, lo que lo hace adecuado para dispositivos con memoria limitada y requisitos térmicos estrictos (52 °C medidos).
- Clasificación y resumen de textos cortos en inglés, chino o coreano: con 1024 tokens de contexto, es viable para resúmenes de documentos breves o extracción de información en flujos de procesamiento por lotes.
- Generación de respuestas en asistentes de voz o interfaces embebidas: la baja huella de memoria permite integrarlo en sistemas con NPU dedicada sin depender de la nube.
- Prototipado de aplicaciones on-device con `onnxruntime-qnn`: el script `run_qnn_llm.py` facilita pruebas rápidas de inferencia en hardware Qualcomm.
- Evaluación de cuantización W4A16 en producción: útil para investigadores que comparan calidad y latencia de modelos cuantizados en NPU frente a GPU.
- Despliegue en entornos con restricciones de conectividad: al ejecutarse localmente en NPU, no requiere acceso a servicios externos, lo que resulta adecuado para escenarios de privacidad o redes aisladas.
- Generación de código en herramientas locales de desarrollo: aunque no se documenta tool calling, el modelo base Qwen3-14B tiene capacidades de código que podrían aprovecharse en autocompletado o generación de fragmentos.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 7.73 GB / 6.97 GB | 33.51 | 1.41 | 256 MB / 52.0 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Solo se reportan métricas de rendimiento de inferencia en el hardware indicado.

## Requisitos de hardware

- VRAM/RAM estimada: 256 MB de RSS en QCS6490 DragonWing según la medición publicada; el repositorio completo ocupa 16,3 GB en disco.
- GPU recomendadas: no aplica; el modelo está orientado a NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing).
- Cabe en consumer GPU: no disponible; no se documenta ejecución en GPU convencional, solo en NPU Qualcomm.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` con el script `run_qnn_llm.py` incluido en el repositorio.
- Latencia y throughput: 33,51 tokens/s en prefill (pp128) y 1,41 tokens/s en generación (tg32) en QCS6490 DragonWing con `ctx_len=1024`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-14B-QC | 14.8B | 1024 | Binarios QNN | Apache-2.0 | NPU Qualcomm Hexagon |
| Qwen/Qwen3-14B (base) | 14.8B | no disponible en esta ficha | safetensors (original) | Apache-2.0 | GPU/CPU |
| Otras cuantizaciones de Qwen3-14B (p. ej. GGUF) | 14.8B | variable | GGUF | Apache-2.0 | CPU/GPU |

La comparativa se limita al modelo base y a cuantizaciones genéricas, ya que no se dispone de información sobre otras conversiones QNN equivalentes de Qwen3-14B. La diferencia clave de esta versión es el empaquetado específico para NPU Qualcomm y la reducción de contexto a 1024 tokens.

## Limitaciones y advertencias

- Contexto muy limitado (1024 tokens) en comparación con el modelo base, lo que restringe conversaciones multi-turno y documentos largos.
- Solo se declaran tres idiomas (en, zh, ko); no hay soporte documentado de español ni de otros idiomas.
- La cuantización W4A16 y la caché KV en UINT8 pueden degradar la calidad respecto al modelo base en tareas sensibles a precisión.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso en esta conversión.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de calidad específicas para esta cuantización.
- Dependencia de hardware Qualcomm Hexagon; no es ejecutable en GPU o CPU convencionales según la documentación.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm Incorporated.
- Licencia Apache-2.0 heredada del modelo base; se recomienda revisar el archivo NOTICE para condiciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-14B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Repositorio de referencia de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de benchmarks: BENCHMARKS.md (referenciado en la model card, sin URL directa disponible)
- Licencia: LICENSE (referenciado en la model card)
- Aviso legal: NOTICE (referenciado en la model card)
