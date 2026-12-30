# Xylolabs/Nanbeige4.3-3B-QCS6490

## Resumen

Nanbeige4.3-3B-QCS6490 es una distribucion cuantizada del modelo de lenguaje Nanbeige4.3-3B de 3.000 millones de parametros, publicada por Xylolabs y empaquetada especificamente para ejecutarse en la NPU Hexagon HTP v68 del SoC Qualcomm QCS6490 (plataforma DragonWing). Los pesos se exportan como context binaries de QNN cargados mediante ONNX Runtime QNN, con cuantizacion W4A16, cabeza LM de 8 bits y cache KV de 8 bits, y una ventana de contexto de 1.024 tokens.

La ficha es relevante para desarrolladores que despliegan LLM en dispositivos de borde con hardware Qualcomm: permite generar texto en la NPU local sin GPU dedicada y con un consumo de memoria RSS de 426 MB, a costa de una degradacion notable de precision (el autor indica 6 aciertos de 8 en un test corto, frente a 8 de 8 del modelo original). El paquete incluye un runner propio (`run_qnn_llm.py`) y reproduce en un mismo juego de pesos de 22 capas, reutilizandolo en ambos bucles de inferencia.

La licencia es Apache-2.0, heredada del modelo base, y el repo ocupa 4,9 GB. El proyecto es independiente y no esta afiliado ni respaldado por Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only; distribucion QNN que reutiliza 22 capas en ambos bucles (44 capas efectivas) |
| Parametros totales | 3B (modelo base Nanbeige4.3-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), LM head INT8, cache KV UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | QNN context binaries (.bin) cargados con ONNX Runtime QNN; tambien artefactos ONNX |
| Libreria | onnxruntime / onnxruntime-qnn |
| Repo | 4,9 GB |
| Hardware objetivo | Qualcomm Hexagon HTP v68 (QCS6490 / DragonWing) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer decoder-only de 3.000 millones de parametros entrenado por Nanbeige con soporte para ingles, chino y coreano. No se ha publicado informacion en la ficha sobre composicion del dataset de entrenamiento, numero de tokens, ni sobre si se aplico RLHF, DPO u otras tecnicas de alineacion.

La build publicada en este repo es una exportacion para NPU: los pesos se transforman en context binaries QNN ejecutables en la NPU Hexagon, optimizando inferencia en borde. Como peculiaridad de ingenieria, la build reutiliza un unico juego de pesos de 22 capas para los dos bucles de atencion/MLP del transformer (implicando 44 capas efectivas), una tecnica de compresion que reduce el uso de memoria a costa de reducir la fidelidad respecto al modelo original. No incluye mecanismos de decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional y respuesta a preguntas cortas.
- Razonamiento basico y aritmetica simple (en la prueba corta fallo 2 de 8 preguntas).
- Soporte multilingue en ingles, chino y coreano.
- Ejecucion en NPU local sin GPU, mediante ONNX Runtime QNN sobre Hexagon HTP v68.
- Integracion con agentes de codigo mediante el prompt de quickstart documentado en la model card.
- No dispone de tool calling, vision ni audio documentados en la informacion disponible.
- No dispone de modo de razonamiento extendido ni etiquetas think documentadas.

## Casos de uso

- Respuesta a preguntas cortas en dispositivo: util para asistentes embebidos con contexto limitado (1.024 tokens) en sistemas de borde con QCS6490 y presupuesto de memoria inferior a 500 MB.
- Clasificacion o etiquetado de texto en borde: el modelo puede generar etiquetas o respuestas breves a partir de prompts estructurados, apto para pipelines de procesamiento en dispositivos IoT.
- Demo educativa de inferencia LLM en NPU: ilustra el flujo completo de ONNX Runtime QNN, cuantizacion W4A16 y carga de context binaries, util para formacion en despliegue de IA embebida.
- Prototipado de asistentes multilingues en ingles, chino y coreano para dispositivos de bajo consumo.
- Pruebas de integracion de agentes de codigo sobre hardware Qualcomm: el prompt de quickstart permite a un agente lanzar y validar el runner automaticamente.
- Generacion de respuestas para sistemas de autocompletado o chat muy acotados donde la latencia de 2,84 tokens/s en generacion es aceptable.
- Evaluacion comparativa de precision vs. rendimiento frente al modelo base original, util para decidir politicas de cuantizacion en produccion en borde.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tok/s) | tg32 (tok/s) | RSS / Temp |
| --- | --- | ---: | ---: | ---: | --- |
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 2.097 MB / 1.598 MB | 58,38 | 2,84 | 426 MB / 58,3 °C |

Precisión frente al original segun el propio autor: 6 aciertos de 8 en un test corto, frente a 8 de 8 del modelo base. El autor indica que publicara una build corregida.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM NPU: pesos entre 1.598 MB y 2.097 MB segun el modo de atencion (`AR=64` / `AR=1`); RSS total medido de 426 MB.
- Hardware objetivo: Qualcomm QCS6490 / DragonWing con Hexagon HTP v68. No es ejecutable en GPU consumer (RTX 4090, etc.) en el formato publicado; para GPU serian necesarios los pesos originales del modelo base.
- No cabe en GPU de escritorio en esta build: los binaries QNN son especificos de NPU Hexagon.
- Opciones de despliegue: ONNX Runtime QNN con el runner `run_qnn_llm.py` incluido; requiere `fastrpc` 1.0.7 y el paquete `fastrpc-dev` en el sistema objetivo. Alternativas como vLLM, llama.cpp o TGI no son compatibles con esta build.
- Latencia y throughput: prefill 58,38 tokens/s (pp128), generacion 2,84 tokens/s (tg32) en HTP v68 a 58,3 °C.
- Temperatura medida en la placa: 58,3 °C en carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Nanbeige4.3-3B-QCS6490 | 3B | 1.024 | QNN context binaries (W4A16, head W8, KV U8) | Apache-2.0 | QCS6490 Hexagon HTP v68 |
| Nanbeige/Nanbeige4.3-3B (base) | 3B | no disponible | safetensors / GGUF segun repo | Apache-2.0 | GPU / CPU / NPU generica |
| Llama-3.2-3B-Instruct | 3B | 128K | safetensors, GGUF | Llama 3.2 Community | GPU / CPU / borde |
| Qwen2.5-3B-Instruct | 3B | 32K | safetensors, GGUF | Apache-2.0 | GPU / CPU / borde |

La build de Xylolabs es la unica de la comparativa orientada especificamente a NPU Hexagon de Qualcomm; su ventaja es el despliegue en borde sin GPU, su desventaja la perdida de precision documentada y el contexto reducido a 1.024 tokens. Las alternativas de 3B requieren, en su formato original, GPU o CPU con backend ONNX/GGUF estandar.

## Limitaciones y advertencias

- Perdida de precision documentada: el propio autor indica 6 aciertos de 8 en un test corto frente a 8 de 8 del modelo base y anuncia una build corregida. No usar en produccion donde la exactitud sea critica sin validar.
- La reutilizacion de 22 capas en ambos bucles compromete la fidelidad funcional del transformer respecto al original.
- Contexto reducido a 1.024 tokens: insuficiente para conversaciones largas o documentos extensos.
- Idiomas limitados a ingles, chino y coreano; el castellano no esta soportado explicitamente.
- Fragilidad operativa: la model card advierte de que el pack puede terminar con error de memoria y de que en versiones previas del runner la NPU podia colgar la placa; requiere monitorizacion.
- Dependencias especificas de la plataforma: `onnxruntime-qnn`, `fastrpc` 1.0.7 y `fastrpc-dev`.
- Riesgo de alucinacion inherente a LLM pequenos en etereo de borde; no hay evaluacion publicada de seguridad.
- Licencia Apache-2.0: permite uso comercial, pero es necesario revisar NOTICE por las marcas de Qualcomm.
- Proyecto independiente: no afiliado ni respaldado por Qualcomm; las marcas Hexagon, Dragonwing y Qualcomm pertenecen a Qualcomm Incorporated.
- No ejecutable en GPU; si se necesita inferencia en GPU o servidor, usar el modelo base en formato safetensors/GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-QCS6490
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (en el repo de Hugging Face): https://huggingface.co/Xylolabs/Nanbeige4.3-3B-QCS6490/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-QCS6490/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-QCS6490/blob/main/NOTICE
