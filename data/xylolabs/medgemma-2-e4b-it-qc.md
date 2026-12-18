# Xylolabs/medgemma-2-E4B-it-QC

## Resumen

medgemma-2-E4B-it-QC es una cuantizacion de google/medgemma-2-E4B-it, un modelo de lenguaje orientado al dominio medico, publicada por Xylolabs. El artefacto no es un modelo nuevo en sentido estricto: son binarios de contexto QNN (Qualcomm Neural Network) compilados para ejecutarse en la NPU Hexagon de Qualcomm, con cuantizacion W4A16 en el decodificador de texto y PLE en INT8. El decodificador de texto tiene 42 capas y la torre de vision del modelo base se ha omitido, por lo que el resultado es un modelo solo de texto.

La relevancia de esta ficha radica en que permite ejecutar un modelo medico de la familia Gemma 2 en hardware edge con NPU Qualcomm (por ejemplo, la plataforma QCS6490 DragonWing), con un consumo de memoria de alrededor de 667 MB y binarios de 2,08-2,72 GB. La ventana de contexto se limita a 1024 tokens, muy por debajo del modelo base, lo que condiciona fuertemente los casos de uso.

La licencia es Health AI Developer Foundations de Google, no una licencia open source estandar, y el proyecto es una iniciativa comunitaria independiente sin afiliacion con Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (42 capas en el decodificador de texto), cuantizado para QNN |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) + PLE en INT8 |
| Idiomas soportados | en, ko |
| Licencia | health-ai-developer-foundations (Google) |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN / Hexagon HTP) |
| Tamano del repositorio | 9,1 GB |
| Binarios de inferencia | 2,72 GB (AR=1) / 2,08 GB (AR=64) |
| Torre de vision | Omitida (modelo solo texto) |
| Libreria | onnxruntime / onnxruntime-qnn |

## Arquitectura y entrenamiento

El modelo base es google/medgemma-2-E4B-it, de la familia MedGemma 2 de Google, orientado a tareas medicas. La version QC conserva unicamente el decodificador de texto de 42 capas, cuantizado a W4A16 con PLE (per-layer embeddings) en INT8, y lo compila como binarios de contexto QNN para la NPU Hexagon (HTP v68 en el hardware de referencia). La torre de vision del modelo base se elimina, de modo que no hay capacidad multimodal en este artefacto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. Tampoco se documentan innovaciones de decodificacion especulativa ni mecanismos de atencion lineal en esta cuantizacion. El unico dato tecnico de entrenamiento/compilacion disponible es el modo de ejecucion `burst` en Hexagon HTP y la configuracion de contexto de 1024 tokens.

## Capacidades

- Generacion de texto en dominio medico (preguntas y respuestas clinicas, explicaciones de conceptos).
- Razonamiento textual de un solo turno o de varios turnos cortos, limitado por la ventana de 1024 tokens.
- Soporte multilingue limitado a ingles y coreano.
- Ejecucion en NPU Qualcomm Hexagon mediante ONNX Runtime QNN.
- Capacidad de ejecucion en modo autoregresivo con dos variantes de binario (AR=1 y AR=64).
- No incluye vision, audio ni capacidades multimodales (torre de vision omitida).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido (etiquetas think).
- No se documenta soporte de agentes ni razonamiento multi-paso.

## Casos de uso

- Asistente clinico en dispositivos edge: el modelo puede responder preguntas medicas basicas en un dispositivo con NPU Qualcomm, con un consumo de memoria de 667 MB, adecuado para terminales o equipos portatiles sin GPU dedicada.
- Triaje y orientacion preliminar en entornos con conectividad limitada: al ejecutarse localmente en hardware QCS6490, permite generar respuestas de orientacion sin depender de la nube, siempre que la consulta quepa en 1024 tokens.
- Educacion medica y material de repaso: generacion de explicaciones breves sobre enfermedades, tratamientos o terminologia clinica en ingles o coreano.
- Prototipado de aplicaciones de salud en movilidad: integracion en aplicaciones Android o embebidas que aprovechen la NPU Hexagon mediante onnxruntime-qnn.
- Evaluacion de cuantizacion W4A16 en dominio medico: util para investigadores que quieran medir la degradacion de calidad frente al modelo base google/medgemma-2-E4B-it en tareas clinicas.
- Generacion de resumenes cortos de notas clinicas: con contexto de 1024 tokens, puede resumir fragmentos breves de historiales o informes, aunque no documentos largos.
- Despliegue en entornos con requisitos de privacidad: al no requerir conexion externa, facilita el procesamiento local de datos sensibles de salud, sujeto a la licencia Health AI Developer Foundations.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a rendimiento de inferencia en hardware QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + INT8 PLE | 2,72 GB / 2,08 GB | 71,83 | 3,35 | 667 MB / 50,4 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. No se dispone de comparativas de precision frente al modelo base.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 667 MB de RSS en el hardware de referencia; los binarios ocupan 2,08-2,72 GB en disco.
- GPU recomendadas: no aplica; el artefacto esta compilado para NPU Qualcomm Hexagon (HTP v68), no para GPU NVIDIA o AMD.
- Hardware objetivo: plataformas Qualcomm con NPU Hexagon, como QCS6490 DragonWing.
- No cabe en GPU consumer estandar porque los binarios QNN no son ejecutables en CUDA ni en ROCm.
- Opciones de despliegue: onnxruntime con el proveedor onnxruntime-qnn; el repositorio incluye el script `run_gemma4_qc.py`.
- Latencia y throughput: 71,83 tokens/s en prefill (pp128) y 3,35 tokens/s en generacion (tg32) en QCS6490 con AR=1/AR=64.
- Temperatura de operacion medida: 50,4 °C en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medgemma-2-E4B-it-QC (este) | no disponible | 1024 | NPU Qualcomm Hexagon | health-ai-developer-foundations | Hugging Face (Xylolabs) |
| google/medgemma-2-E4B-it | no disponible | no disponible | GPU/CPU generica | health-ai-developer-foundations | Hugging Face (Google) |
| Modelos medicos cuantizados en GGUF | no disponible | no disponible | CPU/GPU consumer | variable | no disponible |

No se dispone de datos suficientes para comparar parametros, rendimiento ni contexto con alternativas concretas. La comparativa mas relevante es frente al modelo base google/medgemma-2-E4B-it, del que esta version difiere por la cuantizacion W4A16, la omision de la torre de vision, la reduccion de contexto a 1024 tokens y el formato QNN especifico para NPU Qualcomm.

## Limitaciones y advertencias

- Contexto muy reducido (1024 tokens), lo que impide tareas que requieran documentos largos o conversaciones extensas.
- Torre de vision omitida: no hay capacidad multimodal, a diferencia del modelo base.
- Solo ingles y coreano; no hay soporte documentado de castellano.
- Riesgo de alucinacion inherente a modelos de lenguaje, especialmente critico en dominio medico; no debe usarse como sustituto de diagnostico o consejo clinico profesional.
- Licencia Health AI Developer Foundations con terminos especificos de Google; es necesario revisar las condiciones antes de cualquier uso comercial o clinico.
- Artefacto comunitario independiente, no afiliado ni respaldado por Qualcomm ni por Google; sin garantias de soporte.
- Dependencia de hardware Qualcomm Hexagon: no es portable a GPU NVIDIA, AMD ni a CPU generica sin recompilacion.
- Cuantizacion W4A16: puede degradar la precision respecto al modelo base; no se han publicado evaluaciones de calidad que lo cuantifiquen.
- Sin datos publicados sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad clinica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-QC
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Revision del modelo base referenciada: https://huggingface.co/google/medgemma-2-E4B-it/tree/394ee9f08c07a240872abc64a7b63e0bb8cbc13b
- Terminos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks (BENCHMARKS.md): https://huggingface.co/Xylolabs/medgemma-2-E4B-it-QC/blob/main/BENCHMARKS.md
- Aviso legal (NOTICE): https://huggingface.co/Xylolabs/medgemma-2-E4B-it-QC/blob/main/NOTICE
