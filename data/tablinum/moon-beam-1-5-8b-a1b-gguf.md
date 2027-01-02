# tablinum/Moon-Beam-1.5-8B-A1B-GGUF

## Resumen

Moon-Beam 1.5 (8B-A1B) es un modelo de lenguaje de tipo mixtura de expertos (MoE) desarrollado por tablinum, publicado en estado de vista previa pública. Cuenta con 7,89 mil millones de parámetros totales y aproximadamente 1.000 millones de parámetros activos por token, y se construye a partir de Moon-Beam 1.0 (`merged-r2`), su predecesor abierto. Su arquitectura, denominada `bailing_hybrid`, combina 18 capas KDA con 6 capas MLA y 128 expertos enrutados con selección top-8 más un experto compartido.

La versión de este repositorio es una escalera de cuantizaciones GGUF («Lite-Beam v3») que abarca desde BF16 hasta 1 bit, e incorpora una cabeza de borrador MTP de capa 24 (0,55 GB) para decodificación especulativa, así como un manifiesto `tablinum.json` con hashes SHA-256. El modelo está orientado a generación de texto conversacional en inglés y se distribuye con licencia MIT, lo que facilita su uso comercial y su despliegue con llama.cpp u otros motores compatibles con GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida `bailing_hybrid` (18 capas KDA + 6 capas MLA; 128 expertos enrutados, top-8 + 1 experto compartido) |
| Parametros totales | 7.893.392.800 (7,89B) |
| Parametros activos | ~1B por token (A1B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP8 Block-128 (ue8m0), Q8_0, Q6_K, Q4_K_M, IQ3_XXS, LB3-IQ2_M, LB3-IQ2_XXS, LB3-IQ1_M (y variante Healed), LB3-IQ1_S-Ultra (y variante Healed); MLX 4b/8b |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (repositorio actual), safetensors (BF16), FP8, MLX |

## Arquitectura y entrenamiento

Moon-Beam 1.5 emplea una arquitectura MoE híbrida conocida como `bailing_hybrid`, con 18 capas KDA (atención lineal de estado discreto) y 6 capas MLA (atención latente multi-cabeza), más 128 expertos enrutados con enrutamiento top-8 y un experto compartido. El checkpoint se denomina `GRPO-R3`, lo que indica que el ajuste se ha realizado mediante RL con GRPO (Group Relative Policy Optimization). El modelo se entrenó a partir de Moon-Beam 1.0 (`merged-r2`), del que hereda la base de pesos.

La model card menciona innovaciones específicas de esta versión: una escalera de cuantización «Lite-Beam v3» con suavizado Po2 bit-exacto y «exact expert 1-bit healing», una cabeza de borrador MTP de capa 24 (0,55 GB) para decodificación especulativa, y funcionalidades de inferencia como «Adaptive Swarm» (muestreo paralelo con comprobación en navegador y votación) y «RalphLoop» a 2K de contexto. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset más allá de que el ajuste final usa RL.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y matemáticas evaluadas en benchmarks (MATH-500, AIME 24/26, GPQA Diamond, W2-Hard).
- Generación de código: la demo «Orbit Editions» produce código funcional de interfaz web (HTML/CSS/JS) a partir de una descripción breve.
- Modo de pensamiento más corto: según la model card, usa aproximadamente un 31 % menos de tokens en un «thinking» típico (etiquetas think gestionadas internamente).
- Decodificación especulativa con la cabeza MTP de capa 24 integrada en el GGUF.
- Capacidad de inferencia multi-muestra mediante «Adaptive Swarm», con comprobación automática en navegador y votación entre candidatos.
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Visión: no disponible. Audio: no disponible.
- Multilingüe: no; solo inglés.

## Casos de uso

- Generación de código de interfaz en producción: la demo publicada (una tienda de arte modernista de tres productos) generó código funcional en 22,6 segundos con un pase único sobre Q4_K_M en una RTX 4050 Laptop, lo que permite integrar el modelo en pipelines de generación de prototipos web.
- Inferencia con memoria muy restringida: la cuantización de 1 bit `LB3-IQ1_S-Ultra-Healed` ocupa 2,57 GB, por lo que el modelo cabe en GPUs de consumo, portátiles y dispositivos con 4-8 GB de VRAM, manteniendo ~1B de parámetros activos por token.
- Aceleración en llama.cpp: con la cabeza MTP de capa 24 (0,55 GB) se puede habilitar decodificación especulativa en llama.cpp (probado con la build b13368 y caché KV Q4_0), reduciendo la latencia en generación larga.
- Razonamiento matemático y científico: los benchmarks reportados (MATH-500, AIME 24/26, GPQA Diamond) cubren tareas de razonamiento competitivo, y el modo «RalphLoop @ 2K» está diseñado para bucles de autocomprobación.
- Despliegue en Apple Silicon: las variantes MLX (4,93 GB en mixto 4b/8b y 8,88 GB en 8-bit g64) permiten ejecutar el modelo en ordenadores Mac con memoria unificada.
- Evaluación rápida de MoE de bajo coste: con ~1B de activos por token y licencia MIT, sirve para experimentación académica e industrial sin restricciones de uso comercial.
- Agentes de comprobación iterativa: el patrón «Adaptive Swarm» permite lanzar varias generaciones, validarlas con scripts y elegir la que pasa las comprobaciones, aplicable a tareas de código verificable.

## Benchmarks y rendimiento

La model card reporta evaluaciones en estado de vista previa pública (`GRPO-R3`): benchmarks de uso previsto (`AdaptiveSwarm` y `RalphLoop @ 2K` sobre `MATH-500`, `AIME 24/26` y `GPQA Diamond`), pruebas retenidas (`RLVR RalphLoop` y `W2-Hard`) y una prueba pública del GGUF `LB3-IQ1_S-Ultra-Healed` de 2,57 GB. Sin embargo, los valores numéricos concretos de esos benchmarks no están incluidos en la información proporcionada.

| Benchmark | Resultado |
|---|---|
| MATH-500 | no disponible (reportado en la card, sin cifra en la información) |
| AIME 24/26 | no disponible |
| GPQA Diamond | no disponible |
| RLVR RalphLoop | no disponible |
| W2-Hard | no disponible |

Datos de rendimiento de la demo publicada (Q4_K_M, llama.cpp b13368, RTX 4050 Laptop, temperatura 1.0): pase único en 22,6 s; Adaptive Swarm en 103,8 s sobre cinco candidatos con comprobación y votación.

## Requisitos de hardware

- VRAM estimada: la escalera GGUF cubre de 2,57 GB (LB3-IQ1_S-Ultra-Healed) a 15,80 GB (BF16). El formato Q4_K_M y similares, con 1-bit/2-bit, se sitúan en el rango bajo.
- GPUs recomendadas: para BF16, 16-24 GB (RTX 4080/4090, A100 40 GB, H100). Para cuantizaciones 4-bit o inferiores, GPUs de 8-10 GB son suficientes.
- GPU de consumo: sí. La demo se ejecutó en una RTX 4050 Laptop GPU (6 GB VRAM) con Q4_K_M y caché KV Q4_0.
- Opciones de despliegue: llama.cpp (probado con build b13368), plataformas compatibles con GGUF como Ollama; también hay variantes FP8 y MLX para, respectivamente, GPUs con soporte FP8 y Apple Silicon.
- Latencia y throughput: la única medida publicada es la de la demo (22,6 s de generación de un pase para una página web). No hay cifras de tokens por segundo.
- La cabeza MTP añade 0,55 GB adicionales al GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moon-Beam 1.5 8B-A1B | 7,89B | ~1B | no disponible | MIT | GGUF, BF16, FP8, MLX |
| Moon-Beam 1.0 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (tablinum/Moon-Beam-8B-A1B) |
| inclusionAI/Ling-3.0-tiny-fp8 | no disponible | no disponible | no disponible | no disponible | layout FP8 usado como referencia por el autor |
| no disponible | | | | | |

No se dispone de datos de rendimiento comparativos entre Moon-Beam 1.5 y otros modelos MoE de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Estado de vista previa: la propia model card la etiqueta como «Public Preview (`GRPO-R3`)», por lo que la calidad y la estabilidad pueden cambiar entre versiones.
- Solo inglés: no está entrenado ni evaluado para castellano u otros idiomas.
- Riesgo de alucinación: es un modelo de 1B de parámetros activos; sin datos de calibración, conviene validar salidas en producción.
- Sesgos: no se documentan análisis de sesgo ni de seguridad en la información proporcionada.
- La escalera de 1 bit (LB3-IQ1_S-Ultra) está en fase de prueba pública; la card menciona una «public hold test», pero no cuantifica la pérdida de calidad.
- El contexto máximo no está publicado: no se debe asumir una ventana larga sin verificar la configuración de llama.cpp.
- La funcionalidad Adaptive Swarm exige comprobaciones externas (navegador) y varias llamadas, multiplicando el coste por cuatro o cinco.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero conviene verificar los términos de los modelos de los que deriva (Moon-Beam 1.0 se publica bajo MIT según los metadatos del Hub).
- Repositorio de 56,9 GB: descargar la escalera completa puede ser problemático; conviene bajar solo la variante necesaria.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-GGUF
- Modelo base (Moon-Beam 1.0): https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Checkpoint BF16: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B
- Versión FP8: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-FP8
- Versión MLX: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-MLX
- Versión MLX 8-bit: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-MLX-8bit
- Vídeo demo «Orbit Editions»: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B/resolve/main/assets/orbit-editions.mp4
- CSV de candidatos de la demo: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B/resolve/main/assets/orbit-editions-votes.csv
