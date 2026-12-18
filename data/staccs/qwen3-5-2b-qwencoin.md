# staccs/Qwen3.5-2B-qwencoin

## Resumen

`staccs/Qwen3.5-2B-qwencoin` es un repositorio derivado de `Qwen/Qwen3.5-2B` publicado por el usuario `staccs` bajo licencia Apache 2.0. Segun los metadatos del Hub, el checkpoint tiene 3.973.601.632 parametros y un tamano de repositorio de 13,5 GB, con pesos en safetensors (bfloat16, 7,40 GiB en dos ficheros) y arquitectura declarada `qwen3_5` (familia `Qwen3_5ForConditionalGeneration`). La model card lo describe como un "open bake" —una construccion experimental— y declara explicitamente que no es Qwencoin ni Leanify, y que la "bake" no esta probada en los pesos de este commit.

El interes practico del repositorio es limitado: la propia model card documenta que la puerta de validacion (gate) falla en dos filas (`stock-loader` y `forward-reads-circuit`), que no hay manifiesto de circuitos, que no se ha publicado ninguna cuantizacion GGUF y que el modo del commit es "card revision (no weights changed)". Es decir, el repositorio publica documentacion y una narrativa de proyecto (bitcoin, ordinals, tool-calling, nodos en red) sin evidencia de que los pesos hayan sido modificados respecto al modelo base.

Para evaluar el modelo en si, la referencia util es `Qwen/Qwen3.5-2B`; este repo debe tratarse como un artefacto experimental de procedencia dudosa y no como un finetune verificado. No hay resultados de benchmarks, no se declaran idiomas soportados y no hay plantilla de chat upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen3_5` (familia `Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 3.973.601.632 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno en este repositorio; solo safetensors bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), 7,40 GiB en 2 ficheros; repo total 13,5 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Modo del commit | revision de model card, sin cambios en los pesos |
| Plantilla de chat | no disponible (la card indica "none upstream") |

## Arquitectura y entrenamiento

La arquitectura declarada en la configuracion es `qwen3_5`, dentro de la familia `Qwen3_5ForConditionalGeneration`. La model card senala una inconsistencia relevante: la configuracion declara `Qwen3_5ForConditionalGeneration` mientras la receta de construccion nombra `Qwen3_5ForCausalLM`, lo que provoca el fallo de la fila `stock-loader` en la puerta de validacion. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

No hay evidencia de entrenamiento adicional sobre el modelo base: la fila `forward-reads-circuit` falla porque el checkpoint preparado no tiene mapa de pesos, y la card afirma que "una construccion que no produjo tensores no es una bake". El commit de bake (`4d7468a2...`) esta marcado como revision de documentacion sin modificacion de pesos. Tampoco existe manifiesto `qwencoin-circuits.json`, aunque el repo incluye un fichero suelto `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre. Las afirmaciones previas sobre circuitos SHA-256, QWork/1 o Leanify/1 en los pesos estan retiradas por el propio autor.

## Capacidades

- Generacion de texto en formato conversacional segun el pipeline declarado (`text-generation`).
- Tool calling / function calling: aparece como tag del repositorio, aunque no hay documentacion de formato ni ejemplos de uso verificados.
- Capacidades de agentes y razonamiento multi-paso: no documentadas de forma especifica para este checkpoint; serian las heredadas del modelo base Qwen3.5-2B, no verificadas aqui.
- Capacidades multilingues: no disponibles; el repositorio no declara idiomas.
- Modo "thinking" o etiquetas think: no documentado en la informacion disponible.
- Vision, audio u otras modalidades: no disponibles.
- Integracion con nodos de red (instalador Linux/WSL2, comandos `pipeline.sh`, explorador en `aichat.fyi`): descrita en la card, pero asociada al modelo de 0,8B que corre en los nodos, no a este checkpoint de 2B.

## Casos de uso

- Evaluacion comparativa del modelo base: el checkpoint puede cargarse en transformers o vLLM para medir si difiere de `Qwen/Qwen3.5-2B` en tareas estandar. Es el unico uso claramente justificable dado que la card indica que no se modificaron pesos.
- Investigacion de procedencia de checkpoints: util como caso de estudio de repositorios que publican narrativa (bitcoin, ordinals, circuitos) sin artefactos verificables; permite practicar auditoria de model cards y gates de validacion.
- Reproduccion de la puerta de validacion: las filas `stock-loader`, `base-identity`, `forward-reads-circuit`, `sha256-trace`, `leanify-trace` y `node-invariant` documentadas en la card sirven como plantilla para construir un pipeline de verificacion propio antes de desplegar pesos de terceros.
- Pruebas de carga en transformers: con 7,40 GiB en bfloat16, el checkpoint cabe en una GPU de 24 GB y permite validar configuraciones de `Qwen3_5ForConditionalGeneration` frente a `Qwen3_5ForCausalLM` en un entorno controlado.
- Experimentacion con tool calling en un modelo de ~4B parametros: si se confirma que hereda las capacidades del base, podria usarse para prototipos de function calling en local, aunque requeriria validacion previa porque el repo no aporta ejemplos ni plantilla de chat.
- Analisis de seguridad de la cadena de suministro de modelos: el caso ilustra riesgos de descargar checkpoints con tags llamativos (bitcoin, ordinals) y sin benchmarks; puede integrarse en formacion de equipos que consumen modelos de Hugging Face.
- No se recomienda su uso en produccion: la ausencia de benchmarks, de plantilla de chat, de idiomas declarados y de pesos verificados descarta escenarios como atencion al cliente, generacion de codigo en CI/CD o analisis documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 7,5 GB totales (7,40 GiB de pesos mas overhead), segun la tabla de la propia model card.
- Cabe en GPU de 24 GB (RTX 3090, RTX 4090, A10G), 36 GB y 128 GB (Strix Halo), segun la card.
- GPU recomendadas: no hay recomendaciones especificas del autor; por tamano, cualquier GPU consumer con 12-16 GB o mas es suficiente en bfloat16.
- No hay cuantizaciones GGUF en el repositorio, por lo que no se puede ejecutar en llama.cpp u Ollama sin convertir los pesos.
- Opciones de despliegue declaradas: transformers y vLLM con safetensors. TensorFold (ROCm, MLX, MPS) figura como "coming", con PRs abiertos y sin ningun token generado aun desde ningun checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| staccs/Qwen3.5-2B-qwencoin | 3.973.601.632 | no disponible | Apache 2.0 | Experimental; gate fallido en 2 filas; sin benchmarks |
| Qwen/Qwen3.5-2B (base) | no disponible en la informacion | no disponible | Apache 2.0 (heredada) | Modelo oficial de referencia |
| Qwen3-8B (mencionado en la card) | ~8B | no disponible | no disponible | Citado como ejecutado on-chain en crekk; sin datos comparativos |

La comparativa relevante es con el propio modelo base: este repositorio no aporta mejoras verificadas y su unica diferencia documentada es la model card y un fichero de circuitos sin manifiesto. Frente a alternativas de ~4B parametros de otros fabricantes no hay datos en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos no han sido modificados respecto al modelo base segun la propia card ("card revision (no weights changed)"); cualquier expectativa de comportamiento especifico (bitcoin, ordinals, circuitos) carece de respaldo.
- La puerta de validacion falla en `stock-loader` (inconsistencia entre `Qwen3_5ForConditionalGeneration` y `Qwen3_5ForCausalLM`) y en `forward-reads-circuit` (checkpoint sin mapa de pesos).
- No existe manifiesto `qwencoin-circuits.json`; el fichero `model-qwencoin-circuits.safetensors` incluido no esta cubierto por ningun manifiesto.
- Afirmaciones previas del autor sobre circuitos SHA-256, QWork/1 y Leanify/1 en los pesos estan retiradas.
- No hay plantilla de chat upstream, lo que complica el uso conversacional sin configuracion manual.
- No se declaran idiomas soportados ni longitud de contexto; no se puede asumir soporte multilingue ni ventanas largas.
- No hay benchmarks publicados; riesgo de alucinacion y de comportamiento impredecible no cuantificado.
- La licencia Apache 2.0 permite uso comercial, pero la falta de verificacion de pesos y de procedencia desaconseja su despliegue en produccion.
- El repositorio incluye scripts de instalacion remotos (`install.sh` desde Hugging Face) y comandos que ejecutan un nodo; deben auditarse antes de ejecutarse.
- Los resultados de busqueda web sobre "STACCS" corresponden a un juego de cartas y no guardan relacion con este modelo; no aportan informacion tecnica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3.5-2B-qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio qwencoin citado en la card: https://huggingface.co/staccs/qwencoin
- Script de instalacion citado: https://huggingface.co/staccs/qwencoin/resolve/main/install.sh
- Radio del autor: https://fullstacc.fun
- Explorador y grafo: https://aichat.fyi/ y https://aichat.fyi/graph
- Agentes del grafo: https://aichat.fyi/graph/agents.txt
- PRs de TensorFold citados: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
