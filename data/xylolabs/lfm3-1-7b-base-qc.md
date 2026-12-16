# Xylolabs/LFM3-1.7B-Base-QC

## Resumen

LFM3-1.7B-Base-QC es una compilación cuantizada del modelo LiquidAI/LFM3-1.7B-Base (commit `52affabf8b04`) publicada por Xylolabs en formato de binarios de contexto QNN para la NPU Hexagon de Qualcomm. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: pesos en W4A16 con caché KV en UINT8, empaquetados como binarios ejecutables con onnxruntime-qnn. El modelo base tiene 1.700 millones de parámetros y está orientado a generación de texto multilingüe (inglés, coreano y otros).

Su relevancia radica en que permite ejecutar un modelo de 1,7B en hardware de borde con NPU Qualcomm (por ejemplo, QCS6490 DragonWing con Hexagon HTP v68) con un consumo de memoria de aproximadamente 241 MB de RSS y una temperatura de 49,2 °C. Es un proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm, y hereda la licencia LFM Open License v1.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LiquidAI/LFM3-1.7B-Base; artefacto en formato ONNX/QNN) |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) + KV cache UINT8 |
| Idiomas soportados | Ingles, coreano, multilingue |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0, license: other) |
| Formato de pesos | Binarios QNN context (onnxruntime-qnn), no safetensors ni GGUF |
| Tamano del repo | 2.3 GB |
| Libreria | onnxruntime |
| Hardware objetivo | Qualcomm Hexagon NPU (QNN), probado en QCS6490 DragonWing (HTP v68) |

## Arquitectura y entrenamiento

La arquitectura del modelo base LFM3-1.7B-Base no se detalla en la informacion proporcionada; el artefacto publicado es una conversión cuantizada a binarios QNN para ejecución en NPU Hexagon. La cuantización aplicada es W4A16 (pesos de 4 bits con activaciones de 16 bits) y la caché KV se almacena en UINT8, con una longitud de contexto fijada en 1024 tokens. El tamaño de los binarios es de 1,01 GB para el modo `AR=1` (incluyendo cabeza de salida) y 747,4 MB para `AR=64`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineamiento. Tampoco se documentan innovaciones técnicas específicas del modelo base en la información disponible.

## Capacidades

- Generación de texto en inglés, coreano y otros idiomas (etiqueta `multilingual`).
- Ejecución en NPU Qualcomm Hexagon mediante onnxruntime-qnn, con binarios precompilados para el modo `burst`.
- Inferencia con contexto de 1024 tokens y caché KV cuantizada en UINT8.
- Soporte de dos modos de ejecución: `AR=1` (autoregresivo token a token, con cabeza de salida) y `AR=64` (procesamiento en bloques de 64 tokens).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Inferencia en dispositivos de borde con NPU Qualcomm: el modelo está empaquetado específicamente para Hexagon HTP v68 (QCS6490 DragonWing), lo que permite ejecutar generación de texto localmente con un consumo de memoria de ~241 MB de RSS y sin depender de la nube.
- Prototipado de asistentes embebidos: con 1,7B parámetros y contexto de 1024 tokens, es adecuado para tareas de generación de texto breve en dispositivos con recursos limitados (IoT, robótica, electrónica de consumo).
- Evaluación de pipelines onnxruntime-qnn: sirve como referencia práctica para medir throughput (`pp128` = 259,66 tokens/s, `tg32` = 11,56 tokens/s) y temperatura en hardware Qualcomm antes de desplegar modelos mayores.
- Generación de texto multilingüe en inglés y coreano en entornos sin conexión, aprovechando la etiqueta `multilingual` del modelo base.
- Benchmarking de cuantización W4A16 + KV UINT8: útil para comparar el impacto de la cuantización en calidad y latencia frente al modelo base en precisión completa.
- Integración en aplicaciones de línea de comandos o scripts mediante el script `run_lfm3_qc.py` incluido en el repositorio, para pruebas rápidas de prompts.

## Benchmarks y rendimiento

Resultados medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1.01 GB (AR=1 + head) / 747.4 MB (AR=64) | 259.66 | 11.56 | 241 MB / 49.2 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~241 MB de RSS en QCS6490 DragonWing durante la inferencia con los binarios QNN.
- GPU/NPU recomendadas: NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing); no se documenta soporte para GPU NVIDIA/AMD en este artefacto.
- No cabe en GPU consumer en el sentido habitual: el artefacto está compilado para onnxruntime-qnn y no para CUDA/ROCm.
- Opciones de despliegue: onnxruntime + onnxruntime-qnn (dependencias: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers`, `huggingface-hub`), con el script `run_lfm3_qc.py`.
- Latencia y throughput: `pp128` = 259,66 tokens/s (prefill de 128 tokens) y `tg32` = 11,56 tokens/s (generación de 32 tokens) en QCS6490 DragonWing.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la información proporcionada. Como referencia estructural, el modelo base LiquidAI/LFM3-1.7B-Base es el punto de comparación natural (mismo tamaño, 1,7B parámetros, licencia LFM Open License v1.0), pero no se han publicado métricas de calidad en esta ficha para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Xylolabs/LFM3-1.7B-Base-QC | 1.7B | 1024 | LFM Open License v1.0 | Binarios QNN |
| LiquidAI/LFM3-1.7B-Base | 1.7B | No disponible | LFM Open License v1.0 | No disponible |

## Limitaciones y advertencias

- El contexto está limitado a 1024 tokens en los binarios QNN publicados, lo que restringe tareas que requieran ventanas largas.
- La cuantización W4A16 y la caché KV en UINT8 pueden degradar la calidad de generación respecto al modelo base en precisión completa; no se han publicado métricas de calidad que cuantifiquen esta pérdida.
- El artefacto está compilado específicamente para NPU Qualcomm Hexagon (HTP v68); no es portable a GPU NVIDIA/AMD ni a CPU genérica sin reconversión.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Qualcomm Incorporated; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm.
- La licencia LFM Open License v1.0 puede imponer restricciones para uso comercial; es necesario revisar el archivo LICENSE y NOTICE del repositorio antes de desplegar en producción.
- Riesgo de alucinación inherente a modelos de 1,7B parámetros; no se documentan evaluaciones de sesgo ni de robustez.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no se recomienda su uso en pipelines que dependan de estas funciones sin validación previa.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-Base-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Repositorio de herramientas (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (incluido en el repositorio de Hugging Face)
- Licencia: LICENSE y NOTICE (incluidos en el repositorio de Hugging Face)
