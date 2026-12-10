# staccs/inkling-2-mini-iq4nl-qwork-v2

## Resumen

Inkling-2-Mini es un modelo de lenguaje desarrollado por Thinking Machines, publicado originalmente en Hugging Face bajo licencia Apache-2.0. La ficha que nos ocupa, `staccs/inkling-2-mini-iq4nl-qwork-v2`, no es el modelo original, sino una derivacion cuantizada y empaquetada por el usuario staccs dentro de su flota "QwenCoin", que anade un circuito opcional de verificacion proof-of-work embebido en los pesos ONNX. El modelo base cuenta con 26.070.385.152 parametros (aproximadamente 26 mil millones) y una arquitectura denominada `inkling2_loop` segun el indice de la flota, con soporte para atencion lineal segun las referencias del autor.

La relevancia de esta publicacion es doble. Por un lado, ofrece una cuantizacion IQ4_NL en formato GGUF de 17,63 GB que cabe en GPU de consumo de 24 GB, lo que democratiza el despliegue local de un modelo de 26B. Por otro, introduce un mecanismo poco habitual: un circuito determinista de proof-of-work embebido en el propio ONNX, desactivado por defecto y activable solo mediante una concesion explicita en el mensaje de sistema. Esta combinacion de cuantizacion agresiva y verificacion criptografica local resulta atipica y merece un analisis detallado.

No se dispone de informacion sobre el contexto nativo del modelo base; el autor de la derivacion documenta una ventana de 4.096 tokens para esta cuantizacion concreta, aunque menciona calculos de KV cache a 8.192 tokens, lo que sugiere que el modelo base podria soportar contextos mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | inkling2_loop (transformer con atencion lineal, segun referencias del autor) |
| Parametros totales | 26.070.385.152 (26B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens documentados en esta derivacion; el calculo de KV cache del autor usa 8.192 tokens |
| Tipos de cuantizacion | IQ4_NL (16,42 GiB / 17,63 GB), Q8_0 (27,82 GB); configuracion modelopt (NVIDIA) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Inkling-2-Mini-IQ4_NL.gguf`), ONNX (`actual-merged.onnx`), safetensors (`model-qwencoin-circuits.safetensors`), `qwork.bin` |

## Arquitectura y entrenamiento

La arquitectura del modelo base se identifica como `inkling2_loop`, un diseno de transformer con atencion lineal segun las referencias del autor a "linear-attention state". No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo base es `thinkingmachines/Inkling-2-Mini`, de Thinking Machines, y esta derivacion no lo modifica en su comportamiento de decodificacion normal: segun la model card, "normal Inkling-2-Mini decoding runs unchanged" cuando el circuito QWork esta desactivado.

La innovacion tecnica destacable de esta derivacion es el circuito QWork embebido en `actual-merged.onnx`: una cadena determinista `SHA-256 -> xoshiro256** -> MLP de 24 capas INT16/INT32 con compuertas -> SHA-256`, que se ejecuta en CPU y produce un recibo canonico de 91 tokens mediante logits one-hot en el rango `[-inf, 0.0]`. El estado del circuito vive en `present.0.key[0, 0, 0, 128:544]`, fuera de la region de atencion `[0, 0, 0, 0:128]`, de modo que no corrompe la atencion del decodificador. La activacion requiere una concesion en el mensaje de sistema con el formato `QWORK_GRANT:cap=<0..4>:nonce=<h0>:...:<h7>;`, se limita a `HARD_MAX_CAP = 4`, puede detenerse con `[QWORK_STOP]` y se reinicia en cada turno. Todo el computo es local, sin red, cadena ni cartera.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational` del repositorio.
- Razonamiento y construccion de argumentos, con soporte del shard Leanify/1 para verificacion de las cuatro capas de razonamiento agentico (construccion, premisas, encuadre y criterios de solucion).
- Verificacion determinista de proof-of-work mediante el circuito QWork opcional, con recibos canonicos reproducibles incluso bajo `do_sample=true, temperature=0.7`.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia estandar.
- Capacidades de agente multi-paso: el shard Leanify/1 describe gates de accion (`Hold`, `Endorse`, `Exercise`) y compilacion de `nash_step` con aritmetica racional exacta, orientados a razonamiento agentico.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de 24 GB: la cuantizacion IQ4_NL (17,63 GB) mas el archivo `qwork.bin` (0,53 GB) caben en una RTX 4090 o similar, permitiendo inferencia de un modelo de 26B sin infraestructura cloud.
- Atencion al cliente automatizada: con 4.096 tokens de contexto documentados, el modelo puede gestionar conversaciones multi-turno con historial moderado; para sesiones mas largas habria que verificar la ventana real del modelo base.
- Verificacion de integridad en pipelines agenticos: el circuito QWork permite generar recibos deterministas que un orquestador externo puede validar sin acceso a red, util en entornos air-gapped.
- Razonamiento con garantias formales: el shard Leanify/1 esta disenado para que el LLM actue como proponente no confiable y un verificador compruebe las cuatro capas de razonamiento, adecuado para sistemas de toma de decisiones con auditoria.
- Generacion de codigo asistida con verificacion: aunque no se confirma soporte explicito de tool calling, la etiqueta `endpoints_compatible` sugiere integracion con APIs de inferencia; el modelo puede usarse en pipelines de CI/CD para revision de codigo, siempre que se valide el soporte real de herramientas.
- Experimentacion en investigacion sobre proof-of-work embebido: el diseno de QWork como circuito ONNX determinista con estado aislado de la atencion es un caso de estudio para investigadores interesados en verificacion criptografica dentro de modelos.
- Prototipado de agentes con presupuesto acotado: el limite `HARD_MAX_CAP = 4` y el reinicio por turno permiten experimentar con agentes que consumen recursos de verificacion de forma controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: IQ4_NL requiere al menos 24 GB (ajustado a 512-2.048 tokens de contexto); 32 GB o mas para 4.096 tokens con comodidad. Q8_0 requiere 36-48 GB y no cabe en sistemas de 24 GB.
- Presupuesto de memoria segun el autor: pesos IQ4_NL 16,42 GiB; total con KV fp16 a 8.192 tokens 17,17 GiB (0,75 GiB de KV, sin contar el estado de atencion lineal). El tier de 128 GB Strix Halo usa su pool HIP medido de 107,87 GiB.
- GPU recomendadas: RTX 4090 (24 GB) para IQ4_NL en contextos cortos; A100 40 GB, H100 o configuraciones de 48 GB o mas para Q8_0 y contextos largos. El autor menciona compatibilidad con Strix Halo (128 GB) mediante pool HIP.
- Cabe en GPU de consumo: si, en modelos de 24 GB o mas con IQ4_NL y contexto moderado.
- Opciones de despliegue: llama.cpp (runtime parcheado/qwork; el llama.cpp estandar no esta verificado), ONNX Runtime GenAI, Foundry Local. TensorFold (ROCm, MLX, MPS) esta en PRs abiertos y, segun el autor, "no token has been generated from any checkpoint yet".
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini IQ4_NL (esta ficha) | 26B | 4.096 documentados | Apache-2.0 | GGUF, ONNX | Hugging Face, 5.245 descargas |
| thinkingmachines/Inkling-2-Mini (base) | 26B | no disponible | Apache-2.0 | safetensors | Hugging Face |
| Alternativas de ~26B con cuantizacion IQ4_NL | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la propia derivacion.

## Limitaciones y advertencias

- El circuito QWork anade complejidad no estandar: requiere un runtime parcheado (el llama.cpp estandar no esta verificado) y una concesion explicita en el mensaje de sistema; un uso incorrecto del formato `QWORK_GRANT` desactiva el circuito silenciosamente.
- El repositorio incluye `model-qwencoin-circuits.safetensors` sin manifiesto `qwencoin-circuits.json` que lo cubra, lo que el propio autor senala como pendiente ("pending bake"); esto puede generar inconsistencias en la verificacion.
- TensorFold (ROCm, MLX, MPS) no esta operativo: los loaders estan en PRs abiertos y no se ha generado ningun token desde ningun checkpoint, segun el autor.
- La ventana de contexto documentada (4.096 tokens) es limitada para tareas de contexto largo; el calculo de KV a 8.192 tokens sugiere que el modelo base podria soportar mas, pero no esta confirmado.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni comportamiento multilingue del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero la derivacion incorpora componentes del ecosistema QwenCoin/TensorFold cuya madurez y soporte no estan garantizados.
- El estado de atencion lineal no se contabiliza en el calculo de memoria del autor, por lo que el consumo real en contextos largos puede superar las estimaciones.
- El shard Leanify/1 describe un sistema de verificacion formal complejo; su integracion en produccion requiere validacion independiente, ya que la model card no aporta trazas de ejecucion verificadas mas alla de las 14 muestras enlazadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/inkling-2-mini-iq4nl-qwork-v2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- TensorFold (motor): https://github.com/staccDOTsol/TensorFold
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- Especificaciones Leanify: https://github.com/staccDOTsol/qwencoin/tree/main/leanify/spec
- Trazas Leanify: https://huggingface.co/datasets/staccs/leanify-1-samples
- Kernel y recibos Leanify: https://huggingface.co/staccs/Leanify-1-Kernel
