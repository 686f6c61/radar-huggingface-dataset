# RogueWeights/LoomCore-DeepSeek-V4.1-Flash

## Resumen

LoomCore-DeepSeek-V4.1-Flash es un derivado cuantizado y recortado del modelo `deepseek-ai/DeepSeek-V4.1-Flash`, publicado por RogueWeights bajo licencia MIT. El autor lo describe como el "Core OS" extraído del checkpoint original: reduce un modelo de 511,9 GB a 12,33 GB (41,5 veces menor) eliminando las tablas de búsqueda Engram de las capas L01 y L14 (196,6 GB) y los 15.360 expertos MoE enrutados, pero conservando intactas la atención MLA de 40 capas y 64 cabezas, el flujo Sinkhorn `mHC` de 4 corrientes y los 40 `shared_experts` en formato MXFP8.

El objetivo declarado no es ofrecer un modelo conversacional autónomo, sino un entorno experimental de bajo peso para estudiar interpretabilidad mecanística, equivarianza del bus `mHC`, recuperación con el núcleo desnudo y prototipado de montaje disperso de cartuchos MXFP4. La card advierte explícitamente de que el modelo sin Engrams ni expertos enrutados produce texto repetitivo (perplexidad de 4.363) hasta que se empareja con un driver Round-Trip o con conjuntos de expertos dinámicos más amplios.

Su relevancia actual es de investigación: demuestra que es posible transmitir por HTTP-206 y cargar un núcleo de 1.480 tensores (BF16 + MXFP8) en 0,99 s con menos de 256 MB de RAM, y ejecutarlo en MLX a 29,7 tok/s en modo desnudo y 23,3 tok/s con un cartucho MXFP4 montado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE derivado de DeepSeek-V4.1-Flash, con atención MLA (40 capas, 64 cabezas), flujo Sinkhorn `mHC` de 4 corrientes, 40 `shared_experts` y capas Engram (eliminadas en este derivado) |
| Parametros totales | No disponible (el derivado pesa 12,33 GB en 1.480 tensores; el modelo base original ocupa 511,9 GB) |
| Parametros activos | No disponible; los 15.360 expertos MoE enrutados del modelo base han sido eliminados |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 + MXFP8 en el núcleo; cartuchos MXFP4 montados en streaming (prueba con `k=200`) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | MLX (`library_name: mlx`, safetensors MLX); repo de 12,3 GB |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash` (MIT), obtenido a partir de `mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp`. Conserva la atención MLA de 40 capas y 64 cabezas, el mecanismo `mHC` de 4 corrientes definido mediante Sinkhorn (el autor afirma una equivarianza $S_4$ del 99,75 %) y 40 `shared_experts` en MXFP8. El ancho oculto es H=5120.

El recorte elimina los 15.360 expertos MoE enrutados del FFN (de unos 18,8 MB por experto) y las tablas Engram de las capas L01 y L14, que sumaban 196,6 GB. La carga se realiza en streaming sobre HTTP-206 a 81,6 MB/s durante 151 s con menos de 256 MB de RAM, y la carga final del núcleo (`strict=True`) tarda 0,99 s. No hay información sobre los datos de entrenamiento del modelo base, el número de tokens, la composición del dataset ni el uso de RLHF o DPO en el material proporcionado; tampoco se han publicado resultados de benchmarks en la información disponible.

## Capacidades

- Generación de texto en modo experimental, con calidad degradada en ausencia de Engrams y expertos enrutados (perplexidad de 4.363 en el núcleo desnudo).
- Recuperación de múltiples saltos en modo desnudo: el autor reporta la resolución de una consulta de tres saltos (`Mira → Oslo → Norway → "Norway currency is the krone."`).
- Extracción de campos estructurados (por ejemplo, `31 years`, `17.23.`).
- Montaje dinámico de cartuchos MXFP4 en streaming (prueba con `k=200`, montaje en 226 ms), que reduce la perplexidad de 4.363 a 4.105 frente a 4.178 del control.
- Soporte de estudios de equivarianza del bus `mHC` y de interpretabilidad mecanística mediante `scry`.
- No consta soporte de tool calling, function calling, razonamiento multi-paso, visión, audio, ni capacidades multilingües documentadas.

## Casos de uso

- Investigación de interpretabilidad mecanística: analizar el flujo `mHC` y la estructura interna del modelo base con un núcleo de 12,33 GB en lugar del checkpoint completo de 511,9 GB.
- Estudio de equivarianza del bus `mHC`: medir el grado de equivarianza $S_4$ bajo perturbaciones controladas usando el núcleo intacto de 4 corrientes.
- Prototipado de montaje disperso de cartuchos MXFP4: cargar conjuntos pequeños de expertos en streaming (`k=200`) y medir el efecto en la perplexidad sin descargar el modelo completo.
- Experimentos de recuperación con núcleo desnudo: validar pipelines de búsqueda multi-salto con un modelo de bajo peso y carga instantánea.
- Extracción estructurada de campos en documentos: aprovechar la resolución de saltos múltiples para extraer atributos como edades o fechas cuando no se requiere fluidez.
- Reproducibilidad académica: proporcionar un artefacto MIT ligero para replicar análisis publicados sobre la "OS oculta" de los LLM (paper número 2, DOI 10.5281/zenodo.25676413).
- Desarrollo de drivers Round-Trip: servir como núcleo mínimo sobre el que construir el sistema que reinyecta expertos y Engrams en tiempo de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento documentados por el autor son:

| Métrica | Resultado |
|---|---|
| Perplexidad núcleo desnudo | 4.363 |
| Perplexidad con cartucho MXFP4 `k=200` | 4.105 |
| Perplexidad control | 4.178 |
| Velocidad `loom serve` (desnudo) | 29,7 tok/s, 11,03 GB de RAM MLX |
| Velocidad `loom serve` (con cartucho MXFP4) | 23,3 tok/s |
| Tiempo de carga (`strict=True`) | 0,99 s |
| Montaje de cartucho MXFP4 `k=200` | 226 ms |
| Descarga en streaming HTTP-206 | 151 s a 81,6 MB/s, < 256 MB RAM |

## Requisitos de hardware

- VRAM estimada: 11,03 GB de RAM MLX en ejecución desnuda; el repo ocupa 12,3 GB en disco.
- GPU recomendadas: no se especifican; el stack MLX apunta a Apple Silicon, por lo que no se han documentado resultados en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: presumiblemente cabe en Apple Silicon con 16 GB o más de memoria unificada, dado el uso de 11,03 GB reportado; no hay datos para GPUs consumer de NVIDIA.
- Despliegue: `loom serve --core ./LoomCore-DeepSeek-V4.1-Flash` tras `hf download RogueWeights/LoomCore-DeepSeek-V4.1-Flash`; no consta soporte en vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: 29,7 tok/s en modo desnudo y 23,3 tok/s con cartucho MXFP4 montado.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| RogueWeights/LoomCore-DeepSeek-V4.1-Flash | 12,33 GB (1.480 tensores) | No disponible | MIT | Publicado, 0 descargas, 0 likes | Núcleo experimental sin Engrams ni expertos enrutados |
| deepseek-ai/DeepSeek-V4.1-Flash | 511,9 GB | No disponible | MIT | Upstream, referencia | Modelo base completo del que deriva |
| mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp | No disponible | No disponible | MIT | Upstream intermedio | Checkpoint del que se extrajo el núcleo |

La comparación se limita a la cadena de derivación declarada por el autor, ya que no se proporcionan datos de terceros con la misma tarea ni de modelos de tamaño equivalente con benchmarks medidos.

## Limitaciones y advertencias

- Calidad degradada: sin Engrams ni expertos enrutados, la generación es repetitiva (perplexidad 4.363) hasta emparejar con un driver Round-Trip o conjuntos de expertos dinámicos mayores.
- No es un modelo listo para producción: la card lo describe como "Research / Bare-OS Benchmark";
- La fila "Granularity & Missing-Engram Law" de la card indica que el tamaño del núcleo refleja el ancho oculto (H=5120) y la precisión BF16+MXFP8, no la fluidez autocontenida.
- Riesgo de alucinación y sesgos: no documentados para este derivado; probablemente heredados del modelo base, pero no se aportan resultados de evaluación.
- Idiomas: no hay idiomas declarados; no se puede asumir multilingüismo.
- Longitud de contexto: no documentada; no se recomienda su uso en tareas que requieran contexto largo.
- Licencia MIT permite uso comercial, pero el modelo no está afiliado ni respaldado por DeepSeek; el autor declara que es un derivado independiente.
- Las cifras de rendimiento y perplexidad son autoinformadas por el autor y no se han verificado de forma independiente.
- Requiere el entorno `loom` y MLX; los resultados de velocidad dependen de la plataforma y no se han publicado pruebas cruzadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RogueWeights/LoomCore-DeepSeek-V4.1-Flash
- Repositorio `scry`: https://github.com/rogueweights/scry
- Repositorio `loom`: https://github.com/rogueweights/loom
- Sitio de RogueWeights: https://rogueweights.com/
- Paper número 2: The Hidden Operating System Inside Large Language Models: https://doi.org/10.5281/zenodo.25676413
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Checkpoint intermedio: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp
