# ShamelesAbyss/LFM2.5-350M-QMF

## Resumen

LFM2.5-350M-QMF es un bundle de artefactos cuantizados en formato nativo Quantum Morph Format (QMF v1) derivados del modelo base LiquidAI/LFM2.5-350M de Liquid AI. Lo desarrolla Quantum Morph Laboratory (bajo el nombre de usuario ShamelesAbyss en Hugging Face) como parte de su proyecto interno PROJECT CHIMERA, en su versión de runtime v0.9.0. No se trata de un modelo afinado ni de un checkpoint cargable en Transformers o llama.cpp, sino de un conjunto de pesos comprimidos para su uso exclusivo en el runtime propietario de QML, escrito en Rust puro.

El modelo base es un transformer híbrido de 354,5 millones de parámetros totales, de los cuales 67,1 millones (18,9 %) corresponden a la matriz compartida `embed_tokens`/`lm_head` de dimensiones [65536, 1024]. La contribución principal de este bundle es la aplicación de técnicas de cuantización sub-4-bit (INT3 con Hadamard, y los esquemas propietarios QMR-300 y QMR-275) sobre ese modelo base, con mediciones de compresión, perplejidad y acuerdo top-1 documentadas por el autor.

La relevancia de esta ficha es fundamentalmente metodológica: el autor documenta un hallazgo negativo explícito sobre los límites de capacidad de los modelos de 0,35B bajo compresión agresiva. Según sus mediciones, la cuantización uniforme a 3 bits hace caer el rendimiento en su suite interna `titan-suite-v1` de 6/12 a 1/12 aciertos, y los presupuestos sub-3-bit lo llevan a 0/12, pese a mantener una generación de frases fluida y una perplejidad relativamente baja. El autor concluye que se necesitan modelos híbridos o MoE dispersos de mayor tamaño para sostener capacidad bajo compresión de 3 bpp o menos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (modelo base LiquidAI/LFM2.5-350M); artefactos en formato nativo QMF v1 |
| Parametros totales | 354,5 M (modelo base); 67,1 M en matriz `embed_tokens`/`lm_head` compartida [65536, 1024] |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT3 con Hadamard (3,256 bpp), QMR-300 (3,000 bpp), QMR-275 (2,750 bpp); referencia BF16 (16,004 bpp) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (licencia `other`, con umbral de ingresos anuales de 10 M USD para uso comercial) |
| Formato de pesos | QMF v1 (Quantum Morph Format, nativo del runtime QML en Rust); no es GGUF ni safetensors cargable en Transformers |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM2.5-350M es un transformer híbrido de 354,5 millones de parámetros, según la información disponible en la model card. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card del bundle QMF no documenta el proceso de entrenamiento original, solo el proceso de compresión.

La innovación técnica del bundle es la transformación de los pesos BF16 del modelo base a artefactos QMF v1 mediante tres políticas de cuantización: una baseline convencional INT3 con rotación de Hadamard y calibración BOS, y dos esquemas propietarios denominados QMR-300 y QMR-275, descritos como "Liquid hybrid protected". Las mediciones se realizaron en el runtime nativo de QML (WGPU Hybrid) sobre una NVIDIA GeForce RTX 4070 Laptop GPU, con `kv_cache_mode=int8` y 93 de 93 operaciones lineales/embedding residentes en GPU sin fallback a CPU. El bundle incluye un manifiesto de checksums SHA256 (`SHA256SUMS.txt`) y un documento `RECOVERY_GENESIS.md` con instrucciones de carga portable y verificación de integridad.

## Capacidades

- Generación de texto y conversación: el modelo base está etiquetado como `text-generation` y `conversational` en Hugging Face.
- Generación de frases fluidas incluso en los artefactos más comprimidos (QMR-275), según las mediciones del autor.
- Razonamiento y resolución de tareas de benchmark: documentado a través de la suite interna `titan-suite-v1` del autor, con resultados que caen drásticamente bajo cuantización sub-4-bit.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.
- No se documentan capacidades multilingües específicas.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).
- El bundle no es cargable en Transformers, llama.cpp ni Ollama; requiere el runtime nativo QML.

## Casos de uso

- Investigación sobre límites de cuantización: el bundle sirve como evidencia empírica reproducible del punto de ruptura de capacidad en modelos de 0,35B bajo compresión sub-4-bit, con métricas de perplejidad, acuerdo top-1 y coseno final documentadas.
- Evaluación de esquemas de cuantización propietarios: QMR-300 y QMR-275 pueden compararse contra la baseline INT3 con Hadamard usando la suite `titan-suite-v1` y el manifiesto de checksums incluido.
- Reproducción de mediciones en hardware de consumo: las cifras se obtuvieron en una RTX 4070 Laptop GPU con 137,31 MiB de VRAM para pesos en INT3 y 115,92 MiB en QMR-275, lo que permite replicar el experimento en equipos modestos.
- Estudio de formatos nativos de runtime: el formato QMF v1 y el runtime QML en Rust puro pueden analizarse como alternativa a GGUF para despliegue embebido, aunque con las limitaciones de compatibilidad que documenta el autor.
- Archivo y preservación de artefactos de investigación: el bundle incluye `RECOVERY_GENESIS.md` y `SHA256SUMS.txt` para verificación de integridad y recuperación de la identidad de origen, útil en contextos de auditoría de modelos derivados.
- Docencia sobre cuantización: el hallazgo negativo (caída de 6/12 a 0/12 en `titan-suite-v1` pese a perplejidad de 1,226x en QMR-275) es un caso ilustrativo de por qué la perplejidad no predice capacidad en modelos pequeños.

## Benchmarks y rendimiento

Resultados medidos por el autor en el runtime QML (WGPU Hybrid, RTX 4070 Laptop GPU, `kv_cache_mode=int8`):

| Artefacto | Metodo | Tamano completo | bpp efectivos | VRAM de pesos | titan-suite-v1 | Ratio de perplejidad | Acuerdo top-1 | Coseno final |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Referencia (BF16) | Baseline sin comprimir | 709.123.075 B | 16,004 | 676,00 MiB | 6/12 (50,0 %) | 1,000x (1850,99) | 100,0 % | 1,000 |
| `int3_hadamard.qmf` | INT3 convencional (BOS-cal) | 144.286.004 B | 3,256 | 137,31 MiB | 1/12 (8,3 %) | 2,060x | 40,5 % | 0,767 |
| `qmr-300.qmf` | QMR-300 propietario | 132.914.351 B | 3,000 | 126,47 MiB | 0/12 (0,0 %) | 3,197x | 36,4 % | 0,715 |
| `qmr-275.qmf` | QMR-275 propietario | 121.847.897 B | 2,750 | 115,92 MiB | 0/12 (0,0 %) | 1,226x | 29,5 % | 0,712 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. `titan-suite-v1` es una suite interna del autor, no un benchmark público reconocido.

## Requisitos de hardware

- VRAM estimada para inferencia: 676,00 MiB para la referencia BF16; 137,31 MiB para INT3 con Hadamard; 126,47 MiB para QMR-300; 115,92 MiB para QMR-275 (solo pesos, medidos por el autor).
- GPU recomendadas: el autor reporta mediciones en una NVIDIA GeForce RTX 4070 Laptop GPU con backend WGPU Hybrid. No se documentan pruebas en A100, H100 ni otras GPU de datacenter.
- Cabe en cualquier GPU de consumo con al menos 1 GB de VRAM libre, según los tamaños de pesos reportados.
- Opciones de despliegue: exclusivamente el runtime nativo QML (distribución estable disponible en la sección GitHub Releases del repositorio del autor, según la model card). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad | Benchmarks publicos |
|---|---|---|---|---|---|---|
| LFM2.5-350M-QMF (este) | 354,5 M | No disponible | QMF v1 | LFM Open License v1.0 | Solo runtime QML | Solo suite interna del autor |
| LiquidAI/LFM2.5-350M (base) | 354,5 M | No disponible | Safetensors (presumible) | LFM Open License v1.0 | Transformers y ecosistema estandar | No disponible en esta ficha |
| LFM3-1.7B (mencionado por el autor) | 1,7 B | No disponible | No disponible | No disponible | No disponible | No disponible |
| LFM2.5-8B-A1B (mencionado por el autor) | 8 B (A1B) | No disponible | No disponible | No disponible | No disponible | No disponible |

El autor menciona explícitamente que modelos híbridos y MoE dispersos de mayor tamaño (LFM3-1.7B, LFM2.5-8B-A1B, LFM2.5-24B-A2B) son necesarios para sostener capacidad bajo compresión de 3,0 bpp o menos, pero no proporciona datos comparativos de rendimiento entre ellos en la información disponible.

## Limitaciones y advertencias

- Capacidad de razonamiento severamente degradada: la suite interna `titan-suite-v1` cae de 6/12 en BF16 a 1/12 en INT3 y a 0/12 en QMR-300 y QMR-275, según el propio autor.
- La perplejidad no es un indicador fiable de capacidad en este modelo: QMR-275 muestra un ratio de perplejidad de solo 1,226x pero un acuerdo top-1 del 29,5 % y 0/12 en la suite.
- No es un modelo afinado ni un checkpoint cargable en Transformers, GGUF o llama.cpp; requiere el runtime QML, lo que limita la portabilidad y la integración en pipelines estándar.
- Licencia LFM Open License v1.0 con umbral de ingresos anuales de 10 M USD para uso comercial; es responsabilidad del usuario verificar el cumplimiento antes de cualquier despliegue productivo.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe.
- Longitud de contexto no documentada; no apta para tareas que requieran ventanas largas sin verificación previa.
- Riesgo de alucinación no cuantificado en la información disponible; la degradación de capacidad bajo compresión sugiere un riesgo elevado en los artefactos sub-4-bit.
- El bundle incluye una dedicatoria personal del autor y referencias a un proyecto interno (PROJECT CHIMERA); no debe interpretarse como validación científica independiente.
- Las mediciones provienen de una única GPU de consumo y de una suite interna no auditada; no hay replicación externa publicada.

## Enlaces

- Hugging Face: https://huggingface.co/ShamelesAbyss/LFM2.5-350M-QMF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Repositorio del runtime QML (GitHub Releases, según la model card): no disponible como URL directa en la información proporcionada
- Documento `RECOVERY_GENESIS.md` (incluido en el repositorio del bundle): https://huggingface.co/ShamelesAbyss/LFM2.5-350M-QMF/blob/main/RECOVERY_GENESIS.md
- Manifiesto de checksums `SHA256SUMS.txt`: https://huggingface.co/ShamelesAbyss/LFM2.5-350M-QMF/blob/main/SHA256SUMS.txt
- Licencia `LICENSE` (LFM Open License v1.0): https://huggingface.co/ShamelesAbyss/LFM2.5-350M-QMF/blob/main/LICENSE
- Atribución `ATTRIBUTION.md`: https://huggingface.co/ShamelesAbyss/LFM2.5-350M-QMF/blob/main/ATTRIBUTION.md
