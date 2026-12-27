# Tarkan61/Kimi-K2.5-TR-SHARC

## Resumen

Kimi-K2.5-TR-SHARC es un checkpoint cuantizado del modelo moonshotai/Kimi-K2.5 publicado por el usuario Tarkan61 en Hugging Face. Se trata de una compresión en streaming de las 61 capas del modelo original con un esquema propietario denominado SHARC-OMEGA v3 combinado con SHARC-TMAC, que incluye transformada de Hadamard bilateral, cuantización vectorial 4D a 2,00 bits con tabla LUT coalescida y escalas de doble cuantización FP8-E4M3. El resultado reduce el peso del modelo desde aproximadamente 2.060 GB en BF16 (o ~595 GB en la versión INT4 de Moonshot) hasta unos 271,2 GB.

El modelo base es un MoE de 1,03 billones de parámetros con 384 expertos por capa, orientado a razonamiento y generación de texto y código. La motivación declarada de esta variante es doble: por un lado, hacer viable la inferencia de un modelo de este tamaño en hardware más modesto; por otro, aplicar una preparación específica para turco mediante una máscara de tokens no latinos (TR-VocabSurg) que indexa 75.210 de 163.584 tokens para una eventual cirugía de vocabulario, sin modificar el archivo `tiktoken.model`. El repo fue creado el 25 de diciembre de 2026 y acumula 204 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base: moonshotai/Kimi-K2.5), 61 capas, 384 expertos por capa |
| Parametros totales | 1,03 T (~1.030.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | SHARC-OMEGA v3 + SHARC-TMAC: Hadamard bilateral, VQ 4D a 2,00 bits, escalas FP8-E4M3; capas 0 y 60 en precision original |
| Idiomas soportados | no disponibles en la model card (etiqueta `turkish` y preparacion TR-VocabSurg) |
| Licencia | other (derivada de moonshotai/Kimi-K2.5; se conserva LICENSE original) |
| Formato de pesos | safetensors (61 archivos `sharc_layer_XX.safetensors`, mas `sharc_embed_norm_lmhead.safetensors`, `sharc_vision_and_projector.safetensors` y `sharc_4dvq_codebook.safetensors`) |

## Arquitectura y entrenamiento

El checkpoint conserva la arquitectura MoE del modelo Kimi-K2.5: 61 capas transformer con 384 expertos por capa, más una torre de visión y proyector (0,88 GB). La compresión SHARC-OMEGA v3 aplica una transformada de Hadamard bilateral seguida de cuantización vectorial 4D a 2,00 bits mediante una tabla LUT coalescida (codebook de 256 × 4D en FP32) y escalas de doble cuantización FP8-E4M3. Las proyecciones de expertos de las capas 1 a 59 se comprimen a ~4,34 GiB por capa, frente a 9,13 GiB en INT4 y ~34 GiB en BF16. La capa 0 (densa) y la capa 60 (frontera de salida) se mantienen en precisión original por estabilidad. Se preserva el 100 % de los expertos: no se elimina ninguno.

No hay información en la model card sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), ni sobre si esta variante incluye fine-tuning adicional. La única adaptación específica es la máscara TR-VocabSurg (`tr_vocabsurg_keep_ids.safetensors` y `tr_vocabsurg_report.json`), que indexa 75.210 de los 163.584 tokens no latinos de escritura extranjera (45,98 %) como material preparatorio para una cirugía de vocabulario en turco, manteniendo el tokenizador original intacto. El repo tiene 293,1 GB, algo mayor que los ~271,2 GB del modelo por los ficheros auxiliares.

## Capacidades

- Generación de texto y razonamiento en el tamaño de un modelo de 1,03 T parámetros, heredados de Kimi-K2.5.
- Capacidades de visión: el repo incluye `sharc_vision_and_projector.safetensors`, por lo que se conserva el componente de imagen del modelo base.
- Preparación para turco: máscara de tokens no latinos indexada para cirugía de vocabulario turca; el tokenizador `tiktoken.model` no se modifica.
- Las capacidades de tool calling, function calling, agentes, modo thinking o multilingüismo del modelo base no están documentadas en la información disponible de esta ficha.
- La compatibilidad con el código de inferencia estándar de Kimi-K2.5 depende de los módulos de `custom_code` incluidos en el repo; no se detalla en la model card.

## Casos de uso

- Despliegue de un MoE de 1,03 T en infraestructura de 256-320 GB de VRAM total: la reducción de ~2.060 GB a ~271 GB permite, con sharding en varias GPU, ejecutar un modelo de frontera donde antes se requería un clúster mucho mayor.
- Evaluación de cuantización extrema a 2 bits en investigación: el checkpoint incluye codebook, escalas y ficheros de máscara, lo que permite estudiar el efecto de SHARC-TMAC sobre perplejidad y calidad frente a BF16 e INT4.
- Fine-tuning o adaptación al turco: la máscara TR-VocabSurg está diseñada para aplicar una cirugía de vocabulario y eliminar tokens no latinos irrelevantes para turco, reduciendo la matriz de embeddings y la cabeza LM.
- Procesamiento de documentos con imágenes: el proyector de visión conservado permite reutilizar el pipeline multimodal de Kimi-K2.5 (OCR, descripción de capturas, extracción de datos de PDF escaneado) si el código de inferencia está disponible.
- Servir el modelo con llama.cpp o vLLM en formatos cuantizados adicionales: al estar en safetensors por capas, se puede particionar la descarga y convertir a otros formatos para consumo.
- Investigación sobre latencia de decodificación en MoE grandes: comparar rendimiento del checkpoint cuantizado frente al original requiere benchmarking que el repo no incluye, pero el propio checkpoint sirve como punto de partida del estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~271,2 GB solo de pesos; con KV cache y overhead de runtime, entre ~300 y ~350 GB repartidos entre varias GPU.
- GPUs recomendadas: clúster de 4× H100 80 GB (320 GB) o 8× A100 80 GB (640 GB) para inferencia cómoda; en el límite, 4× A100 80 GB con cuantización adicional.
- No cabe en GPU de consumo: ni una RTX 4090 (24 GB) ni una workstation con varias 4090 (4× 24 GB = 96 GB) se acercan a los ~271 GB. Solo es viable con almacenamiento NVMe y offload masivo de capas, a costa de latencia muy alta.
- Opciones de despliegue: el formado safetensors con `custom_code` y codebook SHARC no es directamente compatible con llama.cpp, Ollama o TGI estándar; requiere implementación específica del esquema SHARC-OMEGA v3 o conversión previa. vLLM solo sería viable tras conversión a un formato que soporte.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K2.5-TR-SHARC | 1,03 T MoE, 384 expertos/capa | no disponible | safetensors, ~271,2 GB | other (base: moonshotai/Kimi-K2.5) | Hugging Face (Tarkan61) |
| moonshotai/Kimi-K2.5 (BF16) | 1,03 T MoE | no disponible | safetensors, ~2.060 GB | license de Moonshot | Hugging Face (moonshotai) |
| Kimi-K2.5 INT4 de Moonshot | 1,03 T MoE | no disponible | safetensors, ~595 GB | license de Moonshot | Hugging Face (moonshotai) |

No se dispone de modelos comparables de la misma familia con la misma técnica de cuantización SHARC.

## Limitaciones y advertencias

- Cuantización a 2,00 bits: la pérdida de calidad frente a BF16 no está documentada con benchmarks; se recomienda evaluar el checkpoint en las tareas objetivo antes de producción.
- Esquema propietario `custom_code`: sin el código SHARC-OMEGA/TMAC (incluido en el repo o externo), los pesos no son legibles por librerías estándar (transformers, vLLM, llama.cpp).
- No hay información sobre el uso comercial permitido: la licencia es "other" derivada de moonshotai/Kimi-K2.5 y se remite al LICENSE original; conviene revisarlo antes de uso comercial.
- Capacidades y contexto del modelo base no detalladas en esta ficha; no se puede asumir el contexto máximo de Kimi-K2.5 sin verificar la model card original.
- La terminología de "turkish" en las etiquetas y la preparación TR-VocabSurg no implican que el modelo haya sido entrenado en turco ni que su calidad en turco esté verificada; la máscara es preparatoria y opcional.
- El repo pesa 293,1 GB; descargarlo requiere almacenamiento y ancho de banda considerables.
- Riesgo de alucinación y sesgos: no evaluados; el checkpoint no aporta análisis específico.
- El autor no tiene tracción verificable (0 likes, 204 descargas); se recomienda revisar el código y los pesos antes de confiar en reproducción.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/Tarkan61/Kimi-K2.5-TR-SHARC
- Perfil del autor: https://huggingface.co/Tarkan61
- Catálogo de modelos del autor: https://huggingface.co/Tarkan61/models
- Modelo base: https://huggingface.co/moonshotai/Kimi-K2.5
