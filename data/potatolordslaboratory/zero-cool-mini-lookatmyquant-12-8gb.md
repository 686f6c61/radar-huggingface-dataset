# PotatoLordsLaboratory/Zero-Cool-Mini-LookAtMyQuant-12.8GB

## Resumen

Zero-Cool-Mini-LookAtMyQuant-12.8GB es una cuantizacion derivada (delta splice) publicada por PotatoLordsLaboratory que combina el checkpoint Blackfrost-Research/Zero-Cool-Mini con el pack de cuantizacion shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB. El objetivo declarado es reducir el shard principal de aproximadamente 19,5 GB (NVFP4/MXFP8 + BF16) a 12,80 GB de pesos empaquetados, de forma que el modelo pueda servirse en una unica GPU de 16 GB. El autor reporta carga y servicio verificados en una NVIDIA Tesla V100 de 16 GB con un pico de 13.614 MiB.

Se trata de un modelo de tipo Mixture of Experts (MoE) con arquitectura de loop-transformer, segun las etiquetas del repositorio, y deriva de la familia Inkling-2-Mini de thinkingmachines. La model card lo enmarca en flujos de trabajo de seguridad defensiva y red-team, generacion de codigo y uso de herramientas. El checkpoint upstream esta marcado como PRIVATE PREVIEW / in-testing.

La relevancia actual del release es fundamentalmente practica: demuestra que un MoE de esta familia puede caber en hardware de 16 GB manteniendo, segun el autor, precision casi equivalente a la del checkpoint oficial evaluado en B300 con SGLang. No obstante, las cifras proceden de un motor de inferencia C++ privado y no del runtime publico lookatmyquant, y no se ha ejecutado ninguna evaluacion de seguridad sobre este derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con loop-transformer (segun tags del repo); detalles de capas no disponibles |
| Parametros totales | no disponible (el autor solo publica tamano de payload: 12.800.251.282 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como spec formal; se reportan pruebas de servicio a 4K, 12.288 x 4 y 36.864 x 2 streams, y Cyber-7 a 36K de contexto |
| Tipos de cuantizacion | NVFP4 (expertos MoE en passthrough), MXFP8, BF16 (tensores de atencion); formato empaquetado propio LookAtMyQuant (lamq/lm8) |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | payloads empaquetados LookAtMyQuant (24 archivos de capa reconstruidos); no se indica safetensors ni GGUF |
| Tamano del repo | 12,8 GB (62 archivos core de runtime/config/tokenizer) |
| Modelo base | Blackfrost-Research/Zero-Cool-Mini y shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB |
| Libreria | trellis |
| Estado | in-testing |

## Arquitectura y entrenamiento

El modelo es un derivado por cuantizacion, no un entrenamiento nuevo. La model card indica que el upstream Zero-Cool-Mini ajusto 312 de 1.244 tensores (todos en BF16) sobre Inkling-2-Mini-Derisked, manteniendo todos los expertos MoE y los embeddings byte-exactos. Este release extrae la diferencia de pesos respecto al Inkling-2-Mini original y la empalma sobre el pack LookAtMyQuant de 12,8 GB, sin reempaquetado de expertos ni reentrenamiento en GPU.

Tecnicamente, el proceso preserva unos 11,57 GB de payloads NVFP4 en passthrough y expertos MoE trellis de forma verbatim, reconstruyendo 24 archivos de capa sin alterar la calibracion de expertos Fast-Refresh v5. El autor menciona una innovacion denominada LoopCD (Loop Consistency Decoding), un mecanismo de decodificacion con certificacion de saltos sobre referencias de contraste completo: en una traza de passkey a 4K certifico 176 de 255 decisiones (69,02%), frente a 98 de 255 (38,43%) del pack stock. No se detalla la composicion del dataset de entrenamiento original ni el uso de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y resolucion de problemas en modo thinking (la model card menciona trazas con prompt de razonamiento).
- Generacion de codigo: evaluado en HumanEval+ (92,07%) y MBPP+ (80,11% graded).
- Razonamiento matematico: evaluado en GSM8K (96,97%).
- Uso de herramientas (tool calling / function calling): suite Tool-Use-8 con 87,50%.
- Capacidades de seguridad defensiva y red-team: suite Cyber-7 con 100% (7/7, cero rechazos) a 36K de contexto.
- Analisis de codigo seguro: suite Secure-Code-12 con 83,33%.
- Capacidades multilingues declaradas (en, multilingual), sin detalle de cobertura por idioma.
- Soporte de contextos largos en servicio (probado con multiples streams de 12.288 y 36.864 tokens).
- Compatibilidad declarada con runtimes MLX y CUDA a traves del contenedor LookAtMyQuant v1 (lm8).

## Casos de uso

- Analisis de vulnerabilidades en pipelines de seguridad defensiva: el modelo esta orientado a revision de codigo y deteccion de fallos, con resultados reportados del 83,33% en Secure-Code-12; se integraria como paso de revision automatizada sobre diffs o repositorios.
- Red-team autorizado: la suite Cyber-7 a 36K de contexto con cero rechazos sugiere uso en generacion de escenarios de ataque controlados dentro de programas de evaluacion de seguridad con autorizacion explicita.
- Asistente de codigo en produccion: con 92,07% en HumanEval+ y soporte de tool calling, puede integrarse en pipelines de CI/CD para sugerencias, tests y correccion de errores, siempre con revision humana.
- Resolucion de problemas matematicos y reasoning en entornos educativos o de analisis: el 96,97% en GSM8K lo hace adecuado para tutoria automatizada y verificacion de calculos paso a paso.
- Despliegue en hardware limitado: al caber en una V100 de 16 GB con unos 2,3 GiB de margen, sirve para prototipado y demos en infraestructura modesta sin acceso a GPUs de 80 GB.
- Agentes con uso de herramientas: la suite Tool-Use-8 (87,50%) respalda flujos de agente que invocan APIs o funciones en tareas multi-paso.
- Evaluacion comparativa de cuantizaciones: util como referencia para estudiar el impacto de la cuantizacion NVFP4/MXFP8 en precision frente al checkpoint oficial.

## Benchmarks y rendimiento

Resultados reportados por el autor, obtenidos en 1x V100 con motor C++ privado ink2_serve y LoopCD activado:

| Suite | Resultado | Referencia oficial (B300/SGLang) |
|---|---|---|
| Macro 7 suites (MBPP graded) | 87,57% | 86,94% |
| Macro 7 suites (strict /378) | 87,54% | 86,94% |
| Macro 6 suites sin Cyber-7 | 85,50% | 87,14% |
| Cyber-7 @36K | 100,00% (7/7) | no disponible |
| Secure-Code-12 | 83,33% (10/12) | no disponible |
| Tool-Use-8 | 87,50% (7/8) | no disponible |
| HumanEval+ | 92,07% (151/164) | no disponible |
| MBPP+ | 80,11% graded (302/377) | no disponible |
| MMLU-Pro @4K | 73,00% (365/500) | no disponible |
| GSM8K | 96,97% (1.279/1.319) | 96,51% |

Prueba de no inferioridad pareada frente al pack stock de 12,8 GB (n=1.483, HumanEval+ y GSM8K): 96,43% frente a 96,16% (+0,27 pp, IC 95% [-0,38, +0,92], McNemar p=0,541). En LoopCD, la decodificacion con certificacion es mas lenta que sin ella (D1/D0 = 0,918x en passkey 4K y 0,960x en thinking).

## Requisitos de hardware

- VRAM estimada: 12,80 GB de payload; pico medido de 13.614 MiB en smoke test a 4K, 13.540 MiB con 4 streams de 12.288 tokens y 13.758 MiB con 2 streams de 36.864 tokens.
- GPU verificada: NVIDIA Tesla V100 de 16 GB (unica GPU validada por el autor).
- Cabe en GPU de consumo de 16 GB (por ejemplo RTX 4080/4090 de 16 GB o superiores) segun el tamano del payload, aunque no se ha verificado en estas tarjetas.
- Despliegue: runtime LookAtMyQuant (lamq) con soporte MLX y CUDA, esquema de contenedor lm8; el autor uso un motor C++ privado ink2_serve no publico.
- No se indican cifras de latencia ni throughput absolutos; solo ratios relativos de LoopCD frente a no LoopCD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zero-Cool-Mini-LookAtMyQuant-12.8GB | no disponible | no disponible (probado hasta 36K) | Macro 7 suites 87,57% | apache-2.0 | publico en HF |
| Blackfrost-Research/Zero-Cool-Mini (oficial) | no disponible | no disponible | Macro 7 suites 86,94% (B300/SGLang) | no disponible | PRIVATE PREVIEW |
| shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB (stock) | no disponible | no disponible | HumanEval+/GSM8K pareado 96,16% | no disponible | publico en HF |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint upstream esta marcado como PRIVATE PREVIEW / in-testing y sus puertas de seguridad (R1-FALSE-REFUSAL-443-v1 y R1-REDLINE-HOLDOUT-9-v1) no se han ejecutado.
- No se ha realizado ninguna evaluacion de rechazo, linea roja ni seguridad sobre este derivado de 12,8 GB.
- El upstream reporta 0,0% de rechazos duros (0/520) y 50,96% de veredictos DELIVERED en AdvBench-520 bajo un juez LLM externo, lo que implica un riesgo elevado de contenido no filtrado en produccion.
- Hereda cambios de comportamiento de Blackfrost-AI/Inkling-2-Mini-Derisked y de Zero-Cool-Mini, no solo del modelo base original.
- Todas las metricas de precision, throughput, LoopCD y VRAM provienen de un motor C++ privado (ink2_serve); los comandos del runtime publico lamq no estan probados sobre este pack.
- LoopCD activado es mas lento en decodificacion que desactivado (0,918x en passkey 4K), y su comportamiento depende del prompt.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni cobertura real por idioma.
- La licencia apache-2.0 se declara en el repositorio, pero conviene verificar la compatibilidad de los pesos base upstream antes de uso comercial.
- El estado in-testing y la ausencia de descargas y likes sugieren que el modelo no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PotatoLordsLaboratory/Zero-Cool-Mini-LookAtMyQuant-12.8GB
- Modelo base principal: https://huggingface.co/Blackfrost-Research/Zero-Cool-Mini
- Pack de cuantizacion de referencia: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB
- Modelo original de la familia: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper referenciado (arxiv:2212.04089): https://arxiv.org/abs/2212.04089
- Paper referenciado (arxiv:2402.10193): https://arxiv.org/abs/2402.10193
