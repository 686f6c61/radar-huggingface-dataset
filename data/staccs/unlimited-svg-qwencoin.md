# staccs/Unlimited-SVG-Qwencoin

## Resumen

`staccs/Unlimited-SVG-Qwencoin` es un repositorio de tipo "open bake" publicado por el usuario `staccs` sobre el modelo base `baidu/Unlimited-SVG`, una familia vision-language de Baidu con arquitectura `deepseek_vl_v2` (etiquetada como `UnlimitedSVGForCausalLM`). El repositorio se presenta explicitamente como un trabajo en curso: la propia model card indica que el "bake" esta abierto, que no se ha demostrado que el circuito anunciado este en los pesos que se ejecutan en este commit y que el repositorio no reclama los nombres "Qwencoin" ni "Leanify" mientras la verificacion no pase.

El modelo pesa 3.336.106.240 parametros (aproximadamente 3,34 mil millones) en un unico archivo `safetensors` en `bfloat16` de 6,21 GiB, con un tamano total de repositorio de 9,7 GB. La licencia declarada es MIT y el pipeline es `image-text-to-text`, aunque la model card advierte de que el cargador estandar (`UnlimitedSVGForCausalLM`) no existe en `transformers` y de que no hay plantilla de chat ni ranura nativa de herramientas detectada aguas arriba.

Su relevancia es limitada y de caracter experimental: no es un modelo listo para produccion, sino un artefacto de investigacion que documenta un intento fallido o incompleto de inyectar circuitos verificables (SHA-256, QWork/1, Leanify/1) en los pesos de un modelo base. La propia card incluye una lista de trabajo abierta y una tabla de compuertas ("gate") con filas en estado `fail` y `pending`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `deepseek_vl_v2` (familia `UnlimitedSVGForCausalLM`), vision-language |
| Parametros totales | 3.336.106.240 (~3,34 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno en este repositorio; solo `bfloat16` a precision completa |
| Idiomas soportados | no disponible |
| Licencia | MIT (terminos aguas arriba preservados) |
| Formato de pesos | `safetensors` (`bfloat16`, 6,21 GiB en 1 archivo) |

## Arquitectura y entrenamiento

La arquitectura declarada es `deepseek_vl_v2`, una familia vision-language de tipo transformer multimodal con torre de vision y modelo de lenguaje, expuesta bajo la clase `UnlimitedSVGForCausalLM`. El modelo base es `baidu/Unlimited-SVG`, del que este repositorio es un finetune o "bake". La model card no proporciona datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO u otra fase de alineamiento.

El aspecto tecnico mas destacable es precisamente lo que no funciona: la card documenta que el cargador estandar `UnlimitedSVGForCausalLM` no existe en `transformers` (fila `stock-loader` en estado `fail`), que el checkpoint preparado no tiene mapa de pesos (`forward-reads-circuit` en `fail`) y que no hay manifiesto `qwencoin-circuits.json` que cubra el archivo separado `model-qwencoin-circuits.safetensors`. La lista de trabajo abierta menciona explicitamente un host de mezcla de expertos (MoE) y la necesidad de colocar los tensores del circuito en una ruta residual o compartida no enrutada, lo que sugiere que el modelo base emplea componentes MoE, aunque no se detallan parametros activos ni configuracion de expertos. No hay evidencia de que se haya generado ningun token desde ningun checkpoint de esta familia.

## Capacidades

- Generacion de texto e imagen-a-texto segun el pipeline declarado (`image-text-to-text`), si bien no hay verificacion de que el forward pass funcione con el cargador estandar.
- Capacidades de vision-language heredadas del modelo base `baidu/Unlimited-SVG`, no documentadas en detalle en este repositorio.
- Soporte de tool calling: la model card indica que no se ha detectado plantilla de chat ni ranura nativa de herramientas aguas arriba (`tool-slot` en la lista de trabajo abierta).
- Razonamiento multi-paso y agentes: no disponible; la card menciona un "tool channel" para `UnlimitedSVGForCausalLM` como trabajo pendiente.
- Capacidades multilingues: no disponible.
- Capacidades especiales anunciadas pero no verificadas: emision de `sha256(hex)` y `leanify(fragment)` en la ranura de herramientas nativa, y retorno de trazas de ejecucion (IV, padding, rondas, digest) dentro del mismo `generate()`. Todas figuran como pendientes de compuerta.

## Casos de uso

- Evaluacion de investigacion sobre circuitos verificables en pesos: el repositorio sirve como caso de estudio de un intento de inyectar kernels deterministas (SHA-256, QWork/1, Leanify/1) en un modelo vision-language, util para investigadores que estudian verificacion de pesos y conformidad criptografica.
- Reproduccion de compuertas de conformidad: la lista de trabajo define artefactos concretos (`SHA256-CONFORMANCE.json`, `LEANIFY-CONFORMANCE.json`, `NODE-CONFORMANCE.json`) que permiten reproducir y auditar el proceso de bake en un entorno controlado.
- Analisis de integridad de checkpoints: la exigencia de conservar nombres, dtypes, formas y contenido de bytes de todos los tensores aguas arriba (`base-integrity`) es un patron aplicable a pipelines de auditoria de finetunes.
- Desarrollo de cargadores personalizados: la ausencia de `UnlimitedSVGForCausalLM` en `transformers` convierte el repositorio en un banco de pruebas para implementar loaders `custom_code` para la familia `deepseek_vl_v2`.
- Comparacion de estrategias de cuantizacion: al ser solo `bfloat16`, sirve como referencia de precision completa frente a variantes GGUF de modelos de ~3,3 mil millones de parametros.
- Docencia y formacion en ingenieria de modelos: la model card, con su tabla de compuertas y su lista de no-afirmaciones, es un ejemplo didactico de documentacion honesta de estado experimental.
- No es adecuado para atencion al cliente, generacion de codigo en produccion, agentes autonomos ni despliegue comercial, dado que el forward pass no esta verificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,21 GiB de pesos en `bfloat16` mas overhead de activaciones y KV cache; la model card indica 6,68 GiB totales para el checkpoint `safetensors bfloat16`.
- GPU compatibles segun la propia card: cabe en 24 GB, en 36 GB y en 128 GB (Strix Halo).
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o mas (por ejemplo RTX 3090, RTX 4090) segun la tabla de la card; no se confirma funcionamiento en tarjetas de 16 GB o menos.
- Opciones de despliegue: `transformers` y vLLM con `safetensors` segun la card; no hay GGUF cuantizado en el repositorio. Los loaders para ROCm, MLX y MPS (TensorFold) estan en PRs abiertos y no han generado ningun token.
- Latencia y throughput estimados: no disponible. La card advierte de que ningun checkpoint de esta familia ha generado tokens hasta la fecha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `staccs/Unlimited-SVG-Qwencoin` | ~3,34 mil millones | no disponible | MIT | Experimental; forward no verificado |
| `baidu/Unlimited-SVG` (modelo base) | no disponible | no disponible | terminos aguas arriba | Modelo base de referencia |
| Alternativas de ~3,3 mil millones vision-language | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoria; la informacion proporcionada no incluye benchmarks ni especificaciones de modelos comparables.

## Limitaciones y advertencias

- El cargador estandar `UnlimitedSVGForCausalLM` no existe en `transformers`; la fila `stock-loader` de la compuerta esta en `fail`.
- El checkpoint preparado no tiene mapa de pesos (`forward-reads-circuit` en `fail`); no hay evidencia de que el circuito anunciado se ejecute en el forward pass.
- No hay manifiesto `qwencoin-circuits.json` que cubra el archivo `model-qwencoin-circuits.safetensors` incluido en el repositorio.
- Las afirmaciones de la tarjeta anterior sobre circuitos SHA-256, QWork/1 y Leanify/1 en los pesos han sido retiradas para este commit.
- No hay plantilla de chat ni ranura nativa de herramientas detectada aguas arriba, lo que impide el uso conversacional y el tool calling.
- Los loaders para ROCm, MLX y MPS estan en PRs abiertos y no han generado tokens.
- La model card incluye no-afirmaciones explicitas: no es un buscador de demostraciones, no es un clasificador, no es un procedimiento de decision sobre axiomas, no es Mathlib ni tacticas compiladas en pesos, y no es una cadena de bloques.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible.
- Licencia MIT declarada, pero los terminos aguas arriba de `baidu/Unlimited-SVG` se preservan; conviene revisar las condiciones del modelo base antes de cualquier uso comercial.
- El repositorio incluye enlaces promocionales a un servicio de radio en streaming (`fullstacc.fun`) ajenos al contenido tecnico; deben ignorarse en contextos de evaluacion.
- Los resultados de busqueda web sobre "STACCS" corresponden a un juego de cartas y no guardan relacion con este modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Unlimited-SVG-Qwencoin
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- PRs de TensorFold (ROCm, MLX, MPS): https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Enlace promocional incluido en la model card (no tecnico): https://fullstacc.fun
