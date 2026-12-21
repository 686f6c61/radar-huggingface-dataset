# Xylolabs/Nanbeige4.3-3B-QC

## Resumen

Nanbeige4.3-3B-QC es una cuantizacion especifica para NPU de Qualcomm Hexagon del modelo base Nanbeige/Nanbeige4.3-3B, publicada por Xylolabs. No se trata de un modelo nuevo, sino de un paquete de binarios de contexto QNN (Qualcomm Neural Network) listos para ejecutarse sobre el runtime onnxruntime-qnn en hardware Snapdragon/Dragonwing. El modelo subyacente es un transformer de 3.000 millones de parametros orientado a generacion de texto conversacional, con soporte para ingles, chino y coreano.

La relevancia de esta ficha radica en que demuestra una via practica para desplegar un LLM de 3B en hardware movil o edge con aceleracion NPU, sin GPU dedicada. La cuantizacion emplea pesos W4A16 (4 bits de peso, 16 bits de activacion), cabeza LM (LM head) en 8 bits y cache KV en UINT8 con `ctx_len=1024`, lo que reduce el consumo de memoria a unos 2 GB en modo AR=1 y 1,6 GB en AR=64. El repositorio ocupa 4,9 GB e incluye scripts de inferencia (`run_qnn_llm.py`) y binarios QNN precompilados.

Es importante senalar que esta publicacion es un proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm, y que hereda la licencia Apache-2.0 del modelo base Nanbeige.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B), empaquetado como binarios QNN para Hexagon NPU |
| Parametros totales | 3B (modelo base); reutiliza un unico conjunto de 22 capas en dos bucles (44 capas efectivas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024` en esta cuantizacion) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), LM head en 8 bits, cache KV en UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios QNN context (ONNX/QNN), libreria onnxruntime |
| Tamano del repositorio | 4,9 GB |
| Hardware objetivo | Qualcomm Hexagon NPU (probado en QCS6490 DragonWing, HTP v68) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer denso de 3.000 millones de parametros. Esta version cuantizada no reentrena el modelo: aplica una cuantizacion W4A16 con cabeza LM en 8 bits y cache KV en UINT8, y compila los grafos a binarios de contexto QNN para el Hexagon Tensor Processor (HTP). Una particularidad tecnica destacable es que reutiliza un unico conjunto de pesos de 22 capas a traves de dos bucles, lo que da 44 capas efectivas sin duplicar el almacenamiento de pesos; esto reduce la huella de memoria a costa de compartir parametros entre bloques.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal en esta publicacion. La model card solo documenta el proceso de cuantizacion y empaquetado para NPU, no el entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles, chino y coreano.
- Razonamiento basico y respuesta a preguntas (la model card incluye un ejemplo de aritmetica: "What is 23 * 17?").
- Ejecucion en NPU de Qualcomm Hexagon mediante onnxruntime-qnn, con modo `burst` en HTP v68.
- Soporte de dos modos de ejecucion: AR=1 (autoregresivo token a token) y AR=64 (procesamiento por bloques de 64 tokens).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido (etiquetas think) en esta publicacion.
- Capacidades multilingues limitadas a los tres idiomas declarados (en, zh, ko).

## Casos de uso

- Inferencia en dispositivos edge con NPU Qualcomm: el modelo esta compilado para Hexagon HTP y se ejecuta via onnxruntime-qnn, lo que permite desplegar un LLM de 3B en placas como QCS6490 DragonWing sin GPU dedicada, con un consumo de memoria de unos 2 GB en AR=1.
- Asistentes conversacionales embebidos en dispositivos moviles o IoT: con 1024 tokens de contexto y soporte para ingles, chino y coreano, es adecuado para dialogos cortos de atencion al cliente o comandos por voz integrados en el dispositivo.
- Prototipado de pipelines de IA en el borde: los scripts `run_qnn_llm.py` y la guia del Model Zoo permiten validar rapidamente la latencia y el throughput reales (58,38 tokens/s en prefill pp128 y 2,84 tokens/s en generacion tg32) antes de comprometerse con un despliegue mayor.
- Evaluacion de cuantizacion W4A16 en hardware real: util para investigadores que quieran medir el impacto de la cuantizacion de 4 bits en pesos y 8 bits en cache KV sobre la calidad de generacion en un modelo de 3B.
- Aplicaciones de bajo consumo termico: con una temperatura medida de 58,3 °C y un RSS de 426 MB en el dispositivo de prueba, encaja en escenarios donde el presupuesto termico y de memoria es restrictivo.
- Generacion de texto offline en entornos sin conectividad: al ejecutarse localmente sobre NPU, permite funcionalidades de resumen o respuesta a preguntas sin depender de la nube.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 2.097 MB / 1.598 MB | 58,38 | 2,84 | 426 MB / 58,3 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos son de rendimiento y consumo en el hardware de prueba.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 2.097 MB en modo AR=1 y 1.598 MB en AR=64 para los binarios; RSS medido de 426 MB en el dispositivo de prueba.
- GPU recomendadas: no aplica; el modelo esta compilado para NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing). No se documenta ejecucion en GPU NVIDIA o AMD.
- Cabe en consumer GPU: no disponible; el formato QNN no esta pensado para GPU de consumo.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn, script `run_qnn_llm.py` incluido en el repositorio, y guia del Model Zoo de Xylolabs. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 128 tokens a 58,38 tokens/s y generacion de 32 tokens a 2,84 tokens/s en el hardware de prueba. La generacion es lenta (2,84 tokens/s), lo que limita su uso a respuestas cortas o interactivas de baja exigencia.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa con alternativas de la misma categoria (mismo tamano o misma tarea) en la informacion proporcionada. Como referencia cualitativa:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-QC (este) | 3B | 1024 | Binarios QNN para Hexagon NPU | Apache-2.0 | Hugging Face (157 descargas) |
| Nanbeige/Nanbeige4.3-3B (base) | 3B | no disponible | Safetensors (presumible) | Apache-2.0 | Hugging Face |
| Alternativas edge de 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion disponible otros modelos cuantizados especificamente para NPU Qualcomm Hexagon con los que comparar directamente.

## Limitaciones y advertencias

- Contexto muy limitado: `ctx_len=1024` restringe el uso a conversaciones cortas y descarta tareas que requieran documentos largos o multi-turno extenso.
- Rendimiento de generacion bajo: 2,84 tokens/s en tg32 implica respuestas lentas; no es adecuado para aplicaciones en tiempo real con respuestas largas.
- Dependencia de hardware especifico: los binarios QNN solo funcionan en NPU Qualcomm Hexagon compatibles (probado en HTP v68); no son portables a GPU ni a CPU generica.
- Idiomas limitados a en, zh, ko; no se declara soporte de espanol.
- Riesgo de alucinacion: no se documentan evaluaciones de calidad ni tecnicas de alineacion en esta publicacion, por lo que el comportamiento factual del modelo base en esta cuantizacion no esta verificado.
- Sesgos conocidos: no disponible; no se aporta informacion sobre sesgos del modelo base ni del proceso de cuantizacion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero es obligatorio conservar avisos de licencia y NOTICE; el proyecto es comunitario y no esta afiliado a Qualcomm, por lo que no hay soporte oficial del fabricante.
- Reutilizacion de pesos entre dos bucles (22 capas compartidas en 44 efectivas): puede afectar a la calidad frente al modelo base completo; no se aportan metricas comparativas.
- No se documentan capacidades de tool calling, agentes ni vision; no asumir su disponibilidad en produccion.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/Nanbeige4.3-3B-QC
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, dentro del repo)
- LICENSE y NOTICE (dentro del repo)
