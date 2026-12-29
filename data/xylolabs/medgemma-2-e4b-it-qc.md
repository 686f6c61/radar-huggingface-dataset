# Xylolabs/medgemma-2-E4B-it-QC

## Resumen
medgemma-2-E4B-it-QC es una cuantización del modelo médico google/medgemma-2-E4B-it, empaquetada por Xylolabs Inc. en forma de binarios de contexto QNN de ONNX Runtime para ejecutarse sobre la NPU Qualcomm Hexagon. El objetivo es desplegar un modelo médico de tamaño medio en dispositivos de borde con aceleración NPU específica de Qualcomm, en lugar de depender de GPU o servidores en la nube. El repositorio incluye un decoder de texto de 42 capas en precisión W4A16 con embeddings posicionales (PLE) en INT8, y una longitud de contexto de 1024 tokens. La relevancia residencial en la disponibilidad de un modelo médico (con licencia de Health AI Developer Foundations) optimizado para hardware de Qualcomm de bajo consumo, lo que permite inferencia local en dispositivos de borde para aplicaciones sanitarias. Los pesos están en formato ONNX/QNN, con un tamaño de repositorio de 9,1 GB y descargas moderadas (170 en la fecha de la ficha).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 42 capas (base medgemma-2-E4B-it); cuantizada para NPU Hexagon |
| Parametros totales | No disponible (el modelo base se denomina E4B; no se detalla recuento exacto en la información proporcionada) |
| Parametros activos | No disponible (no se indica explícitamente si es MoE en la información disponible) |
| Longitud de contexto | 1024 tokens (ctx_len=1024) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) + INT8 para PLE |
| Idiomas soportados | en, ko |
| Licencia | health-ai-developer-foundations (Health AI Developer Foundations Terms of Use) |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn); no safetensors/GGUF |
| Libreria | onnxruntime |
| Tamano del repo | 9.1 GB |
| Backend / hardware objetivo | Qualcomm Hexagon NPU (QNN), HTP v68 en pruebas |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
El modelo es una cuantización de google/medgemma-2-E4B-it realizada por Xylolabs, que genera binarios de contexto QNN para la NPU Hexagon de Qualcomm mediante ONNX Runtime (onnxruntime-qnn). El decoder de texto tiene 42 capas y se ha cuantizado a W4A16 (pesos de 4 bits y activaciones de 16 bits), con los embeddings posicionales PLE en INT8. La longitud de contexto se fija en 1024 tokens en esta distribución. No se detalla en la información proporcionada el número de tokens de entrenamiento del modelo base, la composición del dataset, ni si hubo fases de RLHF o DPO; estos datos corresponden a la ficha original de google/medgemma-2-E4B-it, no incluida en la información disponible. La innovación destacada de esta distribución es el empaquetado específico para NPU Hexagon, con scripts de ejecución (run_gemma4_qc.py, qnn_multipd.py) y binarios divididos (2,72 GB / 2,08 GB según AR=1 / AR=64).

## Capacidades
- Generación de texto en inglés y coreano, orientada a dominio médico (preguntas y respuestas clínicas, explicación de conceptos de salud).
- Razonamiento y respuesta a preguntas de conocimiento médico (el ejemplo de la model card es "What are the two main types of diabetes mellitus?").
- Capacidad multilingüe limitada a inglés y coreano según los metadatos de idioma.
- Ejecución local en dispositivo de borde con NPU Qualcomm Hexagon (QNN), sin necesidad de GPU dedicada.
- Modo de generación auto-regresiva con soporte para ventana de contexto de 1024 tokens.
- No se documenta en la información disponible soporte explícito de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso
- Asistente clínico en dispositivos de borde: el modelo puede responder preguntas médicas frecuentes en un dispositivo con NPU Hexagon (por ejemplo, una tableta o equipo portátil Qualcomm) con 1024 tokens de contexto, suficiente para consultas de una sola ronda o conversaciones cortas.
- Educación sanitaria multilingüe (inglés/coreano): útil para aplicaciones de divulgación médica dirigidas a pacientes coreanos o angloparlantes en entornos con conectividad limitada.
- Triage inicial en entornos rurales o sin nube: al ejecutarse localmente en NPU, permite clasificar síntomas o responder preguntas de orientación sin enviar datos clínicos a servidores externos.
- Prototipado de investigación en IA médica sobre hardware Qualcomm: el paquete incluye scripts de ejecución y benchmarks (qnn_multipd.py, run_gemma4_qc.py) para evaluar latencia y throughput en placas como QCS6490 DragonWing.
- Integración en aplicaciones de wearables o dispositivos médicos portátiles: el consumo medido (RSS de 667 MB y temperatura de 50,4 °C en la prueba) lo hace apto para equipos con presupuesto térmico y de memoria ajustado.
- Evaluación comparativa de cuantización W4A16 en NPU: el repositorio y el proyecto npu-benchmarks permiten reproducir experimentos de precisión y rendimiento (pp128: 71,83 tokens/s; tg32: 3,35 tokens/s en QCS6490) para validar despliegues antes de producción.

## Benchmarks y rendimiento
Se han publicado mediciones de rendimiento (no de calidad de modelo) en la información proporcionada. Se muestran a continuación; no se incluyen resultados de benchmarks de precisión como MMLU, HumanEval o GSM8K porque no están disponibles en la información proporcionada.

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing (Hexagon HTP v68, burst mode, ctx_len=1024) | W4A16 + INT8 PLE | 2,72 GB / 2,08 GB | 71,83 | 3,35 | 667 MB / 50,4 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: el binario ocupa 2,72 GB (AR=1) o 2,08 GB (AR=64); el RSS medido es de 667 MB en QCS6490 DragonWing.
- GPU/NPU recomendadas: NPU Qualcomm Hexagon con soporte QNN (HTP v68 probado en QCS6490 DragonWing). No se documenta ejecución en GPU NVIDIA ni AMD.
- ¿Cabe en GPU de consumo? No aplica: esta distribución está pensada para NPU Hexagon; no se indica compatibilidad con GPU de consumo en la información disponible.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn, script run_gemma4_qc.py y qnn_multipd.py incluidos en el repositorio; el Model Zoo run guide de Xylolabs describe el procedimiento.
- Latencia y throughput estimados: pp128 = 71,83 tokens/s y tg32 = 3,35 tokens/s en QCS6490 DragonWing con ctx_len=1024; consumo de memoria de 667 MB y temperatura de 50,4 °C.
- Requisitos de software: Python con onnxruntime, onnxruntime-qnn, numpy, tokenizers<1 y huggingface-hub.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato / backend | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/medgemma-2-E4B-it-QC | No disponible (base E4B) | 1024 | ONNX/QNN para NPU Hexagon | health-ai-developer-foundations | Hugging Face (170 descargas) |
| google/medgemma-2-E4B-it | No disponible (base E4B) | No disponible en esta ficha | Pesos originales (no especificado aquí) | health-ai-developer-foundations | Hugging Face |
| Otras cuantizaciones W4A16 de medgemma-2-E4B-it | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

La información disponible no incluye otras alternativas directas comparables con datos suficientes; no se puede establecer una comparativa de rendimiento con modelos similares más allá del modelo base.

## Limitaciones y advertencias
- Contexto limitado a 1024 tokens, insuficiente para documentos médicos extensos o conversaciones largas.
- Idiomas soportados solo inglés y coreano; no hay evidencia de soporte para español u otros idiomas.
- Licencia Health AI Developer Foundations: las restricciones de la Sección 3.2 de los términos y la Prohibited Use Policy aplican a todos los usuarios y redistribuidores; debe revisarse antes de uso comercial o clínico.
- Riesgo de alucinación inherente a un modelo de lenguaje médico de tamaño medio: no debe usarse como sustituto de diagnóstico o consejo clínico profesional sin supervisión.
- Ejecución restringida a hardware Qualcomm Hexagon con QNN; no es un paquete portable a otras arquitecturas sin reconversión.
- Los scripts run_gemma4_qc.py y qnn_multipd.py se actualizaron el 2026-12-29: las versiones antiguas podían colgar la placa si la NPU rechazaba un archivo de pesos; usar las versiones actuales.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- El tamaño del repositorio (9,1 GB) implica un coste de descarga y almacenamiento considerable para un dispositivo de borde.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-QC
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it/tree/394ee9f08c07a240872abc64a7b63e0bb8cbc13b
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/medgemma-2-e4b-it-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Términos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- BENCHMARKS.md (referenciado en la model card, dentro del repositorio HF)
- PROHIBITED_USE_POLICY.md (referenciado en la model card, dentro del repositorio HF)
- NOTICE (referenciado en la model card, dentro del repositorio HF)
