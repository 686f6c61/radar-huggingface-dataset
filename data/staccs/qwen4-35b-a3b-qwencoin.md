# staccs/Qwen4-35B-A3B-Qwencoin

## Resumen

staccs/Qwen4-35B-A3B-Qwencoin es un repositorio derivado del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario staccs. Segun su propia model card, se trata de un "open bake" (un intento de modificacion de pesos) que en el momento de esta revision no ha superado ninguna de las puertas de verificacion internas definidas por el autor. La model card indica explicitamente que el circuito no esta demostrado en los pesos que se ejecutan en este commit, por lo que el repositorio no lleva ni el nombre "Qwencoin" ni "Leanify" como caracteristica activa.

El modelo base es un Mixture-of-Experts (MoE) de la familia Qwen4, con 56.823.261.843 parametros totales segun los tensores safetensors reales del repo (etiquetado comercialmente como "35B-A3B", es decir, 35 mil millones de parametros totales y 3 mil millones activos por token en la nomenclatura del autor base). El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales de entrada imagen y texto.

La relevancia de este repositorio es limitada: se trata de un artefacto de investigacion personal en estado "pending bake", sin cuantizaciones publicadas, sin manifiesto de circuitos y sin resultados de evaluacion. No debe confundirse con un modelo listo para produccion ni con una version oficial de Qwen. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (model_type: qwen4_moe); transformer MoE multimodal |
| Parametros totales | 56.823.261.843 (segun safetensors del repo) |
| Parametros activos | no disponible de forma verificada en el repo (la nomenclatura del nombre sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno en este repo (solo bfloat16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (terminos upstream de Qwen4 preservados) |
| Formato de pesos | safetensors (bfloat16), 33 archivos, ~105,8 GiB de pesos |
| Tamano del repo | 116,7 GB |
| Pipeline | image-text-to-text |
| Chat template | ninguno upstream detectado por el autor |
| Estado de "bake" | open / pending (ninguna puerta superada salvo la de la propia card) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen4MoeForConditionalGeneration, un transformer con mezcla de expertos (MoE) y capacidad multimodal de entrada (image-text-to-text). El repositorio no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de alineacion (RLHF, DPO) del modelo base; esa informacion corresponderia a la model card oficial de Qwen/Qwen4-35B-A3B, que no se ha proporcionado en esta busqueda.

El autor declara que este repositorio no modifica los pesos del modelo base: el commit de "bake" se describe como "card revision (no weights changed)". Se incluye un archivo separado `model-qwencoin-circuits.safetensors` que, segun la propia card, ningun manifiesto cubre y que la puerta `forward-reads-circuit` marca como fallo porque el checkpoint preparado no tiene mapa de pesos. No hay evidencia de que el forward pass estandar de la familia ejecute ningun tensor anadido. Las innovaciones tecnicas anunciadas (circuitos SHA-256, QWork/1, Leanify/1 embebidos en pesos) estan en estado pendiente y no verificadas.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados del modelo base Qwen4-35B-A3B (no verificados en este repositorio).
- Procesamiento de entrada multimodal imagen-texto segun el pipeline declarado image-text-to-text.
- Soporte de tool calling: la model card del autor menciona un "tool slot" nativo de la familia, pero indica que no se ha detectado chat template ni slot nativo upstream, por lo que no esta operativo en este commit.
- Capacidad de agentes y razonamiento multi-paso: no verificada.
- Capacidades multilingues: no disponibles.
- Modo "thinking" o razonamiento extendido: no disponible.
- Funciones de circuito (SHA-256, Leanify, QWork): declaradas como pendientes, no funcionales en este commit.

## Casos de uso

- Investigacion sobre modificacion de pesos en modelos MoE: el repositorio sirve como artefacto de estudio para quienes analizan tecnicas de "baking" de circuitos en modelos de gran tamano, dado que documenta explicitamente el proceso fallido y las puertas de verificacion.
- Auditoria de model cards y claims: util para estudiar como se estructura una verificacion formal de afirmaciones tecnicas (puertas, conformance JSON, no-claims) en un contexto de investigacion.
- Reproduccion de cargas con transformers o vLLM: el modelo base puede cargarse en precision completa con `from_pretrained` en entornos con suficiente memoria, aunque el autor no ha ejecutado esa carga en este commit.
- Evaluacion comparativa de modelos MoE multimodales: como referencia de pesos bfloat16 sin cuantizar de la familia Qwen4 MoE.
- Docencia sobre licencias y herencia de terminos upstream: el repositorio preserva literalmente la licencia Apache 2.0 del modelo base, lo que lo hace util como ejemplo de cumplimiento.
- No recomendado para produccion, atencion al cliente, generacion de codigo ni tareas de agente, dado que no hay evidencia de que el modelo funcione correctamente ni de que los circuitos declarados esten activos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, y el autor indica que la unica prueba de estado es la tabla de puertas, en la que solo la fila `card` figura como `pass`.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 106 GiB de pesos, mas overhead de activaciones y KV cache; en la practica se necesitan del orden de 120-140 GiB para contexto moderado.
- GPU recomendadas: configuraciones multi-GPU con A100 80GB (2x), H100 80GB (2x) o H200; una sola GPU de 80 GB no es suficiente para los pesos en bfloat16.
- Cabe en consumer GPU: no. La model card indica explicitamente "no" para 24 GB y 36 GB, y "yes" para 128 GB Strix Halo (memoria unificada).
- Opciones de despliegue: transformers y vLLM con safetensors en precision completa. No hay GGUF ni cuantizaciones publicadas en este repo, por lo que llama.cpp y Ollama no son viables sin conversion previa.
- TensorFold (ROCm, MLX, MPS): anunciado como "coming", con PRs abiertos en el repositorio del autor; ningun checkpoint ha generado tokens aun.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Estado | Disponibilidad |
|---|---|---|---|---|---|
| staccs/Qwen4-35B-A3B-Qwencoin | 56,8B | no disponible | Apache 2.0 | bake pendiente, sin cuantizaciones | safetensors bfloat16 |
| Qwen/Qwen4-35B-A3B (base) | no disponible en esta busqueda | no disponible | Apache 2.0 | modelo oficial | safetensors, presumiblemente cuantizaciones oficiales |
| Alternativas MoE abiertas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- El repositorio no ha superado ninguna de las puertas de verificacion tecnicas del autor: `stock-loader`, `base-identity`, `forward-reads-circuit`, `sha256-trace`, `leanify-trace` y `node-invariant` estan en estado `pending` o `fail`.
- El archivo `model-qwencoin-circuits.safetensors` no esta cubierto por ningun manifiesto y no hay evidencia de que el forward pass lo ejecute.
- No se ha ejecutado `from_pretrained` sobre este commit; no hay garantia de que el modelo cargue correctamente.
- No hay chat template upstream detectado, lo que limita el uso conversacional directo.
- No hay cuantizaciones publicadas, lo que restringe el despliegue a entornos con ~128 GB de memoria.
- No hay datos de sesgos, alucinacion ni evaluaciones de seguridad especificos de este repositorio; los del modelo base no se han proporcionado.
- La licencia Apache 2.0 se preserva del upstream, pero el autor remite a los terminos y restricciones de uso aceptable del modelo Qwen original, que no se detallan aqui.
- El repositorio no debe citarse como "Qwencoin" ni "Leanify": el propio autor retira esas denominaciones para este commit.
- Riesgo de confusion: el nombre del repo sugiere capacidades criptograficas o de verificacion formal que no estan demostradas en los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PRs de TensorFold (ROCm, MLX, MPS): https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Paper, blog o demo oficial: no disponible
