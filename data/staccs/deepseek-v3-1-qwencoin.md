# staccs/DeepSeek-V3.1-Qwencoin

## Resumen

`staccs/DeepSeek-V3.1-Qwencoin` es un repositorio derivado de `deepseek-ai/DeepSeek-V3.1`, publicado por el usuario `staccs` bajo el paraguas de lo que el autor denomina "open bake". No es un modelo nuevo: segun la propia model card, el estado del repositorio es "quantized" con pesos FP8 (E4M3) y la revision actual se describe como "card revision (no weights changed)", es decir, una revision documental en la que no se han modificado los pesos respecto al checkpoint base.

El modelo subyacente, DeepSeek-V3.1, es un transformer de tipo Mixture-of-Experts (familia `DeepseekV3ForCausalLM`, `model_type: deepseek_v3`) con 684.489.845.504 parametros totales segun los metadatos del Hub, orientado a generacion de texto y conversacion. El repositorio ocupa 694,1 GB y distribuye los pesos en 163 archivos safetensors en precision FP8.

La relevancia de este repositorio es limitada y conviene ser explicito: la model card declara que el "circuit" (una supuesta capa de computacion verificable con componentes SHA-256, QWork/1 y Leanify/1) no esta demostrado en los pesos y que el gate de verificacion esta mayoritariamente en estado `pending` o `fail`. El propio autor retira afirmaciones de versiones anteriores de la ficha. Para un desarrollador o investigador, este repositorio debe tratarse como un experimento en curso, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts, familia `DeepseekV3ForCausalLM` (`model_type: deepseek_v3`) |
| Parametros totales | 684.489.845.504 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) en safetensors; no hay GGUF en el repositorio |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8), 163 archivos, 641,3 GiB de pesos / 641,8 GiB totales |
| Modelo base | `deepseek-ai/DeepSeek-V3.1` (commit upstream `c0781d039fb7a1ba2abc4add0bdc293e92d2b8db`) |
| Abliterado | no (base stock) |
| Plantilla de chat | ninguna upstream |
| Modo | revision de ficha (sin cambios en los pesos) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia DeepSeek V3, un transformer con capas de mezcla de expertos (MoE) y atencion multi-cabeza estandar, implementada en `transformers` mediante `DeepseekV3ForCausalLM` con codigo personalizado (`custom_code`). Los metadatos del Hub indican 684.489.845.504 parametros totales; el numero de parametros activos por token no aparece en la informacion disponible.

No hay informacion sobre el entrenamiento en este repositorio: no se documentan tokens de entrenamiento, composicion del dataset, ni fases de RLHF o DPO. El autor indica que este repositorio no entrena ni modifica el modelo base, sino que parte del checkpoint upstream ya cuantizado a FP8 y le anade, o pretende anadirle, tensores adicionales para un "circuit" verificable. La model card describe ese circuit como compuesto por tres componentes (SHA-256, QWork/1 y Leanify/1) que deberian ejecutarse en el forward pass estandar de la familia, preferiblemente en una ruta residual o compartida no enrutada por el router MoE. Sin embargo, el gate de verificacion registra `forward-reads-circuit: fail` y el resto de filas en `pending`, con la construccion descrita como "none: no conversion of this family has passed the gate". El repositorio incluye un archivo `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre.

## Capacidades

- Generacion de texto y conversacion en el modelo base DeepSeek-V3.1.
- Razonamiento y generacion de codigo heredados del modelo base (no verificados en este repositorio).
- Soporte de tool calling: la model card menciona la sintaxis nativa de herramientas `openai_tools_jinja` de la familia, aunque el slot de herramientas para el circuit esta listado como pendiente (`tool-slot`).
- Capacidades agenticas y de razonamiento multi-paso: no verificadas en este commit.
- Capacidades multilingues: no disponibles en los metadatos.
- Capacidades especiales del bake (SHA-256, QWork/1, Leanify/1): declaradas como objetivo, no demostradas; el gate marca `forward-reads-circuit` como `fail`.

## Casos de uso

- Evaluacion de tecnicas de "baking" de circuitos en modelos MoE: el repositorio sirve como banco de pruebas para investigar si es posible incrustar computacion verificable (hash SHA-256, reglas Leanify) en rutas no enrutadas de un transformer MoE sin degradar el modelo base.
- Auditoria de reproducibilidad de checkpoints cuantizados: los campos de commit upstream, commit de bake y gate de conformidad permiten a un equipo de investigacion comprobar que afirmaciones sobre un checkpoint son verificables y cuales no.
- Estudio de cuantizacion FP8 en modelos de gran escala: con 641,3 GiB de pesos en 163 shards, el repositorio documenta el coste real de servir un modelo de ~684B parametros en FP8.
- Desarrollo de loaders alternativos (TensorFold para ROCm, MLX y MPS): la model card referencia PRs abiertos para estos backends, por lo que el repo puede usarse como caso de prueba de compatibilidad.
- Referencia negativa en formacion: el gate con filas `pending` y `fail` es un ejemplo didactico de como documentar afirmaciones no demostradas en una model card.
- Integracion en pipelines de evaluacion de modelos: el repositorio es compatible con `text-generation-inference` y `endpoints_compatible`, lo que permite desplegarlo en infraestructura de inferencia estandar para comparar su comportamiento con el base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan 641,3 GiB (641,8 GiB totales), por lo que se necesita un nodo multi-GPU con al menos ~700 GB de memoria agregada solo para los pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: no caben en una RTX 4090 (24 GB) ni en una GPU de 36 GB; la propia model card marca "no" para 24 GB, 36 GB y 128 GB Strix Halo. Se requiere un cluster de GPUs de datacenter (A100 80 GB, H100 80 GB, H200, MI300X) en configuracion multi-nodo.
- Cabe en consumer GPU: no.
- Opciones de despliegue: `transformers` y vLLM con safetensors FP8. No hay GGUF en el repositorio, por lo que llama.cpp y Ollama no son opciones directas. Los loaders TensorFold para ROCm, MLX y MPS estan en PRs abiertos y, segun la model card, ningun checkpoint ha generado tokens aun.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| `staccs/DeepSeek-V3.1-Qwencoin` | 684.489.845.504 | no disponible | MIT | safetensors FP8 | Revision de ficha, gate pendiente/fallido |
| `deepseek-ai/DeepSeek-V3.1` (base) | ~684B (segun metadatos del derivado) | no disponible | no disponible en esta ficha | safetensors | Checkpoint upstream de referencia |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion solida es frente al modelo base: este repositorio no modifica los pesos del base en la revision actual y anade documentacion y un archivo de circuitos sin manifiesto. No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El gate de verificacion esta incompleto: `forward-reads-circuit` en `fail` y cinco filas en `pending` (`stock-loader`, `base-identity`, `sha256-trace`, `leanify-trace`, `node-invariant`). Las afirmaciones sobre el circuit no estan demostradas.
- La model card retira explicitamente afirmaciones de versiones anteriores (fleet bookends, secciones de circuit generadas, hashes SHA-256/QWork/1/Leanify/1 en los pesos).
- El archivo `model-qwencoin-circuits.safetensors` no esta cubierto por ningun manifiesto.
- No hay plantilla de chat upstream, lo que complica el uso conversacional directo.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de este derivado; debe asumirse el comportamiento del modelo base.
- Licencia MIT declarada, pero el modelo base puede tener condiciones adicionales no reflejadas en este repositorio; conviene verificar la licencia upstream antes de uso comercial.
- No hay GGUF ni cuantizaciones de menor precision, por lo que el despliegue en hardware consumer no es viable.
- La cuantizacion FP8 puede romper la exactitud bit a bit de tensores enteros o potencias de dos, segun advierte la propia model card en la fila `quantization` de la work list.
- El repositorio ocupa 694,1 GB; la descarga y el almacenamiento son costosos.
- No se recomienda su uso en produccion hasta que el gate este en verde.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/DeepSeek-V3.1-Qwencoin
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V3.1
- FullStacc Radio: https://fullstacc.fun
- Reproductor embebido: https://fullstacc.fun/embed
- Stream: https://fullstacc.fun/stream
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
