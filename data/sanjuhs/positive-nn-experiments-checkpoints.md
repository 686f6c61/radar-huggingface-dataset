# sanjuhs/positive-nn-experiments-checkpoints

## Resumen

`positive-nn-experiments-checkpoints` es un repositorio de artefactos experimentales publicado por el usuario sanjuhs que reúne 876 checkpoints en formato `.pt` (3,71 GiB) junto con informes, currículos y exploradores interactivos para investigar modelos de lenguaje con restricciones de no negatividad estricta, completamente positivos (CP) y semi-no negativos. No es un modelo listo para producción, sino el conjunto de pesos y resultados de una línea de experimentos académicos sobre arquitecturas y reglas de positividad en redes neuronales entrenadas para generar lenguaje.

El repositorio se acompaña de un dataset hermano (`sanjuhs/positive-nn-experiments-corpora`, 1,28 GiB, 112 ficheros) con los corpus `corpus_v1` y `corpus_v2`, y de una batería de informes (Track 10 Hybrid con un modelo disperso bipolar de 10,98 M de parámetros y kernels Triton, Tracks 7-9 con soporte GPU, fases 0 a 1.5) que documentan el entrenamiento y la validación de cada checkpoint. La relevancia es fundamentalmente investigadora: permite reproducir experimentos sobre restricciones de positividad en modelos de lenguaje y auditar los pesos con manifiestos SHA-256.

El conjunto está distribuido con licencia MIT y pensado para descargarse en local o en la nube mediante `huggingface_hub`; los autores indican que los ficheros deben colocarse en las rutas esperadas por el código del proyecto `positive-nn-experiments`. No se trata de un modelo con pipeline de inferencia estándar (pipeline: no disponible).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | experimental de modelos de lenguaje con restricciones de positividad (no negativos estrictos, completamente positivos / CP, semi-no negativos); incluye variante híbrida escalada dispersa bipolar de 10,98 M de parámetros con Triton |
| Parametros totales | no disponible de forma única; los informes citan una variante de 10,98 M; el resto de checkpoints no detallan tamaño |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen sin cuantizar en `.pt`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch), 876 ficheros, 3,71 GiB, con `checkpoints_manifest.json` para verificación SHA-256 |

## Arquitectura y entrenamiento

La model card describe un codebase experimental con currículos, tests unitarios, exploradores offline interactivos e informes de validación verificados, orientados a modelos de lenguaje con restricciones de positividad: no negativos estrictos, completamente positivos (CP) y semi-no negativos. Se organizan en varias fases (Phase 0, 0.5, 1, 1.5 y Tracks 7-10) que cubren desde entrenamientos base hasta variantes híbridas, con soporte GPU y "CleanRail" en los Tracks 7-9, y una arquitectura híbrida escalada dispersa bipolar de 10,98 M de parámetros con kernels Triton en el Track 10.

Los datos de entrenamiento son los corpus `corpus_v1` y `corpus_v2`, publicados en el repo de datasets hermano (1,28 GiB, 112 ficheros) con su propio manifiesto SHA-256 y currículos documentados en `CURRICULUM.md`, `corpus_v1/PREVIEW.md` y `corpus_v2/README.md`. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se detalla si existe decodificación especulativa ni attention lineal.

## Capacidades

- Investigación sobre restricciones de positividad en redes neuronales aplicadas a modelos de lenguaje (no negativos estrictos, CP y semi-no negativos).
- Reproducción de experimentos guiados por los informes publicados (`TRACK_10_HYBRID_TRITON_REPORT.md`, `TRACKS_7_9_GPU_REPORT.md`, `EXPERIMENTS_SUMMARY.md`, `MORNING_REPORT.md`, `EXPERIMENT_NOTES.md`).
- Verificación de integridad de checkpoints y datasets mediante manifiestos SHA-256.
- Exploración interactiva offline de capas, nombres y palabras mediante `LAYER_EXPLORER.html`, `NAME_EXPLORER.html` y `WORD_EXPLORER.html`.
- Ejecución de tests unitarios del codebase con `unittest` sobre `positive_lab` y `curriculum`.
- Descarga selectiva de subconjuntos (por ejemplo, solo `positive_lab/runs/phase1/**` y `phase15/**`) mediante `hf download --include`.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo thinking.

## Casos de uso

- Reproducción de investigación sobre restricciones de positividad: permite descargar los 876 checkpoints y los corpus `corpus_v1`/`corpus_v2` con integridad SHA-256 para reejecutar los experimentos de las fases 0 a 1.5 y de los Tracks 7-10.
- Auditoría de modelos WP/CP: los manifiestos y los pesos en `.pt` permiten inspeccionar con scripts de PyTorch que los pesos o activaciones satisfacen las restricciones de no negatividad o completitud positiva declaradas.
- Desarrollo y validación de kernels Triton: el Track 10 incluye kernels Triton y una variante híbrida dispersa bipolar de 10,98 M de parámetros, útil para probar implementaciones personalizadas de atención y proyecciones con restricciones.
- Enseñanza y divulgación: los exploradores HTML (`LAYER_EXPLORER.html`, `NAME_EXPLORER.html`, `WORD_EXPLORER.html`) permiten observar el comportamiento capa a capa sin conexión, útil en cursos de redes neuronales o sistemas de recomendación de pesos.
- Comparación de fases de entrenamiento: al coexistir checkpoints de las fases 0, 0.5, 1 y 1.5 en subdirectorios, se pueden trazar curvas de convergencia y evaluar el impacto de cada currículo.
- Validación continua en CI: los tests unitarios (`positive_lab` y `curriculum`) y los manifiestos SHA-256 permiten montar pipelines de integridad para asegurar que los pesos descargados coinciden con los publicados antes de lanzar evaluaciones.
- Prototipado de modelos pequeños con restricciones estructurales: el modelo bipolar de 10,98 M de parámetros puede entrenarse y evaluarse en GPU de consumo, sirviendo de banco de pruebas para ideas antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona "verified validation reports" y varios informes de experimentos, pero no incluye cifras de MMLU, HumanEval, GSM8K ni métricas comparables que se puedan tabular sin inventar datos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma global; para la variante híbrida dispersa bipolar de 10,98 M de parámetros, la inferencia cabe holgadamente en GPU de consumo (el orden de 0,1-1 GB según precisión, estimación orientativa; la model card no publica cifras de VRAM).
- GPU recomendadas: la model card cita ejecuciones en GPU y un entorno Colab L4 en la documentación de escala (`PHASE_2.md`, `RUN_STATUS.md`); no se recomienda un modelo concreto de GPU para todos los checkpoints.
- GPU de consumo: no hay una declaración explícita, pero el tamaño del artefacto (3,71 GiB para 876 checkpoints, media de ~4 MB por checkpoint) y la variante de 10,98 M de parámetros sugieren viabilidad en RTX 30/40 sin cuantización adicional.
- Opciones de despliegue: la model card documenta descarga vía `huggingface_hub` y ejecución con PyTorch 2.8.0 + `tokenizers` 0.22.2 + NumPy 2.2.6; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el pipeline de Hugging Face no está definido.
- Latencia y throughput: no disponibles; no se publican mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanjuhs/positive-nn-experiments-checkpoints` | Suite de checkpoints experimentales con restricciones de positividad | Variante dispersa bipolar de 10,98 M documentada; resto no disponible | no disponible | MIT | Repositorio Hugging Face público, 876 `.pt` |
| Modelos de lenguaje abiertos pequeños estándar (p. ej., familias tipo Pythia-14M o GPT-2 small) | Modelos de lenguaje abiertos | ~14-124 M | 1.024-2.048 tokens aprox. | Apache-2.0 / MIT | Repositorios HF estándar con pipeline |
| Librerías de modelos con restricciones (p. ej., implementaciones CP/CRNNP para visión o recomendación) | Librerías académicas sobre redes completamente positivas | Variable | no aplica | Variable (MIT/BSC) | GitHub/HF disperso |

No se identifican modelos directamente comparables en la información disponible: la propuesta diferencial de este repositorio es la combinación de posividad estricta, CP y semi-no negatividad aplicada a modelos de lenguaje con trazabilidad SHA-256 y currículos publicados, no el rendimiento en benchmarks estándar.

## Limitaciones y advertencias

- No es un modelo plug-and-play: no hay pipeline de Hugging Face, no se indica formato GGUF ni tokenizador estándar, y los `.pt` deben colocarse en las rutas esperadas por el proyecto `positive-nn-experiments` para usarse.
- Ausencia total de benchmarks: no hay métricas comparables que permitan afirmar calidad en tareas de generación de texto, código o razonamiento.
- Idiomas y contexto no documentados: no se informa longitud de contexto ni idiomas soportados; los corpus parecen estar orientados a inglés por los artefactos de exploración de "names" y "words", pero no está confirmado.
- Licencia MIT: permite uso comercial y modificación, pero sin garantías; al ser un codebase experimental no hay compromiso de mantenimiento ni correcciones de seguridad.
- Riesgo de alucinación y sesgos: no evaluados ni documentados; los pesos provienen de currículos experimentales y probablemente no se entrenaron con los protocolos habituales de alineación (RLHF/DPO no mencionados).
- Tamaño del repo sin cuantización: 4.8 GB totales (3,71 GiB de checkpoints y el resto de artefactos); descargarlo completo consume disco y ancho de banda, aunque la model card muestra cómo hacer descargas parciales.
- Ausencia de información de hardware y latencia: cualquier planificación de producción requiere medir el rendimiento localmente.
- El contenido del repositorio incluye HTML y scripts interactivos; conviene ejecutarlos en un entorno aislado, pues no se describe un proceso de revisión de seguridad más allá de la verificación SHA-256.

## Enlaces

- Repositorio de checkpoints: https://huggingface.co/sanjuhs/positive-nn-experiments-checkpoints
- Manifiesto de checkpoints: https://huggingface.co/sanjuhs/positive-nn-experiments-checkpoints/blob/main/checkpoints_manifest.json
- Repositorio de datasets y currículos: https://huggingface.co/datasets/sanjuhs/positive-nn-experiments-corpora
- Manifiesto de datasets: https://huggingface.co/datasets/sanjuhs/positive-nn-experiments-corpora/blob/main/datasets_manifest.json
- Informe Track 10 Hybrid Triton: https://huggingface.co/sanjuhs/positive-nn-experiments-checkpoints/blob/main/TRACK_10_HYBRID_TRITON_REPORT.md
- Informe Tracks 7-9 GPU: https://huggingface.co/sanjuhs/positive-nn-experiments-checkpoints/blob/main/TRACKS_7_9_GPU_REPORT.md
- Resumen de experimentos: https://huggingface.co/sanjuhs/positive-nn-experiments-checkpoints/blob/main/EXPERIMENTS_SUMMARY.md
- Informe matinal: https://huggingface.co/sanjuhs/positive-nn-experiments-checkpoints/blob/main/MORNING_REPORT.md
- Notas de experimentos: https://huggingface.co/sanjuhs/positive-nn-experiments-checkpoints/blob/main/EXPERIMENT_NOTES.md
- Explorador de capas: https://huggingface.co/sanjuhs/positive-nn-experiments-checkpoints/blob/main/LAYER_EXPLORER.html
- Explorador de nombres: https://huggingface.co/sanjuhs/positive-nn-experiments-checkpoints/blob/main/NAME_EXPLORER.html
- Explorador de palabras: https://huggingface.co/sanjuhs/positive-nn-experiments-checkpoints/blob/main/WORD_EXPLORER.html
- Currículo: https://huggingface.co/sanjuhs/positive-nn-experiments-checkpoints/blob/main/CURRICULUM.md
- Vista previa del corpus v1: https://huggingface.co/sanjuhs/positive-nn-experiments-checkpoints/blob/main/corpus_v1/PREVIEW.md
- README del corpus v2: https://huggingface.co/sanjuhs/positive-nn-experiments-checkpoints/blob/main/corpus_v2/README.md
- Phase 0: https://huggingface.co/sanjuhs/positive-nn-experiments-checkpoints/blob/main/positive_lab/runs/phase0/README.md
- Phase 0.5: https://huggingface.co/sanjuhs/positive-nn-experiments-checkpoints/blob/main/positive_lab/runs/phase05/README.md
- Phase 1: https://huggingface.co/sanjuhs/positive-nn-experiments-checkpoints/blob/main/positive_lab/runs/phase1/README.md
- Phase 1.5: https://huggingface.co/sanjuhs/positive-nn-experiments-checkpoints/blob/main/positive_lab/runs/phase15/README.md
- Escalado legacy y Colab L4: https://huggingface.co/sanjuhs/positive-nn-experiments-checkpoints/blob/main/PHASE_2.md
- Estado de las ejecuciones: https://huggingface.co/sanjuhs/positive-nn-experiments-checkpoints/blob/main/RUN_STATUS.md
- Perfil del autor: https://huggingface.co/sanjuhs
