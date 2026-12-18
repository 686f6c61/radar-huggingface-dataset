# Xylolabs/gemma-4-E4B-it-QC

## Resumen

`Xylolabs/gemma-4-E4B-it-QC` es un paquete de binarios de contexto QNN (Qualcomm Neural Network) derivados de `google/gemma-4-E4B-it`, empaquetados para ejecutarse sobre la NPU Hexagon de Qualcomm mediante `onnxruntime-qnn`. No es un modelo entrenado desde cero, sino una cuantizacion y conversion del modelo base de Google a un formato ejecutable en hardware Qualcomm: un decodificador de texto de 42 capas en precision W4A16 con PLE (Per-Layer Embeddings) en INT8 y una longitud de contexto fijada en 1024 tokens. Las torres de vision y audio del modelo original se han omitido, por lo que el paquete solo cubre generacion de texto.

La relevancia de este artefacto radica en que permite desplegar un modelo de la familia Gemma 4 en plataformas edge con NPU Hexagon (por ejemplo, el SoC QCS6490 DragonWing con HTP v68) sin depender de GPU ni de servidores en la nube. El repo ocupa 9,4 GB e incluye los binarios QNN junto con un script de ejecucion (`run_gemma4_qc.py`) y documentacion de benchmarks. La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 42 capas (derivado de google/gemma-4-E4B-it); torres de vision y audio omitidas |
| Parametros totales | no disponible (el modelo base se denomina E4B; no se detalla el conteo exacto en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) + PLE en INT8 |
| Idiomas soportados | en, ko, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para Hexagon NPU, cargados via onnxruntime-qnn (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El artefacto es una conversion del modelo `google/gemma-4-E4B-it` a binarios de contexto QNN para la NPU Hexagon de Qualcomm. El decodificador de texto conserva 42 capas y se ha cuantizado a W4A16 (pesos de 4 bits con activaciones de 16 bits), manteniendo los Per-Layer Embeddings (PLE) en INT8. La ventana de contexto se limita a 1024 tokens en esta compilacion. No se incluyen las torres de vision ni de audio del modelo original, de modo que el paquete es exclusivamente de generacion de texto.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF/DPO o tecnicas de alineacion) en la documentacion proporcionada. Tampoco se detallan innovaciones tecnicas del modelo original como decodificacion especulativa o attention lineal. El valor tecnico anadido por este repo es la compilacion a QNN con cuantizacion W4A16 + INT8 PLE y la inclusion de un script de inferencia (`run_gemma4_qc.py`) para ejecutar el modelo sobre hardware Qualcomm.

## Capacidades

- Generacion de texto en ingles, coreano, chino y otros idiomas (etiqueta `multilingual`).
- Inferencia sobre NPU Hexagon de Qualcomm mediante `onnxruntime-qnn`, sin GPU.
- Ejecucion en modo `burst` sobre HTP v68 (QCS6490 DragonWing) con contexto de 1024 tokens.
- No incluye vision ni audio: las torres correspondientes del modelo base se han omitido.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de texto en dispositivos edge con NPU Qualcomm: el modelo puede ejecutarse localmente en SoCs como QCS6490 sin conexion a la nube, gestionando conversaciones de hasta 1024 tokens con un consumo de memoria de aproximadamente 663 MB en RSS.
- Generacion de texto embebida en dispositivos IoT o industriales: al compilarse a binarios QNN y ejecutarse sobre Hexagon, es adecuado para entornos con restricciones de energia y sin GPU dedicada.
- Prototipado de aplicaciones de texto multilingues (en, ko, zh) en hardware Qualcomm: permite validar flujos de generacion en el dispositivo antes de escalar a modelos mayores.
- Clasificacion y resumen de textos cortos en el borde: con contexto de 1024 tokens y throughput de generacion de 3,29 tokens/s en QCS6490, es viable para tareas de respuesta corta y procesamiento por lotes pequenos.
- Evaluacion de pipelines onnxruntime-qnn: sirve como referencia para medir latencia y throughput de un modelo Gemma 4 cuantizado en NPU Hexagon antes de integrarlo en un producto.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en el dispositivo, los datos no salen del hardware, lo que encaja en escenarios de cumplimiento estricto.
- Integracion en pipelines de preprocesado de lenguaje natural en el dispositivo: por ejemplo, normalizacion o generacion de etiquetas en aplicaciones de movilidad o automocion con SoC Qualcomm.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + INT8 PLE | 2,91 GB / 2,26 GB | 68,40 | 3,29 | 663 MB / 47,3 °C |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: no aplica VRAM de GPU; el modelo se ejecuta en NPU Hexagon. El binario ocupa 2,91 GB (AR=1) o 2,26 GB (AR=64) y el RSS medido es de 663 MB en QCS6490.
- GPU recomendadas: no aplica; el artefacto esta compilado para NPU Hexagon (HTP v68 en QCS6490 DragonWing).
- Compatibilidad con GPU consumer: no; los binarios QNN estan orientados a hardware Qualcomm Hexagon.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` con el script `run_gemma4_qc.py` incluido en el repo; descarga via `huggingface-hub`.
- Latencia y throughput: 68,40 tokens/s en prefill (`pp128`) y 3,29 tokens/s en generacion (`tg32`) sobre QCS6490 en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-QC | no disponible (base E4B) | 1024 | QNN / Hexagon NPU | Apache-2.0 | Hugging Face |
| google/gemma-4-E4B-it | no disponible (base E4B) | no disponible | safetensors u otro formato original | Apache-2.0 | Hugging Face |
| Alternativas cuantizadas para NPU Qualcomm de la misma familia | no disponible | no disponible | QNN | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas de la misma categoria (mismo tamano o misma tarea en NPU Qualcomm).

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, insuficiente para tareas que requieran ventanas largas.
- Sin soporte de vision ni audio: las torres correspondientes se han omitido en esta compilacion.
- Solo ejecutable en hardware Qualcomm Hexagon con `onnxruntime-qnn`; no es portable a GPU o CPU convencionales en este formato.
- Throughput de generacion bajo (3,29 tokens/s en QCS6490), lo que limita su uso en aplicaciones interactivas de tiempo real.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0 heredada del modelo base; verificar los terminos de uso de Gemma 4 de Google en el modelo original antes de uso comercial.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- El repo no incluye informacion sobre el proceso de entrenamiento ni evaluaciones de calidad del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-QC
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks del repo: BENCHMARKS.md (referenciado en la model card)
- Licencia: LICENSE (Apache-2.0) y NOTICE en el repositorio
