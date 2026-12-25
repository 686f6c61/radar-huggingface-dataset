# shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

SpectraMind Q Muse Glimmer 1.5 30B Uncensored GGUF es una adaptación mediante fine-tune del modelo AtomicChat/Muse-Glimmer-1.5-30B-Uncensored, publicada por el usuario shafire el 21 de diciembre de 2026. El modelo, de aproximadamente 30.000 millones de parámetros, se distribuye exclusivamente en formato GGUF cuantizado para su ejecución local con llama.cpp. La adaptación está orientada a preguntas de investigación en inglés: verificación de evidencia, interpretación de fuentes contradictorias, cálculo de probabilidades cuánticas y generación de respuestas breves en Python.

El autor publica cuatro cuantizaciones (Q2_K, Q3_K_M, Q4_K_M y Q5_K_M) e incluye un estudio evaluado sobre 200 ítems de respuesta corta que sirve de referencia para elegir el nivel de compresión. El peso más recomendado, Q5_K_M, con 20,72 GB en disco, obtuvo 143/200 respuestas correctas, mientras que Q4_K_M, con 17,93 GB, obtuvo 141/200. Se trata de una variante "uncensored"/abliterada, es decir, con los mecanismos de rechazo reducidos o eliminados, orientada a investigadores que la emplean en investigación abierta o evaluación de modelos.

Es relevante porque demuestra el flujo habitual del ecosistema abierto: un modelo base de terceros es adaptado mediante fine-tune y cuantizado para consumo local, con documentación de evaluación, sumas de verificación SHA-256 y distribución alternativa por BitTorrent. Forma parte de la familia de modelos Muse Glimmer 1.5 y está etiquetado como research-assistant y conversational.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no se especifica en la información proporcionada; el modelo base se distribuye como GGUF y probablemente sea un transformer decoder-only con licencia apache-2.0, pero no consta) |
| Parametros totales | No disponible de forma verificada; el nombre del modelo indica 30B y el recuento de parámetros está sin verificar |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M (GGUF, cuantización con imatrix) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Detalles de tamaño por archivo (GB decimales en disco según el autor):

| Cuantización | Tamaño | Resultado en el test de 200 ítems |
|---|---:|---:|
| Q2_K | 11,81 GB | No disponible |
| Q3_K_M | 14,73 GB | No disponible |
| Q4_K_M | 17,93 GB | 141/200 |
| Q5_K_M | 20,72 GB | 143/200 |

## Arquitectura y entrenamiento

No se ha proporcionado información específica sobre la arquitectura del modelo base: la model card no describe capas, mecanismos de atención ni bocadillo de entrenamiento del base. Solo consta que SpectraMind Q es un fine-tune del modelo AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF (revisión 726ee5fe760f14ab5cc2e28851e680cf5bdf96a9), según la metadato `base_model_relation: finetune` y la etiqueta `lora`. La model card menciona `lora`, `quantization`, `model-evaluation` y `gsm8k`/`arc-challenge` como tags, lo que sugiere que la adaptación se realizó con LoRA, aunque no se detalla el proceso de fusión de adaptadores, ni el volumen de tokens de entrenamiento, ni si hubo RLHF o DPO.

Los ejemplos de entrenamiento de la adaptación cubren, según el autor, la verificación de evidencia, la interpretación de fuentes en conflicto, el cálculo de probabilidades cuánticas y la escritura de respuestas breves en Python. Las cuatro cuantizaciones comparten el mismo peso entrenado (mismo update), lo que significa que las diferencias entre archivos son únicamente de precisión de la cuantización, no de entrenamiento. La model card incluye un estudio PDF revisado, un archivo `builds.json` con detalles de construcción, `training-result.json` y `local-checks.json` con respuestas de prueba locales; estos archivos contienen información adicional que no está transcrita en el texto disponible.

## Capacidades

- Generación de texto en inglés con plantilla de chat integrada en cada archivo GGUF.
- Respuestas conversacionales multi-turno orientadas a asistente de investigación.
- Verificación de evidencia y análisis de fuentes contradictorias (según el autor, es parte del conjunto de entrenamiento).
- Razonamiento matemático y cálculo de probabilidades cuánticas.
- Generación de código Python y respuestas breves en Python.
- Pero "uncensored"/abliterated: sin mecanismos de rechazo activos, lo que permite temas que otros modelos filtran.
- Capacidad de ejecución local con llama.cpp en modo texto.
- No se documentan en la información disponible capacidades de tool calling, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de investigación local: el modelo está afinado específicamente para responder preguntas de investigación en inglés, comprobar evidencias y manejar fuentes conflictivas, lo que lo hace adecuado para un cuaderno de laboratorio o un asistente de literatura en un equipo de investigación pequeño que prefiere no enviar datos a la nube.
- Cálculo y explicación de probabilidades cuánticas: con ejemplos de entrenamiento orientados a cuántica, sirve para resolver dudas docentes o comprobar cálculos exploratorios en un entorno aislado (sin afirmar exactitud; el usuario debe verificar).
- Generación de scripts Python breves: puede redactar funciones o fragmentos cortos de Python con explicación, integrándose en un editor o un cuaderno ejecutado en local.
- Evaluación de modelos abiertos: su condición de adaptación con métricas publicadas (143/200 y 141/200) lo hace útil como referencia para comparar cuantizaciones en documentos sobre robustez de modelos locales.
- Despliegue en estaciones de trabajo sin GPU dedicada: los archivos Q2_K y Q3_K_M (11,81 GB y 14,73 GB) permiten ejecutar el modelo con mezcla de CPU y GPU en máquinas con 16-24 GB de RAM, lo que facilita prototipos de investigación en portátiles.
- Distribución en entornos con conectividad limitada: la publicación incluye torrents y magnet URIs con web seed de Hugging Face, lo que facilita la replicación del modelo en laboratorios con acceso restringido a internet.
- Investigación sobre alineamiento y seguridad: al estar abliterated, puede usarse para estudios sobre comportamiento de modelos sin filtros, si bien requiere supervisión y evaluación ética.

## Benchmarks y rendimiento

Solo se dispone de una evaluación interna del autor sobre 200 ítems de respuesta corta, sin comparación con modelos de referencia. No se detallan los benchmarks MMLU, HumanEval, GSM8K ni ARC-Challenge, pese a las etiquetas `gsm8k` y `arc-challenge`.

| Cuantización | Tamaño (GB) | Aciertos en test de 200 ítems | Nota |
|---|---:|---:|---|
| Q2_K | 11,81 | No disponible | — |
| Q3_K_M | 14,73 | No disponible | — |
| Q4_K_M | 17,93 | 141/200 | 2 respuestas por debajo de Q5 |
| Q5_K_M | 20,72 | 143/200 | Mejor puntuación de los cuatro |

El propio autor indica que estos resultados son de su evaluación local (`local-checks.json`) y no de un harness externo como lm-evaluation-harness.

## Requisitos de hardware

- VRAM estimada (donde encaje: pesos + buffers de contexto + SO). El autor no publica cifras de VRAM; a partir del tamaño de los archivos:
  - Q2_K (11,81 GB): aproximadamente 12-14 GB en GPU si se carga entero, más el espacio de contexto; viable en RTX 4080/4090 de 16-24 GB.
  - Q3_K_M (14,73 GB): aproximadamente 15-17 GB; RTX 4090 de 24 GB o A6000.
  - Q4_K_M (17,93 GB): aproximadamente 18-20 GB; RTX 4090 de 24 GB o A100 40 GB.
  - Q5_K_M (20,72 GB): aproximadamente 21-23 GB; RTX 4090 de 24 GB con contexto moderado, A100 40 GB, H100.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para producción; RTX 4090 de 24 GB para uso local; GPU de 16 GB solo puede albergar Q2_K con contexto reducido.
- Cabe en GPU de consumo: sí, dependiendo del archivo; RTX 4090 (24 GB) puede ejecutar Q5_K_M con contexto moderado; RTX 4080 (16 GB) se limita a Q2_K o Q3_K_M con descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (el autor indica explícitamente usar una build con soporte para Muse Glimmer); la etiqueta `endpoints_compatible` sugiere compatibilidad con API de tipo OpenAI; no se mencionan vLLM, TGI ni Ollama, pero al ser GGUF es probable que Ollama y llama-cpp-python puedan cargarlo con soporte actualizado.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo ni latencia.

## Comparativa con modelos similares

No se dispone de benchmarks comparativos con otros modelos en la información proporcionada. A continuación se comparan características estructurales con alternativas razonables de su categoría (modelos GGUF de ~30B, cuantizados para inferencia local). Los datos de los competidores son los conocidos de sus respectivas fichas públicas y no provienen de esta búsqueda; se marcan como "no verificado en esta información".

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| SpectraMind Q Muse Glimmer 1.5 30B (este) | ~30B (sin verificar) | No disponible | Apache 2.0 | GGUF (Q2_K a Q5_K_M) | Hugging Face + BitTorrent |
| Modelo base AtomicChat/Muse-Glimmer-1.5-30B-Uncensored | 30B (según nombre) | No disponible | Apache 2.0 (según este repo) | GGUF | Hugging Face |
| Alternativas abiertas de ~30B cuantizadas (Llama 3.x 30B, Mistral Small 24B, Gemma 2 27B) | 24-34B | 32K-128K en muchas | Apache/Mistral/Google propietaria | GGUF, safetensors | Hugging Face, Ollama |

No se puede comparar rendimiento en MMLU, HumanEval o GSM8K porque esta ficha no publica resultados de aquellos modelos en la información disponible. Cualquier comparación numérica sería inventada.

## Limitaciones y advertencias

- La condición "uncensored"/abliterated implica ausencia o reducción severa de filtros de seguridad; el modelo puede producir contenido dañino, ofensivo o ilegal. Cualquier despliegue en producción requiere moderación externa o un modelo adicional de filtrado.
- Riesgo de alucinación: no se han publicado medidas de calibración ni de tasa de alucinación; en tareas de investigación, cualquier afirmación debe verificarse con fuentes primarias.
- Soporte de idioma limitado al inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar flujos que requieran ventanas largas.
- Licencia Apache 2.0 en este repo, pero conviene revisar la licencia del modelo base (atomic-chat) y los documentos `LICENSE`, `NOTICE.txt` y `USAGE_POLICY.md` antes de uso comercial. El autor indica explícitamente que hay que consultar la política de uso.
- El recuento de parámetros no está verificado (la ficha oficial advierte que no debe inferirse el tamaño de pesos ni la VRAM a partir de él).
- El test de 200 ítems es una evaluación interna del autor, sin harness público; la comparativa entre cuantizaciones es orientativa.
- Los cuantizados Q2_K pueden degradar notablemente la coherencia; el autor recomienda Q4_K_M o Q5_K_M.
- La variedad de versiones de llama.cpp con soporte Muse Glimmer es necesaria: build sin soporte no cargará el archivo.
- Uso responsable: al tratarse de un modelo abliterated, su uso en entornos abiertos puede infringir las políticas de contenido de los sitios donde se despliegue (APIs, foros, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF/tree/726ee5fe760f14ab5cc2e28851e680cf5bdf96a9
- Estudio PDF: https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-Uncensored-GGUF/blob/main/SpectraMind-Q-Muse-Glimmer-Uncensored-GGUF-study.pdf
- Zenodo: https://doi.org/10.5281/zenodo.25502516
- GitHub (paper): https://github.com/ResearchForumOnline/research/tree/main/papers/spectramind-q-uncensored-gguf-2.0/
- Academia.edu: https://www.academia.edu/184518833
- Sumas SHA-256: https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-Uncensored-GGUF/blob/main/SHA256SUMS
- Releases de llama.cpp con soporte Muse Glimmer: https://github.com/ggml-org/llama.cpp/releases
- Academic Torrents (Q4_K_M): https://academictorrents.com/details/5889136108e63b720141e202c1be4827edb0e6d0
- Academic Torrents (Q5_K_M): https://academictorrents.com/details/0cfe6c370247424bc16dbf133d31b479ecbf8022
