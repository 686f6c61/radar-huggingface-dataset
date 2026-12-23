# Xylolabs/medgemma-2-E4B-it-QC

## Resumen

medgemma-2-E4B-it-QC es una cuantización de google/medgemma-2-E4B-it publicada por Xylolabs, distribuida como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse en la NPU Hexagon de Qualcomm. El modelo base es un modelo de lenguaje orientado al dominio médico, y esta variante se ha convertido a ONNX Runtime con el backend onnxruntime-qnn para su despliegue en hardware Qualcomm.

La ficha técnica de la model card indica que se trata de un decodificador de texto de 42 capas cuantizado en W4A16 (pesos de 4 bits, activaciones de 16 bits) con PLE (per-layer embedding) en INT8 y una longitud de contexto de 1024 tokens. El repositorio ocupa 9,1 GB y se distribuye bajo la licencia Health AI Developer Foundations Terms of Use de Google, con restricciones de uso descritas en la sección 3.2 de dichos términos.

Su relevancia radica en que permite ejecutar un modelo médico en NPU de bajo consumo (el benchmark se ha medido en un QCS6490 DragonWing, un SoC de gama IoT/edge), con un consumo de memoria residente de 667 MB y temperaturas de 50,4 °C bajo carga. Es una alternativa para inferencia local en dispositivos edge con aceleración Hexagon, no para servidores GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decodificador de 42 capas (detalle de atención y capas no disponible en la información proporcionada) |
| Parámetros totales | no disponible (el nombre indica E4B, no se detalla el desglose) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1024 tokens (ctx_len=1024) |
| Tipos de cuantización | W4A16 (pesos 4 bits, activaciones 16 bits) con PLE en INT8 |
| Idiomas soportados | inglés (en) y coreano (ko) |
| Licencia | Health AI Developer Foundations (license: other), con restricciones de la sección 3.2 y Prohibited Use Policy |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (onnxruntime-qnn); no se indica safetensors ni GGUF |
| Librería | onnxruntime |
| Tamaño del repositorio | 9,1 GB |
| Modelo base | google/medgemma-2-E4B-it (commit 394ee9f08c07) |
| Hardware objetivo | NPU Qualcomm Hexagon (HTP v68 en el benchmark) |

## Arquitectura y entrenamiento

La información disponible describe el modelo como un decodificador de texto de 42 capas, cuantizado en W4A16 con PLE en INT8 y contexto de 1024 tokens. No se detallan en la información proporcionada el tipo de atención, el número de cabezas, la dimensión del modelo ni si emplea técnicas como atención lineal o decodificación especulativa. Tampoco se especifican los datos de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO).

La innovación técnica destacable de esta variante es la conversión a binarios de contexto QNN para la NPU Hexagon, lo que permite ejecutar el modelo con aceleración específica de hardware en SoC Qualcomm. La cuantización W4A16 reduce el peso de los pesos a 4 bits manteniendo las activaciones en 16 bits, y el PLE en INT8 reduce el coste de las capas de embedding. El benchmark publicado se ha medido en modo `burst` con `ctx_len=1024` sobre un QCS6490 DragonWing.

## Capacidades

- Generación de texto en inglés y coreano.
- Dominio médico: el modelo base está orientado a aplicaciones de salud, aunque la model card no enumera capacidades clínicas concretas.
- No se documenta soporte de tool calling ni function calling en la información proporcionada.
- No se documenta soporte de agentes ni razonamiento multi-paso en la información proporcionada.
- No se documenta modo de razonamiento (thinking) ni etiquetas think en la información proporcionada.
- No se documenta capacidad de visión, audio ni multimodalidad en la información proporcionada.
- Inferencia en NPU Qualcomm Hexagon mediante ONNX Runtime con el backend onnxruntime-qnn.

## Casos de uso

- Asistencia médica en dispositivos edge: el modelo puede ejecutarse en un SoC Qualcomm con NPU Hexagon (por ejemplo, QCS6490) para responder consultas médicas básicas en local, sin conexión a la nube, con 667 MB de RSS y 50,4 °C bajo carga según el benchmark publicado.
- Triaje o preguntas frecuentes en entornos clínicos con conectividad limitada: con 1024 tokens de contexto, es adecuado para interacciones cortas de una o pocas preguntas, como las del ejemplo de la model card sobre tipos de diabetes mellitus.
- Integración en dispositivos médicos portátiles o wearables con SoC Qualcomm: al estar empaquetado como binarios QNN, se puede desplegar en el mismo stack de inferencia que otros modelos QNN del dispositivo.
- Evaluación de modelos médicos en hardware de bajo consumo: el repositorio incluye benchmarks y un script de ejecución (`run_gemma4_qc.py`) que permite reproducir mediciones de `pp128` y `tg32` en NPU.
- Prototipado de asistentes clínicos en coreano o inglés: el modelo soporta ambos idiomas según la model card, lo que permite probar flujos bilingües en entornos de investigación.
- Investigación en cuantización y despliegue en NPU: la combinación W4A16 + INT8 PLE y los binarios de contexto QNN sirven como referencia para estudiar el impacto de la cuantización en modelos médicos sobre hardware Hexagon.

## Benchmarks y rendimiento

Los únicos datos publicados en la información proporcionada se han medido en un QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precisión | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + INT8 PLE | 2,72 GB / 2,08 GB | 71,83 | 3,35 | 667 MB / 50,4 °C |

No se han publicado en la información disponible resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K u otros) ni comparativas con modelos similares.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68 en el benchmark publicado); requiere el backend onnxruntime-qnn.
- VRAM/memoria: no aplica VRAM de GPU; el benchmark reporta 667 MB de RSS en el dispositivo QCS6490.
- Tamaño de binarios: 2,72 GB (AR=1) y 2,08 GB (AR=64) según la tabla de benchmarks.
- GPU recomendadas: no disponible; el modelo está empaquetado para NPU Qualcomm, no para GPU.
- ¿Cabe en GPU consumer? No es el formato de despliegue previsto; no se documenta.
- Opciones de despliegue: ONNX Runtime con onnxruntime-qnn, script `run_gemma4_qc.py` incluido en el repositorio; instalación vía `pip install onnxruntime onnxruntime-qnn numpy "tokenizers<1" huggingface-hub`.
- Latencia y throughput: 71,83 tokens/s en prefill de 128 tokens (`pp128`) y 3,35 tokens/s en generación de 32 tokens (`tg32`) en QCS6490 DragonWing.
- No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medgemma-2-E4B-it-QC (este) | no disponible (nombre E4B) | 1024 | Binarios QNN para NPU Hexagon | Health AI Developer Foundations | Hugging Face, 76 descargas |
| google/medgemma-2-E4B-it (base) | no disponible en la información | no disponible en la información | Pesos del modelo base (formato no especificado) | Health AI Developer Foundations | Hugging Face |
| Otras alternativas de modelos médicos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, insuficiente para documentos clínicos largos o conversaciones multi-turno extensas.
- Solo soporta inglés y coreano; no se documenta soporte de español.
- Licencia Health AI Developer Foundations con restricciones de uso en la sección 3.2 y Prohibited Use Policy; es obligatorio revisar los términos antes de cualquier uso comercial o redistribución.
- El modelo está orientado al dominio médico; no se documentan evaluaciones clínicas ni garantías de precisión diagnóstica.
- Riesgo de alucinación no cuantificado en la información proporcionada; en dominio médico debe tratarse como advertencia crítica.
- Formato específico para NPU Qualcomm Hexagon; no es directamente portable a GPU o CPU sin reconversión.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm.
- El modelo base fue modificado por Jiyong Youn (hletrd), Xylolabs Inc.; consultar el archivo NOTICE.
- No se documentan sesgos conocidos en la información proporcionada.
- El repositorio tiene 76 descargas y 0 likes en el momento de la consulta; ecosistema de uso muy reducido.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-QC
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it/tree/394ee9f08c07a240872abc64a7b63e0bb8cbc13b
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/medgemma-2-e4b-it-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
