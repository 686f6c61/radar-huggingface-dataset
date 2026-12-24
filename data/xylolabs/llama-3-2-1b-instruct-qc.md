# Xylolabs/Llama-3.2-1B-Instruct-QC

## Resumen

Llama-3.2-1B-Instruct-QC es una version cuantizada del modelo instructivo Llama-3.2-1B-Instruct de Meta, publicada por Xylolabs como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse en la NPU Hexagon de Qualcomm. No es un modelo nuevo: los pesos derivan del checkpoint oficial de Llama-3.2-1B-Instruct (revision `9213176726f5`) y se han convertido a un formato denso de cuantizacion W4A16, con cabeza LM de 8 bits y cache KV de 8 bits, limitado a una longitud de contexto de 1024 tokens.

El modelo esta pensado para despliegue en el borde (edge), concretamente sobre hardware Qualcomm QCS6490 DragonWing con Hexagon HTP v68, y se ejecuta mediante `onnxruntime-qnn`. Su relevancia radica en que permite llevar un LLM de 1.100 millones de parametros a un SoC de bajo consumo con un RSS en torno a 228 MB y una temperatura de 47,3 °C, lo que habilita asistentes conversacionales locales sin depender de la nube.

Al estar construido sobre Llama 3.2, hereda el soporte multilingue de ocho idiomas (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) y la licencia Llama 3.2 Community License, que impone restricciones para usos comerciales de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.240 millones (1.0B segun nomenclatura oficial de Llama 3.2 1B; cifra exacta no disponible en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (limite impuesto por el binario QNN; `ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 con cabeza LM en 8 bits y cache KV en 8 bits (UINT8) |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol, tailandes (8) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (`onnxruntime-qnn`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente, Llama-3.2-1B-Instruct, es un transformer decoder-only con normalizacion RMSNorm, atencion de tipo grouped-query y activacion SwiGLU, entrenado por Meta sobre un corpus multilingue y afinado por instrucciones. La version QC no incluye informacion sobre el proceso de entrenamiento original en la model card; unicamente se documenta el proceso de cuantizacion y empaquetado.

La innovacion tecnica de esta ficha no reside en el entrenamiento sino en el despliegue: los pesos se han cuantizado a W4A16 (pesos de 4 bits y activaciones de 16 bits), con la cabeza LM a 8 bits y la cache KV a 8 bits, y se han compilado como binarios de contexto QNN para la NPU Hexagon. El repositorio ocupa 1,8 GB e incluye scripts de ejecucion (`run_qnn_llm.py`) junto con el manifiesto de dependencias (`onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1`, `huggingface-hub`). El modelo base se identifica por el hash `9213176726f5` del repositorio de Meta.

## Capacidades

- Generacion de texto y conversacion instructiva en ocho idiomas.
- Razonamiento y respuesta a preguntas sencillas en formato chat.
- Generacion de codigo basica y tareas de estilo instruction-following, heredadas de Llama-3.2-1B-Instruct.
- Soporte multilingue limitado a los ocho idiomas declarados.
- Ejecucion local en NPU Hexagon sin necesidad de conexion a red.
- Inferencia de baja latencia en el borde (edge) con dos modos de ejecucion autoregrestiva: `AR=1` (decodificacion token a token) y `AR=64` (decodificacion especulativa por bloques), segun se documenta en los benchmarks.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la model card.

## Casos de uso

- Asistentes conversacionales en dispositivos moviles o SoC de borde: el modelo se ejecuta sobre la NPU Hexagon de un QCS6490 con un uso de memoria de aproximadamente 228 MB y consumo termico contenido (47,3 °C), lo que lo hace apto para integrarlo en un asistente local sin enviar datos a la nube.
- Automatizacion de tareas por lotes en hardware Qualcomm: util como procesador de texto para clasificacion, extraccion de entidades o resumenes breves en sistemas embebidos que ya integran la NPU, mediante `onnxruntime-qnn`.
- Generacion de texto en entornos con conectividad limitada: al caber en un SoC de bajo perfil, permite atender peticiones de chat y respuestas instruccionales en campo, vehiculos o equipos industriales sin acceso continuo a internet.
- Prototipado rapido de aplicaciones de IA local: el repositorio incluye `run_qnn_llm.py` y dependencias minimas, de modo que un desarrollador puede clonar el modelo y ejecutar `python3 llama-3.2-1b-qc/run_qnn_llm.py --prompt "..."` para evaluar el comportamiento en su propio hardware.
- Evaluacion de pipelines QNN/ONNX Runtime: util como caso de prueba para validar entornos `onnxruntime-qnn` y medir rendimiento en el dispositivo con los benchmarks publicados (`pp128` = 294,65 tokens/s, `tg32` = 14,52 tokens/s).
- Procesamiento de texto en aplicaciones de bajo consumo: tareas de generacion moderada donde prima la eficiencia energetica y el coste por inferencia frente a la capacidad conversacional de modelos mayores.

## Benchmarks y rendimiento

Medidas disponibles en la model card, sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (`AR=1` / `AR=64`) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 764,1 MB / 504,8 MB | 294,65 | 14,52 | 228 MB / 47,3 °C |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon con soporte QNN (probado en QCS6490 DragonWing, Hexagon HTP v68 en modo `burst`).
- VRAM/RAM: RSS de aproximadamente 228 MB durante la inferencia; el binario de contexto ocupa 764,1 MB en modo `AR=1` y 504,8 MB en modo `AR=64`.
- GPU recomendadas: no aplica; la model card no documenta ejecucion en GPU convencionales (A100, H100, RTX 4090) ni en CPU. El modelo esta empaquetado para NPU de Qualcomm.
- No cabe en GPU de consumo convencional mediante este formato; requiere hardware con NPU Hexagon y el runtime `onnxruntime-qnn`.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` (dos ruedas de paquetes Python), con script `run_qnn_llm.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI con estos binarios.
- Latencia y throughput: `pp128` (prefill de 128 tokens) de 294,65 tokens/s y `tg32` (generacion de 32 tokens) de 14,52 tokens/s en QCS6490 DragonWing, segun la tabla publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / Hardware objetivo | Licencia |
|---|---|---|---|---|
| Xylolabs/Llama-3.2-1B-Instruct-QC | 1,0B / 1,24B (segun nomenclatura) | 1024 | QNN para NPU Hexagon | Llama 3.2 Community License |
| meta-llama/Llama-3.2-1B-Instruct | 1,0B / 1,24B | 128K | safetensors, GPU/CPU | Llama 3.2 Community License |
| Llama 3.2 1B en formato GGUF (comunidad) | 1,0B / 1,24B | 128K | GGUF, llama.cpp | Llama 3.2 Community License |

No se dispone de datos de rendimiento comparables para los modelos anteriores en la informacion proporcionada, por lo que no es posible establecer una comparativa numerica. La diferencia principal no es la capacidad, sino el soporte de hardware y la reduccion de contexto (1024 frente a 128K del modelo base).

## Limitaciones y advertencias

- Contexto reducido a 1024 tokens: el binario QNN impone `ctx_len=1024`, muy inferior a la ventana de 128K del Llama-3.2-1B-Instruct original, lo que limita conversaciones largas y documentos extensos.
- Cuantizacion agresiva: los pesos en 4 bits, la cabeza LM en 8 bits y la cache KV en 8 bits pueden degradar la calidad de la generacion en comparacion con el modelo en precision completa; no hay informacion sobre la perdida de calidad medida.
- Dependencia de hardware propietario: requiere NPU Hexagon y el runtime `onnxruntime-qnn`, lo que restringe el uso a SoC de Qualcomm y complica la portabilidad.
- Riesgo de alucinacion: al ser un modelo de 1.0B, es propenso a errores factuales y generacion incoherente en tareas complejas de razonamiento o codigo.
- Sesgos: no se documentan sesgos especificos para esta ficha; se heredan los del modelo base Llama-3.2-1B-Instruct.
- Licencia Llama 3.2 Community License: sujeta al AUP de Llama y con condiciones especificas para uso comercial a gran escala; el modelo no se basa en Meta y la model card indica que es un proyecto comunitario independiente de Xylolabs, no afiliado a Meta ni a Qualcomm.
- Uso en produccion: los binarios QNN estan compilados para un hardware y versiones concretas; cambios de firmware o de runtime pueden invalidar el binario.
- No se documentan capacidades de tool calling ni agentes; no debe asumirse su funcionamiento para flujos con herramientas externas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-QC
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct/tree/9213176726f574b556790deb65791e0c5aa438b6
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-1b-instruct-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq/
