# staccs/DeepSeek-V4.1-Flash-1017-lecore-vq10sh12-GGUF

## Resumen

`staccs/DeepSeek-V4.1-Flash-1017-lecore-vq10sh12-GGUF` es una cuantizacion experimental del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1017`, publicado por el usuario `staccs` bajo el formato GGUF con una tecnica propietaria de cuantizacion vectorial denominada `lecore-vq10sh12`. El repositorio contiene un unico fichero de pesos de 99,12 GB (92,31 GiB) y declara 102.247.695.722 parametros completos en los metadatos del Hub, lo que situa al modelo base en la categoria de modelos de mezcla de expertos (MoE) de gran escala.

La model card es inusualmente transparente sobre el estado del artefacto: el propio autor califica la publicacion como "open bake" y reconoce que la carga con `llama.cpp`, `vLLM` u `Ollama` no es posible porque esos runtimes no pueden leer los blobs de cuantizacion vectorial. Solo el runtime parcheado `ds4-server` (repositorio `staccs/ds4-winhip`) puede ejecutarlo, y requiere aproximadamente 203 GB adicionales en shards "Engram". La tabla de compuertas (gate) del repositorio marca como fallidos los controles de carga con el loader estandar y de lectura del circuito en la pasada forward.

Por tanto, este repositorio debe tratarse como un experimento de investigacion sobre cuantizacion vectorial aplicada a un modelo MoE de DeepSeek, no como una distribucion lista para produccion. Su interes radica en documentar una tecnica alternativa de compresion (VQ frente a las cuantizaciones escalares habituales tipo Q4_K_M) y en la honestidad de su trazabilidad, pero no existe evidencia publicada de que genere tokens correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia `DeepseekV41ForCausalLM` (`model_type: deepseek_v41`) |
| Parametros totales | 102.247.695.722 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `lecore-vq10sh12` (cuantizacion vectorial, `lecore VQ`); fichero etiquetado como `q4k-mtpnative` |
| Idiomas soportados | ingles (`en`) segun los tags del repositorio |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero unico de 99,12 GB / 92,31 GiB) y `safetensors` para el manifiesto de circuitos |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia `DeepseekV41ForCausalLM` con arquitectura de mezcla de expertos, segun los tags `deepseek` y `moe` del repositorio y el identificador de modelo `deepseek_v41`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card de este repositorio no describe el entrenamiento del modelo original y la informacion proporcionada no incluye la ficha de `deepseek-ai/DeepSeek-V4.1-Flash-1017`.

La innovacion tecnica del repositorio es la cuantizacion vectorial `lecore-vq10sh12`, que sustituye la cuantizacion escalar por bloques por un esquema de cuantizacion vectorial (VQ) con codebooks aprendidos. El autor advierte de que esta tecnica rompe la exactitud bit a bit de los tensores enteros y de potencia de dos, lo que obliga a mantener ciertos tensores sin cuantizar en la ruta de dequantizacion del runtime o a ejecutarlos antes de las capas cuantizadas. El repositorio incluye ademas un fichero `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre y que, segun la propia tabla de compuertas, no ha sido verificado.

## Capacidades

- Generacion de texto en ingles, segun el `pipeline_tag: text-generation` y el tag de idioma `en`.
- Razonamiento y codigo: capacidades heredadas del modelo base DeepSeek-V4.1-Flash-1017, no verificadas en este artefacto.
- Soporte de tool calling: la model card menciona la sintaxis `openai_tools_jinja` (`generic_openai`/`deepseek_tools`) como ranura nativa de herramientas del modelo base, pero el elemento `tool-slot` de la lista de trabajo figura como abierto.
- Modo de circuitos (SHA-256, QWork/1, Leanify/1): el autor los describe como componentes del "bake", pero las compuertas `forward-reads-circuit`, `sha256-trace` y `leanify-trace` estan en estado fallido o pendiente.
- Capacidades multilingues: solo ingles declarado; no hay evidencia de soporte de otros idiomas.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido ("thinking").

## Casos de uso

- Investigacion sobre cuantizacion vectorial: el repositorio sirve como banco de pruebas para evaluar si un esquema VQ con codebooks aprendidos (`lecore-vq10sh12`) mantiene la perplejidad de un MoE de 102.000 millones de parametros frente a cuantizaciones escalares como Q4_K_M, midiendo la degradacion en tareas de generacion de texto en ingles.
- Analisis de trazabilidad de artefactos: la tabla de compuertas (gate) y la lista de trabajo abierta permiten estudiar metodologias de verificacion de pesos cuantizados, incluyendo comprobaciones de integridad del modelo base (`base-integrity`) y conformidad SHA-256.
- Desarrollo de runtimes alternativos: el repositorio documenta los requisitos de un loader capaz de leer blobs de cuantizacion vectorial, lo que resulta util para quienes trabajan en `ds4-server` o en los PR abiertos de TensorFold para ROCm, MLX y MPS.
- Evaluacion de hardware de gran memoria: con 92,93 GiB totales, el artefacto solo cabe en equipos con 128 GB de memoria unificada como Strix Halo, por lo que puede emplearse para caracterizar el rendimiento de inferencia de MoE cuantizados en ese tipo de plataforma.
- Docencia y divulgacion sobre cuantizacion: la model card explica de forma explicita por que la cuantizacion de tensores enteros y de potencia de dos rompe la exactitud bit a bit, lo que la convierte en material didactico sobre los limites de las tecnicas de compresion.
- Auditoria de licencias y procedencia: al declarar licencia MIT y modelo base identificado, el repositorio permite practicar flujos de verificacion de procedencia de pesos derivados antes de su uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye mediciones de MMLU, HumanEval, GSM8K ni de perplejidad, y la propia tabla de compuertas indica que no se ha generado ningun token desde ningun checkpoint (`no token has been generated from any checkpoint yet`).

## Requisitos de hardware

- VRAM estimada para inferencia: 92,93 GiB totales para la cuantizacion `lecore-vq10sh12` (92,31 GiB de pesos). No cabe en GPUs de 24 GB ni de 36 GB; requiere al menos 128 GB de memoria unificada (Strix Halo) segun la tabla del autor.
- Memoria adicional: aproximadamente 203 GB en shards "Engram" para el runtime `ds4-server`.
- GPU recomendadas: no disponible. La unica plataforma confirmada en la model card es Strix Halo con 128 GB; el soporte para ROCm, MLX y MPS esta en PR abiertos de TensorFold y no se ha validado.
- Cabe en GPU de consumo: no, ni en RTX 4090 (24 GB) ni en GPUs de 36 GB.
- Opciones de despliegue: exclusivamente `ds4-server` del repositorio `staccs/ds4-winhip` (builds para Windows/HIP). `llama.cpp`, `vLLM` y `Ollama` no pueden cargar los blobs VQ.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `staccs/DeepSeek-V4.1-Flash-1017-lecore-vq10sh12-GGUF` | 102.247.695.722 | no disponible | GGUF, VQ `lecore-vq10sh12` (92,93 GiB) | MIT | Solo con `ds4-server`; gates de carga fallidos |
| `deepseek-ai/DeepSeek-V4.1-Flash-1017` (modelo base) | no disponible | no disponible | `safetensors` | no disponible | Checkpoint remoto; sin bytes locales para comparar |
| Cuantizaciones GGUF estandar (Q4_K_M y similares) de modelos MoE de ~100.000 millones | ~100.000 millones | no disponible | GGUF escalar | depende del modelo base | Compatibles con `llama.cpp`, `vLLM` y `Ollama` |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada. La diferencia principal frente a cuantizaciones GGUF convencionales es que estas ultimas son cargables por los runtimes estandar, mientras que `lecore-vq10sh12` exige un runtime parcheado.

## Limitaciones y advertencias

- El artefacto no es cargable con `llama.cpp`, `vLLM` ni `Ollama`; solo funciona con `ds4-server`, y la compuerta `stock-loader` figura como fallida porque `DeepseekV41ForCausalLM` no existe en `transformers`.
- La compuerta `forward-reads-circuit` esta en estado `fail`: el checkpoint preparado no tiene mapa de pesos, por lo que no hay evidencia de que la pasada forward lea los tensores del circuito.
- Las compuertas `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant` estan pendientes; no existen los ficheros `SHA256-CONFORMANCE.json`, `LEANIFY-CONFORMANCE.json` ni `NODE-CONFORMANCE.json`.
- No se ha generado ningun token desde ningun checkpoint segun la propia model card; no hay evidencia empirica de calidad de generacion.
- La cuantizacion vectorial puede romper la exactitud bit a bit de tensores enteros y de potencia de dos; el autor reconoce que debe mantenerse una ruta de dequantizacion sin cuantizar o ejecutar esos tensores antes de las capas cuantizadas.
- El repositorio incluye un fichero `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre, lo que plantea dudas sobre la procedencia y el proposito de esos tensores.
- El estado "abliterated" no esta confirmado, aunque la model card lo menciona; esto afecta a las garantias de alineacion y seguridad del modelo.
- Idioma limitado al ingles; no hay evidencia de capacidades multilingues.
- Licencia MIT declarada, pero el modelo base es de terceros y no se detallan las obligaciones de atribucion ni las restricciones de uso comercial del checkpoint original.
- El repositorio incluye enlaces promocionales a un servicio de radio en streaming (`fullstacc.fun`) ajenos al contenido tecnico del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-lecore-vq10sh12-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Runtime `ds4-server`: https://huggingface.co/staccs/ds4-winhip
- PR de TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- Enlace promocional incluido en la model card (no relacionado con el modelo): https://fullstacc.fun
