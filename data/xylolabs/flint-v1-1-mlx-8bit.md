# Xylolabs/flint-v1.1-MLX-8bit

## Resumen

Flint v1.1 MLX 8-bit es la version cuantizada a 8 bits del modelo Flint 1.1 de Recursive, un modelo de lenguaje de tipo mixture-of-experts (MoE) disenado especificamente para agentes de programacion. Esta conversion, realizada por Xylolabs, traduce el checkpoint BF16 original al formato MLX para su ejecucion en Apple Silicon mediante la libreria `mlx-lm`, con pesos de 8 bits que ocupan 42,3 GB en el repositorio.

El modelo base cuenta con 39.800 millones de parametros totales y aproximadamente 2.500 millones activos por token, lo que lo situa en la categoria "40B-A2.5B". Su proposito principal es investigar bases de codigo, corregir errores, implementar funcionalidades y escribir tests, con soporte para razonamiento y uso de herramientas multi-turno. Es relevante ahora porque la version BF16 obtiene un 91,5% en SWE-bench Pro v2, un 76,6% en SWE-bench Verified y un 64,5% en Terminal-Bench 2.1, y esta cuantizacion 8-bit conserva un 87,07% de acuerdo top-1 con el modelo BF16 en WikiText-2, con una divergencia KL media de 0,29.

La ventana de contexto documentada del modelo base es de 262.144 tokens, incluyendo prompt y salida generada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only MoE (49 capas: 2 densas + 47 MoE) |
| Parametros totales | 39.800 millones (39.8B) |
| Parametros activos | Aproximadamente 2.500 millones por token (incluye la cabeza de salida; cuerpo activo ~2.200 millones) |
| Longitud de contexto | 262.144 tokens (configuracion documentada del base) |
| Tipos de cuantizacion | 8-bit MLX (esta version); el modelo base dispone de variante 4-bit mix (24,94 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

Flint 1.1 es un transformer decoder-only MoE desarrollado por Recursive. Consta de 49 capas: dos capas densas iniciales seguidas de 47 capas MoE. La atencion combina 35 capas con ventana deslizante de 513 tokens (el token actual mas los 512 anteriores) y 14 capas de atencion completa sin codificacion posicional; las capas de ventana usan RoPE. Emplea 32 cabezas de query y 4 de key/value con dimension de cabeza 128, normalizacion QK RMSNorm por cabeza y attention sinks aprendidos por cabeza. Cada capa MoE dispone de 256 expertos enrutados, seleccionando 6 por token, mas un experto compartido siempre activo. El vocabulario es de 150.144 tokens y la fecha de corte de conocimiento declarada es junio de 2026.

El repositorio original contiene el checkpoint BF16, configuracion, tokenizador, plantilla de chat y un kit de servicio SGLang. Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Entre las innovaciones tecnicas destacables figuran los attention sinks por cabeza, la mezcla de atencion ventana/full, y una robustez a cuantizacion especialmente disenada: segun el autor, la cuantizacion NVFP4 simulada reduce la tasa de resolucion 1,2 puntos en Flint 1.1 frente a 3,4 puntos en Flint, con errores de llamada a herramienta casi nulos (0,0% en 4-bit). La conversion MLX 8-bit registra divergencia KL media de 0,290489 (WikiText-2), 0,214646 (chat) y 0,276756 (held-out), con acuerdos top-1 de 87,07%, 89,98% y 87,82% respectivamente frente al BF16.

## Capacidades

- Generacion de texto, razonamiento y conversacion multi-turno.
- Uso de herramientas (tool calling / function calling) orientado a agentes de programacion.
- Investigacion de bases de codigo, correccion de errores, implementacion de funcionalidades y escritura de tests.
- Razonamiento multi-paso y generalizacion entre distintos harness de agente (Pi, Mini-SWE-Agent, Claude Code, Cline, Codex).
- Capacidad multilingue: no documentada de forma explicita en la informacion disponible (idiomas "no disponibles").
- Modo de texto unicamente: entrada y salida de texto, sin vision ni audio.
- Instrucciones y seguimiento de formato: 96,2% en IFEval segun el autor.

## Casos de uso

- Mantenimiento de repositorios en produccion: el modelo explora bases de codigo, localiza el origen de un bug y propone un parche verificable, aprovechando su entrenamiento en SWE-bench (76,6% Verified, 91,5% Pro v2) para tareas de resolucion de incidencias sobre repos reales.
- Automatizacion de agentes de programacion en CLI: gracias al uso robusto de herramientas (hasta 93,5% de tasa de resolucion en seis harness con menos de 0,4% de errores de llamada), puede integrarse en flujos tipo terminal donde ejecuta comandos y edita archivos.
- Generacion de tests unitarios: se le pide leer un modulo existente y redactar baterias de tests coherentes con la API, tarea cubierta explicitamente en su diseno.
- Revision de codigo asistida en CI/CD: el modelo puede revisar diffs y señalar problemas mediante function calling, con la ventana de 262.144 tokens permitiendo analizar ficheros y contexto extensos en una sola pasada.
- Orquestacion de busqueda y recuperacion web dentro de agentes: la puntuacion de 66,6% en WideSearch (Item F1) sugiere utilidad en flujos que combinan busqueda y sintesis para tareas de investigacion tecnica.
- Asistentes de desarrollo en Apple Silicon local/privado: esta variante MLX 8-bit ejecuta el modelo en Macs equipados con Apple Silicon con un repo de 42,3 GB, permitiendo inferencia local para equipos que no pueden usar GPUs NVIDIA en la nube.
- Generacion de codigo con formato estricto: el 96,2% en IFEval lo hace util para salidas JSON o estructuras fijas en pipelines automatizados.

## Benchmarks y rendimiento

Datos del modelo base Flint 1.1 (BF16) publicados por Recursive, salvo la fila de fidelidad de la cuantizacion MLX:

| Benchmark | Flint 1.1 (BF16) |
|---|---|
| Terminal-Bench 2.1 (Terminus 2) | 64,5% pass@1 (media de 5 intentos) |
| SWE-bench Pro v2 | 91,5% pass@1 (media de 5 intentos) |
| SWE-bench Verified (mini-swe-agent) | 76,6% pass@1 (media de 5 intentos) |
| MCP-Atlas (filtrado, subs. 407/500) | 66,8% pass@0.75 |
| WideSearch | 66,6% Item F1 |
| IFEval | 96,2% pass@1 (media de 5 intentos) |
| Tasa de resolucion en 6 harness de agente (200 tareas c/u, 1 intento) | 91,0%–93,5%, con errores de herramienta <= 0,4% |

Fidelidad de la cuantizacion MLX respecto a BF16 (MLX, `mlx-lm` commit `2d4df8d9`, chunks de 512 tokens):

| Version | Tamano | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 42,30 GB | 0,290489 / 87,07% | 0,214646 / 89,98% | 0,276756 / 87,82% |
| Xylolabs MLX 4-bit mix | 24,94 GB | 0,812588 / 74,33% | 0,611345 / 80,43% | 0,765404 / 75,95% |

No se han publicado otros resultados (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 42,3 GB de pesos en safetensors (8-bit MLX); el modelo BF16 original es sustancialmente mayor.
- Inferencia en Apple Silicon: esta variante MLX esta pensada para ejecutarse con `mlx-lm` (main tras el tag v0.32.2, commit `2d4df8d9`, con MLX 0.32.5). Requiere memoria unificada suficiente para cargar 42,3 GB de pesos mas overhead de contexto; no se indica un modelo de Mac concreto en la informacion disponible.
- Inferencia del modelo base BF16: segun el autor, Flint 1.1 se ejecuta en una GPU B300 o H200 por replica con SGLang (la model card se corta tras "with the SGL...").
- GPU consumer (RTX 4090, etc.): no disponible para esta variante MLX; no hay datos de ejecucion en CUDA para el checkpoint 8-bit MLX.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.chat`) para esta variante; SGLang para el checkpoint BF16 en NVIDIA. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tip de carga: la model card advierte que el recuento de parametros no esta verificado y que no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint 1.1 (RecursiveSI/flint-v1.1, BF16) | 39,8B totales / ~2,5B activos | 262.144 tokens | 91,5% SWE-bench Pro v2; 76,6% Verified; 64,5% Terminal-Bench 2.1 | Apache 2.0 | Hugging Face (formato MLX/SGLang) |
| Xylolabs MLX 8-bit (este) | 39,8B totales / ~2,5B activos | La del base (262.144 tokens documentados) | Fidelidad al BF16: 87,07% top-1 en WikiText-2; 89,98% en chat | Apache 2.0 | Hugging Face, libreria MLX |
| Xylolabs MLX 4-bit mix | 39,8B totales / ~2,5B activos | La del base | Fidelidad al BF16: 74,33% top-1 en WikiText-2; 80,43% en chat | Apache 2.0 | Hugging Face, 24,94 GB |
| Flint (version anterior) | No disponible | No disponible | 81,6% tasa de resolucion media en harness (BF16) | No disponible | No disponible |

No se dispone de datos de otros modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo de codigo, cabe esperar sesgos derivados de datos de programacion, pero no hay evidencia publicada aqui.
- Riesgo de alucinacion: no cuantificado en la model card; el rendimiento en agentes de codigo sugiere que los errores de llamada a herramienta son bajos (<= 0,4%), pero no elimina alucinaciones en texto o codigo generado.
- Contexto e idioma: la ventana de 262.144 tokens es la configuracion documentada del base; las capas de atencion completa no usan codificacion posicional, lo que conviene tener presente en casos de contexto extremo. Los idiomas soportados no estan disponibles y la model card no aclara el multilingue.
- Licencia: Apache 2.0 permite uso comercial sin restricciones adicionales conocidas; las modificaciones de conversion y cuantizacion estan registradas en el fichero NOTICE del repositorio.
- Dependencias de ejecucion: esta variante MLX requiere `mlx-lm` desde main tras v0.32.2 (commit concreto `2d4df8d9`) y MLX 0.32.5; no funcionara con versiones anteriores de la libreria ni fuera de plataformas MLX.
- Fidelidad limitada: la cuantizacion 8-bit introduce divergencia KL media de 0,29 respecto al BF16; para tareas sensibles conviene validar contra el checkpoint original.
- Metodologia de benchmark: las puntuaciones de SWE-bench/IFEval son medias de 5 intentos y Terminal-Bench 2.1 penaliza soluciones obtenidas por recuperacion web; comparar con cuidado frente a evaluaciones de un solo intento.
- Fecha de corte de conocimiento declarada: junio de 2026; el modelo puede desconocer cambios posteriores en APIs o librerias.

## Enlaces

- Modelo en Hugging Face (esta variante): https://huggingface.co/Xylolabs/flint-v1.1-MLX-8bit
- Modelo base BF16: https://huggingface.co/RecursiveSI/flint-v1.1
- Variante 4-bit MLX: https://huggingface.co/Xylolabs/flint-v1.1-MLX-4bit
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/flint-v1.1-MLX-8bit/blob/main/BENCHMARKS.md
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Organizacion RecursiveSI en Hugging Face: https://huggingface.co/RecursiveSI
- Motor local de Recursive: https://github.com/recursive-oss/rec
- Documentacion de Recursive: https://docs.recursive.com/getting-started
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
