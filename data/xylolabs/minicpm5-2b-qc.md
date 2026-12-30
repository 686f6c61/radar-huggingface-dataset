# Xylolabs/MiniCPM5-2B-QC

## Resumen

MiniCPM5-2B-QC es una distribucion cuantizada de openbmb/MiniCPM5-2B preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm mediante ONNX Runtime con el execution provider QNN. No es un modelo nuevo: es un paquete de binarios de contexto QNN con los pesos cuantizados en W4A16 (activaciones de 16 bits, pesos de 4 bits), cabeza LM de 8 bits y cache KV de 8 bits, con una longitud de contexto fijada en 1024 tokens.

Su relevancia practica esta en el despliegue en el borde: permite ejecutar un modelo de lenguaje de 2 mil millones de parametros en SoCs Qualcomm como el QCS6490 DragonWing (Hexagon HTP v68) sin GPU dedicada. El autor reporta 287 tokens/s en prefill (pp128) y 10,54 tokens/s en generacion (tg32) con un consumo de memoria RSS de 181 MB y 58,3 °C de temperatura en placa.

El repositorio ocupa 2,8 GB, se publica bajo licencia Apache-2.0 (heredada del modelo base) y declara soporte para ingles, chino y coreano. Es un proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base MiniCPM5-2B); artefacto distribuido como binarios de contexto QNN para ONNX Runtime |
| Parametros totales | 2B (segun el nombre del modelo base openbmb/MiniCPM5-2B) |
| Parametros activos | no disponible (no es un MoE segun la informacion disponible) |
| Longitud de contexto | 1024 tokens (ctx_len=1024, fijado en la compilacion QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), cabeza LM 8 bits, cache KV UINT8 |
| Idiomas soportados | Ingles (en), chino (zh), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN EP); tamano de binario 1.288,2 MB (AR=1) y 1.025,2 MB (AR=64) |

## Arquitectura y entrenamiento

El artefacto deriva de openbmb/MiniCPM5-2B (revision `42433e90dad9`). Xylolabs no ha reentrenado el modelo: ha cuantizado los pesos a 4 bits con activaciones de 16 bits, ha fijado la cabeza de salida en 8 bits y la cache KV en 8 bits, y ha compilado los grafos en binarios de contexto especificos para la NPU Hexagon de Qualcomm mediante el execution provider QNN de ONNX Runtime.

No se dispone en la informacion proporcionada de detalles del entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni de innovaciones tecnicas como decodificacion especulativa. La informacion tecnica disponible se limita a la configuracion de cuantizacion, el contexto de 1024 tokens y los dos modos de ejecucion reportados (AR=1 autoregresivo token a token y AR=64 en bloque de 64).

## Capacidades

- Generacion de texto autoregresiva en ingles, chino y coreano.
- Ejecucion en modo AR=1 (un token por iteracion) y AR=64 (bloques de 64 tokens), este ultimo con menor huella de memoria (1.025,2 MB frente a 1.288,2 MB).
- Inferencia sobre NPU Hexagon mediante ONNX Runtime QNN, sin GPU.
- Integracion con el runtime Python incluido en el repo (`run_qnn_llm.py`) y con Hugging Face Hub para descarga.
- Capacidades de razonamiento, codigo, matematicas, tool calling o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes en dispositivo para moviles y placas Qualcomm: el modelo cabe en Hexagon HTP v68 con 181 MB de RSS, lo que permite respuestas locales sin conexion a la nube en SoCs de bajo consumo.
- Generacion de texto en tiempo casi real sobre placa: con 287 tokens/s de prefill y 10,54 tokens/s de generacion, es adecuado para prompts cortos y respuestas de menos de 200 tokens en interfaces de voz o texto embebidas.
- Automatizacion de mensajes en chino, ingles y coreano: la cobertura trilingue lo hace util para teclados predictivos, resumenes de notificaciones y respuestas sugeridas en dispositivos vendidos en mercados asiaticos.
- Demos y prototipos sobre DragonWing: el repositorio incluye runner y guia de ejecucion, lo que permite validar modelos en QCS6490 antes de portar sistemas mayores.
- Clasificacion y etiquetado de texto corto en el borde: tareas de extraccion de entidades o categorizacion de tickets de hasta 1024 tokens, ejecutadas localmente por privacidad.
- Evaluacion de cuantizacion W4A16 en NPU: sirve como referencia para medir el impacto de la cuantizacion de 4 bits y de la cache KV UINT8 en calidad y throughput frente a implementaciones en CPU o GPU.

## Benchmarks y rendimiento

Mediciones del autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario AR=1 / AR=64 | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
| --- | --- | ---: | ---: | ---: | --- |
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 1.288,2 MB / 1.025,2 MB | 287,00 | 10,54 | 181 MB / 58,3 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon de Qualcomm; el benchmark se realizo en QCS6490 DragonWing con Hexagon HTP v68.
- No requiere GPU dedicada; el despliegue usa el execution provider QNN de ONNX Runtime.
- Memoria de pesos: 1.288,2 MB en AR=1 y 1.025,2 MB en AR=64; el proceso consume 181 MB de RSS en la configuracion medida.
- Dependencias de software: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1` y `huggingface-hub`; con `fastrpc` 1.0.7 en la placa hace falta `sudo apt install fastrpc-dev`.
- Throughput esperado: 287,00 tokens/s en prefill (pp128) y 10,54 tokens/s en generacion (tg32) segun la medicion del autor.
- Opciones de despliegue: ONNX Runtime QNN con el script `run_qnn_llm.py` incluido; no se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Cabida en GPU de consumo: no disponible; el artefacto no esta pensado para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-2B-QC | 2B | 1024 tokens | QNN context binaries (W4A16, KV UINT8) | Apache-2.0 | Cuantizado para NPU Hexagon, medido en QCS6490 |
| openbmb/MiniCPM5-2B | 2B | no disponible | safetensors (pesos originales) | Apache-2.0 | Modelo base sin cuantizar; requiere GPU o CPU |
| Otros modelos similares | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa con otros modelos de 2B cuantizados para NPU no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion W4A16 con cache KV UINT8 y cabeza LM de 8 bits introduce perdida de precision frente al modelo base; no se publican evaluaciones de calidad que cuantifiquen esa degradacion.
- La longitud de contexto queda fijada en 1024 tokens por la compilacion QNN; no se puede ampliar sin recompilar los binarios.
- El artefacto es especifico de NPU Hexagon y del execution provider QNN; no es portable a GPU o CPU sin volver a convertir el modelo.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso de licencia y el NOTICE del modelo base.
- El proyecto es comunitario e independiente; no esta afiliado ni respaldado por Qualcomm, y las marcas Qualcomm, DragonWing y Hexagon pertenecen a Qualcomm Incorporated.
- La version del runner anterior al 29 de diciembre de 2026 podia colgar la placa si la NPU rechazaba un fichero de pesos; se recomienda usar la version actual de `run_qnn_llm.py`.
- No se dispone de datos sobre sesgos, riesgo de alucinacion o rendimiento fuera de los idiomas en, zh y ko en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-QC
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Revision del modelo base citada: https://huggingface.co/openbmb/MiniCPM5-2B/tree/42433e90dad95123ab87729fd7011e7110629556
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/minicpm5-2b-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
