# Xylolabs/kanana-2-v-decide-3b-2611-QC

## Resumen

Kanana-2-v-decide-3b-2611 en formato QC es una compilación precompilada de los pesos del modelo de decisión multimodal (Embedding Decision Model, EDM) de Kakao para la NPU Hexagon HTP v68 de Qualcomm en la plataforma QCS6490 DragonWing. No genera texto libre: codifica conjuntamente el estado (texto, JSON o conversación, opcionalmente con imágenes) y la pregunta, y puntúa cada respuesta candidata mediante similitud coseno y softmax, devolviendo una distribución de probabilidad calibrada. El paquete, publicado por Xylolabs bajo el ID `Xylolabs/kanana-2-v-decide-3b-2611-QC`, está pensado para ejecutarse en hardware embebido con ONNX Runtime QNN, sin GPU.

El modelo base es `kakaocorp/kanana-2-v-decide-3b-2611`, que combina el modelo de lenguaje Kanana-2-3b con el codificador de visión Kanana. Esta réplica cuantizada ocupa 3,1 GB en el repositorio e incluye un codificador de visión de 384x384 en W8A16 (694,7 MB) y un backbone de decisión de 32 capas en W4A16 con proyecciones down selectivas en W8 (1.701,9 MB), distribuido en cuatro shards con AR=64 y dos FastRPC Protection Domains.

Su relevancia ahora radica en que permite ejecutar en NPU de gama embebida (QCS6490, con ≈1 GB de pesos en precisión mixta) un modelo de decisión multimodal que en PyTorch BF16 requeriría bastante más memoria, manteniendo una paridad declarada de 0,9992 de similitud coseno media en embeddings y 6/6 decisiones correctas frente al modelo oficial, con una latencia de 1.021,9 ms en el codificador de visión y 69,37 tok/s de prefill en el backbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language encoder-decoder de decision (EDM): codificador de vision 384x384 con gated-attention + backbone transformer de 32 capas |
| Parametros totales | 3B (modelo base); no se detalla el desglose de parametros por componente |
| Parametros activos | no disponible (no es MoE de acuerdo con la informacion disponible) |
| Longitud de contexto | 1.024 tokens en el benchmark de la NPU; hasta 20.480 tokens segun la model card del modelo base |
| Tipos de cuantizacion | W8A16 (vision encoder), W4A16 con proyecciones down selectivas W8 (backbone) |
| Idiomas soportados | ko, en |
| Licencia | kanana-open-license (`other`) |
| Formato de pesos | ONNX compilado para QNN / Hexagon HTP v68 (libreria onnxruntime) |

## Arquitectura y entrenamiento

El modelo es un Embedding Decision Model (EDM) construido sobre Kanana-2-v-3b: la parte de lenguaje es Kanana-2-3b y la parte visual es el codificador de vision de Kanana. En lugar de generar tokens, el EDM codifica el estado de entrada (texto, JSON estructurado o conversacion, con hasta 10 imagenes opcionales) y cada respuesta candidata de forma independiente en un espacio de embeddings compartido. La probabilidad de cada candidato se obtiene aplicando softmax a las similitudes coseno entre el embedding de la consulta y los de los candidatos.

La cuantizacion de Xylolabs reduce el coste computacional y de memoria: el codificador de vision se convierte a W8A16 y el backbone de 32 capas a W4A16 con proyecciones down selectivas en W8, repartido en cuatro shards con AR=64 y ejecutado sobre dos Protection Domains FastRPC en Hexagon HTP v68 (`soc_model=93`, `vtcm_mb=2`). El pipeline cubre tres tipos de pregunta: *choice* (elegir una opcion), *noul* (si/no) y *score* (escalas ordinales). No se especifican en la informacion disponible los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Clasificacion zero-shot y decision con puntuaciones de probabilidad calibradas sobre un conjunto arbitrario de opciones.
- Tres tipos de tarea: choice, noul (si/no) y score (escala ordinal).
- Entrada multimodal: texto, JSON estructurado, conversaciones con role-play y hasta 10 imagenes por peticion.
- Multiples preguntas por solicitud, cada una con su distribucion de probabilidad completa sobre las opciones suministradas.
- Soporte coreano e ingles.
- No es un modelo generativo: no produce texto libre, por lo que no ofrece tool calling, agentes ni razonamiento multi-paso.
- Funciona en NPU Hexagon HTP v68 (QCS6490 DragonWing) via ONNX Runtime QNN, con un runner Python incluido.

## Casos de uso

- Moderacion de contenido en dispositivos edge: el modelo puede clasificar texto e imagenes (hasta 10 por peticion) en categorias de seguridad mediante *choice*, ejecutandose en NPU sin salir del dispositivo.
- Enrutado y triaje de tickets de soporte: dado un JSON con metadatos del ticket y una lista de categorias o colas, el modelo devuelve probabilidades calibradas para elegir la categoria correcta, útil en flujos donde hay que umbralizar la confianza.
- Puntuacion de calidad de respuestas en un pipeline de evaluacion: con preguntas de tipo *score* sobre escala ordinal, se puede automatizar la evaluacion de salidas de otros modelos sin generar juicios libres.
- Control de acceso y verificacion de acciones: el modelo responde si/no (*noul*) a preguntas del tipo "¿cumple esta solicitud con la politica?", integrable en sistemas de decision en tiempo real.
- Seleccion de respuesta en agentes: en un agente que genera varias opciones, el EDM sirve como componente de desempate o verificador de consistencia, ejecutandose en paralelo en NPU con latencias de milisegundos (1.021,9 ms en el vision encoder y 69,37 tok/s de prefill en el backbone).
- Clasificacion multilingue en coreano e ingles sobre edicion de formularios o documentos: el modelo admite estado en JSON y opciones arbitrarias, por lo que puede clasificar campos o solicitudes con probabilidades calibradas.
- Deteccion de intencion desde imagen y texto: con hasta 10 imagenes, puede decidir si una captura o foto corresponde a una clase concreta, util en aplicaciones de inspeccion visual de bajo consumo.

## Benchmarks y rendimiento

Los benchmarks publicados en la model card del paquete QC miden latencia y paridad frente a PyTorch BF16 sobre QCS6490 DragonWing (Radxa Dragon Q6A, 12 GiB LPDDR5, QNN HTP v68 `burst`, contexto 1.024). No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Componente | Precision | Tamano (MB) | Latencia / Velocidad | Paridad vs HF BF16 |
|---|---:|---:|---:|---:|
| Vision encoder (384x384) | W8A16 | 694,7 | 1.021,9 ms mediana | 0,9866 coseno |
| Backbone de decision 32L (2-PD, AR=64) | W4A16 + W8 selectivo | 1.701,9 | 69,37 tok/s prefill | 0,9992 coseno medio en embeddings, 6/6 decisiones |

La model card del modelo base menciona que Kanana-2-v-decide-3b-2611 obtiene la media mas alta (61,23) entre los modelos comparados en Decision Index y Decision Index Vision, incluyendo la mejor puntuacion en Decision Index Vision. No se detallan en la informacion proporcionada los resultados por caso.

## Requisitos de hardware

- VRAM/RAM: los componentes suman 694,7 MB (codificador de vision) + 1.701,9 MB (backbone) ≈ 2,4 GB de pesos; el repositorio completo ocupa 3,1 GB. El hardware de referencia dispone de 12 GiB LPDDR5.
- Hardware objetivo: QCS6490 DragonWing con Hexagon HTP v68 (`soc_model=93`, `vtcm_mb=2`), dos FastRPC Protection Domains.
- GPU de escritorio: no disponible; el paquete esta compilado solo para QNN/NPU. Para ejecutar el modelo base en GPU se necesita el modelo oficial en PyTorch.
- Opciones de despliegue: ONNX Runtime QNN (`onnxruntime-qnn`) con el runner `run_kanana_v_decide_qcs6490.py` incluido, o vLLM v0.36.0rc0 o superior a traves del endpoint `/v1/systemone` para el modelo base.
- Rendimiento medido en la NPU: 1.021,9 ms mediana en el codificador de vision; 69,37 tok/s de prefill en el backbone; contexto de 1.024 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento declarado |
|---|---|---|---|---|---|
| Kanana-2-v-decide-3b-2611 QC (este) | 3B | 1.024 en benchmark; 20.480 en model card | kanana-open-license | ONNX QNN para QCS6490 | Paridad 0,9992 coseno en embeddings, 6/6 decisiones, 1.022 ms vision |
| Kanana-2-v-decide-3b-2611 (base) | 3B | 20.480 tokens, hasta 10 imagenes | kanana-open-license | PyTorch, vLLM | Media 61,23 en Decision Index/Vision |
| Kakaocorp Kanana-2-3b (LLM base) | 3B | no disponible | kanana-open-license | Hugging Face | no disponible |

No hay disponibles en la informacion proporcionada otros modelos EDM comparables de terceros con los que establecer una comparativa numerica detallada.

## Limitaciones y advertencias

- No es un modelo generativo: no responde con texto libre ni mantiene conversacion abierta; solo puntua opciones predefinidas por el usuario.
- Contexto limitado en la ejecucion QNN: 1.024 tokens de contexto en el benchmark; el limite de 20.480 tokens corresponde al modelo base y no necesariamente a esta compilacion.
- Solo coreano e ingles; el rendimiento en otros idiomas no esta documentado.
- Paridad imperfecta: el vision encoder se aleja del modelo BF16 (0,9866 de similitud coseno), por lo que en imagenes puede haber diferencias en las probabilidades.
- Licencia kanana-open-license de Kakao Corp.: el uso comercial puede estar restringido; es necesario revisar `LICENSE` y las `Guidelines for Responsible AI` de Kakao, que tambien aplican a terceros a los que se pasen los ficheros.
- Es un proyecto comunitario de Xylolabs, no afiliado a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son marcas registradas.
- No se han documentado sesgos especificos, tasas de alucinacion (no hay generacion libre) ni comportamientos de seguridad en la informacion disponible.
- El paquete solo funciona en QCS6490 DragonWing con HTP v68; no es portable a otras NPU o GPUs sin recompilacion.
- No se dispone de informacion sobre el dataset de entrenamiento ni sobre el proceso de alineamiento del modelo base.

## Enlaces

- [Modelo en Hugging Face (Xylolabs/kanana-2-v-decide-3b-2611-QC)](https://huggingface.co/Xylolabs/kanana-2-v-decide-3b-2611-QC)
- [Modelo base: kakaocorp/kanana-2-v-decide-3b-2611](https://huggingface.co/kakaocorp/kanana-2-v-decide-3b-2611)
- [Blog de Kakao (coreano)](https://tech.kakao.com/posts/846)
- [Demo en Hugging Face Spaces](https://huggingface.co/spaces/kakaocorp/kanana-2-v-decide-3b-2611)
- [Guia de ejecucion en Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/kanana-2-v-decide-3b-2611-qc/)
- [Repositorio de benchmarks en NPU de Xylolabs](https://github.com/XylolabsInc/npu-benchmarks)
- [Repositorio tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Pull request de vLLM #68878](https://github.com/vllm-project/vllm/pull/68878)
- [Documentacion de vLLM para modelos de decision estructurada](https://docs.vllm.ai/en/latest/models/structured_decisions_models/#kanana-2-v-decide)
- [Guia de IA responsable de Kakao](https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI)
