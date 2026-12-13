# SZLHOLDINGS/TinyKhipu-Nano

## Resumen

TinyKhipu-Nano es un artefacto sintético publicado por SZL Holdings (Stephen P. Lutar Jr.) en Hugging Face bajo licencia Apache-2.0. No es un modelo de lenguaje en el sentido convencional: se trata de un archivo NumPy (`.npz`) de 3.568 bytes que contiene un conjunto de pesos mínimos para una tarea de clasificación binaria muy acotada, decidir entre las etiquetas NAVIGATE o ABSTAIN a partir de embeddings de tokens y "handles" (identificadores candidatos). El autor lo describe explícitamente como un *test fixture* (fixture de pruebas), no como un modelo de producción.

La arquitectura declarada es extremadamente pequeña: una matriz de embeddings de 24 tokens por 12 dimensiones (`E`, shape `[24, 12]`), una cabeza lineal de dos clases (`W`, shape `[2, 12]`, más sesgo `b` de shape `[2]`) y un vector de puntuación de handles (`Wc`, shape `[12]`). El forward pass no se incluye en el repositorio: vive en el paquete canónico `szl_khipu` del autor. No hay `config.json` ni loader empaquetado para el Hub.

Su relevancia es, por tanto, metodológica más que funcional: sirve como ejemplo de publicación de artefactos con trazabilidad declarada (recibos de entrenamiento, hashes SHA-256, etiquetas de honestidad) y como banco de pruebas para el esquema NAVIGATE|ABSTAIN antes de gastar recursos en GPU. Cualquier evaluación de capacidades generativas, razonamiento o código queda fuera del alcance de este artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embedding de tokens (24 tokens × 12 dimensiones) con cabeza lineal de dos clases y cabeza de puntuación de handles; no es un transformer |
| Parametros totales | 288 en `E` + 24 en `W` + 2 en `b` + 12 en `Wc` = 326 valores `float64` (según shapes reportados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el vocabulario reportado es de 24 tokens) |
| Tipos de cuantizacion | No disponible; los pesos se reportan como `float64` en un archivo `.npz` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | NumPy `.npz` (`tiny_khipu.npz`, 3.568 bytes reportados); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto no es un modelo de lenguaje. Según la model card, consiste en un *mean pooling* de embeddings de tokens seguido de una cabeza lineal de clasificación binaria (NAVIGATE vs. ABSTAIN) y una puntuación adicional de handles. Los arrays reportados son `E [24, 12]`, `W [2, 12]`, `b [2]` y `Wc [12]`, todos en `float64`. El forward pass no se distribuye con los pesos: reside en el paquete `szl_khipu` del autor, y el repositorio del Hub no incluye `config.json` ni loader empaquetado.

El entrenamiento se documenta mediante un `TRAINING_RECEIPT.json` (semilla `20260721`, 280 pasos) que el propio autor etiqueta como **REPORTED** y **SYNTHETIC**. El recibo es no firmado y el autor advierte que no establece generalización, garantía de rechazo ni preparación para producción. No se especifican número de tokens de entrenamiento, composición del dataset, ni uso de RLHF/DPO. La model card menciona además un marco denominado "Doctrine v11" con 749 declaraciones, 14 axiomas y 163 *sorries*, sin que se detalle su relación técnica con los pesos.

## Capacidades

- Clasificación binaria sintética entre las etiquetas NAVIGATE y ABSTAIN a partir de embeddings de tokens y handles.
- Puntuación de handles candidatos mediante el vector `Wc`.
- ABSTAIN se declara como clase por defecto, no como filtro posterior.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- No se documenta modo *thinking* ni ninguna capacidad especial más allá de la clasificación descrita.

## Casos de uso

- Pruebas unitarias del esquema NAVIGATE|ABSTAIN: el artefacto permite validar contratos de entrada/salida (embeddings y handles → etiqueta) antes de invertir en cómputo GPU, tal como declara el autor en su uso previsto.
- Verificación de pipelines de carga NumPy: sirve para comprobar que un loader lee correctamente arrays `float64` con `allow_pickle=False` y detecta formas y tipos esperados.
- Validación de integración con el paquete `szl_khipu`: permite comprobar que el forward pass canónico consume el archivo `.npz` con la revisión correcta.
- Pruebas de reproducibilidad y trazabilidad: el recibo de entrenamiento y el hash SHA-256 reportado permiten ensayar flujos de verificación de artefactos (aunque el hash no está firmado).
- Docencia y demostración de publicación responsable: la model card incluye etiquetas de honestidad (SYNTHETIC, REPORTED, UNAVAILABLE) que ilustran cómo declarar limitaciones en un artefacto de ejemplo.
- Integración en CI como fixture de regresión: al ser un archivo de 3.568 bytes, puede incluirse en suites de test sin coste de almacenamiento ni de inferencia significativos.

## Benchmarks y rendimiento

Los únicos datos disponibles son los del recibo sintético reportado por el autor, no verificados de forma independiente:

| Metrica | Valor reportado | Etiqueta |
|---|---|---|
| plan_valid | 1.00 | SYNTHETIC / REPORTED |
| abstain | 1.00 | SYNTHETIC / REPORTED |
| hallucinated | 0 | SYNTHETIC / REPORTED |

El autor indica explícitamente que estos valores no constituyen una garantía de fiabilidad ni una evaluación de modelos hermanos, y que el número de muestras, la identidad del split y la generalización no están establecidos de forma independiente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el archivo pesa 3.568 bytes y los arrays suman 326 valores `float64`.
- GPU recomendadas: no se requiere GPU; cualquier CPU puede ejecutar el forward pass del paquete `szl_khipu`.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: carga directa con `numpy.load(..., allow_pickle=False)` y el paquete `szl_khipu`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; por el tamaño del artefacto, el coste computacional del forward pass es despreciable.

## Comparativa con modelos similares

No disponible. TinyKhipu-Nano no es comparable con modelos de lenguaje: no comparte categoría (clasificador binario sintético de 326 valores frente a transformers de miles de millones de parámetros). El autor menciona explícitamente que este fixture es distinto del "Atelier four-feature MLP" y del "Khipu 1.5B", pero no proporciona especificaciones de esos otros artefactos en esta model card.

## Limitaciones y advertencias

- No es un modelo de producción: el autor lo etiqueta como SOFTWARE / REFERENCE / TEST FIXTURE.
- El forward pass no se incluye en el repositorio; depende del paquete externo `szl_khipu` y de vincular la revisión exacta del archivo.
- El recibo de entrenamiento es no firmado; un digest sin firma no autentica autoría ni medición.
- Los resultados reportados (plan_valid=1.0, abstain=1.0, hallucinated=0) son sintéticos y no establecen generalización.
- Vocabulario de 24 tokens y embeddings de 12 dimensiones: no apto para texto real.
- Sin `config.json` ni loader empaquetado para el Hub; la integración requiere código externo.
- La model card advierte que las afirmaciones sobre energía en julios están UNAVAILABLE salvo que un medidor firmado indique MEASURED, y que "GGUF como objeto firmado" es FALSE.
- La afirmación de unicidad de Λ se declara como conjetura abierta (Conjecture 1 OPEN), no como teorema.
- Licencia Apache-2.0 permite uso comercial del artefacto, pero su naturaleza de fixture sintético hace que cualquier uso en producción carezca de sentido técnico.
- Riesgo de alucinación: no aplica en el sentido generativo; el artefacto no genera texto.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/TinyKhipu-Nano
- Snapshot inmutable de la model card revisada: https://huggingface.co/SZLHOLDINGS/TinyKhipu-Nano/blob/d890010f874ecafd3f2f1ef4066d84b810ba775e/README.md
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/TinyKhipu-Nano/blob/d890010f874ecafd3f2f1ef4066d84b810ba775e/TRAINING_RECEIPT.json
- Fuente canónica (repositorio): https://github.com/szl-holdings/szl-khipu
- README canónico del artefacto: https://github.com/szl-holdings/szl-khipu/blob/e53e3d24b22e356eb986c373aee27b3b3e7947ec/hf/TinyKhipu-Nano/README.md
- README revisado (evidencia): https://github.com/szl-holdings/szl-khipu/blob/8d06c9333b636a86a27d88feb49097906833af30/hf/TinyKhipu-Nano/README.md
- Demo Command Lab: https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Perfil del autor en Hugging Face: https://huggingface.co/SZLHOLDINGS
- ORCID del autor: https://orcid.org/0009-0001-0110-4173
