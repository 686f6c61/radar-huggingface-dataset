# Xylolabs/MiniCPM5-2B-QCS6490

## Resumen

MiniCPM5-2B-QCS6490 es una cuantizacion del modelo base openbmb/MiniCPM5-2B, publicada por Xylolabs en formato de binarios de contexto QNN para la NPU Hexagon de Qualcomm. El repositorio original en Hugging Face se distribuye bajo el identificador Xylolabs/MiniCPM5-2B-QCS6490 (el README interno lo denomina MiniCPM5-2B-QC). Resuelve el problema de ejecutar un LLM de 2.000 millones de parametros sobre hardware movil y de borde con aceleracion NPU, en lugar de CPU o GPU, mediante sesiones de ONNX Runtime con el ejecutor QNN.

La relevancia actual del artefacto es practica: permite desplegar generacion de texto en placas con Qualcomm QCS6490 y Hexagon HTP v68 con un consumo de memoria muy reducido (181 MB de RSS medidos, con binarios de 1.288,2 MB en modo AR=1 y 1.025,2 MB en modo AR=64) y una latencia reportada de 287 tokens/s en prefill y 10,54 tokens/s en generacion. La cuantizacion es W4A16 con cabeza LM de 8 bits y cache KV de 8 bits, limitada a una longitud de contexto de 1.024 tokens. Los idiomas declarados son ingles, chino y coreano, y la licencia es Apache-2.0.

Conviene senalar que este repositorio no es el modelo original, sino un paquete de despliegue derivado: no publica arquitectura, numero de tokens de entrenamiento ni datos de preentrenamiento, y su model card remite al modelo base para esos detalles. Cualquier evaluacion de calidad debe hacerse remitiendose a openbmb/MiniCPM5-2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (el repositorio es una cuantizacion QNN del modelo base openbmb/MiniCPM5-2B; el tag llama indica familia LLM de tipo transformer, sin detalle confirmado) |
| Parametros totales | 2B segun el nombre del modelo base (openbmb/MiniCPM5-2B); cifra exacta no disponible |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 1.024 tokens (`ctx_len=1024` en los binarios QNN) |
| Tipos de cuantizacion | W4A16 para pesos, cabeza LM en 8 bits, cache KV en 8 bits (UINT8) |
| Idiomas soportados | Ingles (en), chino (zh), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime QNN (libreria onnxruntime); repo de 2,8 GB; no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base ni su proceso de entrenamiento. Lo unico verificable es que se trata de una cuantizacion de openbmb/MiniCPM5-2B (revision `42433e90dad95123ab87729fd7011e7110629556`) empaquetada como binarios de contexto QNN ejecutables sobre Hexagon HTP v68 mediante `onnxruntime-qnn`. El tag `llama` apunta a una familia de transformers autoregresivos, pero no hay detalle confirmado sobre atencion, normalizacion o posiciones.

En cuanto a la innovacion tecnica del artefacto, el esquema W4A16 con cabeza LM y cache KV en 8 bits reduce la huella de memoria hasta el entorno de 1 GB de binarios, y la ejecucion se ha medido en modo `burst` sobre QCS6490 DragonWing con `ctx_len=1024`. No se indica si el modelo base se entreno con RLHF, DPO u otra tecnica de alineamiento, ni el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto autoregresiva en ingles, chino y coreano.
- Ejecucion sobre NPU Qualcomm Hexagon mediante ONNX Runtime QNN (tag `onnxruntime-qnn`, `qualcomm`, `qnn`).
- Inferencia con contexto corto: ventana de 1.024 tokens.
- Ejecucion con bajo consumo de memoria (181 MB de RSS medidos en la placa de referencia).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo "thinking": no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes locales en placas QCS6490: el modelo corre sobre la NPU Hexagon con 181 MB de RSS, por lo que es adecuado para dispositivos de borde con restricciones de memoria y sin GPU dedicada.
- Generacion de respuestas cortas en dispositivos IoT industriales: con 1.024 tokens de contexto y 10,54 tokens/s en generacion, encaja en tareas de clasificacion de texto, extraccion de campos y respuestas breves en ingles, chino o coreano.
- Clasificacion y enrutamiento de texto en el borde: el prefill de 287 tokens/s permite procesar entradas de hasta 128 tokens por peticion con latencia baja en un entorno sin servidor.
- Prototipado de aplicaciones moviles con ONNX Runtime: el repositorio incluye `run_qnn_llm.py` y un prompt de arranque para agentes de codigo, lo que facilita la integracion en un pipeline existente de ONNX Runtime.
- Evaluacion de cuantizacion W4A16 en NPU: el repositorio proporciona cifras de precision, tamano de binario y temperatura (58,3 grados C) para comparar el impacto de la cuantizacion frente al modelo base.
- Inferencia offline en entornos sin conectividad: al ser binarios locales con licencia Apache-2.0 y sin dependencia de API, sirve para escenarios de privacidad o campo sin red.
- Benchmarking de placas con Hexagon HTP v68: se puede usar como carga de referencia en el proyecto XylolabsInc/npu-benchmarks para comparar rendimiento entre dispositivos.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son mediciones de inferencia del propio artefacto, no resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.). No se han publicado resultados de benchmarks de calidad en la informacion disponible.

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temperatura |
|---|---|---|---|---|---|
| QCS6490 DragonWing (Hexagon HTP v68, modo burst, ctx_len=1024) | W4A16 + UINT8 KV + W8 head | 1.288,2 MB / 1.025,2 MB | 287,00 | 10,54 | 181 MB / 58,3 grados C |

## Requisitos de hardware

- VRAM/RAM: 181 MB de RSS medidos durante la inferencia; los binarios ocupan 1.288,2 MB (AR=1) y 1.025,2 MB (AR=64).
- GPU recomendadas: no aplica; el artefacto esta construido para la NPU Hexagon HTP v68 de Qualcomm, con la placa QCS6490 DragonWing como referencia medida.
- Cabe en consumer GPU: no disponible; el formato QNN no esta pensado para GPU de escritorio.
- Opciones de despliegue: ONNX Runtime con el ejecutor `onnxruntime-qnn`; el repositorio incluye el script `run_qnn_llm.py`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de software: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1` y `huggingface-hub`.
- Latencia y throughput: 287,00 tokens/s en prefill de 128 tokens (`pp128`) y 10,54 tokens/s en generacion de 32 tokens (`tg32`), en modo `burst` sobre QCS6490 DragonWing.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-2B-QCS6490 (este) | 2B (modelo base) | 1.024 tokens | ONNX Runtime QNN / NPU Hexagon | Apache-2.0 | pp128 287,00 t/s; tg32 10,54 t/s en QCS6490 |
| openbmb/MiniCPM5-2B | 2B | no disponible | no disponible | Apache-2.0 | no disponible en la informacion proporcionada |
| Otros modelos de 2B para NPU Qualcomm | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de comparativas frente a otros modelos cuantizados para NPU en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto muy limitado: 1.024 tokens fijados en los binarios QNN; no es adecuado para tareas de contexto largo ni conversaciones extensas.
- Solo tres idiomas declarados (ingles, chino y coreano); no hay soporte declarado de espanol.
- No hay datos de calidad (benchmarks tipo MMLU o HumanEval) en la informacion proporcionada; el rendimiento medido es exclusivamente de velocidad y memoria.
- La cuantizacion W4A16 con cache KV en 8 bits puede degradar la calidad frente al modelo base; no se publica una comparativa de perplejidad ni de precision.
- El repositorio esta atado a hardware Qualcomm concreto (Hexagon HTP v68, QCS6490); no es portable a GPU o CPU sin reconversion.
- El changelog del 2026-12-29 indica que `run_qnn_llm.py` se reemplazo porque la version anterior podia colgar la placa si la NPU rechazaba un fichero de pesos; hay que usar la version actual del script.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es una advertencia general para modelos de 2B cuantizados.
- Sesgos conocidos: no disponible.
- Licencia Apache-2.0 permite uso comercial con atribucion y aviso de cambios; el repositorio incluye un fichero NOTICE que debe conservarse.
- El proyecto es una iniciativa comunitaria independiente, no afiliada a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- La model card menciona el identificador `Xylolabs/MiniCPM5-2B-QC` en sus instrucciones de descarga, mientras que el repositorio publicado es `Xylolabs/MiniCPM5-2B-QCS6490`; conviene verificar las rutas antes de automatizar descargas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-QCS6490
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B/tree/42433e90dad95123ab87729fd7011e7110629556
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/minicpm5-2b-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de referencia del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalle de benchmarks del repositorio: BENCHMARKS.md (citado en la model card)
- Licencia: LICENSE (Apache-2.0, citado en la model card)
- Aviso de marcas: NOTICE (citado en la model card)
