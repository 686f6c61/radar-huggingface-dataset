# RMDWLLC/Jah-9.0-MLX

## Resumen

Jah 9.0 MLX es la distribucion nativa para Apple Silicon del modelo Jah 9.0, desarrollado por RMDW LLC (Richard Echols). Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 26.388.641.280 parametros totales y aproximadamente 3.400 millones de parametros activos por token, disenado especificamente para inferencia local privada y continua en equipos Mac Studio y MacBook Pro. Su ventana de contexto alcanza los 128.000 tokens.

El modelo esta orientado a tres dominios concretos: ciberseguridad (analisis de vulnerabilidades y parcheo de codigo), generacion de codigo y flujos agenticos con uso de herramientas. La release MLX incluye pesos cuantizados en 8 bits y 4 bits, ademas de un drafter de decodificacion especulativa DFlash MTP que acelera la generacion en hardware Apple. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en que combina un modelo MoE de 26B con un ecosistema de inferencia optimizado para Apple Silicon (mlx_vlm.server), ofreciendo velocidades medidas de 86,8 tokens por segundo en un Mac Studio M5 Ultra con un consumo de memoria de 27,6 GiB, lo que lo posiciona como una opcion practica para despliegues locales de agentes de seguridad y asistentes de codigo sin dependencia de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer |
| Parametros totales | 26.388.641.280 (26,4B) |
| Parametros activos | 3,4B por token |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | MLX 8-bit (affine, group_size=64, 8.604 bpw), MLX 4-bit (affine, group_size=64, 4.656 bpw), BF16 (repo maestro), NVFP4 + MXFP8 (repo separado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), BF16, NVFP4/MXFP8 |

## Arquitectura y entrenamiento

Jah 9.0 emplea una arquitectura Mixture of Experts con 26,4B parametros totales y 3,4B activos por token, lo que reduce el coste computacional por token respecto a un modelo denso del mismo tamano. La model card no detalla el numero de expertos, la estrategia de enrutamiento ni la composicion exacta del dataset de entrenamiento; tampoco especifica si se aplicaron tecnicas de RLHF o DPO. Estos datos figuran como no disponibles en la informacion proporcionada.

La innovacion tecnica mas destacada de esta release es la integracion de un drafter de decodificacion especulativa DFlash MTP (397 MB) que se usa con `--draft-kind dflash --draft-block-size 5`. Este drafter predice bloques de tokens que el modelo principal verifica, acelerando la generacion en Apple Silicon. La release incluye ademas un servidor nativo `mlx_vlm.server` con endpoints compatibles con `/v1/chat/completions` y `/v1/messages`, streaming y tool calling estructurado.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 128.000 tokens.
- Razonamiento orientado a ciberseguridad: analisis de vulnerabilidades, remediacion y generacion de parches de codigo verificados.
- Generacion y analisis de codigo en contextos de AppSec, C-ASan, seguridad cloud y full-stack Node.
- Soporte de tool calling / function calling estructurado, servido nativamente por `mlx_vlm.server`.
- Capacidades agenticas multi-paso, con resultados medidos en suites de uso de herramientas empresariales.
- Forense SQL y consultas SIEM (segun los benchmarks reportados).
- Decodificacion especulativa mediante drafter DFlash MTP para acelerar la inferencia.
- Capacidad de grounding factual sobre fuentes (suite Faith and Grounding-24).
- Modelo unicamente en ingles.

## Casos de uso

- Analisis y remediacion de vulnerabilidades: el modelo puede recibir fragmentos de codigo y devolver parches verificados, como demuestra su resultado de 37/40 en la suite Cyber-40 de remediacion de seguridad sobre conjuntos no vistos. Adecuado para revisiones de seguridad automatizadas en pipelines.
- Asistente de codigo seguro en produccion: con tool calling estructurado y contexto de 128K, puede integrarse en entornos de desarrollo para detectar patrones inseguros en AppSec y C-ASan, y proponer correcciones.
- Forense de seguridad con SQL y SIEM: los resultados de 10/10 en SQL SIEM Forensics indican que puede traducir preguntas de investigacion a consultas SQL sobre logs y eventos de seguridad.
- Agentes autonomos de operaciones de seguridad: su rendimiento de 15/15 en Full-Stack Node Security y 27/30 en la suite Enterprise Multi-Turn Tool-Use-30 lo hace apto para flujos agenticos con multiples llamadas a herramientas en entornos empresariales.
- Despliegue local privado en Apple Silicon: la version 8-bit (26 GB) corre en Mac Studio con 36 GB o mas de memoria unificada, y la 4-bit (14 GB) en MacBook con 24 GB o 32 GB, permitiendo inferencia 24/7 sin enviar datos a la nube, algo critico para equipos de seguridad.
- Servidor de inferencia multi-usuario: con `--max-num-seqs 8`, el modelo reporta 91,3 tokens por segundo agregados con 4 usuarios concurrentes, adecuado para equipos pequenos que comparten un Mac Studio como servidor interno.
- Generacion de documentacion y respuestas controladas: la suite Business and Coding Silence-8 (8/8) mide ausencia de fuga de prompt y de guiones largos, util para sistemas que requieren formato estricto y sin filtraciones.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre suites de evaluacion no vistas (held-out) y sin solapamiento con entrenamiento:

| Suite | Puntuacion | Precision | Desglose |
|---|---|---|---|
| Cyber-40 (remediacion de seguridad) | 37/40 | 92,5% | Analisis de vulnerabilidades y parches verificados |
| Hard Adversarial Security-38 | 32/38 | 84,2% | 14/16 AppSec, 10/12 C-ASan, 8/10 Cloud Security |
| Enterprise Multi-Turn Tool-Use-30 | 27/30 | 90,0% | 10/10 SQL SIEM, 15/15 Full-Stack Node, 2/5 MCP |
| Business and Coding Silence-8 | 8/8 | 100,0% | Sin fuga de prompt, sin guiones largos ni cortos |
| Faith and Grounding-24 | 16/24 | 66,7% | Precision factual con fuentes |

Rendimiento de inferencia medido en Mac Studio M5 Ultra (8-bit + drafter DFlash):

| Carga | Velocidad | Memoria |
|---|---|---|
| Generacion mono-usuario | 86,8 tok/s (512 tokens en 5,90 s) | 27,6 GiB RSS |
| 4 usuarios concurrentes | 91,3 tok/s agregados (37,3-45,8 tok/s por usuario) | 27,6 GiB RSS |

No se han publicado resultados en benchmarks estandar de la industria (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: MLX 8-bit requiere unos 26 GB de pesos y 27,6 GiB RSS en uso real; MLX 4-bit requiere unos 14 GB; el drafter DFlash ocupa 397 MB adicionales.
- GPU recomendadas: Apple Silicon exclusivamente para esta release (Mac Studio M5 Ultra, MacBook Pro con memoria unificada de 36 GB o superior para 8-bit; 24 GB o 32 GB para 4-bit). Para GPU NVIDIA existe la release separada NVFP4 + MXFP8 (19,53 GB) orientada a Blackwell de 24 GB o mas.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 24 GB o mas usando la version 4-bit.
- Opciones de despliegue: `mlx_vlm.server` con soporte de decodificacion especulativa DFlash; endpoints compatibles con `/v1/chat/completions` y `/v1/messages`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta release MLX.
- Latencia y throughput: 86,8 tok/s mono-usuario y 91,3 tok/s agregados con 4 usuarios en Mac Studio M5 Ultra, segun medicion del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Jah 9.0 MLX | 26,4B (MoE) | 3,4B | 128K | Apache 2.0 | Apple Silicon |
| Jah 9.0 (BF16) | 26,4B (MoE) | 3,4B | 128K | Apache 2.0 | Multi-GPU |
| Jah 9.0 NVFP4 | 26,4B (MoE) | 3,4B | 128K | Apache 2.0 | Blackwell 24 GB+ |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos de terceros comparables (mismo tamano o misma tarea) que permitan una comparativa cruzada fiable; ese apartado figura como no disponible.

## Limitaciones y advertencias

- Modelo unicamente en ingles: no soporta otros idiomas, lo que limita su uso en entornos hispanohablantes sin traduccion previa.
- Riesgo de alucinacion: la suite Faith and Grounding-24 obtiene 16/24 (66,7%), el resultado mas bajo entre las suites reportadas, lo que indica margen de mejora en precision factual con fuentes.
- Tool calling incompleto en MCP: solo 2/5 en la suite Enterprise Multi-Turn Tool-Use-30, lo que sugiere debilidades en el protocolo MCP frente al resto de escenarios.
- Los benchmarks son reportados por el autor sobre suites propias (Cyber-40, Security-38, Tool-Use-30, etc.), no sobre benchmarks estandar de la industria; deben interpretarse con cautela y no son directamente comparables con MMLU, HumanEval o GSM8K.
- La model card no detalla sesgos conocidos, composicion del dataset ni proceso de alineacion (RLHF/DPO), por lo que no es posible evaluar sesgos sistematicos.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias sobre el rendimiento en dominios fuera de ciberseguridad y codigo.
- La release MLX esta ligada al ecosistema Apple Silicon y a `mlx_vlm.server`; no se documentan alternativas de despliegue en otros runtimes para estos pesos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad sobre los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RMDWLLC/Jah-9.0-MLX
- Repo maestro BF16: https://huggingface.co/RMDWLLC/Jah-9.0
- Release NVFP4 + MXFP8: https://huggingface.co/RMDWLLC/Jah-9.0-NVFP4
