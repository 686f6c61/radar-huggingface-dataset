# zhangyubin/Qwen4-35B-A3B-LowVRAM-imatrix

## Resumen

Qwen4-35B-A3B-LowVRAM-imatrix es un conjunto de cuantizaciones GGUF de bajo consumo de VRAM del modelo Qwen4-35B-A3B, publicado por el usuario zhangyubin el 18 de diciembre de 2026. El modelo base, desarrollado por el equipo Qwen (Alibaba), es un transformer MoE de 35.000 millones de parámetros totales con 3.000 millones activos por token, complementado con una tabla n-gram (engram) de 20.000 millones de parámetros y 2.000 millones de parámetros MTP, con una longitud de contexto nativa de 1.048.576 tokens.

El repositorio resuelve un problema concreto: ejecutar un MoE de 35B en GPU de consumo (16 GB y 24 GB) manteniendo calidad cercana al original. Para ello ofrece tres niveles cuantizados con calibración imatrix bilingüe (inglés y chino): Q4_K_M (33,60 GiB, pérdida de perplejidad del +0,08%), IQ3_S (26,00 GiB, +3,4%) e IQ3_XXS (24,47 GiB, +6,8%), validados respectivamente hasta 256K, 64K y 128K de contexto con caché KV cuantizada.

Es relevante ahora porque demuestra que es posible desplegar en local un modelo de contexto de un millón de tokens con hardware asequible, con metodología de evaluación pública, cadena de custodia sha256 y un informe honesto de anomalías (el tipo Q3_K_M queda excluido por un aumento de perplejidad del +35% en esta arquitectura).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tabla n-gram (engram) y MTP (multi-token prediction); arquitectura interna qwen4exp en llama.cpp |
| Parámetros totales | 56.376.690.560 (metadatos del Hub); modelo base: 35B totales + 20B de tabla engram + 2B MTP |
| Parámetros activos | 3B |
| Longitud de contexto | 1.048.576 tokens nativos; validado en cuantización hasta 256K (Q4_K_M), 128K (IQ3_XXS) y 64K (IQ3_S) |
| Tipos de cuantizacion | Q4_K_M, IQ3_S, IQ3_XXS (k-quants e i-quants de llama.cpp); 19 tensores especiales forzados a q8_0 mediante typefile |
| Idiomas soportados | No disponibles (calibración imatrix bilingüe inglés y chino; etiqueta conversational) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería gguf de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE sparse con 35B parámetros totales y 3B activos, al que se añaden una tabla n-gram/engram de 20B parámetros (mapeada en memoria desde CPU RAM en tiempo de ejecución, unos 10-13 GB) y 2B parámetros de MTP. En las cuantizaciones IQ3_S e IQ3_XXS, 19 tensores de la arquitectura qwen4exp (prefijos `output_hc_*`, `blk.40.*` y `nextn`/MTP) son inaccesibles para el forward de imatrix o presentan forma incompatible, por lo que se fuerzan a q8_0 mediante typefile, con el archivo de asignación `special-tensors-q8.txt` publicado.

La cuantización se realizó con llama.cpp commit `d26407674` (build CPU del cuantizador). La calibración imatrix usó un corpus bilingüe público: 19 libros de Gutenberg en inglés con resúmenes modernos y 1.867 artículos de wikimedia en chino, intercalados (14,3% CJK), con 633 entradas y 60 chunks de imatrix. La evaluación frente a validación quedó estrictamente separada, con sha256 publicados. Un experimento de control solo-inglés midió una perplejidad retenida de 10,4219 frente a 10,3148 con calibración bilingüe (mejora del 1,0% en general y del 0,87% en chino, esta última no estadísticamente significativa, por debajo de 1σ combinada). Se aplicó un parche local a llama-quant.cpp para cambiar el error por forma incompatible en imatrix de excepción a aviso con omisión del tensor.

## Capacidades

- Generación de texto conversacional y de contexto largo hasta 1.048.576 tokens nativos (validado hasta 256K en la cuantización recomendada).
- Razonamiento y predicción multi-token gracias a los 2B parámetros MTP del modelo base.
- Capacidad de contexto largo verificada mediante needle-in-haystack hasta 512K en 4×A100 y cardinalidad validada por nivel de cuantización.
- Calibración bilingüe inglés-chino que mejora la perplejidad en ambos idiomas.
- Biblioteca GGUF compatible con endpoints y con el ecosistema llama.cpp.
- No se dispone de información sobre tool calling, function calling, uso de agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Despliegue local en RTX 3090 o RTX 4090 (24 GB): usar Q4_K_M con contexto de hasta 256K y caché KV cuantizada (q4), con pérdida de perplejidad del +0,08% y 23,05 GiB medidos.
- Despliegue en GPU de 16 GB: elegir IQ3_XXS para contexto de hasta 128K (14,67 GiB medidos) o IQ3_S como opción priorizando calidad con contexto de 64K.
- Análisis de documentos extensos y código en contexto largo: aprovechar la ventana validada de 256K para resumir, buscar o transformar repositorios y expedientes largos en una sola pasada.
- Asistentes conversacionales multilingües inglés-chino: la calibración imatrix bilingüe reduce la perplejidad también en chino (12,4216 ±0,1123 en validación).
- Servidores con poca VRAM pero carta de 32 GB o superior: Q4_K_M hasta 512K de contexto (extrapolado a unos 25,8 GiB).
- Integración con llama.cpp en entornos de desarrollo: la publicación de sha256 en cadena de custodia y archivos de asignación permite auditar artefactos antes de producción.
- Evaluación de portabilidad en hardware no NVIDIA: existe un benchmark companion con llama.cpp SYCL frente a CUDA en Intel Data Center GPU Max 1550.

## Benchmarks y rendimiento

| Archivo | Cuantización | Tamaño | PPL retenida (Δ vs BF16) | Pruebas funcionales | Hard benchmark (44 preguntas) | Contexto validado |
|---|---|---|---|---|---|---|
| `Qwen4-35B-A3B-Q4_K_M-zhen.gguf` | Q4_K_M | 33,60 GiB | 10,3148 (+0,08%) | 3/3 | 44/44 (×2 ejecuciones) | 256K (23,05 GiB medidos) |
| `Qwen4-35B-A3B-IQ3_S-zhen.gguf` | IQ3_S | 26,00 GiB | 10,6615 (+3,4%) | No disponible | 43/44 (un fallo divulgado) | 64K |
| `Qwen4-35B-A3B-IQ3_XXS-zhen.gguf` | IQ3_XXS | 24,47 GiB | 11,0034 (+6,8%) | No disponible | 44/44 | 128K (14,67 GiB medidos) |

Además, el autor publica un experimento de control con calibración solo-inglés: PPL retenida total de 10,4219 frente a 10,3148 bilingüe (+1,0%), y PPL retenida en chino de 12,5302 ±0,1139 frente a 12,4216 ±0,1123 bilingüe (+0,87%, no significativo). El tipo Q3_K_M queda excluido por anomalía de perplejidad del +35% en esta arquitectura, con forense publicada. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks académicos estándar en la información disponible.

## Requisitos de hardware

- VRAM para Q4_K_M: 23,05 GiB medidos con caché KV en q4 a 256K; unos 25,8 GiB extrapolados a 512K. Para IQ3_XXS: 14,67 GiB medidos a 128K; para IQ3_S: 64K validado (tamaño exacto de VRAM no disponible).
- GPU recomendadas: 24 GB (RTX 3090, RTX 4090) para Q4_K_M; 16 GB para IQ3_S o IQ3_XXS; 32 GB o superior para Q4_K_M con contexto de 512K; 4×A100 para validación needle-in-haystack a 512K.
- Cabe en GPU de consumo: sí, en 16 GB (IQ3_XXS validado a 128K) y en 24 GB (Q4_K_M validado a 256K).
- RAM del sistema: se recomienda un mínimo de 16 GB para los niveles más bajos, porque la tabla engram de 20B se mapea desde CPU RAM (unos 10-13 GB adicionales).
- En Windows, el entorno de escritorio suele reservar 1,5-2 GB de VRAM: arrancar con 64K-128K de contexto en tarjeta de 16 GB y 128K-256K en tarjeta de 24 GB; si la generación se degrada, reducir `--ctx-size` o activar caché KV cuantizada con `-ctk q4_0 -ctv q4_0`.
- Software: llama.cpp con soporte qwen4exp, commit `d26407674` o posterior (versiones anteriores no pueden cargar esta arquitectura); compatible con llama.cpp SYCL y CUDA.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-LowVRAM-imatrix (Q4_K_M / IQ3_S / IQ3_XXS) | 35B base + 20B engram + 2B MTP | 3B | 1.048.576 nativos | Apache-2.0 | Hugging Face | Cuantizaciones GGUF de baja VRAM con imatrix bilingüe y evaluación pública |
| Qwen/Qwen4-35B-A3B (base) | 35B base + 20B engram + 2B MTP | 3B | 1.048.576 nativos | Apache-2.0 | Hugging Face | Modelo original sin cuantizar; requiere mucha más VRAM/almacenamiento |
| Q3_K_M del mismo modelo base | 35B base + 20B engram + 2B MTP | 3B | No disponible | Apache-2.0 | Excluido del repositorio | Presenta un aumento de perplejidad del +35% en esta arquitectura |

No hay datos comparativos disponibles frente a modelos de otros fabricantes de la misma categoría.

## Limitaciones y advertencias

- El tipo Q3_K_M se considera anómalo y está excluido del repositorio. No usarlo.
- El nivel IQ3_S tiene un pequeño fallo documentado en el benchmark de 44 preguntas (43/44); no se ajusta a la misma calidad que los otros dos niveles.
- El nivel IQ3_XXS es un escalón extremo con pérdida de perplejidad del +6,8%, publicado explícitamente; asumir mayor degradación en tareas sensibles a precisión.
- La tabla engram de 20B se mapea desde la RAM del sistema; en máquinas con menos de 16 GB de RAM libre pueden aparecer fallos de memoria.
- En Windows o con aplicaciones de escritorio abiertas, la VRAM disponible real es menor que la nominal; un contexto demasiado alto puede provocar degradación abrupta o cierres.
- Requiere llama.cpp en la versión especificada (commit `d26407674` o posterior). Las versiones más antiguas no cargan la arquitectura qwen4exp.
- Se modificó llama-quant.cpp en local para que la incompatibilidad de formas en imatrix emita un aviso y omita el tensor en vez de abortar.
- La mejora medida de la calibración bilingüe en chino no alcanza significación estadística al tamaño de muestra del autor.
- No se han publicado el número de tokens de entrenamiento ni la composición completa del dataset del modelo base, ni datos sobre sesgos o riesgo de alucinación.
- La licencia es Apache-2.0, sin restricciones de uso comercial indicadas, pero el modelo base y su documentación deben revisarse por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zhangyubin/Qwen4-35B-A3B-LowVRAM-imatrix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio companion en GitHub: https://github.com/okzhangyubin/Qwen4-LowVRAM-Quantization
- Benchmark companion en Intel Data Center GPU Max 1550: https://huggingface.co/datasets/zhangyubin/Qwen4-35B-A3B-Intel-Max1550-FirstRun
