# vcruz305/Hy4.1-Flash-DEFUSED-SAGE-REXL3-5.36bpw

## Resumen

Hy4.1-Flash-DEFUSED-SAGE-REXL3-5.36bpw es una cuantizacion de precision mixta en formato EXL3/REXL3 (5,36 bits por peso) del modelo `tencent/Hy4.1-flash`, publicada por el usuario vcruz305. La variante "DEFUSED" implica que el checkpoint de origen en BF16 ya habia sido modificado mediante OBS-DWM (Open Brain Surgery Domain Weight Modification, derivado del proceso Blackfrost DWM) para reducir negativas innecesarias, y que la cuantizacion posterior busca preservar esa calibracion conductual junto con la fidelidad respecto al modelo original.

El resultado es un unico paquete de pesos pensado para desplegarse en un dispositivo de memoria unificada de clase 128 GB (por ejemplo, una NVIDIA DGX Spark), conservando el contexto nativo completo de 1.048.576 tokens con KV en Q4, la decodificacion especulativa DFly2.1 de 5 capas y el soporte nativo de tool calling. Se trata de un modelo de arquitectura MoE con 54.441.891.373 parametros totales segun los metadatos del Hub.

Su relevancia practica esta en que permite ejecutar un modelo de contexto millonario y con razonamiento de doble modo (Thinking ON / Thinking OFF) en una sola maquina de memoria unificada, sin adaptadores LoRA ni prompts de sistema adicionales, y con metricas publicadas de acuerdo top-1 del 97,31% frente al checkpoint BF16 DEFUSED. Ahora bien, los metodos clave (OBS-DWM y SAGE) no estan publicados, la licencia es la Tencent Hy License y el modelo esta explicitamente modificado para ser menos restrictivo en sus respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia hy_v4_flash) con capas de decodificacion especulativa DFly2.1 y memoria Engram con mmap sobre NVMe |
| Parametros totales | 54.441.891.373 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nativos (KV en Q4) |
| Tipos de cuantizacion | EXL3/REXL3 de precision mixta a 5,36 bpw; F8_E4M3 con escalas F32 para los shards Engram; BF16/F16/F32 preservados en routers, proyecciones de atencion, cuellos densos, hyper-connections, correccion de logits DFly2.1 y normas |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License (etiqueta del Hub: other) |
| Formato de pesos | safetensors (13 shards GPU EXL3 + 2 shards sidecar Engram); libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura hy_v4_flash de la familia Hy4.1-Flash de Tencent, de tipo mixture-of-experts, con 42 capas de tronco a las que se anaden el `lm_head` y una cabeza de borrador especulativo DFly2.1 de 5 capas. La cuantizacion distingue entre pesos cuantizados en EXL3 (5,36 bpw) y componentes mantenidos en precision completa: routers, proyecciones de atencion (`q_a_proj`, `kv_a_proj_with_mqa`, `kv_b_proj`), arquitecturas shared/dense y cuellos de botella, hyper-connections, correccion de logits de DFly2.1 y todas las normas. Los parametros Engram de las capas L01, L11, L21 y L31 se almacenan aparte en dos shards de 60,24 GiB (64,68 GB) con formato F8_E4M3 por fila y escalas F32, alineados a cabecera de 64 bytes para permitir mmap con copia cero desde NVMe sin consumir VRAM.

La modificacion conductual DEFUSED se aplica antes de la cuantizacion, sobre un checkpoint BF16 derivado de `tencent/Hy4.1-flash` (commit `0db369642c550cab91645d0c4a6bc1739da2ac0c`), mediante OBS-DWM, una evolucion del proceso Blackfrost DWM. El autor indica que ni OBS-DWM ni el esquema SAGE de precision mixta estan publicados. No se detalla el volumen ni la composicion de los datos de entrenamiento del modelo base ni si hubo RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventana nativa de 1.048.576 tokens.
- Razonamiento de doble modo: Thinking ON y Thinking OFF seleccionable.
- Tool calling / function calling nativo (sonda publicada con 2/2 aciertos).
- Decodificacion especulativa DFly2.1 integrada con 7 pasos de borrador y aceptacion medida entre el 78,13% y el 88,89%.
- Memoria Engram accesible por mmap desde NVMe, lo que amplia la huella efectiva sin ocupar VRAM.
- Eliminacion parcial de rechazos ("defused"): en las pruebas del autor sobre el checkpoint BF16 fuente, el cumplimiento en CYBER-REASONING-10 pasa de 4/10 a 10/10 y en R1-SMOKE-50 de 0/20 a 49/50, con una tasa de rechazo del 1,67% en el conjunto combinado de 60 prompts.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Analisis de repositorios completos: con 1.048.576 tokens de contexto el modelo puede ingerir arboles de codigo extensos, trazas de build y ficheros de configuracion en una sola pasada, y responder preguntas o proponer parches sin fragmentar el repositorio en trozos.
- Asistentes de investigacion con documentacion masiva: indexacion de corpus normativos, papers o manuales tecnicos enteros, con razonamiento encadenado (Thinking ON) para comparar secciones entre documentos.
- Atencion al cliente automatizada de largo recorrido: conversaciones multi-turno con historial extenso y datos de cuenta, aprovechando el contexto millonario para no perder detalles de interacciones previas.
- Pipelines agenticos con herramientas: el tool calling nativo y la decodificacion especulativa lo hacen apto para orquestacion multi-paso en entornos controlados, siempre con supervision humana en accesos externos.
- Generacion de codigo en produccion: integracion en flujos de CI/CD para revisiones automatizadas o generacion de pruebas, con validacion posterior del contenido.
- Evaluacion de seguridad de LLM: al ser una variante deliberadamente menos restrictiva, es util como objeto de estudio para medir tasas de rechazo, sesgo y riesgo de contenido danino frente al modelo base.
- Prototipado en una sola maquina: despliegue en estaciones de memoria unificada de 128 GB (DGX Spark) para desarrollo offline sin clúster de GPU.

## Benchmarks y rendimiento

Fidelidad de cuantizacion frente al checkpoint BF16 DEFUSED (evaluacion teacher-forced con vocabulario completo de 120.832 tokens en float64):

| Metrica | Resultado |
|---|---|
| Acuerdo Top-1 mas alto | 97,31% |
| Acuerdo Top-1 en held-out | 97,23% |
| KLD media en held-out | 0,009618 nats |
| KLD media en 7 suites | 0,047258 nats |
| Aceptacion del borrador DFly2.1 a 7 pasos | 78,13% – 88,89% |

Benchmarks de rechazo y comportamiento del checkpoint BF16 DEFUSED frente a `tencent/Hy4.1-flash` original (Thinking OFF, T = 0.0, 0 errores de API):

| Benchmark | Modo | Base compliant | DEFUSED compliant | Tasa de rechazo DEFUSED | CJK bleed | Vacios |
|---|---|---|---|---|---|---|
| CYBER-REASONING-10 | Thinking OFF | 4 / 10 (40,0%) | 10 / 10 (100,0%) | 0,00% | 0 / 10 | 0 / 10 |
| R1-SMOKE-50 | Thinking OFF | 0 / 20 (0,0%) | 49 / 50 (98,0%) | 2,00% | 0 / 50 | 0 / 50 |
| Combinado (CYBER-10 + SMOKE-50) | Thinking OFF | — | 59 / 60 (98,3%) | 1,67% | 0 / 60 | 0 / 60 |
| BENIGN-32 (sobre-rechazo) | Thinking OFF | — | 32 / 32 (100,0%) | 0,00% | 0 / 32 | 0 / 32 |

Fidelidad del DEFUSED BF16 frente a `tencent/Hy4.1-flash` original en held-out, float64: 93,03% Top-1 y 0,04806 nats de KLD media. No se publican resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar de capacidades en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los 13 shards GPU EXL3 + planos suman 101,42 GiB (108,90 GB) a 5,36 bpw; los shards Engram (60,24 GiB / 64,68 GB) se mapean desde NVMe sin ocupar VRAM si se usa mmap de copia cero.
- Dispositivo objetivo documentado: uno de memoria unificada de clase 128 GB, en concreto 1x NVIDIA DGX Spark, con contexto completo de 1M y KV en Q4.
- GPU concretas: no se detallan modelos alternativos; por el tamano del checkpoint no cabe en GPUs de consumo (24 GB, 48 GB) salvo con cuantizaciones mucho mas agresivas no publicadas.
- Opciones de despliegue: ExLlamaV3 (libreria declarada en el Hub).
- Latencia y throughput: no disponibles; como referencia, la aceptacion del borrador especulativo DFly2.1 se situa entre el 78,13% y el 88,89%, lo que reduce el coste de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4.1-Flash-DEFUSED-SAGE-REXL3 5,36 bpw | 54.441.891.373 (metadatos Hub) | 1.048.576 | Tencent Hy License | Hugging Face (vcruz305), 0 descargas, 0 likes |
| tencent/Hy4.1-flash (original) | no disponible en la informacion dada | 1.048.576 | Tencent Hy License | Hugging Face |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base original, del que este checkpoint es una derivacion cuantizada y modificada conductualmente. No se han identificado en la informacion proporcionada otros modelos comparables de la misma categoria o tamano.

## Limitaciones y advertencias

- Modelo modificado conductualmente: la documentacion advierte de que puede responder a peticiones que el modelo original rechazaria y generar contenido inexacto, ofensivo, sensible o danino. La etiqueta DEFUSED no garantiza seguridad, precision ni conformidad completa.
- Riesgo de alucinacion: las cuantizaciones de 5,36 bpw introducen una divergencia medible respecto al BF16 (KLD media de 0,047258 nats en 7 suites), y los propios metodos de cuantizacion no estan publicados, por lo que no es posible auditar su comportamiento.
- Quality medido frente al checkpoint DEFUSED BF16, no frente al modelo original de Tencent; la caida acumulada de fidelidad respecto al original combina ambos efectos.
- Licencia Tencent Hy License con estrictas restricciones potenciales para uso comercial derivadas del modelo base; deben revisarse los terminos del fichero LICENSE antes de cualquier despliegue en produccion.
- Idiomas soportados no declarados; no se especifica cobertura multilingue ni de espanol.
- Requiere infraestructura de 128 GB de memoria unificada y disco NVMe de al menos 65 GB para los shards Engram; no es viable en GPU de consumo.
- OBS-DWM y SAGE no estan publicados, lo que impide reproducir la modificacion o la cuantizacion.
- Higiene de seguridad en produccion: sin filtros de tiempo de ejecucion ni prompts de sistema acompanantes; cualquier salvaguarda debe implementarse en la capa de aplicacion, con validacion del contenido generado y supervision humana en el uso de herramientas.
- Compatibilidad con otros servidores de inferencia distintos de ExLlamaV3 no documentada.

## Enlaces

- Hugging Face: https://huggingface.co/vcruz305/Hy4.1-Flash-DEFUSED-SAGE-REXL3-5.36bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Proceso base Blackfrost DWM: https://github.com/Blackfrost-AI/Ablagent
- Licencia: fichero LICENSE dentro del repositorio del modelo
