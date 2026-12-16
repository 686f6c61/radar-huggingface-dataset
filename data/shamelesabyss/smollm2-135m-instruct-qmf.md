# ShamelesAbyss/SmolLM2-135M-Instruct-QMF

## Resumen

SmolLM2-135M-Instruct-QMF es una representación cuantizada experimental del modelo SmolLM2-135M-Instruct de HuggingFaceTB, publicada por el usuario ShamelesAbyss bajo el marco de investigación Quantum Morph Laboratory (QML). El artefacto publicado, `qmr-300-general.qmf`, es una derivación cuantizada con una tasa de compresión de 2,999936 bits por parámetro (bpp) que ocupa 50.442.044 bytes frente a los 269.145.551 bytes (16,006871 bpp) del control original en BF16, lo que supone una reducción de tamaño de aproximadamente el 81 %.

La relevancia de esta ficha no reside en una mejora funcional del modelo base, sino en su carácter de banco de pruebas reproducible para compresión extrema de pesos. El autor documenta explícitamente que las variantes son "representaciones experimentales de investigación" y que los resultados obtenidos (0/12 en TITAN, 0/12 en CHIMERA, 0/16 en tareas SCRIBE, 34/40 casos truncados por límite y 30 bucles detectados) no permiten afirmar que el modelo conserve inteligencia general ni que sea utilizable como asistente fiable. El modelo base subyacente es un transformer decoder-only de 135 millones de parámetros con contexto de 2.048 tokens.

La publicación es relevante ahora por su valor metodológico: documenta de forma verificable (hashes SHA-256, commits, manifiestos de recuperación) un pipeline de cuantización calibrada consciente de activaciones (GPTQ/Hadamard) con presupuestos de calibración explícitos y métricas de fidelidad numérica, algo poco habitual en artefactos de cuantización publicados en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 135 millones (modelo base); representación QMR-300 General con 2,999936 bpp |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens (context2048 en la configuración de evaluación) |
| Tipos de cuantizacion | QMR-300 General (2,999936 bpp) y QMR-275 General/LaTeX (2,7499 bpp) documentados; solo se publica `qmr-300-general.qmf`; control INT3 General (3,284852 bpp); KV cache INT8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (derivados del modelo fuente); software QML y fixtures originales bajo MIT |
| Formato de pesos | QMF (Quantum Morph Format), formato nativo propietario; no es GGUF ni Safetensors y no es cargable directamente por Transformers ni llama.cpp |

## Arquitectura y entrenamiento

El modelo base es SmolLM2-135M-Instruct, un transformer decoder-only denso de 135 millones de parámetros. Sobre él, la publicación aplica una compresión calibrada consciente de activaciones del tipo GPTQ/Hadamard, que el autor describe explícitamente como "no entrenamiento ni fine-tuning". La calibración general utilizó 6 documentos originales con un total de 196 tokens; la calibración LaTeX utilizó 4 documentos con 58 tokens. El autor advierte que estos presupuestos desiguales de tokens confunden cualquier afirmación de especialización causal.

La innovación técnica destacable no está en la arquitectura del modelo sino en el marco de evaluación y reproducibilidad: el runtime nativo Q-Core (versión 0.11.0, commit de origen registrado `0fc2b5c62fb2e6c21fd3622c497bb48e559f0258`) ejecuta inferencia con backend GPU-hybrid sobre Vulkan, KV cache INT8, decodificación greedy, contexto de 2.048 tokens y máximo de 1.024 tokens generados. Se documentan diagnósticos de capa mediante reconstrucción determinista de filas muestreadas y mediciones espectrales de submatrices truncadas, nunca rango de matriz completa ni sensibilidad de activaciones. El autor advierte que la equivalencia de reconstrucción determinista no está establecida por esta publicación.

## Capacidades

- Generación de texto y conversación en el modelo base; en la representación QMR-300 General publicada, la generación muestra fallos graves documentados (30 bucles, 34/40 casos truncados por límite).
- Razonamiento y matemáticas: no demostrados; 0/16 tareas SCRIBE y 0/12 en TITAN y CHIMERA en la representación QMR-300 General.
- Generación de código: no demostrada; el autor indica explícitamente que estos fixtures no establecen un asistente de programación fiable.
- Tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible; los bucles detectados (30 en QMR-300 General) indican comportamiento degenerativo.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: ninguna documentada; el autor señala que los indicadores nativos de fallo catastrófico, repetición y truncamiento permanecen visibles en `FINAL_RESULTS.json` y en los informes brutos.

## Casos de uso

- Investigación en compresión extrema de pesos: el artefacto sirve como fixture reproducible para comparar tasas de compresión (2,999936 bpp frente a 16,006871 bpp del control BF16) y medir el impacto en perplejidad nativa (ratio 2,278580 frente al control). Es adecuado porque incluye manifiestos de recuperación, hashes SHA-256 y recetas de campaña.
- Validación de runtimes de cuantización: el bundle permite verificar que un runtime nativo (Q-Core) carga y ejecuta representaciones QMF con KV cache INT8 y backend GPU-hybrid, usando los comandos `qml prepare-publication`, `qml generate` y `qml campaign run` documentados.
- Reproducción de benchmarks de fidelidad numérica: los 15 informes, 80 salidas brutas de SCRIBE, evidencia de transformación de rutas y diagnósticos de capa muestreados permiten reproducir mediciones de PPL y fidelidad compuesta; es adecuado porque el autor preserva todas las cadenas de respuesta sin modificar.
- Estudio de fallos degenerativos en modelos pequeños cuantizados: los 30 bucles y 34/40 casos truncados en QMR-300 General, frente a 5 bucles y 7/40 truncados en el control BF16, ofrecen un conjunto de datos concreto para analizar cómo la cuantización agresiva induce repetición y truncamiento.
- Auditoría de licencias y procedencia de derivados: el bundle separa licencia Apache-2.0 del modelo fuente y MIT del software QML y fixtures, con `source-provenance.json` y `SHA256SUMS.txt`, lo que permite auditar la cadena de derivación sin redistribuir pesos originales.
- Docencia sobre cuantización calibrada: los presupuestos de calibración explícitos (196 tokens generales, 58 tokens LaTeX) y la advertencia sobre confusión causal sirven como caso práctico de buenas prácticas de documentación experimental.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (una ejecución por representación, decodificación greedy, KV INT8, GPU-hybrid, contexto 2048, máximo 1024 tokens generados; Windows 11, i9-14900HX, 32 GiB RAM, RTX 4070 Laptop/Vulkan, límite de diez workers):

| Representacion | Bytes completos | bpp | TITAN | CHIMERA | SCRIBE | Comprobaciones literales | Casos truncados | Bucles | Ratio PPL nativa |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Control BF16 original | 269.145.551 | 16,006871 | 1/12 | 2/12 | 0/16 | 28/63 | 7/40 | 5 | 1,000000 |
| INT3 General | 55.232.732 | 3,284852 | 0/12 | 0/12 | 1/16 | 35/63 | 33/40 | 30 | 1,682848 |
| QMR-300 General | 50.442.044 | 2,999936 | 0/12 | 0/12 | 0/16 | 39/63 | 34/40 | 30 | 2,278580 |
| QMR-275 General | 46.238.373 | 2,749931 | 0/12 | 0/12 | 0/16 | 42/63 | 32/40 | 27 | 3,584754 |
| QMR-275 LaTeX | 46.238.270 | 2,749925 | 0/12 | 0/12 | 0/16 | 41/63 | 12/40 | 11 | 5,047401 |

El autor advierte que TITAN y CHIMERA son proxies heurísticos nativos, que SCRIBE tiene 16 tareas y 63 comprobaciones literales (no corrección semántica matemática ni ejecutable), y que PPL y fidelidad numérica compuesta no equivalen a inteligencia retenida. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto publicado ocupa 50.442.044 bytes (aproximadamente 48 MiB) en disco, por lo que la residencia en memoria es muy reducida.
- GPU recomendadas: la evaluación se realizó en una RTX 4070 Laptop con backend Vulkan y ejecución GPU-hybrid; no se documentan pruebas en A100, H100 ni otras GPU de datacenter.
- Cabe en GPU de consumo: sí, la RTX 4070 Laptop es la única GPU documentada; por el tamaño del artefacto (unos 48 MiB) es razonable esperar compatibilidad con GPU de consumo de gama media, aunque no se aportan mediciones para otras.
- Opciones de despliegue: exclusivamente el runtime nativo Q-Core de Quantum Morph Laboratory, distribuido mediante GitHub Releases; no es cargable por vLLM, llama.cpp, Ollama ni TGI. Comandos documentados: `qml prepare-publication`, `qml generate` con `--backend gpu-hybrid --kv-cache int8 --chat` y `qml campaign run`.
- Latencia y throughput: no disponibles; el autor indica que la residencia real, los fallbacks, el TTFT y las tasas de decodificación extremo a extremo están en cada informe, pero no se incluyen cifras en la model card.
- Requisitos de reproducción: ejecutar las campañas pesadas secuencialmente con diez workers y 6 GiB de RAM libre; se requiere obtener el Safetensors original fijado y verificar `source-provenance.json`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-135M-Instruct (base) | 135 M | 2.048 tokens (según configuración de evaluación) | Control BF16: TITAN 1/12, CHIMERA 2/12, SCRIBE 0/16, PPL ratio 1,000000 | Apache-2.0 | Safetensors en Hugging Face, cargable por Transformers |
| QMR-300 General (este artefacto) | 135 M comprimido a 2,999936 bpp | 2.048 tokens | TITAN 0/12, CHIMERA 0/12, SCRIBE 0/16, PPL ratio 2,278580, 30 bucles | Apache-2.0 (derivado); software MIT | QMF nativo, solo runtime Q-Core |
| QMR-275 General | 135 M comprimido a 2,749931 bpp | 2.048 tokens | TITAN 0/12, CHIMERA 0/12, SCRIBE 0/16, PPL ratio 3,584754, 27 bucles | Apache-2.0 (derivado) | Pesos no publicados (solo mediciones comparativas) |
| INT3 General | 135 M comprimido a 3,284852 bpp | 2.048 tokens | TITAN 0/12, CHIMERA 0/12, SCRIBE 1/16, PPL ratio 1,682848, 30 bucles | Apache-2.0 (derivado) | Pesos no publicados (solo mediciones comparativas) |

No se dispone de comparativas con otros modelos de 135 millones de parámetros en la información proporcionada; las alternativas listadas son las variantes del propio estudio del autor.

## Limitaciones y advertencias

- El autor declara explícitamente que estas representaciones son experimentales y que no establecen un asistente de programación fiable ni inteligencia general preservada; no emite recomendación de uso dependiente.
- Riesgo elevado de alucinación y degeneración: 30 bucles detectados y 34/40 casos truncados por límite en QMR-300 General, frente a 5 bucles y 7/40 truncados en el control BF16.
- La cuantización degrada la perplejidad nativa en un factor de 2,278580 respecto al control, y las variantes QMR-275 llegan a 3,584754 y 5,047401.
- Los presupuestos de calibración son muy reducidos (196 tokens generales, 58 tokens LaTeX) y desiguales entre dominios, lo que confunde cualquier afirmación de especialización causal.
- El formato QMF no es compatible con Transformers, llama.cpp, vLLM, Ollama ni TGI; requiere el runtime nativo Q-Core, cuya distribución es exclusivamente vía GitHub Releases.
- La reproducción requiere obtener el Safetensors original fijado (revisión `12fd25f77366fa6b3b4b768ec3050bf629380bac`) y verificar identidades de procedencia; no se redistribuyen pesos originales.
- La versión 0.11.0 del runtime puede rechazar metadatos inocuos de SmolLM2; el autor recomienda consultar las notas de la release en lugar de eliminar características del modelo silenciosamente.
- La equivalencia de reconstrucción determinista no está establecida por esta publicación.
- Las métricas TITAN, CHIMERA y SCRIBE son proxies heurísticos y comprobaciones literales, no corrección semántica matemática ni ejecutable.
- La licencia Apache-2.0 aplica a los derivados del modelo fuente; el software QML y los fixtures originales tienen licencia MIT separada, lo que exige atención a la hora de redistribuir.
- No se documentan idiomas soportados ni sesgos conocidos específicos en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ShamelesAbyss/SmolLM2-135M-Instruct-QMF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct/tree/12fd25f77366fa6b3b4b768ec3050bf629380bac
- Releases del runtime nativo Q-Core: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory/releases
- Repositorio Quantum Morph Laboratory: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory
