# staccs/Qwen4-35B-A3B-Dflash2-Qwencoin

## Resumen

`staccs/Qwen4-35B-A3B-Dflash2-Qwencoin` es un repositorio de Hugging Face publicado por el usuario `staccs` que se presenta como un "open bake" del modelo base `RadixArk/Qwen4-35B-A3B-Dflash2`, un modelo de la familia Qwen4 con arquitectura MoE (35B totales, 3B activos segun la nomenclatura del identificador) y un componente de decodificacion especulativa denominado Dflash2. El repositorio no contiene pesos convertidos ni cuantizados: la model card indica explicitamente que el estado es "full-precision only", con un unico archivo safetensors en bfloat16 de 0,74 GiB, y que la construccion del "bake" no ha superado ninguna de las comprobaciones de validacion (gate).

El propio autor retira en la model card las afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 o Leanify/1 incrustados en los pesos, y declara que el repositorio "no es Qwencoin ni Leanify". La tabla de gate muestra fallos en `stock-loader` (la clase `DFlash2DraftModel` no existe en transformers) y en `forward-reads-circuit` (el checkpoint no tiene mapa de pesos), con varias filas en estado pendiente por ausencia de ficheros de conformidad. En consecuencia, el artefacto debe tratarse como un trabajo en curso sin evidencia de que los pesos funcionen en inferencia real.

Su relevancia actual es limitada: se trata de un experimento de investigacion abierta sobre decodificacion especulativa y "bakes" de circuitos, no de un modelo listo para produccion. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3/Qwen4 con componente de decodificacion especulativa DFlash2 (`model_type: qwen3`, familia `DFlash2DraftModel`); detalles de capas no disponibles |
| Parametros totales | 35B segun el identificador del modelo; no verificado en la model card |
| Parametros activos | 3B segun el identificador del modelo (MoE); no verificado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno en este repositorio; solo bfloat16 en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (terminos upstream preservados literalmente) |
| Formato de pesos | safetensors (bfloat16), 0,74 GiB en 1 archivo; archivo adicional `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra |

## Arquitectura y entrenamiento

La model card identifica el modelo base como `RadixArk/Qwen4-35B-A3B-Dflash2`, de la familia `DFlash2DraftModel` con `model_type: qwen3`. El identificador sugiere una arquitectura MoE con 35B parametros totales y 3B activos, mas un modulo de borrador (draft model) para decodificacion especulativa Dflash2. Sin embargo, la propia card advierte que la clase `DFlash2DraftModel` no existe en transformers, por lo que el cargador estandar falla (`stock-loader: fail`), y que el checkpoint preparado carece de mapa de pesos (`forward-reads-circuit: fail`). No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si se aplico RLHF o DPO.

El repositorio se describe como un "bake" que intenta anadir tensores de circuito (SHA-256, QWork/1 y Leanify/1) sobre el modelo base sin modificar los tensores originales. La lista de trabajo abierta incluye tareas de host-forward, ubicacion del circuito en el modulo de atencion deslizante (`sliding_attention`), cobertura de componentes, ranura de herramientas nativa (la card indica que no se detecto plantilla de chat ni ranura de herramientas upstream) y ficheros de conformidad (`SHA256-CONFORMANCE.json`, `LEANIFY-CONFORMANCE.json`, `NODE-CONFORMANCE.json`), ninguno de los cuales esta presente. No se documenta ninguna innovacion tecnica validada.

## Capacidades

- Generacion de texto: el pipeline declarado es `text-generation`, pero no hay evidencia de que el checkpoint cargue o genere tokens.
- Decodificacion especulativa: el modelo base incorpora un componente Dflash2, aunque la clase de cargador no existe en transformers segun la propia card.
- Tool calling / function calling: la card indica que no hay plantilla de chat ni ranura de herramientas nativa detectada upstream; el item `tool-slot` de la lista de trabajo esta abierto.
- Razonamiento multi-paso y agentes: no disponible; no hay documentacion ni evaluacion.
- Capacidades multilingues: no disponible; el campo de idiomas no esta informado.
- Capacidades especiales (vision, audio, modo thinking): no disponible.
- Circuitos SHA-256, QWork/1 y Leanify/1: las afirmaciones previas fueron retiradas por el autor para este commit; no hay tensores ejecutables ni ficheros de conformidad que las respalden.

## Casos de uso

- Investigacion sobre decodificacion especulativa: el repositorio puede servir como referencia para estudiar la integracion de un draft model Dflash2 con un modelo Qwen MoE, aunque su estado de gate fallido limita su utilidad practica.
- Experimentos de "baking" de circuitos en pesos: la lista de trabajo abierta documenta un protocolo de validacion (host-forward, circuit-site, conformance) que puede reutilizarse como plantilla metodologica en proyectos de interpretabilidad.
- Evaluacion de pipelines de conformidad: los requisitos de ficheros `SHA256-CONFORMANCE.json`, `LEANIFY-CONFORMANCE.json` y `NODE-CONFORMANCE.json` ilustran un esquema de verificacion reproducible para artefactos derivados.
- Pruebas de cargadores en transformers: el fallo documentado de `DFlash2DraftModel` permite reproducir el error y contribuir a la implementacion del cargador en la libreria.
- Estudio de licencias y trazabilidad de modelos derivados: la preservacion literal de terminos Apache 2.0 y los commits upstream/bake documentados sirven como ejemplo de trazabilidad.
- No es adecuado para atencion al cliente, generacion de codigo en produccion, agentes ni despliegues reales: no hay pesos funcionales verificados ni evidencia de generacion de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la card indica 0,74 GiB para el archivo safetensors en bfloat16, pero advierte que no debe inferirse tamano de pesos ni VRAM a partir del recuento de parametros; no hay pesos funcionales verificados.
- GPU recomendadas: la tabla de la card marca compatibilidad nominal con 24 GB, 36 GB y 128 GB Strix Halo para el archivo de 0,74 GiB, sin evidencia de ejecucion.
- GPU de consumo: el archivo cabe nominalmente en cualquier GPU de 24 GB o superior, pero el cargador estandar falla.
- Opciones de despliegue: transformers y vLLM son las indicadas por el autor para safetensors; no hay GGUF cuantizado en el repositorio. TensorFold (ROCm, MLX, MPS) esta en PRs abiertos y, segun la card, no se ha generado ningun token desde ningun checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/Qwen4-35B-A3B-Dflash2-Qwencoin | 35B totales / 3B activos (segun identificador, no verificado) | no disponible | sin benchmarks; gate fallido | Apache 2.0 | repositorio publico, sin pesos funcionales verificados |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | modelo base referenciado en la card |
| Qwen3 MoE de la familia Qwen | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El gate de validacion esta fallido o pendiente en la mayoria de filas: `stock-loader: fail`, `forward-reads-circuit: fail`, y `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant` en estado pendiente.
- La clase `DFlash2DraftModel` no existe en transformers, por lo que el cargador estandar no puede cargar el modelo.
- El checkpoint preparado no tiene mapa de pesos; la card afirma que "una construccion que no produjo tensores no es un bake".
- No hay plantilla de chat ni ranura de herramientas nativa upstream, lo que impide tool calling en el formato esperado.
- El archivo `model-qwencoin-circuits.safetensors` no esta cubierto por ningun manifiesto.
- Las afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 y Leanify/1 en los pesos estan retiradas para este commit.
- La card incluye "non-claims" explicitos: no es un demostrador de teoremas, no es Mathlib ni un elaborador compilado en pesos, no es Solana ni una cadena nueva, y no implica que el modelo confie mas en si mismo.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma, ni evaluacion de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero al no haber pesos funcionales verificados el modelo no es desplegable en produccion.
- El contenido de la model card incluye enlaces promocionales a un sitio externo (radio en streaming) ajenos al modelo; deben ignorarse como fuente tecnica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-Dflash2-Qwencoin
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Enlaces promocionales incluidos en la card (no tecnicos): https://fullstacc.fun , https://fullstacc.fun/embed , https://fullstacc.fun/stream
- Los resultados de busqueda web sobre "STACCS" corresponden a un juego de cartas homonimo y no guardan relacion con el modelo.
