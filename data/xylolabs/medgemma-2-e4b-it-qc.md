# Xylolabs/medgemma-2-E4B-it-QC

## Resumen

medgemma-2-E4B-it-QC es una cuantizacion especifica para hardware Qualcomm del modelo medico google/medgemma-2-E4B-it, publicada por Xylolabs el 17 de diciembre de 2026. Se distribuye como binarios de contexto QNN (Qualcomm Hexagon Neural Network) y se ejecuta mediante ONNX Runtime con el execution provider QNN, pensados para acelerar la inferencia sobre NPUs Hexagon integradas en plataformas Snapdragon/Dragonwing. El resultado son ficheros de pesos W4A16 (4 bits los pesos, 16 bits las activaciones) con embeddings de posicion (PLE) en INT8, un decoder de texto de 42 capas y una longitud de contexto reducida a 1024 tokens.

El modelo resuelve el problema de desplegar un modelo medico en dispositivos con NPU Qualcomm de recursos limitados: en una placa QCS6490 DragonWing (HTP v68) ocupa unos 2,1-2,7 GB segun el binario y consume unos 682 MB de RSS, con 82,84 tokens/s en prefill (pp128) y 3,92 tokens/s en generacion (tg32). Es relevante porque el ecosistema de modelos medicos abiertos cada vez se orienta a inferencia en el borde (edge), y esta ficha ofrece una via concreta, con scripts y binarios listos, para ejecutar un modelo de la familia MedGemma en NPU en lugar de GPU.

Es una cuantizacion derivada, no un modelo entrenado desde cero: hereda arquitectura, capacidades y limitaciones del base google/medgemma-2-E4B-it, y anade restricciones propias de la compilacion QNN (contexto fijado en 1024, formatos de peso propietarios y dependencia de la version de fastrpc/QNN). Su licencia es la Health AI Developer Foundations Terms of Use, con restricciones de uso adicionales en la seccion 3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma, base medgemma-2-E4B-it), 42 capas de decoder de texto; compilado a QNN para Hexagon NPU |
| Parametros totales | No disponible de forma explicita; el nombre del modelo base indica una variante E4B (efectiva ~4B, no confirmado en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | 1024 tokens (ctx_len fijado en la compilacion QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) + PLE en INT8 |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Health AI Developer Foundations Terms of Use (licencia "other"), con Prohibited Use Policy |
| Formato de pesos | Binarios de contexto QNN para Hexagon NPU, consumidos via onnxruntime-qnn; tamano del repo 9,1 GB |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base; solo la cuantizacion. Se sabe que medgemma-2-E4B-it-QC es una cuantizacion de google/medgemma-2-E4B-it (commit 394ee9f08c07), con un decoder de texto de 42 capas compilado como binarios de contexto QNN para la NPU Hexagon. La cuantizacion aplicada es W4A16 con PLE (positional language embeddings) en INT8, y los binarios son de dos tipos: AR=1 (autoregresivo paso a paso, 2,72 GB) y AR=64 (bloque de 64 tokens, 2,08 GB).

No hay informacion en la ficha sobre corpus de entrenamiento, numero de tokens, datos medicos empleados, ni si el base uso RLHF o DPO. Tampoco se detalla el metodo de cuantizacion exacto (por ejemplo GPTQ, AWQ o cuantizacion propia de Xylolabs), aunque el repositorio de utilidades se llama tensix-bfp-gptq, lo que sugiere una variante de GPTQ. La innovacion practica de esta version es el empaquetado para NPU: permite ejecutar el modelo con QNN HTP en modo "burst" y con longitud de contexto fijada a 1024, a cambio de reducir el contexto respecto al modelo base.

## Capacidades

- Generacion de texto en ingles y coreano.
- Razonamiento y respuesta a preguntas de caracter general, con orientacion al dominio medico heredada del modelo base.
- Soporte de inferencia en modo autoregresivo (AR=1) y por bloques (AR=64) sobre NPU Hexagon.
- Ejecucion local en dispositivos con NPU Qualcomm mediante ONNX Runtime QNN.
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- **Asistente clinico en el borde en dispositivos medicos portatiles**: ejecucion local del modelo en una placa QCS6490 para responder preguntas frecuentes del paciente o del personal sin depender de la nube, aprovechando que los binarios caben en unos 2,1-2,7 GB y el uso de memoria es de unos 682 MB.
- **Triaje inicial en entornos con conectividad limitada**: generacion de resumenes y preguntas de aclaracion sobre sintomas en ingles o coreano, con contexto util de hasta 1024 tokens para historiales breves.
- **Punto de atencion en clinicas y farmacias**: integracion via ONNX Runtime QNN en sistemas empotrados que ya usan chips Snapdragon; el modelo puede atender consultas informativas con baja latencia de prefill (82,84 tokens/s) y generacion aceptable para respuestas cortas (3,92 tokens/s).
- **Prototipado de aplicaciones medicas con requisitos de privacidad**: al ejecutarse localmente, los datos de paciente no salen del dispositivo, lo que simplifica el cumplimiento en despliegues donde no se permite envio a servicios externos.
- **Benchmarking y validacion de despliegues en NPU**: el repositorio incluye scripts (`run_gemma4_qc.py`, `qnn_multipd.py`) y el proyecto npu-benchmarks permite medir throughput y latencia en hardware Qualcomm antes de integrar el modelo en producto.
- **Evaluacion de modelos medicos en investigacion**: util como punto de comparacion entre cuantizaciones en NPU frente a ejecuciones en GPU para estudios de eficiencia energetica y coste por token.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing con Hexagon HTP v68, modo `burst` y `ctx_len=1024`:

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + INT8 PLE | 2,72 GB / 2,08 GB | 82,84 | 3,92 | 682 MB / 46,9 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La tabla interna BENCHMARKS.md del repo puede contener desgloses adicionales, pero no se ha incluido en los datos proporcionados.

## Requisitos de hardware

- **VRAM/memoria**: no aplica VRAM; se ejecuta sobre NPU Hexagon con aproximadamente 682 MB de RSS en el hardware medido. Los binarios ocupan 2,72 GB (AR=1) y 2,08 GB (AR=64), por lo que se necesita almacenamiento para ambos casos, mas el tamano del repo (9,1 GB).
- **GPU recomendadas**: ninguna; el modelo esta compilado para NPU Qualcomm Hexagon (HTP v68 en la medicion). No es ejecutable sobre GPUs NVIDIA o AMD en este formato.
- **Consumer GPU**: no. Requiere una plataforma con NPU Hexagon compatible (por ejemplo, QCS6490 DragonWing) y la version adecuada de fastrpc/QNN (se menciona fastrpc 1.0.7 con `sudo apt install fastrpc-dev`).
- **Opciones de despliegue**: ONNX Runtime con `onnxruntime-qnn`; scripts incluidos en el repo (`run_gemma4_qc.py`, `qnn_multipd.py`); guia en el Model Zoo de Xylolabs. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son compatibles con este formato.
- **Latencia y throughput**: 82,84 tokens/s en pp128 y 3,92 tokens/s en tg32 sobre QCS6490 con contexto de 1024, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/plataforma | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| Xylolabs/medgemma-2-E4B-it-QC | No disponible (base E4B) | 1024 | QNN / Hexagon NPU | Health AI Developer Foundations ToU | 82,84 pp128 y 3,92 tg32 en QCS6490 |
| google/medgemma-2-E4B-it (base) | No disponible | No disponible | Safetensors, inferencia general (GPU/CPU) | Health AI Developer Foundations ToU | No disponible en la informacion |
| Cuantizaciones GGUF de la familia MedGemma | No disponible | Segun configuracion | GGUF, llama.cpp | Segun el repositorio | No disponible en la informacion |
| Modelos medicos abiertos comparables (p. ej. otros MedGemma o BioMistral) | No disponible | No disponible | Varios | Varias | No disponible en la informacion |

No se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada; la comparativa se limita a formato, plataforma y licencia.

## Limitaciones y advertencias

- **Contexto reducido**: la compilacion QNN fija `ctx_len=1024`, muy por debajo de los contextos habituales en modelos de la familia Gemma; las conversaciones o documentos largos se truncan o fallan.
- **Plataforma cerrada**: solo funciona en NPU Hexagon compatible; no hay version para GPU ni CPU en este repositorio.
- **Riesgo de alucinacion**: al ser un modelo de dominio medico, las respuestas pueden ser incorrectas o inventadas; la model card no documenta evaluaciones de seguridad clinica para esta cuantizacion.
- **Sesgos**: no se documentan analisis de sesgo; hereda los del modelo base google/medgemma-2-E4B-it, no detallados en la informacion disponible.
- **Idiomas**: solo ingles y coreano; sin garantia de calidad en castellano.
- **Licencia restrictiva**: Health AI Developer Foundations Terms of Use con Prohibited Use Policy en la seccion 3.2, aplicable a cualquier uso o redistribucion; es necesario revisar las condiciones antes de uso comercial.
- **Dependencias fragiles**: version de fastrpc (se menciona 1.0.7) y `tokenizers<1`; cambios en el entorno QNN pueden provocar errores al cargar los pesos (el changelog del 29-12-2026 documenta un fallo de carga de pesos).
- **Proyecto comunitario**: no afiliado ni respaldado por Qualcomm; las marcas Dragonwing y Hexagon son de Qualcomm Incorporated.
- **Descargas muy bajas**: 360 descargas y 0 "likes" en el momento de la ficha; ecosistema y soporte limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-QC
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/medgemma-2-e4b-it-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de utilidades (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
