# staccs/MiniCPM5-15B-A2.5B-Qwencoin

## Resumen

staccs/MiniCPM5-15B-A2.5B-Qwencoin es una revisión de la model card (sin cambios en los pesos) del checkpoint base openbmb/MiniCPM5-15B-A2.5B, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de la familia MiniCPM5MoEForCausalLM (model_type: minicpm5_moe). El autor, staccs, lo publica como "open bake": un espacio de trabajo abierto para intentar incorporar circuitos ejecutables (SHA-256, QWork/1 y Leanify/1) dentro de los pesos del modelo, pero el propio autor declara explícitamente que esa integración no está probada ni completada en este commit.

El modelo base apunta a un perfil de 15B parámetros totales con 2,5B activos (según el nombre), orientado a contexto largo, tool calling y despliegue en dispositivo (on-device / edge-ai), con soporte declarado de inglés y chino. La relevancia de esta ficha es sobre todo documental: la model card detalla un sistema de compuertas ("gate") de verificación y una lista de trabajo abierta, y reconoce que el cargador estándar de transformers no reconoce todavía la clase MiniCPM5MoEForCausalLM, por lo que el checkpoint no es ejecutable de forma fiable tal como se publica.

En resumen, no debe tratarse como un modelo listo para producción: es un artefacto experimental de investigación con pesos en bfloat16 (27,95 GiB en 6 ficheros safetensors), sin cuantizaciones publicadas y con varias compuertas de conformidad en estado pendiente o fallido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts), familia MiniCPM5MoEForCausalLM (model_type: minicpm5_moe) |
| Parametros totales | 15B (según el nombre del modelo; no verificado en la información disponible) |
| Parametros activos | 2,5B (según el nombre del modelo; no verificado en la información disponible) |
| Longitud de contexto | no disponible (la model card solo indica el tag "long-context") |
| Tipos de cuantizacion | ninguno en este repositorio; solo safetensors en bfloat16 |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16), 27,95 GiB en 6 ficheros; fichero adicional model-qwencoin-circuits.safetensors sin manifiesto asociado |

## Arquitectura y entrenamiento

La arquitectura declarada es un transformer con mezcla de expertos (MoE) de la familia MiniCPM5MoEForCausalLM, con un router aprendido y rutas residuales/compartidas, según se desprende de las notas del autor sobre dónde colocar los circuitos ("un router aprendido no puede poseer el circuito; los tensores deben ir en una ruta residual/compartida no enrutada que el forward estándar ejecute para cada token"). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras etapas de alineamiento.

El aspecto técnico más destacable de este repositorio no es el entrenamiento, sino el mecanismo de "bake": el autor intenta añadir tensores nuevos (sin renombrar, redimensionar ni modificar los tensores originales del base) que implementen funciones ejecutables de SHA-256, QWork/1 y Leanify/1, invocables mediante el slot nativo de tool calling del modelo (sintaxis detectada qwen_hermes/qwen_hermes_json con etiquetas tool_call). Sin embargo, la propia model card reconoce que la compuerta "forward-reads-circuit" falla porque el checkpoint preparado no tiene mapa de pesos, y que "stock-loader" falla porque la clase MiniCPM5MoEForCausalLM no existe en transformers. No hay evidencia de que los circuitos se ejecuten realmente en el forward pass.

## Capacidades

- Generación de texto conversacional en inglés y chino, según los tags "conversational", "text-generation", "en", "zh".
- Soporte declarado de tool calling / function calling (tag "tool-calling"), con sintaxis de tool_call tipo qwen_hermes/qwen_hermes_json según las notas del autor.
- Contexto largo declarado mediante el tag "long-context" (longitud exacta no disponible).
- Orientación a despliegue on-device y edge-ai (tags "on-device", "edge-ai").
- Capacidad experimental (no probada) de emitir llamadas sha256(hex) y leanify(fragment) a través del slot de herramientas, con retorno de trazas (IV, padding, rondas, digest, pasos del kernel) según la lista de trabajo abierta.
- No se documentan capacidades de visión, audio, razonamiento matemático ni modo de pensamiento (thinking) en la información disponible.

## Casos de uso

- Evaluación de investigación sobre "baking" de circuitos en MoE: usar este repositorio como banco de pruebas para estudiar si es posible incrustar funciones ejecutables (SHA-256, Leanify) en rutas residuales no enrutadas de un MoE sin alterar los tensores base. Es adecuado porque la model card documenta explícitamente el protocolo de compuertas y la lista de trabajo pendiente.
- Auditoría de reproducibilidad de checkpoints: el repositorio incluye commits de upstream y de bake, y un sistema de conformance JSON (SHA256-CONFORMANCE.json, LEANIFY-CONFORMANCE.json, NODE-CONFORMANCE.json) que sirve como caso de estudio de verificación de artefactos de IA.
- Base para experimentos de tool calling estructurado: si se logra cargar la familia MiniCPM5MoEForCausalLM, el modelo está pensado para emitir llamadas a herramientas en sintaxis qwen_hermes, útil en pipelines de agentes que necesiten invocar funciones deterministas desde el propio modelo.
- Despliegue en hardware de gran memoria (128 GB Strix Halo o GPUs de 36 GB o más): la tabla del autor indica que el checkpoint bfloat16 (28,16 GiB totales) cabe en 36 GB y en 128 GB Strix Halo, pero no en 24 GB, lo que lo hace apto para estaciones de trabajo con memoria unificada.
- Estudio de modelos MoE de perfil 15B/2,5B activos: como referencia para comparar eficiencia de activación y requisitos de memoria frente a alternativas densas del mismo rango.
- Integración en entornos transformers/vLLM solo en fase de pruebas: el autor indica que "runs on now: transformers / vLLM (safetensors)", aunque la compuerta stock-loader falla, por lo que cualquier uso en producción requeriría primero resolver la carga de la clase del modelo.
- Análisis de sesgos y comportamiento multilingüe en inglés y chino: el modelo declara solo esos dos idiomas, lo que lo hace útil para estudios comparativos de rendimiento entre en y zh, no para otros idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 28,16 GiB totales en bfloat16 (27,95 GiB de pesos en 6 ficheros safetensors), según la tabla del autor.
- GPU recomendadas: el autor indica que cabe en 36 GB y en 128 GB Strix Halo; no cabe en 24 GB. No se especifican modelos concretos como A100, H100 o RTX 4090.
- ¿Cabe en consumer GPU? No en GPUs de 24 GB (RTX 4090, 3090) en bfloat16 sin cuantizar; sí en configuraciones de 36 GB o más y en Strix Halo de 128 GB.
- Opciones de despliegue: transformers y vLLM con safetensors (según el autor), aunque la compuerta stock-loader falla porque MiniCPM5MoEForCausalLM no existe en transformers. No hay GGUF cuantizado en el repositorio. TensorFold (ROCm, MLX, MPS) está en PRs abiertos y, según el autor, "no se ha generado ningún token desde ningún checkpoint".
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado en este repositorio |
|---|---|---|---|---|
| staccs/MiniCPM5-15B-A2.5B-Qwencoin | 15B totales / 2,5B activos (según nombre) | no disponible (tag long-context) | apache-2.0 | Revisión de card sin cambios de pesos; compuertas fallidas o pendientes |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales / 2,5B activos (según nombre) | no disponible | no disponible en la información proporcionada | Modelo base upstream; el autor indica que su checkpoint es "remote metadata only" |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento (benchmarks) con alternativas; la comparativa se limita a los datos estructurales del propio repositorio y su base.

## Limitaciones y advertencias

- El propio autor retira las afirmaciones previas de que un circuito SHA-256, QWork/1 o Leanify/1 estuviera en los pesos; en este commit esas afirmaciones no están respaldadas.
- La compuerta stock-loader falla: la clase MiniCPM5MoEForCausalLM no existe en transformers, por lo que el modelo no se carga de forma estándar.
- La compuerta forward-reads-circuit falla: el checkpoint preparado no tiene mapa de pesos; una construcción que no produjo tensores no constituye un bake.
- Las compuertas base-identity, sha256-trace, leanify-trace y node-invariant están pendientes; no hay ficheros de conformidad (SHA256-CONFORMANCE.json, LEANIFY-CONFORMANCE.json, NODE-CONFORMANCE.json).
- No hay cuantizaciones publicadas (sin GGUF), lo que limita el despliegue en GPUs de consumo de 24 GB.
- El fichero model-qwencoin-circuits.safetensors no está cubierto por ningún manifiesto, lo que impide verificar su contenido.
- Solo se declaran inglés y chino; no hay evidencia de soporte para otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el estado experimental del repositorio y las compuertas fallidas desaconsejan su uso en producción sin verificación previa.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos; al tratarse de un base sin alineamiento declarado en esta card, no hay garantías de comportamiento seguro.
- La model card incluye enlaces promocionales a un servicio de radio (fullstacc.fun) ajenos al modelo; no deben interpretarse como parte de la documentación técnica.
- No se documenta plantilla de chat ("Chat template: none upstream"), lo que complica el uso conversacional consistente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/MiniCPM5-15B-A2.5B-Qwencoin
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- PRs de TensorFold mencionados por el autor: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Enlaces promocionales incluidos en la model card (no técnicos): https://fullstacc.fun, https://fullstacc.fun/embed, https://fullstacc.fun/stream
- Resultados de búsqueda web: los enlaces devueltos corresponden a un juego de cartas llamado STACCS (boardgamegeek.com, sticcy.cc, amazon.fr, amazon.com) y no guardan relación con este modelo; se descartan como fuentes.
