# ShamelesAbyss/SmolLM2-1.7B-Instruct-QMF

## Resumen

SmolLM2-1.7B-Instruct-QMF es un paquete de investigación publicado por ShamelesAbyss que redistribuye el modelo SmolLM2-1.7B-Instruct de HuggingFaceTB en un formato propietario denominado QMF (Quantum Morph Format, versión v1), gestionado por la librería `quantum-morph-laboratory`. El repositorio contiene tres artefactos: una referencia BF16 sin cuantizar (3,42 GB) y dos derivados cuantizados, INT3 General (696 MB, ~3,25 bits por parámetro) y QMR-300 General (642 MB, ~3,00 bits por parámetro). No se trata de checkpoints GGUF ni Safetensors, y no son cargables directamente con Transformers ni con llama.cpp.

El interés de esta publicación es metodológico más que práctico: documenta un pipeline de compresión calibrada con GPTQ y transformadas de Hadamard sobre 6 documentos (196 tokens) y publica métricas nativas (TITAN, CHIMERA, SCRIBE, perplejidad) junto con hashes SHA-256 de cada artefacto. El propio autor advierte explícitamente de que los resultados son experimentales y no constituyen una recomendación de uso fiable.

La relevancia actual es limitada: el modelo subyacente (SmolLM2-1.7B-Instruct) es un transformer pequeño de 1.700 millones de parámetros con contexto de 2.048 tokens, y esta variante solo es ejecutable mediante el runtime Q-Core del autor, distribuido por GitHub Releases.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B-Instruct) |
| Parametros totales | ~1.700 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (context2048 en los informes nativos) |
| Tipos de cuantizacion | BF16 (referencia), INT3 General (~3,25 bpp), QMR-300 General (~3,00 bpp) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache-2.0 (derivados del modelo fuente); runtime QML y fixtures originales bajo MIT |
| Formato de pesos | QMF v1 (propietario, no GGUF ni Safetensors) |

Tamaños exactos de los artefactos publicados:

| Artefacto | Bytes exactos | SHA-256 |
|---|---:|---|
| `original-bf16.qmf` | 3.422.990.473 | `6922c2c1c18654a87294c83e403956821015825c24c2938b353c7221f7cc4632` |
| `int3-general.qmf` | 695.676.779 | `218b981ce08455c2574aff03e4ee9f94324374eee28b9cc34c9e59c6efadb20d` |
| `qmr-300-general.qmf` | 641.744.690 | `01913c4539271b7457e05581e23c61782b8b6725c9991fb3c362d6133354ecec` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-1.7B-Instruct, un transformer decoder-only de la familia SmolLM2 de Hugging Face, con 1.700 millones de parámetros y ventana de contexto de 2.048 tokens. Sobre esa base, esta publicación no entrena ni ajusta el modelo: aplica una compresión calibrada activación-consciente basada en GPTQ con transformadas de Hadamard, calibrada con 6 documentos originales que suman 196 tokens. El autor indica explícitamente que no se trata de entrenamiento ni de fine-tuning, y que no hay calibración con LaTeX ni especialización entrenada alguna.

Los tres artefactos comparten configuración de evaluación: decodificación greedy, caché KV en INT8, backend GPU-híbrido, contexto de 2.048 y máximo de 1.024 tokens generados. El entorno de medida fue Windows 11 sobre un i9-14900HX con 32 GiB de RAM y una RTX 4070 Laptop con Vulkan, limitado a diez workers y diez CPUs lógicas. El runtime nativo es Q-Core versión 0.11.0 (commit de fuente `0fc2b5c62fb2e6c21fd3622c497bb48e559f0258`), y la reproducción requiere una build que incluya los arreglos de admisión de WAVE II; la release original v0.11.0 puede rechazar metadatos inocuos de SmolLM2.

Como innovación técnica destaca el propio formato QMF y las métricas nativas heurísticas (TITAN, CHIMERA, SCRIBE) que el autor define para medir fidelidad de la compresión. Los diagnósticos por capa son reconstrucción determinista de filas muestreadas y medidas espectrales de submatrices truncadas, no rango de matriz completa ni sensibilidad de activación real.

## Capacidades

- Generación de texto conversacional, heredada del modelo base SmolLM2-1.7B-Instruct (pipeline `text-generation`).
- Razonamiento y código: el autor declara explícitamente que estos fixtures no establecen un asistente de programación fiable ni inteligencia general preservada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; los informes nativos registran fallos de bucle, repetición y truncado por límite.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Visión y audio: no soportados (el pipeline declarado es únicamente text-generation).

## Casos de uso

- Investigación sobre compresión de modelos: el caso de uso principal y explícito es estudiar el efecto de la cuantización INT3 y QMR-300 sobre un transformer de 1,7B, comparando perplejidad nativa y tasas de fallo frente a la referencia BF16.
- Reproducción de experimentos de calibración: los informes incluidos (9 reportes, 48 salidas SCRIBE en bruto, recetas de campaña y procedencia de calibración) permiten replicar el pipeline con `qml campaign run reproduction/general-campaign.json`.
- Auditoría de artefactos: los hashes SHA-256 publicados y `SHA256SUMS.txt` permiten verificar integridad de los ficheros antes de cargarlos en el runtime nativo.
- Evaluación de formatos alternativos a GGUF: útil para quienes investigan contenedores de pesos propietarios y comparan bits por parámetro (16,00 bpp en BF16 frente a 3,25 y 3,00 bpp en los cuantizados).
- Despliegue en entornos con restricciones de memoria muy severas: el artefacto QMR-300 ocupa 642 MB, lo que permitiría, en principio, inferencia en GPU de gama media-baja, siempre que se use el runtime Q-Core y se acepte la degradación documentada.
- Docencia sobre cuantización post-entrenamiento: la publicación incluye diagnósticos por capa y comparativas de perplejidad que sirven como material didáctico sobre GPTQ y transformadas de Hadamard.

## Benchmarks y rendimiento

Los datos provienen de los informes nativos del autor, con una sola ejecución por representación y sin afirmación de superioridad estadística ni de velocidad. TITAN y CHIMERA son proxies heurísticos nativos; SCRIBE consta de 16 tareas y 63 comprobaciones literales, no de corrección semántica matemática ni ejecutable.

| Representación | Bytes | bpp | TITAN | CHIMERA | SCRIBE | Comprobaciones literales | Casos truncados | Bucles | Ratio PPL nativa |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 original (control) | 3.422.990.473 | 16,001111 | 6/12 | 5/12 | 6/16 | 50/63 | 0/40 | 0 | 1,000000 |
| INT3 General | 695.676.779 | 3,252011 | 7/12 | 2/12 | 2/16 | 37/63 | 6/40 | 5 | 1,710287 |
| QMR-300 General | 641.744.690 | 2,999900 | 6/12 | 4/12 | 2/16 | 38/63 | 2/40 | 2 | 2,181471 |

Lectura de los datos: la cuantización INT3 mantiene TITAN (7/12 frente a 6/12) pero hunde CHIMERA a 2/12 y SCRIBE a 2/16, con 6 casos truncados y 5 bucles. QMR-300 reduce el tamaño a 642 MB pero duplica la perplejidad relativa (2,18×) y también cae a 2/16 en SCRIBE. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; como referencia, el artefacto BF16 ocupa 3,42 GB en disco y el QMR-300 642 MB, por lo que el espacio de pesos en memoria sería del mismo orden más la caché KV en INT8 para 2.048 tokens.
- GPU recomendadas: el autor midió sobre una RTX 4070 Laptop con backend Vulkan y ejecución GPU-híbrida (parte del trabajo en host). No se documentan pruebas en A100, H100 ni otras GPUs de datacenter.
- Cabe en GPU de consumo: sí, en principio, dado el tamaño de los artefactos cuantizados; el autor confirma ejecución en una RTX 4070 Laptop, aunque con trabajo híbrido en CPU.
- Opciones de despliegue: exclusivamente el runtime nativo Q-Core de Quantum Morph Laboratory, distribuido vía GitHub Releases. No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: no disponibles como cifras agregadas; el autor indica que TTFT y tasas de decodificación extremo a extremo están en cada informe, pero no se publican en la model card.
- RAM del host: la reproducción completa requiere ejecutarse secuencialmente con diez workers y 6 GiB de RAM libre.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-1.7B-Instruct-QMF (este) | ~1,7B | 2.048 | QMF v1 propietario | Apache-2.0 (derivados) | HF + runtime Q-Core vía GitHub Releases |
| SmolLM2-1.7B-Instruct (original) | ~1,7B | 2.048 | Safetensors | Apache-2.0 | HF, cargable con Transformers |
| SmolLM2-1.7B-Instruct cuantizado en GGUF (Q4_K_M, Q8_0, etc.) | ~1,7B | 2.048 | GGUF | Apache-2.0 | HF, cargable con llama.cpp/Ollama |

La diferencia clave frente a las alternativas no está en parámetros ni contexto, sino en el formato y el ecosistema: el original y sus derivados GGUF son directamente utilizables con herramientas estándar, mientras que esta publicación exige el runtime propietario Q-Core. No se dispone de datos comparativos de rendimiento frente a las alternativas GGUF en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que los tres artefactos son representaciones experimentales de investigación y que no establecen un asistente de programación fiable ni inteligencia general preservada.
- No son cargables con Transformers, llama.cpp ni ninguna herramienta estándar; requieren el runtime Q-Core y una build con los arreglos de admisión de WAVE II.
- La release v0.11.0 original puede rechazar metadatos inocuos de SmolLM2; el autor recomienda consultar las notas de la release en lugar de borrar características del modelo.
- La cuantización degrada severamente las métricas nativas: SCRIBE cae de 6/16 a 2/16 en ambos derivados, con ratios de perplejidad de 1,71× (INT3) y 2,18× (QMR-300), y aparecen bucles y truncados por límite.
- La calibración se hizo con solo 6 documentos y 196 tokens, lo que limita la representatividad de la compresión.
- Los diagnósticos por capa son medidas de submatrices truncadas, no rango de matriz completa ni sensibilidad real de activación; los tensores rechazados o no medidos quedan etiquetados como tales.
- Una sola ejecución por representación: no hay afirmaciones estadísticas ni de superioridad de velocidad.
- No se establece equivalencia de reconstrucción determinista ni paridad con el modelo upstream en Transformers.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada; el modelo base SmolLM2 tiene sesgos conocidos propios de su dataset de entrenamiento, no documentados aquí.
- Idiomas soportados no documentados en esta ficha; el modelo base es principalmente inglés.
- Restricciones de licencia: Apache-2.0 para los derivados del modelo fuente; el software QML y los fixtures originales son MIT y se licencian por separado. La redistribución exige conservar los sidecars de licencia y atribución.
- El archivo Safetensors upstream no se sube al repositorio; la reproducción requiere obtener la fuente original fijada y verificar `source-provenance.json`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ShamelesAbyss/SmolLM2-1.7B-Instruct-QMF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Revisión fijada del modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct/tree/31b70e2e869a7173562077fd711b654946d38674
- Releases del runtime Quantum Morph Laboratory: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory/releases
- Repositorio Quantum Morph Laboratory: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory
