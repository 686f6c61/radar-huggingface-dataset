# staccs/Muse-Spark-Open-816B-A42B-lecore-mlx

## Resumen

`staccs/Muse-Spark-Open-816B-A42B-lecore-mlx` es una cuantización en 4 bits (formato MLX affine, etiqueta `lecore`) del modelo base `meta-models/Muse-Spark-Open-816B-A42B`, publicada por el usuario `staccs`. El nombre del repositorio indica una arquitectura de mezcla de expertos (MoE) con 816B parámetros totales y 42B activos, aunque la model card no documenta explícitamente estos datos y la propia ficha advierte de que el recuento de parámetros no está verificado.

El repositorio se presenta como un "open bake" en estado abierto: la model card indica explícitamente que la construcción no ha superado las pruebas de verificación (gate) y que no se ha generado ningún token a partir de estos pesos. El único modo de ejecución declarado es `mlx-lm` sobre Apple Silicon, con un fichero `muse_spark.py` que debe copiarse manualmente en `mlx_lm/models/` porque la librería no incluye todavía esta familia.

Su relevancia es limitada y experimental: se trata de un artefacto de cuantización no validado, con 356 descargas y 1 like, orientado a experimentación en hardware Apple, no a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según el nombre del modelo; `model_type: muse_spark`, familia `MuseSparkForConditionalGeneration`); no detallada en la model card |
| Parametros totales | 816B (según el nombre del repositorio; recuento no verificado) |
| Parametros activos | 42B (según el nombre del repositorio; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit affine, etiqueta `lecore`, precisión mixta |
| Idiomas soportados | inglés (`en`) |
| Licencia | other (Muse Model License + Usage Policy, Exhibit A) |
| Formato de pesos | safetensors (MLX), 33 shards, 242,4 GiB de pesos / 242,9 GiB totales; repo de 263,3 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna, los datos de entrenamiento, el número de tokens ni si hubo RLHF o DPO. Lo único que se puede afirmar es que la familia se declara como `MuseSparkForConditionalGeneration` con `model_type: muse_spark`, que el nombre del repositorio sugiere una MoE de 816B totales y 42B activos, y que el modelo base es `meta-models/Muse-Spark-Open-816B-A42B`. La ficha menciona un "host de mezcla de expertos" con un router aprendido, pero sin detalles de capas, dimensiones ni configuración de expertos.

El repositorio es una cuantización, no un entrenamiento nuevo: la model card indica "mode: card revision (no weights changed)" y que no se ha ejecutado ninguna conversión de esta familia que pase el gate. Se incluye un fichero `muse_spark.py` (11,7 KB) con la implementación MLX, probada con `mlx-lm 0.32.1` y `mlx 0.32.4`. También se menciona un fichero `model-qwencoin-circuits.safetensors` sin manifiesto asociado y una lista de trabajo abierta (host-forward, circuit-site, circuit-coverage, tool-slot, trace-return, base-integrity) que describe componentes de "circuito" (SHA-256, QWork/1, Leanify/1) no verificados.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, tag `conversational`).
- Plantilla de chat incluida (`chat_template.jinja`, 16,3 KB), aunque la ficha indica "Chat template: none upstream".
- Soporte de tool calling: la lista de trabajo menciona un "tool slot" nativo con sintaxis `generic_openai_tools` / `openai_tools_jinja`, pero está marcado como pendiente y no verificado.
- Capacidades de razonamiento, código, matemáticas, visión o audio: no disponibles o no documentadas.
- Multilingüismo: solo inglés.
- Modo "thinking" o etiquetas think: no disponible.
- Ejecución en Apple Silicon vía MLX; TensorFold (ROCm, MLX, MPS) anunciado como "coming" con PRs abiertos y sin tokens generados todavía.

## Casos de uso

- Experimentación con cuantización MLX en Apple Silicon: el modelo se puede cargar con `mlx-lm` tras copiar `muse_spark.py` en `mlx_lm/models/`, lo que permite evaluar el comportamiento de una MoE de gran tamaño en hardware Apple con pesos de 4 bits.
- Investigación sobre cuantización de precisión mixta: el repositorio sirve como caso de estudio de una cuantización MLX 4-bit affine con etiqueta `lecore` sobre un modelo base de 816B, útil para comparar técnicas de compresión.
- Evaluación de tool calling en modelos abiertos: si se completa el "tool-slot" pendiente, el modelo podría emitir llamadas a herramientas en sintaxis OpenAI, aunque hoy no está verificado.
- Reproducción y auditoría de artefactos: la ficha incluye commits de upstream y de bake, y una tabla de gate con estados, lo que permite auditar qué se ha verificado y qué no.
- Desarrollo de loaders alternativos: los PRs de TensorFold (ROCm, MLX, MPS) convierten este repositorio en un banco de pruebas para portar la familia `muse_spark` a otras plataformas.
- Docencia y divulgación sobre MoE: el nombre 816B-A42B y la estructura de shards permiten ilustrar cómo se organiza una MoE de gran escala en safetensors, siempre con la advertencia de que los pesos no están validados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en 4 bits ocupan 242,4 GiB (242,9 GiB totales), según la tabla de la model card. La propia ficha indica que no cabe en 24 GB, ni en 36 GB, ni en 128 GB Strix Halo.
- GPU recomendadas: no disponibles. El único modo de ejecución declarado es `mlx-lm` sobre Apple Silicon (memoria unificada), sin cifras de memoria recomendada.
- Cabe en GPU de consumo: no, según la tabla de la model card (24 GB y 36 GB marcados como "no").
- Opciones de despliegue: `mlx-lm` (con `muse_spark.py` copiado manualmente); TensorFold (ROCm, MLX, MPS) en desarrollo; vLLM, llama.cpp, Ollama y TGI no están soportados ni mencionados.
- Latencia y throughput: no disponibles. La ficha indica que no se ha generado ningún token a partir de ningún checkpoint.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la información proporcionada. La única referencia es el modelo base `meta-models/Muse-Spark-Open-816B-A42B`, del que este repositorio es una cuantización 4-bit MLX.

| Modelo | Parametros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| `staccs/Muse-Spark-Open-816B-A42B-lecore-mlx` | 816B / 42B activos (no verificado) | no disponible | other (Muse Model License) | safetensors MLX 4-bit | cuantización no validada |
| `meta-models/Muse-Spark-Open-816B-A42B` | 816B / 42B activos (según nombre) | no disponible | other | no disponible | modelo base |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los pesos no están validados: la tabla de gate marca `forward-reads-circuit` como "fail" y el resto de filas como "pending"; la ficha afirma que no se ha generado ningún token a partir de estos checkpoints.
- El recuento de parámetros (816B totales, 42B activos) procede del nombre del repositorio y no está verificado; la propia plataforma advierte de que no se infiera tamaño de pesos ni VRAM a partir de él.
- La cuantización 4-bit puede degradar la calidad respecto al modelo base; no hay evaluaciones que lo cuantifiquen.
- Solo inglés: no hay soporte multilingüe documentado.
- Licencia "other" (Muse Model License con Usage Policy, Exhibit A): es obligatorio incluir copias de `LICENSE.md` y `USE_POLICY.md`; las restricciones comerciales concretas no están detalladas en la información disponible.
- Requiere copiar manualmente `muse_spark.py` en `mlx_lm/models/`; no hay soporte nativo en `mlx-lm` ni en otros motores de inferencia.
- El repositorio incluye un fichero `model-qwencoin-circuits.safetensors` sin manifiesto y componentes de "circuito" (SHA-256, QWork/1, Leanify/1) no verificados; la ficha retira afirmaciones previas sobre ellos.
- Tamaño de 263,3 GB en disco y 242,4 GiB de pesos: inviable en GPU de consumo y en configuraciones de 128 GB.
- Riesgo de alucinación y sesgos: no evaluados ni documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Muse-Spark-Open-816B-A42B-lecore-mlx
- Modelo base: https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Radio del autor (enlace promocional de la model card): https://fullstacc.fun
- Resultados de búsqueda web: no relevantes (corresponden al juego de cartas STACCS, sin relación con el modelo).
