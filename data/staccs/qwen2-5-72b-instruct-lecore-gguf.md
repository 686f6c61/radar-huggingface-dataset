# staccs/Qwen2.5-72B-Instruct-lecore-GGUF

## Resumen

`staccs/Qwen2.5-72B-Instruct-lecore-GGUF` es una cuantizacion GGUF experimental del modelo `Qwen/Qwen2.5-72B-Instruct`, publicada por el usuario `staccs` bajo el marco de trabajo que el autor denomina "open bake". El modelo base es un transformer decoder-only de la familia `Qwen2ForCausalLM` con 72.706.203.648 parametros (unos 72,7 B), orientado a generacion de texto conversacional y ajustado para instrucciones.

La relevancia de esta publicacion es cuestionable desde el punto de vista tecnico: la propia model card declara que el "bake status" es OPEN y que la construccion del checkpoint no ha superado ninguna de las comprobaciones de su proceso (gate). En concreto, la fila `forward-reads-circuit` figura como "fail", el checkpoint no tiene mapa de pesos y la propia tarjeta indica que "no se ha generado ningun token desde ningun checkpoint". Es decir, se distribuyen pesos cuantizados de un modelo conocido, pero las afirmaciones adicionales del autor sobre circuitos SHA-256, QWork/1 o Leanify/1 estan explicitamente retiradas para este commit.

Para un desarrollador que necesite un Qwen2.5-72B-Instruct cuantizado en GGUF, la fuente recomendada es el repositorio oficial de Qwen o cuantizaciones de terceros consolidadas; este repositorio debe tratarse como un artefacto experimental sin validacion de calidad demostrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Qwen2 (`Qwen2ForCausalLM`, `model_type: qwen2`) |
| Parametros totales | 72.706.203.648 (~72,7 B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | `lecore-mix` (28,87 GiB de pesos; 31,37 GiB total) y `Q4_K_M` (44,16 GiB de pesos; 46,66 GiB total) |
| Idiomas soportados | Ingles (segun metadatos del Hub y model card) |
| Licencia | `other` (licencia del modelo base Qwen2.5-72B-Instruct; consultar terminos de Qwen) |
| Formato de pesos | GGUF (libreria `gguf`); el repositorio incluye ademas un archivo `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen2.5-72B-Instruct` es un transformer decoder-only de la familia Qwen2 con normalizacion RMSNorm, atencion con RoPE y atencion de consulta agrupada (GQA), entrenado por Alibaba Qwen con un corpus multilingue y posteriormente ajustado con instrucciones y preferencias. Los detalles exactos de numero de tokens de entrenamiento, composicion del dataset y metodo de alineacion (RLHF/DPO) no estan disponibles en la informacion proporcionada para este repositorio derivado.

La contribucion especifica de `staccs` es una cuantizacion GGUF en dos variantes: una denominada `lecore-mix`, que segun la model card usa los mismos bits por tensor que unos pesos MLX de referencia, y una `Q4_K_M` estandar. La model card menciona tambien un modo "circuits" en estado `pending bake`, sin manifiesto `qwencoin-circuits.json`, y un archivo `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre. El autor retira explicitamente las afirmaciones de la tarjeta anterior sobre circuitos SHA-256, QWork/1 y Leanify/1 incrustados en los pesos. No hay innovaciones tecnicas verificadas (decodificacion especulativa, atencion lineal, etc.) documentadas para este checkpoint.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-72B-Instruct.
- Razonamiento, codigo y matematicas: capacidades del modelo base, no verificadas de forma independiente en este checkpoint.
- Soporte de tool calling / function calling: la model card menciona la sintaxis nativa de Qwen (`qwen_hermes` / `qwen_hermes_json`, con etiquetas `tool_call`), pero el item `tool-slot` del work list figura como pendiente.
- Soporte de agentes y razonamiento multi-paso: no verificado en este checkpoint.
- Capacidades multilingues: los metadatos declaran solo ingles; el modelo base Qwen2.5 soporta mas idiomas, pero este repositorio no lo documenta.
- Modo "thinking", vision o audio: no disponibles.
- Nota critica: la model card indica que no se ha generado ningun token desde ningun checkpoint de este repositorio, por lo que ninguna capacidad esta empiricamente confirmada.

## Casos de uso

- Evaluacion de cuantizaciones GGUF: el caso de uso mas realista es comparar la calidad de `lecore-mix` frente a `Q4_K_M` y frente a cuantizaciones oficiales de Qwen2.5-72B-Instruct en tareas de generacion en ingles, usando `llama.cpp` o LM Studio.
- Despliegue local en hardware de gran memoria: la variante `lecore-mix` (31,37 GiB totales) cabe en equipos con 36 GB de memoria unificada (Mac con 36 GB) o en Strix Halo con 128 GB, segun la tabla de la model card; `Q4_K_M` requiere 46,66 GiB totales y solo cabe en configuraciones de 128 GB o superiores.
- Inferencia con llama.cpp en GPU AMD via HIP o Vulkan: la model card indica soporte para builds HIP, Vulkan y Metal de llama.cpp; util para entornos sin CUDA.
- Integracion con Ollama: el repositorio documenta `ollama run hf.co/staccs/Qwen2.5-72B-Instruct-lecore-GGUF:Q4_K_M`, lo que permite probar el modelo en flujos de trabajo locales con Ollama.
- Experimentacion con el marco "open bake" del autor: investigadores interesados en reproducir o auditar el proceso de gate descrito en la model card (filas `stock-loader`, `base-identity`, `sha256-trace`, etc.) pueden usar el repositorio como caso de estudio.
- Generacion de texto en ingles de proposito general: si se valida la calidad de los pesos, el modelo base es adecuado para resumen, redaccion y respuesta a preguntas en ingles; no obstante, se recomienda usar el repositorio oficial de Qwen para produccion.

## Benchmarks y rendimiento

La model card reporta resultados de `lm-eval-harness 0.4.9` sobre los pesos enviados dequantizados a bf16 en GPU. Se trata de subconjuntos: MMLU 5-shot sobre las primeras 10 preguntas de cada una de las 57 materias, y GSM8K 5-shot sobre los primeros 100 problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). El autor advierte de un ruido de muestreo de ±2-4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (pesos MLX; el GGUF lecore-mix usa los mismos bits por tensor) | 82,1 % | 83,0 % | 75,0 % |
| stock 3-bit affine, group 64 (simulado) | 84,0 % | 92,0 % | 76,0 % |

No se ejecutaron benchmarks de tareas downstream. No hay datos de benchmarks para la variante `Q4_K_M` en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: `lecore-mix` requiere 31,37 GiB totales (28,87 GiB de pesos); `Q4_K_M` requiere 46,66 GiB totales (44,16 GiB de pesos).
- GPU recomendadas: la model card indica compatibilidad con builds HIP, Vulkan y Metal de llama.cpp; no especifica modelos de GPU concretos.
- Cabe en consumer GPU: segun la tabla del autor, `lecore-mix` no cabe en 24 GB, si cabe en 36 GB y en 128 GB Strix Halo; `Q4_K_M` no cabe en 24 GB ni en 36 GB, solo en 128 GB Strix Halo.
- Opciones de despliegue: llama.cpp (`llama-cli -hf staccs/Qwen2.5-72B-Instruct-lecore-GGUF -p "Hello" -n 256`), Ollama (`ollama run hf.co/staccs/Qwen2.5-72B-Instruct-lecore-GGUF:Q4_K_M`), LM Studio (buscar `staccs/Qwen2.5-72B-Instruct-lecore-GGUF`). TensorFold (ROCm, MLX, MPS) figura como "coming", con PRs abiertos y sin tokens generados aun.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `staccs/Qwen2.5-72B-Instruct-lecore-GGUF` | 72,7 B | No disponible | MMLU 82,1 % (subset, lecore-mix); GSM8K strict 83,0 % | `other` | GGUF en Hub; gate de validacion en estado fail/pending |
| `Qwen/Qwen2.5-72B-Instruct` (oficial) | 72,7 B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Licencia Qwen | Safetensors en Hub; referencia oficial |
| Cuantizaciones GGUF de terceros de Qwen2.5-72B-Instruct (p. ej. Q4_K_M) | 72,7 B | No disponible | No disponible en la informacion proporcionada | Segun el publicador | GGUF en Hub; ampliamente usadas |

No se dispone de datos verificados de modelos comparables en la informacion proporcionada mas alla del propio modelo base.

## Limitaciones y advertencias

- Estado de validacion: la model card declara `forward-reads-circuit: fail`, `stock-loader: pending`, `base-identity: pending`, `sha256-trace: pending`, `leanify-trace: pending` y `node-invariant: pending`. Solo la fila `card` figura como `pass`.
- Sin generacion verificada: el autor indica que no se ha generado ningun token desde ningun checkpoint de este repositorio.
- Afirmaciones retiradas: las afirmaciones de la tarjeta anterior sobre circuitos SHA-256, QWork/1 y Leanify/1 incrustados en los pesos estan explicitamente retiradas para este commit.
- Archivo sin manifiesto: el repositorio incluye `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre.
- Sesgos: no documentados en la informacion proporcionada; heredados del modelo base Qwen2.5-72B-Instruct.
- Riesgo de alucinacion: no evaluado en este checkpoint; el modelo base es un LLM de 72,7 B con riesgo habitual de alucinacion en tareas factuales.
- Idioma: los metadatos declaran solo ingles, aunque el modelo base soporta mas idiomas.
- Licencia: `other`; para uso comercial deben consultarse los terminos de la licencia de Qwen2.5-72B-Instruct.
- Caveat de produccion: no se recomienda su uso en produccion sin validacion independiente de la calidad de los pesos y sin confirmar que el checkpoint carga correctamente con el loader estandar de llama.cpp.
- Plantilla de chat: la model card indica "none upstream" para la plantilla de chat, lo que puede afectar al formateo de conversaciones.
- Ruido de benchmarks: los resultados reportados provienen de subconjuntos con ±2-4 puntos de ruido de muestreo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen2.5-72B-Instruct-lecore-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-72B-Instruct
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Sitio del autor (FullStacc Radio): https://fullstacc.fun
- Reproductor embebido: https://fullstacc.fun/embed
- Stream: https://fullstacc.fun/stream

Nota: los resultados de busqueda web sobre "STACCS" corresponden a un juego de cartas de BoardGameGeek y a la tienda STICCY, sin relacion con este modelo; se omiten por no ser relevantes.
