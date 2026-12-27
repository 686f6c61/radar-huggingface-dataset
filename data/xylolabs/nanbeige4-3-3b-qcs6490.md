# Xylolabs/Nanbeige4.3-3B-QCS6490

## Resumen

Nanbeige4.3-3B-QCS6490 (también referido en la model card como Nanbeige4.3-3B-QC) es una conversión cuantizada del modelo Nanbeige/Nanbeige4.3-3B, publicada por Xylolabs, pensada para ejecutarse en la NPU Hexagon de los SoC Qualcomm de la serie QCS6490 (DragonWing, HTP v68). El paquete distribuye context binaries QNN en formato ONNX Runtime con el backend `onnxruntime-qnn`, no pesos estándar tipo safetensors o GGUF, e incluye un script de inferencia (`run_qnn_llm.py`) para lanzar generación de texto desde línea de comandos.

La conversión reutiliza un único conjunto de pesos de 22 capas en ambos bucles del modelo (44 capas efectivas) en precisión W4A16, con LM head en 8 bits y caché KV UINT8 limitada a 1024 tokens. El objetivo es habilitar inferencia local de un modelo de ~3B parámetros en hardware embebido de bajo consumo, un escenario hasta ahora reservado a modelos mucho más pequeños.

Es relevante ahora porque el repo (4,9 GB, actualizado el 24 de diciembre de 2026) demuestra un flujo completo de despliegue de LLM en NPU Qualcomm con métricas medidas: 58,38 tokens/s de prefill (`pp128`) y 2,84 tokens/s de generación (`tg32`) con 426 MB de RSS y 58,3 °C en una placa QCS6490 DragonWing. La licencia Apache-2.0 heredada del modelo base facilita el uso comercial, aunque las limitaciones de contexto (1024 tokens) y de hardware (solo NPU Qualcomm) acotan su aplicabilidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B); pesos reempaquetados como context binaries QNN para Hexagon HTP v68 |
| Parámetros totales | ~3B (según nombre del modelo base; el repositorio cuantizado ocupa 4,9 GB) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024` en la build QNN) |
| Tipos de cuantización | W4A16 con LM head en 8 bits y caché KV UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Context binaries QNN / ONNX Runtime QNN (tags: onnxruntime, onnx, qnn, onnxruntime-qnn); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio no incluye detalles del entrenamiento del modelo base Nanbeige4.3-3B más allá de la referencia al commit `2840e39d4ab7` de su repositorio original. La arquitectura sobre la que trabaja la conversión es un transformer de aproximadamente 3B parámetros. La innovación técnica de este repositorio es el empaquetado para NPU: reutiliza un mismo conjunto de pesos de 22 capas en ambos bucles (44 capas efectivas) y exporta dos binarios (`AR=1` y `AR=64`) de 2097 MB y 1598 MB respectivamente, ambos con decodificación autorregresiva en modo `burst` del Hexagon HTP v68.

Todo el flujo de inferencia se ejecuta con `onnxruntime` y el backend `onnxruntime-qnn`, por lo que no se necesita un runtime de GPU ni de CPU convencional. No se documenta en la model card si el modelo base se entrenó con RLHF, DPO o datos sintéticos, ni el número de tokens de entrenamiento.

## Capacidades

- Generación de texto en inglés, chino y coreano.
- Conversación multirronda dentro del límite de 1024 tokens de contexto.
- Razonamiento básico y cálculo aritmético sencillo (el quickstart usa "What is 23 * 17?" como ejemplo).
- Inferencia local en NPU Hexagon sin GPU dedicada.
- Ejecución mediante script Python (`run_qnn_llm.py`) con dependencias mínimas: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1` y `huggingface-hub`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio, ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Asistente conversacional embebido en equipos industriales o IoT con SoC QCS6490: el modelo corre en la NPU Hexagon con 426 MB de RSS, dejando el resto de recursos para la aplicación principal y manteniendo la conversación dentro de los 1024 tokens de contexto.
- Generación y resumen de texto en castellano no soportado; los casos realistas se limitan a inglés, chino y coreano, por ejemplo resúmenes de log o mensajes cortos en inglés generados localmente en dispositivos DragonWing.
- Cálculo y respuestas rápidas en campo sin conectividad: el ejemplo del quickstart (23 × 17) ilustra un uso de asistente offline para operarios, donde no se requiere precisión conversacional larga sino respuestas puntuales.
- Prototipado de despliegues NPU: desarrolladores que quieran validar pipelines ONNX Runtime QNN antes de portar modelos propios pueden usar este repo y el run guide del Model Zoo como referencia funcional.
- Evaluación de rendimiento en hardware objetivo: el repositorio incluye BENCHMARKS.md y enlaces a `XylolabsInc/npu-benchmarks`, útil para comparar `pp128`/`tg32` frente a otras builds QNN antes de decidir un despliegue.
- Integración en aplicaciones móviles o embebidas que requieran generación de texto sin GPU y con licencia permisiva Apache-2.0, siempre que el idioma de trabajo esté entre inglés, chino y coreano y las interacciones no superen 1024 tokens.
- Automatización de flujos de código con agentes que lancen el quickstart (`hf download` + `run_qnn_llm.py`) para desplegar el modelo en un dispositivo QCS6490 de forma reproducible.

## Benchmarks y rendimiento

Datos medidos por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precisión | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 2097 MB / 1598 MB | 58,38 | 2,84 | 426 MB / 58,3 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento corresponden a las métricas de inferencia anteriores.

## Requisitos de hardware

- La build está compilada específicamente para la NPU Hexagon HTP v68 de Qualcomm, tal y como indican los tags (`qualcomm`, `hexagon`, `qnn`) y el identificador QCS6490 del nombre del repositorio.
- Tamaño de los binarios: 2097 MB (`AR=1`) y 1598 MB (`AR=64`); el repo completo ocupa 4,9 GB.
- Consumo de memoria RAM durante la inferencia: 426 MB de RSS medidos en dispositivo.
- Temperatura medida en la placa: 58,3 °C.
- No cabe en GPU consumer convencional ni en CPU con estos binarios, ya que los context binaries QNN están ligados a la NPU Qualcomm; para ejecutar el modelo base Nanbeige4.3-3B en GPU o CPU habría que usar los pesos originales del repositorio `Nanbeige/Nanbeige4.3-3B`, cuyos requisitos no aparecen en la información disponible.
- Despliegue: exclusivamente con `onnxruntime` + `onnxruntime-qnn`; no se han publicado builds para vLLM, llama.cpp, Ollama o TGI.
- Throughput medido: 58,38 tokens/s en prefill (`pp128`) y 2,84 tokens/s en generación (`tg32`). No se documenta latencia por token ni de extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Nanbeige4.3-3B-QCS6490 | ~3B | 1024 | W4A16, LM head W8, KV UINT8 | NPU Hexagon (QCS6490, HTP v68) | Apache-2.0 | Hugging Face, 364 descargas |
| Nanbeige/Nanbeige4.3-3B | ~3B | no disponible en esta información | Precisión original no disponible | General (GPU/CPU) | Apache-2.0 | Hugging Face, modelo base |
| Otras builds QNN de la comunidad | no disponible | no disponible | no disponible | no disponible | no disponible | No se han encontrado referencias concretas en la información |

No se dispone de datos comparativos de calidad (benchmarks) entre el modelo cuantizado y otras alternativas; la diferencia principal frente al modelo base es que la versión QCS6490 es una build específica de la NPU Hexagon y no un repositorio de pesos reutilizable.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, lo que descarta aplicaciones de documentos largos, agentes con memoria extensa o conversaciones prolongadas.
- Compatible únicamente con NPU Qualcomm Hexagon HTP v68 (QCS6490); no se garantiza que los context binaries funcionen en otros SoC o versiones de HTP.
- Idiomas soportados solo en inglés, chino y coreano; no hay soporte declarado para castellano, lo que puede provocar respuestas degradadas o incorrectas si se usa en español.
- Cuantización W4A16 y KV UINT8 pueden introducir pérdida de precisión y erosionar capacidades de razonamiento, código o matemáticas frente al modelo base.
- No se han publicado benchmarks de calidad ni evaluación de alucinación; no hay evidencia de robustez en producción.
- Reutilización de 22 capas en dos bucles (44 capas efectivas): este patrón puede afectar a la calidad respecto al modelo original, aunque el autor no documenta la magnitud del impacto.
- Licencia Apache-2.0: permite uso comercial, pero el código QNN de Qualcomm y las marcas DragonWing y Hexagon tienen sus propios términos, y el repositorio advierte de que no está afiliado ni respaldado por Qualcomm.
- Disponibilidad baja (364 descargas, 0 likes) y autoría comunitaria (Xylolabs): sin garantía de mantenimiento ni soporte.
- La precisión reportada en la tabla de benchmarks no detalla el contexto exacto del prompt ni la varianza de las mediciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-QCS6490
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de la toolchain: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks incluido en el repo: `BENCHMARKS.md` (dentro del repositorio de Hugging Face)
- Licencia y NOTICE: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-QCS6490/blob/main/LICENSE y https://huggingface.co/Xylolabs/Nanbeige4.3-3B-QCS6490/blob/main/NOTICE
