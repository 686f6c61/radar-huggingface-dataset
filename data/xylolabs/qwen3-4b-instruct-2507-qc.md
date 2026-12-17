# Xylolabs/Qwen3-4B-Instruct-2507-QC

## Resumen

Qwen3-4B-Instruct-2507-QC es una distribucion cuantizada del modelo Qwen/Qwen3-4B-Instruct-2507 preparada por Xylolabs en forma de binarios de contexto QNN para la NPU Hexagon de Qualcomm. No es un modelo entrenado desde cero, sino un artefacto de despliegue: el transformer de 36 capas con atencion GQA del modelo base se ha convertido a grafos ONNX compilados para el backend `onnxruntime-qnn`, con pesos en W4A16 y cache KV en UINT8.

El interes practico reside en que permite ejecutar un LLM de 4.000 millones de parametros en hardware movil y de borde con aceleracion NPU, algo relevante para dispositivos con SoC Qualcomm (serie Dragonwing, Snapdragon) donde la CPU y la GPU son demasiado limitadas o ineficientes energeticamente. El autor reporta 79,59 tokens/s en prefill (`pp128`) y 4,17 tokens/s en generacion (`tg32`) sobre un QCS6490 DragonWing con contexto de 1024 tokens.

La ficha se centra en el artefacto tal como se publica: un repositorio de 5,0 GB con scripts de inferencia, binarios QNN y documentacion de benchmarks. La licencia Apache-2.0 se hereda del modelo base Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 36 capas con atencion GQA (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens en los binarios QNN publicados (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 para pesos, UINT8 para cache KV |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios QNN context (ONNX/QNN), repo de 5,0 GB; no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-Instruct-2507, un decoder transformer denso de 36 capas con atencion de consultas agrupadas (GQA) y 4.000 millones de parametros, publicado por el equipo Qwen de Alibaba. La variante -2507 corresponde a la revision de julio de 2025 del modelo Instruct, orientada a instrucciones generales y con soporte multilingue en ingles, chino y coreano.

Xylolabs no entrena el modelo: lo cuantiza y lo compila. El pipeline descrito en la model card produce grafos QNN con pesos en W4A16 (4 bits para los pesos de las matrices, 16 bits para activaciones) y cache KV en UINT8, con una ventana de contexto fijada en 1024 tokens. El repositorio incluye dos variantes de binario segun el factor de autoregresion: `AR=1` (2,28 GB) y `AR=64` (1,91 GB), lo que sugiere decodificacion especulativa o por bloques en el caso de 64. No se detallan en la informacion disponible los datos de entrenamiento del modelo base, el uso de RLHF/DPO ni la composicion del dataset.

## Capacidades

- Generacion de texto en ingles, chino y coreano.
- Razonamiento de multiples pasos y seguimiento de instrucciones, heredado del modelo Instruct.
- Generacion de codigo y resolucion de problemas matematicos basicos (capacidades del modelo base, no verificadas en esta cuantizacion).
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta soporte de agentes ni de modo de razonamiento explicito (etiquetas think) en esta variante.
- No hay capacidades de vision, audio ni multimodalidad.
- La inferencia se ejecuta mediante un script Python (`run_qnn_llm.py`) sobre `onnxruntime-qnn`, con `numpy`, `tokenizers` y `huggingface-hub` como dependencias.

## Casos de uso

- Asistentes en dispositivo movil: el modelo cabe en 1,91-2,28 GB de binario y se ejecuta en la NPU Hexagon de un QCS6490, lo que permite un asistente de texto en ingles, chino o coreano sin conexion a la nube en moviles, tablets o dispositivos IoT con SoC Qualcomm.
- Generacion de texto en el borde para kioscos y terminales industriales: con 79,59 tokens/s en prefill y 4,17 tokens/s en generacion, es adecuado para respuestas cortas a preguntas frecuentes o resumenes de menos de 1024 tokens.
- Clasificacion y extraccion de informacion estructurada en local: el contexto de 1024 tokens permite procesar documentos breves (correos, tickets, formularios) y devolver JSON o campos extraidos sin enviar datos a terceros.
- Traduccion y asistencia multilingue en ingles, chino y coreano: util en interfaces de usuario de dispositivos vendidos en esos mercados, con la limitacion de que el castellano no esta en la lista de idiomas soportados.
- Prototipado de pipelines de IA en borde: el repositorio incluye `run_qnn_llm.py` y `BENCHMARKS.md`, lo que facilita medir latencia y consumo en un dispositivo concreto antes de integrar el modelo en una aplicacion.
- Evaluacion de cuantizacion W4A16 sobre NPU: sirve como referencia para comparar la perdida de calidad frente al modelo base en tareas de generacion corta, dado que el autor no publica metricas de calidad (perplejidad, MMLU, etc.).

## Benchmarks y rendimiento

El autor publica una unica medicion en la model card, sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
| --- | --- | ---: | ---: | ---: | --- |
| QCS6490 DragonWing | W4A16 + UINT8 KV | 2,28 GB / 1,91 GB | 79,59 | 4,17 | 380 MB / 49,6 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El archivo `BENCHMARKS.md` del repositorio contiene, segun la model card, el desglose completo de precision y detalles adicionales, pero su contenido no esta incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM: el binario ocupa 2,28 GB (`AR=1`) o 1,91 GB (`AR=64`); el RSS medido durante la inferencia es de 380 MB, por lo que el modelo cabe en dispositivos con 4 GB de RAM o mas.
- GPU/NPU: disenado especificamente para la NPU Hexagon de Qualcomm (HTP v68 en el QCS6490 DragonWing). No se documenta ejecucion en GPU NVIDIA, AMD o Apple Silicon.
- Consumo y temperatura: 49,6 °C medidos en el QCS6490 durante la prueba, lo que indica un perfil termico apto para dispositivos pasivos.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn`, con el script `run_qnn_llm.py` incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no son aplicables a binarios QNN.
- Latencia y throughput: 79,59 tokens/s en prefill de 128 tokens y 4,17 tokens/s en generacion de 32 tokens sobre QCS6490. No hay datos para otros SoC.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-QC | 4.000 M | 1024 | Binarios QNN, onnxruntime-qnn | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3-4B-Instruct-2507 | 4.000 M | no disponible en esta ficha | safetensors, transformers | Apache-2.0 | Hugging Face, modelo base oficial |
| Otras cuantizaciones de Qwen3-4B (GGUF, AWQ, GPTQ) | 4.000 M | depende de la variante | GGUF / safetensors | Apache-2.0 | Comunidad, no verificadas en esta ficha |

La comparativa se limita al modelo base y a cuantizaciones genericas porque no se dispone de datos verificados de alternativas especificas para NPU Hexagon en la informacion proporcionada. Frente al modelo base, esta variante sacrifica contexto (1024 frente al contexto nativo de Qwen3-4B-Instruct-2507) y precision (W4A16) a cambio de ejecucion en NPU con un binario de menos de 2,3 GB.

## Limitaciones y advertencias

- Contexto muy limitado: 1024 tokens fijados en los binarios QNN, insuficiente para documentos largos, conversaciones multi-turno extensas o tareas de recuperacion con muchos pasajes.
- Cuantizacion agresiva: W4A16 sobre pesos y UINT8 en la cache KV puede degradar la calidad respecto al modelo base; el autor no publica metricas de calidad que permitan cuantificar la perdida.
- Idiomas: solo ingles, chino y coreano. El castellano no esta soportado oficialmente.
- Hardware: los binarios QNN estan compilados para Hexagon HTP v68 (QCS6490 DragonWing). No son portables a otras NPU, GPU o CPU sin recompilacion.
- Licencia: Apache-2.0 heredada del modelo base, con un archivo NOTICE que debe revisarse para cumplir los requisitos de atribucion.
- Proyecto comunitario: la model card indica explicitamente que no esta afiliado, respaldado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 17 de diciembre de 2026: no hay evidencia de uso en produccion ni de validacion independiente.
- Riesgo de alucinacion: inherente a un modelo de 4.000 M de parametros en tareas de conocimiento factual, agravado por la cuantizacion y por el contexto corto.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507 (revision `cdbee75f17c0`)
- Repositorio del proyecto Tensix BFP GPTQ (referenciado en los assets de la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks del autor: `BENCHMARKS.md` dentro del repositorio de Hugging Face
- Script de inferencia: `run_qnn_llm.py` dentro del repositorio de Hugging Face
