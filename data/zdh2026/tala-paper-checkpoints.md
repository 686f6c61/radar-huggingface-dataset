# zdh2026/TALA-Paper-Checkpoints

## Resumen

TALA es una familia de checkpoints de investigación publicada por el usuario zdh2026 en Hugging Face, asociada al artículo arXiv 2611.39694. El repositorio reúne 94 checkpoints verificados procedentes de los experimentos no escalados del paper: comparativas entre TALA y LT-MLA a 100B de tokens, 20 ablaciones, 24 instantáneas de gates y variantes de 10B/20B de una sola pasada. El objetivo del trabajo es estudiar por qué funciona TALA frente a LT-MLA, variando el número de bucles, el tramo de compartición y la compresión de KV cache.

La propuesta técnica es un transformer con bucles (looped transformer) de 26 capas y 4 iteraciones en la configuración principal de 1,2B, junto con variantes de 450M (18 capas × 4) y modelos de 152M de 12 capas y 2 bucles. En total el repo de checkpoints ocupa 135,1 GB y los pesos están en formato safetensors. La licencia es Apache 2.0 y el único idioma declarado en la model card es inglés.

Su relevancia ahora es de carácter reproducible y de investigación: el autor publica revisiones fijadas, checksums SHA-256, ajustes de inferencia y herramientas (paquete `tala`, notebook de Colab, comprobaciones en CPU con un checkpoint de 606 MB) para reproducir resultados y reentrenar desde cero. No es un modelo pensado para producción conversacional, sino un artefacto de laboratorio para validar hipótesis de arquitectura sobre bucles, atención lineal y compresión de KV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), configuraciones de 26 capas × 4 bucles, 18 capas × 4 bucles y 12 capas × 2 bucles; variantes con atención completa, ventana y compresión KV |
| Parametros totales | No disponible de forma única; el paquete incluye configuraciones de 152M, 450M, 1,2B, 10B y 20B (single pass) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (se menciona evaluación RULER-13 a 4K tras SFT con 100M de posiciones adicionales de UltraChat) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer con recurrencia interna por capas compartidas: las configuraciones principales usan 26 capas ejecutadas 4 veces (y una variante de 18 capas × 4 bucles para 450M). La comparación central del paper es TALA frente a LT-MLA en dos ajustes de atención: TALA B1024 / S256 (bloque y ventana) frente a LT-MLA con rango 240. Las ablaciones sistemáticas cubren tramo de compartición, profundidad de recursión y compresión de KV, con variantes de atención completa, ventana de 64 tokens y modelos con embeddings no atados (untied).

El entrenamiento se evalúa a 100B de tokens en la pareja de pretraining de 1,2B y a 20B en la pareja de 450M. Para la evaluación instruccional se aplica SFT sobre 100M de posiciones adicionales de UltraChat a los checkpoints de 100B, midiendo RULER-13 a 4K de contexto. Los diagnósticos de gates (24 instantáneas, dos condiciones) se registran durante el entrenamiento de un modelo de 10B (B150). No se indica en la información disponible si hubo RLHF, DPO u otras fases de alineación posteriores al SFT. Tampoco se detalla la composición del dataset de pretraining más allá de su tamaño en tokens.

La innovación destacada es la propia formulación de TALA frente a LT-MLA, junto con la reproducibilidad exhaustiva: 94 checkpoints con revisión fijada, ficheros `INDEX.md`, `SETTINGS.md` y `REPRODUCE.md`, y comprobaciones numéricas deterministas (por ejemplo, tras el prompt `[42, 17, 42]` TALA produce de forma greedy `[17, 42, 17, 42]`, mientras que el control LT-MLA tras `[11, 47, 222]` produce `[11, 290, 262, 584]`).

## Capacidades

- Modelado de lenguaje causal en inglés, pensado como modelo de investigación con tokenizador y vocabulario de juguete en los checkpoints pequeños.
- Reproducción determinista de inferencia greedy con revisiones y checksums fijados, útil para verificación numérica.
- Reentrenamiento y reanudación desde el primer paso (el notebook de CPU comprueba `"resume_matches": true`).
- Evaluación de razonamiento de contexto largo mediante RULER-13 a 4K tras SFT con UltraChat.
- Comparación controlada de variantes arquitectónicas (bucles, ventana de atención, compresión de KV, embeddings atados/no atados).
- Inspección de diagnósticos internos (gates por paso de entrenamiento y por condición de entrenamiento).
- Ejecución en CPU para checkpoints pequeños (152M, descarga de 606 MB).
- No se declaran capacidades de tool calling, agentes, visión, audio ni etiquetas think en la información disponible.

## Casos de uso

- Validación académica de arquitecturas con bucles: usar las parejas TALA vs. LT-MLA de 100B y 450M-20B para medir el efecto de la profundidad de recursión y del tramo de compartición con evaluaciones fijas (tablas 2, 3, 5 y 15 del paper) y control de sesgo experimental.
- Estudio de mecanismos de gates: las 24 instantáneas del modelo de 10B B150 permiten analizar la evolución de los gates durante el entrenamiento en dos condiciones distintas, sin necesidad de reentrenar.
- Punto de partida para experimentos de compresión de KV: las ablaciones de 3B (20 checkpoints) cubren configuración de compresión KV, profundidad de recursión y ventana de atención, útiles para predecir el efecto antes de escalar.
- Reproducción de resultados en entornos modestos: el notebook de Colab y el script `tala_cpu.py --offline` permiten comprobar carga de pesos, generación de texto, puntuación de frases y reanudación de entrenamiento con un modelo de 152M y 606 MB, sin GPU.
- Desarrollo de herramientas de evaluación y carga: el paquete `tala` incluye loaders, utilidades de entrenamiento y evaluación, tests y 94 registros de modelos fijados (`tala-models check`, `tala-models compare`, `tala-models fetch`), útil para construir pipelines de verificación de reproducción.
- Estudio del efecto del SFT con datos conversacionales: la pareja SFT de 1,2B tras 100M de posiciones de UltraChat sirve para medir cómo un ajuste corto afecta a tareas de largo contexto (RULER-13 a 4K) comparado con LT-MLA.
- Investigación metodológica sobre trazabilidad de checkpoints: el índice con revisiones fijadas, ajustes de inferencia y SHA-256 es un ejemplo de registro reproducible aplicable a proyectos de modelado experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a tablas concretas del paper (tablas 2, 3, 5, 6, 15–21 y 24, figuras 2, 3, 6 y 8) con comparativas TALA frente a LT-MLA y variantes, pero los valores numéricos no se incluyen en la información proporcionada. Se cita la evaluación RULER-13 a 4K tras 100M de posiciones adicionales de UltraChat, sin cifras.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Referencia indirecta: el checkpoint de 152M (ablations/recursion-3b, r02_tala_b384_s096) pesa 606 MB en descarga y requiere aproximadamente 1,9 GB de espacio temporal para la comprobación de entrenamiento; se ejecuta en CPU.
- GPU recomendadas: no disponibles. Los modelos de 10B y 20B (una sola pasada) y el par de 1,2B de pretraining implican, por tamaño, GPU con memoria importante o CPU con paciencia, pero el autor no publica requisitos. El repo completo ocupa 135,1 GB, por lo que conviene un volumen de almacenamiento amplio o descarga selectiva por checkpoint.
- Cabe en GPU de consumo: solo hay confirmación explícita para el modelo de 152M (CPU). Para el resto, no disponible.
- Opciones de despliegue: paquete Python `tala` (extra `tala[release]` desde un zip con SHA-256 fijado), notebook de Colab en CPU y scripts `tala_cpu.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se documentan resultados deterministas (por ejemplo, tokens greedy `[17, 42, 17, 42]` y `[11, 47, 11, 47]`), no tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TALA (este repo) | 152M / 450M / 1,2B / 10B / 20B segun variante | No disponible | Transformer con bucles (hasta 26 capas × 4) | Apache 2.0 | 94 checkpoints en HF, 6 en repos propios |
| LT-MLA 1,2B (control del paper) | 1,2B | No disponible | Baseline de atención lineal frente a TALA | No disponible | Repo del mismo autor (`zdh2026/LT-MLA-...`) |
| LT-MLA 450M-20B | 450M | No disponible | Baseline de atención lineal | No disponible | Repo del mismo autor |
| Otros modelos abiertos de 1B-1,3B | No disponible | No disponible | Transformer estándar | Variable | No disponible |

La comparación más directa y documentada es con LT-MLA, el baseline del propio paper, tanto en pretraining (100B tokens, 26 capas × 4 bucles, TALA B1024/S256 frente a LT-MLA rango 240) como tras SFT con UltraChat. No se proporcionan comparaciones con modelos comerciales o abiertos de terceros.

## Limitaciones y advertencias

- Es un artefacto de investigación: los checkpoints pequeños emplean vocabulario y prompts de prueba de juguete (ids enteros como `[42, 17, 42]`), no están orientados a uso conversacional general ni a producción.
- Idioma: solo inglés declarado; no hay evidencia de multilingüismo.
- No hay datos publicados de benchmarks, parámetros exactos por checkpoint, contexto máximo, cuantizaciones soportadas ni requisitos de GPU; cualquier número de rendimiento debe extraerse del paper.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser checkpoints de investigación de pretraining y SFT corto, no puede asumirse alineación ni robustez.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el propósito y la documentación del repo son de reproducibilidad académica; conviene citar el paper (arXiv 2611.39694) y verificar la licencia de cada repositorio derivado (algunos checkpoints están en repos separados con su propia metadata).
- Tamaño del repositorio: 135,1 GB; descargar todo es costoso. El autor recomienda descargas selectivas y fijar revisiones.
- Algunos checkpoints están en repositorios independientes (6 de 94), lo que complica la trazabilidad si solo se copia el índice principal.
- Instalación desde zip enlazado en Hugging Face: el propio autor recomienda inspeccionar el código antes de instalar; hay que verificar checksums.
- No hay información sobre política de datos, filtrado de datasets ni mitigaciones de seguridad en el entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zdh2026/TALA-Paper-Checkpoints
- Índice de checkpoints: https://huggingface.co/zdh2026/TALA-All-94-Checkpoints/blob/main/INDEX.md
- Ajustes comparados: https://huggingface.co/zdh2026/TALA-All-94-Checkpoints/blob/main/SETTINGS.md
- Reproducción: https://huggingface.co/zdh2026/TALA-All-94-Checkpoints/blob/main/REPRODUCE.md
- CSV de ajustes: https://huggingface.co/zdh2026/TALA-All-94-Checkpoints/resolve/main/settings.csv
- Notebook de Colab en CPU: https://colab.research.google.com/github/ddshif/TALA/blob/main/examples/tala_cpu.ipynb
- Script de demo CPU: https://huggingface.co/zdh2026/TALA-All-94-Checkpoints/resolve/main/tala_cpu.py
- Paquete de reproducción (94 registros, sin pesos): https://huggingface.co/zdh2026/TALA-All-94-Checkpoints/resolve/bc4878583799f7b489bc9dc521d0d8822c16c16f/tala-reproduction-94.zip
- Checkpoint de 152M (Figura 6a): https://huggingface.co/zdh2026/TALA-All-94-Checkpoints/tree/497d4a8708f0bd603d3b213d9176c0b153b1a14c/ablations/recursion-3b/r02_tala_b384_s096/step-00005722
- Par de pretraining de 100B (TALA): https://huggingface.co/zdh2026/TALA-1.2B-100B/tree/741592cb8b69c2eaf8a0b3fb8dd71d3625a2cf17
- Control LT-MLA de 100B: https://huggingface.co/zdh2026/TALA-All-94-Checkpoints/tree/a1fc3295674a04542f78eeef895fa98a6a07efaf/looped/100b/lt_mla_l26_100b/step-00190735
- SFT TALA (UltraChat-100M): https://huggingface.co/zdh2026/TALA-All-94-Checkpoints/tree/a1fc3295674a04542f78eeef895fa98a6a07efaf/sft/ultrachat-100m/sft_tala_l26_100b/step-00000763
- SFT LT-MLA (UltraChat-100M): https://huggingface.co/zdh2026/TALA-All-94-Checkpoints/tree/a1fc3295674a04542f78eeef895fa98a6a07efaf/sft/ultrachat-100m/sft_lt_mla_l26_100b/step-00000763
- TALA 450M-20B: https://huggingface.co/zdh2026/TALA-450M-20B/tree/f974dc4e0d629809b512cd53d8767f08c1dcf75a
- LT-MLA 450M-20B: https://huggingface.co/zdh2026/LT-MLA-450M-20B/tree/be5f2fef7f742ec0a0150da2fb480946f084bc69
- Bloque 10B: https://huggingface.co/zdh2026/TALA-All-94-Checkpoints/tree/main/nonloop/10b
- Bloque 20B (single pass): https://huggingface.co/zdh2026/TALA-All-94-Checkpoints/tree/main/nonloop/20b
- Ablaciones de 3B: https://huggingface.co/zdh2026/TALA-All-94-Checkpoints/tree/main/ablations
- Gates B150 (10B): https://huggingface.co/zdh2026/TALA-All-94-Checkpoints/tree/main/diagnostics/gates-10b
- Paper: https://arxiv.org/abs/2611.39694v2
- Código en GitHub: https://github.com/ddshif/TALA
