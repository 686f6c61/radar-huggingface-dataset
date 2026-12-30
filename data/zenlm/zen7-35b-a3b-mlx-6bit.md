# zenlm/zen7-35b-a3b-mlx-6bit

## Resumen
Zen 7 Base 35B-A3B · MLX 6-bit es el paquete cuantizado a 6 bits para Apple Silicon del modelo Zen 7 Base, distribuido por zenlm (Vinculado a Hanzo AI, Inc. y Zoo Labs Foundation). Se trata de un transformer de mezcla de expertos (MoE) con nombre comercial 35B-A3B: la configuracion declara 40 capas, 256 expertos enrutados y 8 expertos activos por token, bajo la arquitectura `qwen4_moe`. El paquete ocupa 45.225.165.847 bytes repartidos en 10 ficheros, con 2.271 tensores mapeados a 9 shards.

El modelo esta orientado a generacion de texto y codigo agentico (etiquetas `agentic-coding`, `mcp`, `freehand`), con soporte declarado de ingles, chino y multilingue. Su licencia Apache-2.0 facilita el uso comercial y la modificacion, y la exportacion MLX permite ejecutarlo en Macs con chip Apple Silicon sin depender de CUDA.

Su relevancia actual radica en que ofrece una ventana declarada de 1.048.576 posiciones en un paquete de ~45 GB apto para equipos de escritorio Apple, algo poco frecuente en modelos MoE de este rango. No obstante, la propia model card advierte de que el limite de posiciones no garantiza la calidad de recuperacion a esa longitud y que no acompaña ningun informe de benchmarks a estos pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (configuracion `qwen4_moe`), 40 capas, 8 expertos enrutados activos de 256, `ple_layer_ids = [2]` |
| Parametros totales | No verificado (el recuento de parametros del repo no es verificable; el nombre comercial indica 35B-A3B) |
| Parametros activos | No verificado (A3B sugiere ~3B activos, dato no confirmado en la informacion disponible) |
| Longitud de contexto | 1.048.576 posiciones (segun `config.json`; la calidad de recuperacion a esa longitud no esta establecida) |
| Tipos de cuantizacion | MLX 6-bit: 586 modulos indexados a 6 bits y 76 modulos a 8 bits, todos con grupos de 64 |
| Idiomas soportados | Ingles (en), chino (zh) y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX + safetensors (9 shards de 45.200.616.060 bytes, mas `extras/zen7_loop_weights.safetensors` de 24.549.787 bytes) |

## Arquitectura y entrenamiento
La configuracion es una MoE de 40 capas con 256 expertos enrutados y 8 activos por token, mas una capa de embeddings posicionales (`ple_layer_ids = [2]`). El paquete MLX cuantiza 586 modulos a 6 bits y 76 a 8 bits, todos con grupos de 64, lo que reduce el peso respecto al BF16 manteniendo precision superior a 4 bits en los modulos mas sensibles. Incluye un fichero adicional de pesos de recurrencia (`zen7_loop_weights.safetensors`, 24.549.787 bytes), lo que sugiere algun mecanismo de estado recurrente o de bucle, aunque la model card no detalla su funcionamiento.

No se han publicado datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF, DPO o ajuste por instrucciones en la informacion proporcionada. La model card indica explicitamente que la etiqueta de liberacion de este paquete MLX (`v20261215-nullspace-v2f-r3`) no coincide con la del paquete BF16 (`v20261219-v2g-enso-v2-hardortho-a085`) y que los registros disponibles no permiten establecer que esta exportacion derive de esa revision BF16; la certificacion de formato emparejado queda sin verificar.

## Capacidades
- Generacion de texto conversacional y multilingue (ingles, chino y otros idiomas declarados como `multilingual`).
- Codigo agentico: las etiquetas `agentic-coding`, `mcp` y `freehand` indican orientacion a flujos de agentes, servidores MCP (Model Context Protocol) e interfaces de ejecucion libre.
- Contexto muy largo declarado (1.048.576 posiciones), apto en principio para tareas de recuperacion sobre documentos extensos; sin garantia de calidad a esa longitud.
- Soporte de conversacion multi-turno segun la etiqueta `conversational`.
- No se documentan en la informacion disponible capacidades de vision, audio, modo de razonamiento explicito ni tool calling verificado.

## Casos de uso
- Agentes de programacion sobre repositorios extensos: con una ventana declarada de 1.048.576 posiciones y etiquetas de `agentic-coding` y `mcp`, puede cargar arboles de proyecto completos y servir como backend de agentes que invocan herramientas via MCP.
- Asistente de desarrollo local en Mac: al estar empaquetado en MLX 6-bit (~45 GB), se ejecuta en Apple Silicon sin GPU dedicada, lo que permite integrarlo en un IDE local para autocompletado y refactorizacion sin enviar codigo a la nube.
- Analisis de documentos largos en ingles o chino: la ventana de contexto permite procesar contratos, informes tecnicos o historiales completos, con la advertencia de que la calidad de recuperacion a longitudes maximas no esta verificada.
- Atencion al cliente bilingue (en/zh): conversaciones multi-turno en mercados angloparlantes y sinoparlantes con la misma instancia del modelo.
- Procesamiento por lotes en estaciones de trabajo Apple: para tareas de generacion de texto y resumen sobre grandes volumenes de datos con licencia Apache-2.0, sin restricciones de uso comercial.
- Evaluacion comparativa de formatos MLX frente a BF16: dado que los ficheros incluyen `SHA256SUMS` y manifiesto de empaquetado, el paquete sirve para reproducir experimentos de cuantizacion 6/8-bit y medir perdida de calidad frente al paquete BF16.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card lo indica de forma explicita: "No benchmark report for this package accompanies the weights."

## Requisitos de hardware
- VRAM/memoria unificada estimada: el paquete pesa 45.225.165.847 bytes (~42,1 GiB) mas `zen7_loop_weights.safetensors`; se necesita memoria unificada Apple Silicon de al menos 48 GB para cargarlo con holgura, y 64 GB o mas para trabajar con contexto largo.
- Este paquete es MLX, por lo que solo es ejecutable en Apple Silicon (series M); no es directamente compatible con GPU NVIDIA/AMD sin reconvertir a GGUF u otro formato.
- No cabe en GPUs de consumo con 16-24 GB (RTX 4090, RTX 5090) en su formato actual.
- Opciones de despliegue: `mlx-lm` sobre macOS con Apple Silicon; descarga via `hf download zenlm/zen7-35b-a3b-mlx-6bit` con verificacion `shasum -a 256 -c SHA256SUMS`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| zen7-35b-a3b-mlx-6bit | No verificado (nombre comercial 35B-A3B) | 1.048.576 | Apache-2.0 | MLX safetensors 6/8-bit | Paquete MLX para Apple Silicon |
| zenlm/zen7-35b-a3b (BF16) | No verificado | No indicado en la informacion | Apache-2.0 | Safetensors BF16 | Revision `v20261219-v2g-enso-v2-hardortho-a085`; no se confirma relacion con este paquete |
| Otras MoE de rango 30-40B (Qwen MoE, Mixtral, etc.) | No disponible | No disponible | No disponible | No disponible | No se han aportado datos comparables en la informacion recibida |

No se dispone de datos verificados de benchmarks ni de parametros exactos para hacer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias
- El recuento de parametros del repositorio no es verificable; no conviene inferir tamano de pesos ni VRAM a partir de la etiqueta 35B-A3B.
- La model card advierte que el limite de 1.048.576 posiciones no implica calidad de recuperacion a esa longitud: hay que validar la degradacion con pruebas propias.
- No se confirma que este paquete MLX derive de la revision BF16 publicada; la certificacion de formato emparejado queda sin verificar.
- No hay benchmarks publicados para estos pesos: cualquier afirmacion de rendimiento comparativo carece de respaldo.
- Solo se documentan ingles, chino y la etiqueta generica `multilingual`; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion no cuantificado; sin datos sobre alineacion (RLHF/DPO) en la informacion disponible.
- Requiere macOS con Apple Silicon y al menos 48-64 GB de memoria unificada; no apto para entornos CUDA sin conversion previa.
- Licencia Apache-2.0 permite uso comercial, pero debe respetarse el fichero NOTICE con atribuciones.

## Enlaces
- Paquete en Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit
- Paquete BF16 de referencia: https://huggingface.co/zenlm/zen7-35b-a3b
- Checksums del paquete: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit/raw/main/SHA256SUMS
- Licencia Apache-2.0: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit/raw/main/NOTICE
- Manifiesto MLX: `./zen7_mlx_manifest.json` (en el repositorio)
- Indice de tensores: `./model.safetensors.index.json` (en el repositorio)
- Pesos de recurrencia: `./extras/zen7_loop_weights.safetensors` (en el repositorio)
- Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
