# theideaisthere/Qwen4-35B-A3B-Unbound-v1.0-MLX-Serve-iQ4

## Resumen

Qwen4-35B-A3B-Unbound-v1.0-MLX-Serve-iQ4 es un empaquetado cuantizado a 4 bits del modelo nokeepai/Qwen4-35B-A3B-Unbound, un derivado descensurado (uncensored) del Qwen/Qwen4-35B-A3B original. Lo publica el usuario theideaisthere en Hugging Face y está pensado para su uso con la librería mlx-serve sobre hardware Apple Silicon. No es un modelo nuevo: es una conversión de pesos a formato MLX con calibración imatrix, orientada a reducir el espacio en disco y la memoria necesaria para inferencia en Macs.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (de ahí el sufijo A3B), lo que lo sitúa en la gama de modelos dispersos eficientes. Incorpora componentes poco habituales como sparse-attention, ngram-embedding, hyper-connections, un índice QSA y una cabeza MTP (multi-token prediction) para decodificación especulativa. La variante Unbound aplica una edición de base de rango 3 más una cadena de once adaptadores sobre el modelo original, con el objetivo declarado de eliminar restricciones de alineación.

La relevancia de este pack concreto es práctica: ofrece un modelo de 35B en un formato que ocupa 45,99 GB en disco y requiere 22,95 GB de memoria al cargar, con decodificación especulativa funcional y un rendimiento medido de 121,8 tok/s en un Apple M5 Max. Está licenciado bajo Apache 2.0 y soporta entrada de imagen y texto (image-text-to-text).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con sparse-attention, ngram-embedding, hyper-connections, indice QSA y cabeza MTP |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit con 505 overrides a 8-bit (grupo 64, affine); sidecar ngram a 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) + ngram_table.bin |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atención dispersa (sparse-attention), hiper-conexiones (hyper-connections) y un índice QSA. Incluye además un mecanismo de ngram-embedding y una cabeza MTP de 31 tensores que habilita decodificación especulativa. La variante Unbound se construye sobre el checkpoint BF16 original (1.466 tensores) mediante una edición de base de rango 3 más una cadena de once adaptadores de post-entrenamiento, presumiblemente con DPO, dado que el autor indica que los adaptadores DPO recaen sobre los expertos enrutados. El resultado son 113,65 GB en 33 shards.

La conversión a este pack iQ4 utiliza calibración imatrix con 725 entradas y 353.186 tokens, recogidos sobre el checkpoint BF16 de Blackfrost-AI/Cyber-Frost-35B. La política de cuantización es idéntica a la del pack Dark-Frost iQ4: mismos 505 overrides a 8 bits (164 en hyper-connections, 150 en proyecciones GDN linear_attn, 123 en el experto compartido, 44 en atención completa, 11 en el índice QSA y 13 en PLE, lm_head, embed_tokens y MTP). El análisis del autor muestra que el 23,0% de los tensores difieren respecto a Dark-Frost, con los 80 expertos enrutados modificados al completo, mientras que hyper-connections, índice QSA y MTP permanecen intactos (0 diferencias en 374 tensores), lo que permite reutilizar la calibración y mantener la tasa de aceptación de la decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento (thinking) configurable mediante el parámetro reasoning.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con un fichero de visión de 0,89 GB.
- Generación de código y matemáticas (capacidad declarada por el ecosistema Qwen, aunque no se detallan resultados específicos en la información disponible).
- Decodificación especulativa mediante cabeza MTP, con ratio medido de 2,45 y 7,11 tokens por paso.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles.
- Variante descensurada (uncensored): el modelo base aplica una ablación direccional para reducir rechazos.

## Casos de uso

- Asistente conversacional local en Mac: el pack está diseñado para mlx-serve y requiere 22,95 GB de memoria, por lo que puede ejecutarse en un Apple Silicon de 32 GB o superior, ofreciendo un asistente privado sin conexión.
- Generación de código en estación de trabajo: con 121,8 tok/s de decodificación y 2.947,7 tok/s de prefill, es adecuado para autocompletado y generación de fragmentos de código en un entorno de desarrollo local sobre macOS.
- Análisis de imágenes y documentos: al soportar image-text-to-text, puede emplearse para describir capturas, extraer información de diagramas o responder preguntas sobre imágenes en flujos de trabajo personales.
- Agentes autónomos de múltiples pasos: los 75/88 en tareas agénticas y el 99% de conformidad lo hacen viable para pipelines de agentes con llamadas a herramientas, aunque el soporte de tool calling no está confirmado explícitamente.
- Prototipado de investigación sin censura: la naturaleza uncensored del modelo base permite estudiar comportamientos sin rechazos en entornos controlados de investigación sobre alineación y seguridad.
- Inferencia de alto rendimiento en Apple Silicon: con el TTFT más bajo de los cuatro packs comparados (142 ms), es apto para aplicaciones interactivas que requieran baja latencia en Mac.
- Evaluación comparativa de cuantizaciones: al compartir receta de cuantización con el pack Dark-Frost iQ4, sirve como referencia para estudiar el impacto de los pesos en la calidad final.

## Benchmarks y rendimiento

Resultados medidos con llmprobe 0.6.18 sobre mlx-serve 26.12.2 en un Apple M5 Max de 128 GB, muestreo greedy, el 8 de diciembre de 2026:

| Metrica | Resultado |
|---|---|
| Agéntico (88 tareas) | 75/88 (85,2%) |
| Conformidad | 99% |
| Capacidad | 36/37 |
| Fidelidad | 100% (36/36) |
| Decodificación (mediana) | 121,8 tok/s |
| Prefill | 2.947,7 tok/s |
| TTFT | 142 ms |
| Especulativo (ratio) | 2,45 |
| Especulativo (tok/paso) | 7,11 |
| tok/s predecibles / novedosos | 268,8 / 109,6 |
| Tiempo total | 18,3 min (1.929.701 entrada / 76.783 salida) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria al cargar: 22,95 GB (los 23,04 GB del sidecar ngram_table.bin se mapean en memoria, no residen).
- Espacio en disco: 45,99 GB (22,06 GB de shards del tronco, 0,89 GB de visión, 23,04 GB de sidecar).
- Hardware de referencia: Apple M5 Max con 128 GB, donde se obtuvieron las métricas anteriores.
- Cabe en equipos Apple Silicon con 32 GB o más de memoria unificada; no está pensado para GPUs NVIDIA ni para CUDA.
- Despliegue: mlx-serve (comando `mlx-serve --model ... --serve`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 142 ms, 121,8 tok/s de decodificación y 2.947,7 tok/s de prefill en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento agéntico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (Unbound iQ4) | 35B totales / 3B activos | no disponible | 75/88 (85,2%) | Apache 2.0 | Hugging Face, mlx-serve |
| Dark-Frost iQ4 | 35B totales / 3B activos | no disponible | 77/88 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (stock) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face |

La comparación con Dark-Frost iQ4 es la más directa: comparten receta de cuantización (mismos 505 overrides, mismo imatrix, mismo alloc file), por lo que la diferencia de dos tareas sobre 23 tareas discriminantes se considera un empate, con este pack más rápido en decodificación y TTFT.

## Limitaciones y advertencias

- Modelo descensurado: la ablación direccional y los adaptadores reducen los rechazos, lo que aumenta el riesgo de generar contenido inapropiado, sesgado o dañino sin filtros.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad factual más allá del 100% de fidelidad en el probe interno.
- Idiomas soportados no documentados; el rendimiento fuera del inglés y el chino (idiomas habituales de la familia Qwen) es incierto.
- Longitud de contexto no disponible en la información proporcionada.
- Soporte de tool calling no confirmado explícitamente.
- Exclusivo para Apple Silicon vía mlx-serve; no hay soporte documentado para CUDA, ROCm ni otras plataformas.
- El sidecar ngram_table.bin de 23,04 GB debe estar presente para el funcionamiento completo; su ausencia puede degradar el rendimiento.
- Aunque la licencia es Apache 2.0, el modelo base incorpora una cadena de adaptadores cuyo origen y condiciones conviene verificar antes de uso comercial.
- Fecha de creación y actualización en 2026; el ecosistema mlx-serve puede evolucionar y romper compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/theideaisthere/Qwen4-35B-A3B-Unbound-v1.0-MLX-Serve-iQ4
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de calibración: Blackfrost-AI/Cyber-Frost-35B (referenciado en la model card, sin URL directa disponible)
- Licencia: LICENSE (incluida en el repositorio)
