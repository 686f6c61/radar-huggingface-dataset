# staccs/MiniCPM5-15B-A2.5B-Qwencoin

## Resumen

MiniCPM5-15B-A2.5B-Qwencoin es un repositorio publicado por el usuario staccs sobre el checkpoint base openbmb/MiniCPM5-15B-A2.5B, un modelo de lenguaje de tipo Mixture of Experts (MoE) con 15.002.556.640 parametros totales y 2.500 millones de parametros activos por token, orientado a generacion de texto, contexto largo, tool calling y despliegue en dispositivos edge. El modelo base pertenece a la familia MiniCPM5 de OpenBMB y se distribuye bajo licencia Apache 2.0, con soporte declarado de ingles y chino.

La particularidad de este repositorio es que no contiene un modelo afinado funcional, sino lo que su autor denomina un "open bake": un intento de incorporar en los pesos circuitos ejecutables (SHA-256, QWork/1 y Leanify/1) sobre el checkpoint base. Segun la propia model card, el estado del bake es "OPEN" y el repositorio no lleva ni el nombre Qwencoin ni Leanify porque el circuito no esta probado en los pesos de este commit. La tabla de compuertas (gate) del autor muestra varios fallos explicitos: el cargador estandar no existe en transformers, la construccion no ha producido tensores y no hay manifiesto de circuitos.

Por tanto, esta ficha describe un artefacto experimental de investigacion, no un modelo listo para produccion. Los unicos datos verificables son los del checkpoint base (arquitectura MoE, 15B totales, 2.5B activos, pesos en bfloat16 de 27.95 GiB en seis ficheros safetensors) y la licencia Apache 2.0 heredada del upstream. Cualquier capacidad adicional atribuida al bake debe considerarse no demostrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia `MiniCPM5MoEForCausalLM` (`model_type: minicpm5_moe`) |
| Parametros totales | 15.002.556.640 |
| Parametros activos | 2.500 millones (aprox., segun el nombre del checkpoint) |
| Longitud de contexto | no disponible (la model card solo etiqueta "long-context" sin cifra) |
| Tipos de cuantizacion | ninguno incluido en el repositorio; solo bfloat16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 (terminos upstream preservados) |
| Formato de pesos | safetensors (bfloat16), 27.95 GiB en 6 ficheros |
| Tamano del repositorio | 33.0 GB |
| Modelo base | openbmb/MiniCPM5-15B-A2.5B (commit `7fb38b9e63b56bf2bf9558a961bccca65fc2d2b6`) |
| Commit del bake | `830f07695e4f5c0ebfe9e474dfbec2a3955b830dc238a95da675eda5a13aa465` |
| Plantilla de chat | ninguna en upstream |
| Estado del bake | abierto (gate no superado) |

## Arquitectura y entrenamiento

El checkpoint base es un transformer con capas de mezcla de expertos: un router aprendido selecciona un subconjunto de expertos por token, de modo que el modelo activa aproximadamente 2.5B de los 15B parametros en cada paso. Esta configuracion busca reducir el coste computacional por token manteniendo la capacidad de un modelo denso de mayor tamano, lo que encaja con el objetivo declarado de despliegue en edge y dispositivos con memoria limitada.

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible: no se detallan el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias. El repositorio de staccs no reentrena el modelo; segun su propia descripcion, el bake "anade el circuito" sin retargetizar, renombrar, ensanchar ni reescalar los tensores base, conservando nombre, dtype, forma y contenido de byte de cada tensor upstream. La innovacion tecnica propuesta (incrustar rutinas SHA-256, QWork/1 y Leanify/1 en rutas residuales no enrutadas del MoE) aparece como trabajo pendiente: la fila `circuit-site` del work list exige colocar los tensores en una ruta compartida que el forward estandar ejecute para cada token, y la fila `forward-reads-circuit` figura como fallida.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y respuesta multi-turno (capacidad heredada del checkpoint base, sin evaluacion publicada en este repositorio).
- Tool calling: la model card menciona la sintaxis nativa `qwen_hermes`/`qwen_hermes_json` con formato `<tool_call>{"name":...,"arguments":...}</tool_call>`, aunque la fila `tool-slot` del work list indica que el cableado de las llamadas `sha256(hex)` y `leanify(fragment)` sigue pendiente.
- Orientacion a contexto largo (etiqueta "long-context" sin cifra concreta).
- Despliegue en edge y dispositivos on-device (etiqueta "edge-ai", "on-device").
- Circuitos ejecutables SHA-256, QWork/1 y Leanify/1: declarados como objetivo del bake, no demostrados en este commit (las compuertas `sha256-trace`, `leanify-trace` y `node-invariant` estan en estado "pending" y `forward-reads-circuit` en "fail").
- Capacidades multimodales, de vision o audio: no disponibles.

## Casos de uso

- Evaluacion de tecnicas de incrustacion de circuitos en pesos: el repositorio sirve como banco de pruebas para investigar si es posible que un forward estandar de un MoE ejecute rutinas deterministas (hash, validacion de terminos) sin anadir un solver en el host. Apto para laboratorios de interpretabilidad y seguridad de modelos.
- Reproduccion de compuertas de conformidad: un investigador puede partir del work list y de los commits indicados para intentar producir `SHA256-CONFORMANCE.json`, `LEANIFY-CONFORMANCE.json` y `NODE-CONFORMANCE.json`, que son los artefactos que el autor exige para cerrar el bake.
- Estudio de la familia MiniCPM5 MoE en transformers: dado que `MiniCPM5MoEForCausalLM` no existe en la libreria segun la propia gate, el repositorio documenta el problema de integracion del cargador y sirve para desarrollar la clase o el `trust_remote_code` necesario.
- Generacion de texto bilingue en escenarios de prototipado: si se carga el checkpoint base subyacente, puede usarse para conversacion en ingles y chino en entornos de prueba, siempre con la advertencia de que este repositorio concreto no ha superado verificacion.
- Analisis de licencias y trazabilidad de artefactos: util para estudiar como se preservan los terminos Apache 2.0 del upstream y como se documenta la integridad de un checkpoint derivado (nombres de tensor, dtype, hashes de commit).
- Formacion y auditoria de model cards: el documento es un ejemplo de divulgacion negativa (non-claims) y de trazabilidad de estado, util para equipos que disenan procesos de publicacion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, y las compuertas de conformidad del bake figuran como pendientes o fallidas, por lo que tampoco existen resultados de los circuitos SHA-256, QWork/1 o Leanify/1.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: 27.95 GiB de pesos mas overhead, aproximadamente 28.16 GiB totales segun la tabla del autor.
- GPU de 24 GB (por ejemplo RTX 4090, A10G): no cabe en bfloat16 segun la propia tabla del repositorio.
- GPU de 36 GB o superior: si cabe en bfloat16.
- AMD Strix Halo con 128 GB de memoria unificada: si cabe en bfloat16.
- Cuantizacion: no hay GGUF ni otros formatos cuantizados en el repositorio; para reducir memoria habria que generar cuantizaciones propias a partir del checkpoint base.
- Despliegue: transformers y vLLM con safetensors. El soporte de TensorFold (ROCm, MLX, MPS) esta en PRs abiertos y, segun el autor, "no token has been generated from any checkpoint yet".
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Estado |
|---|---|---|---|---|
| staccs/MiniCPM5-15B-A2.5B-Qwencoin | 15B / 2.5B | no disponible | Apache 2.0 | Bake abierto, gate no superado |
| openbmb/MiniCPM5-15B-A2.5B | 15B / 2.5B | no disponible | Apache 2.0 | Checkpoint base upstream |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el checkpoint base del que deriva; no se dispone de datos de rendimiento de terceros para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene un modelo funcional verificado: la gate `stock-loader` falla porque `MiniCPM5MoEForCausalLM` no existe en transformers, y `forward-reads-circuit` falla porque el checkpoint preparado no tiene mapa de pesos.
- No hay manifiesto `qwencoin-circuits.json`; el fichero `model-qwencoin-circuits.safetensors` incluido no esta cubierto por ningun manifiesto.
- Las afirmaciones de versiones anteriores de la model card sobre circuitos SHA-256, QWork/1 o Leanify/1 incrustados en los pesos han sido retiradas por el propio autor para este commit.
- No hay resultados de conformidad (`SHA256-CONFORMANCE.json`, `LEANIFY-CONFORMANCE.json`, `NODE-CONFORMANCE.json`), por lo que ninguna capacidad de circuito puede darse por probada.
- No hay plantilla de chat en upstream, lo que complica el uso conversacional directo sin definir un formato propio.
- Solo se declaran ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser un checkpoint base sin ajuste por preferencias documentado, deben asumirse los riesgos habituales de un modelo preentrenado.
- Uso comercial: la licencia Apache 2.0 del upstream se preserva, pero la ausencia de verificacion tecnica hace desaconsejable su uso en produccion.
- El autor declara explicitamente que el bake no es un demostrador de teoremas, no es un clasificador filosofico, no es Mathlib ni un elaborador compilado en pesos, y no constituye una cadena de bloques ni un sistema de custodia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/MiniCPM5-15B-A2.5B-Qwencoin
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- PR de TensorFold (ROCm, MLX, MPS) #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
