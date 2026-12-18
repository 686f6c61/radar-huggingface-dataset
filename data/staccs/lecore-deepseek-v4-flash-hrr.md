# staccs/lecore-deepseek-v4-flash-hrr

## Resumen

`staccs/lecore-deepseek-v4-flash-hrr` es un repositorio de superposicion (overlay) experimental construido sobre el checkpoint base `deepseek-ai/DeepSeek-V4-Flash-0731`. Su autor, la cuenta `staccs`, lo describe como un "open bake" para una arquitectura de memoria holografica denominada HRR (holographic reduced representations), distribuida como un unico shard parcheado (`model-00001-of-00048.safetensors`, 0,99 GiB en fp8) que sustituye al shard de embeddings del modelo original, junto con un archivo de configuracion `lecore.json`.

El repositorio no contiene pesos completos: segun la propia model card, no hay safetensors ni GGUF utilizables como modelo autonomo y el estado de la "bake" figura como abierta, con la puerta de validacion en estado `pending` o `fail` en la mayoria de sus filas. El autor retira explicitamente las afirmaciones de versiones anteriores de la ficha sobre circuitos SHA-256, QWork/1 o Leanify/1 incrustados en los pesos. Se trata, por tanto, de un artefacto de investigacion en fase temprana, no de un modelo listo para produccion.

Su relevancia es acotada: sirve como ejemplo de tecnica de memoria externa por overlay sobre un modelo grande, pero no debe confundirse con un modelo entrenado o afinado de forma convencional. La licencia declarada es MIT y el pipeline es `text-generation` con la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer DeepSeek V4 (clase `DeepseekV4ForCausalLM`), con overlay HRR sobre el shard de embeddings |
| Parametros totales | no disponible (depende del modelo base; este repo solo contiene un shard de 0,99 GiB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la ficha; en las pruebas del autor se sirvio con `max_model_len` de 32768 |
| Tipos de cuantizacion | fp8 (safetensors); el autor menciona "HRR gates" sin detallar |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp8), 1 archivo de 0,99 GiB; tamano total del repo 4,1 GB |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado desde cero, sino una superposicion que reemplaza el shard `model-00001-of-00048.safetensors` (correspondiente a `embed.weight`) del checkpoint oficial `deepseek-ai/DeepSeek-V4-Flash-0731`. La arquitectura subyacente es la del modelo base DeepSeek V4 Flash, un transformer con mezcla de expertos (MoE) segun la nomenclatura de la familia DeepSeek V4, aunque la ficha no aporta el numero de parametros ni la configuracion de expertos.

La innovacion propuesta es un mecanismo de memoria denominado HRR (holographic reduced representations) gestionado por una pasarela externa (`leCore gateway`) que ofrece funciones de "spill", "bind" y "sticky", con cabeceras HTTP `X-HRR-Thread` y `X-HRR-Sticky`. El autor indica que las filas del overlay por si solas no recuperan las 99 millones de palabras mencionadas en sus pruebas, y que se requiere la pasarela para ello. No se documenta ningun proceso de entrenamiento, RLHF, DPO ni composicion de dataset; el autor aclara que la "bake" sigue abierta y que la puerta de validacion (`forward-reads-circuit`) figura como `fail` porque el checkpoint preparado no tiene mapa de pesos.

## Capacidades

- Generacion de texto en ingles mediante el modelo base DeepSeek V4 Flash, siempre que se combine con los 47 shards restantes del checkpoint oficial.
- Memoria externa experimental mediante overlay HRR y pasarela leCore (spill, bind, sticky), con aislamiento de hilos por cabecera `X-HRR-Thread`.
- Control de "amnesia" mediante `X-HRR-Sticky: off`, segun la documentacion del autor.
- Compatibilidad con endpoints estilo OpenAI a traves de `https://lecore-front.fly.dev/v1` con el nombre de modelo `deepseek-v4-flash`.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Investigacion sobre memoria externa en LLM: el repositorio permite reproducir el montaje de overlay HRR sobre DeepSeek V4 Flash para estudiar tecnicas de recuperacion de contexto largo sin reentrenar el modelo base.
- Pruebas de concepto de pasarela de memoria: integracion con el gateway leCore para experimentar con spill de KV cache y politicas sticky en entornos de laboratorio.
- Evaluacion de tecnicas de compresion de embeddings: el shard parcheado de 0,99 GiB permite comparar el comportamiento del modelo con y sin la modificacion del peso de embeddings.
- Auditoria de reproducibilidad: el repositorio incluye referencias a pruebas de conformidad (SHA-256, Leanify, invariantes de nodo) utiles para validar pipelines de despliegue de modelos cuantizados en fp8.
- Docencia y formacion: sirve como caso practico de como se estructura un overlay de pesos y por que no debe servirse como modelo completo.
- Integracion en clientes OpenAI: mediante el endpoint compatible se puede apuntar un cliente (por ejemplo Cursor) al servicio para experimentar con el modelo en tareas de generacion de texto en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mediciones internas del autor (por ejemplo, `gpu_tokens=938` en una prueba de 99 millones de palabras y `spill_tokens_est=6296298`), pero no constituyen benchmarks estandarizados ni comparables.

## Requisitos de hardware

- VRAM estimada para el overlay: 0,99 GiB de pesos en fp8 y 1,66 GiB totales segun la tabla del autor; cabe en GPU de 24 GB, 36 GB y 128 GB (Strix Halo).
- Para servir el modelo completo es necesario descargar los 48 shards del checkpoint base DeepSeek V4 Flash (el autor menciona 156 GB).
- GPU recomendadas segun el autor: 2x H200 o 2x RTX PRO 6000 Blackwell; el despliegue de referencia se hizo en Vast con 2x H200.
- El autor advierte que las banderas DeepGEMM MegaMoE y FP4 indexer son especificas de Blackwell, por lo que en Hopper se sirvio sin `--moe-backend deep_gemm_mega_moe` ni `use_fp4_indexer_cache`.
- Opciones de despliegue: vLLM con `--trust-remote-code --tensor-parallel-size 2 --enable-expert-parallel`; el autor menciona loaders para ROCm, MLX y MPS en PRs abiertos de TensorFold, sin tokens generados aun.
- Latencia y throughput: no disponible; el autor indica que la primera conversacion tras inactividad puede tardar minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `staccs/lecore-deepseek-v4-flash-hrr` | overlay de 0,99 GiB sobre DeepSeek V4 Flash | 32768 en las pruebas del autor | MIT | repo experimental, sin pesos completos |
| `deepseek-ai/DeepSeek-V4-Flash-0731` | no disponible en la informacion | no disponible | MIT | checkpoint oficial de 48 shards |
| Otros overlays de memoria externa | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio no contiene pesos completos: no debe servirse como modelo autonomo de 48 shards.
- La "bake" figura como abierta; la fila `forward-reads-circuit` de la puerta de validacion esta en estado `fail` y varias otras en `pending`.
- El autor retira afirmaciones previas sobre circuitos SHA-256, QWork/1 y Leanify/1 incrustados en los pesos.
- El modelo solo declara soporte de ingles.
- La memoria HRR depende de una pasarela externa (leCore gateway); las filas del overlay por si solas no recuperan el contexto anunciado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero aplicables por herencia del modelo base.
- Licencia MIT declarada, sin restricciones comerciales explicitas en la ficha, aunque el caracter experimental del artefacto desaconseja su uso en produccion.
- El despliegue en Hopper requiere desactivar banderas especificas de Blackwell; no hay garantia de paridad de rendimiento entre plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/lecore-deepseek-v4-flash-hrr
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Endpoint compatible OpenAI: https://lecore-front.fly.dev/v1
- PR de capacidades leCore: https://github.com/staccDOTsol/leCore/pull/4
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Radio del autor (referenciada en la model card): https://fullstacc.fun
