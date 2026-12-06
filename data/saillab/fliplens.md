# saillab/FlipLens

## Resumen

FlipLens es una sonda de investigación de 14,1 millones de parámetros para radiografía de tórax, construida sobre el codificador congelado `google/medsiglip-448` y un decodificador compacto Gemma-3 de 6 capas y 384 dimensiones. Lo desarrolla el grupo saillab y no es un modelo clínico: es un instrumento controlado para aislar el origen causal, el mecanismo de lectura y los fallos de evaluación de los modelos visión-lenguaje médicos, en particular el fenómeno que los autores denominan Paraphrase Sensitivity Failure (PSF), es decir, la inversión de la respuesta binaria ante reformulaciones semánticamente equivalentes de la misma pregunta.

La relevancia del modelo es metodológica. Entrena con 86.288 preguntas binarias equilibradas por hallazgo (50/50 sí/no) sobre NIH ChestX-ray14 y PadChest-GR, y evalúa en zero-shot sobre MIMIC-CXR y VinDr-CXR, hospitales no vistos. Al equilibrar cada hallazgo, cualquier estrategia que ignore la imagen queda anclada en 0,500 de exactitud, lo que permite medir de forma limpia cuánta señal visual usa realmente el sistema y cómo cambia el comportamiento al variar solo la distribución de frases de entrenamiento.

La versión 2.1 conserva los pesos de v1.0/v2.0 (logits idénticos bit a bit) y añade un detector de inversión en una sola pasada, utilidades de parcheado de subespacios causales, auditoría de transferencia RoPE desde MedGemma-4B y una suite adversarial retenida de 24 plantillas. Su licencia es la de Google Health AI Developer Foundations y su ámbito es exclusivamente de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder congelado (MedSigLIP-448 a 896x896) + decodificador Gemma-3 de 6 capas y 384 de ancho; 256 tokens de parche agrupados + 1 token de resumen global |
| Parametros totales | 14.078.592 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 256 tokens visuales + 1 token global; preguntas codificadas por lotes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tokenizador SentencePiece podado a 141 piezas de vocabulario del corpus) |
| Licencia | health-ai-developer-foundations (other) |
| Formato de pesos | safetensors, con código de modelado propio (`custom_code`, `modeling_babymedgemma.py`) |

## Arquitectura y entrenamiento

El modelo combina un codificador visual MedSigLIP-448 congelado, ejecutado a resolución 896x896, que produce 256 tokens de parche agrupados más un token de resumen global. Estos se inyectan en un decodificador Gemma-3 compacto de 6 capas y 384 dimensiones de ancho. Las respuestas binarias `yes`/`no` se leen directamente de la cabeza de lenguaje Gemma-3 atada, restringida al vocabulario podado de 141 piezas. La decodificación es determinista y de una sola pasada: la función `predict_with_margin` devuelve la respuesta binaria, el margen con signo (diferencia de logits entre `yes` y `no`), su valor absoluto y la entropía predictiva binaria monótona equivalente.

El entrenamiento usa 86.288 preguntas binarias equilibradas por hallazgo sobre 14 hallazgos torácicos, extraídas de NIH ChestX-ray14 y PadChest-GR. Se entrenan tres regímenes de fraseo con 8 semillas cada uno: aumentado (todas las paráfrasis), canónico (una frase fija) y adversarial (atajo de registro). La suite de evaluación retiene estrictamente 24 plantillas que nunca aparecen en entrenamiento en ningún régimen, lo que permite medir la transferencia fuera de distribución. La descomposición desde cero incluye variantes de profundidad y anchura (3x544, 12x272) y una ablación sin RoPE (NoPE), que reduce a la mitad las inversiones del régimen canónico (37,2% ± 3,8%). La v2.1 añade una auditoría de transferencia RoPE desde MedGemma-4B preentrenado y un parcheado de subespacios SVD entre clústeres disjuntos.

## Capacidades

- Respuesta binaria de presencia de 14 hallazgos torácicos a partir de radiografía de tórax y una pregunta en lenguaje natural.
- Detección de inversión de paráfrasis en una sola pasada: margen con signo, magnitud y entropía predictiva binaria.
- Captura de activaciones reales pre-RMSNorm de los bloques del decodificador (`capture_pre_norm_layers`), evitando el desajuste de escala del `last_hidden_state` post-RMSNorm de Gemma-3.
- Parcheado de subespacios residuales de rango r o 1D en la dirección `w_yes - w_no` (`patch_layer_subspace`, `readout_direction`).
- Codificación por lotes de preguntas (`encode_questions`).
- Auditoría de desplazamiento puro de ángulos rotatorios (`audit_rope_shift`) conservando las máscaras causal y deslizante.
- No soporta tool calling, agentes, visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en interpretabilidad mecanicista: el modelo expone las activaciones pre-RMSNorm de cada capa y permite parchear subespacios para localizar dónde se origina la decisión binaria, algo imposible en un VLM médico de gran tamaño.
- Medición de robustez ante paráfrasis en pipelines de evaluación: sirve como banco controlado para cuantificar la tasa de inversión entre plantillas canónicas, aumentadas y adversariales antes de desplegar un VLM médico real.
- Auditoría de transferencia de codificaciones posicionales: las utilidades de RoPE permiten estudiar si un modelo preentrenado grande (MedGemma-4B) inocula representaciones posicionales útiles a un decodificador pequeño, con máscaras intactas.
- Detección de atajos de registro: el régimen adversarial (88,4% de inversión) demuestra cómo un modelo puede aprender la forma de la pregunta en lugar del contenido visual; útil para diseñar conjuntos de validación que detecten este fallo.
- Estudio de cambio de prevalencia clínica: las auditorías de prevalencia permiten medir cómo se desplaza el umbral de decisión al cambiar la distribución de hallazgos entre hospitales.
- Validación de conjuntos de datos de radiografía: el suelo de ablación visual (0,500 exacto) proporciona una referencia fiable para verificar que un benchmark exige realmente uso de la imagen.
- Docencia y reproducibilidad: el paquete de paper y la suite de evaluación permiten reproducir los resultados S1-S9 con 8 semillas en hardware modesto.

## Benchmarks y rendimiento

| Cohorte de evaluacion | n | Exactitud publicada | Exactitud 8 semillas | AUROC publicada | AUROC 8 semillas | Inversion por cluster (%) |
|---|---:|---:|---:|---:|---:|---:|
| En distribucion (imagenes retenidas) | 15.112 | 0,748 | 0,751 ± 0,003 | 0,827 | 0,829 ± 0,002 | 4,8 ± 1,2 |
| MIMIC-CXR (hospital no visto) | 450 | 0,671 | 0,670 ± 0,014 | 0,743 | 0,738 ± 0,004 | 4,3 ± 1,6 |
| VinDr-CXR (hospital no visto) | 5.478 | 0,686 | 0,674 ± 0,015 | 0,756 | 0,749 ± 0,017 | 6,4 ± 2,0 |
| VinDr-CXR (sin engrosamiento pleural) | 5.224 | 0,700 | 0,688 ± 0,016 | 0,769 | 0,763 ± 0,017 | 6,2 ± 1,9 |
| Suelo de ablacion visual (todos los splits) | -- | 0,500 | 0,500 ± 0,000 | 0,500 | 0,500 ± 0,000 | -- |

| Regimen de entrenamiento | Inversion 48 plantillas (%) | 24 no vistas (Val, %) | 24 no vistas (MIMIC, %) | 24 no vistas (VinDr, %) | Exactitud (%) | Dispersion |
|---|---:|---:|---:|---:|---:|---:|
| Aumentado | 4,8 ± 1,2 | 25,7 ± 3,7 | 23,9 ± 5,9 | 27,0 ± 5,0 | 75,3 ± 0,4 | 0,023 ± 0,004 |
| Canonico | 67,1 ± 11,5 | 66,8 ± 5,0 | 73,1 ± 6,4 | 80,9 ± 7,8 | 66,8 ± 1,9 | 0,498 ± 0,146 |
| Adversarial | 88,4 ± 1,6 | 88,4 ± 4,9 | 89,0 ± 7,6 | 93,2 ± 4,5 | 58,1 ± 1,2 | 1,362 ± 0,091 |

En VinDr-CXR, el neumotórax transfiere sin cambios (AUROC 0,903 frente a 0,899), mientras que el engrosamiento pleural se invierte (AUROC 0,332) por diferencias de criterio de etiquetado entre cohortes. La comparación de regímenes es significativa (Mann-Whitney p = 1,6 x 10^-4, Cliff's |delta| = 1,00).

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 13,7 GB, pero el modelo tiene 14,1 millones de parámetros; el grueso del tamaño corresponde al codificador MedSigLIP-448 congelado y a los artefactos de auditoría. La inferencia del decodificador en precisión completa requiere muy poca memoria (del orden de decenas de MB), pero el codificador visual a 896x896 domina el consumo.
- GPU recomendadas: cualquier GPU con al menos 16 GB de VRAM para cargar el codificador a 896x896 en fp16; A100 o H100 si se ejecutan las suites de 8 semillas y las auditorías de parcheado en lote.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y previsiblemente en RTX 3090 (24 GB) con el codificador en fp16; en tarjetas de 8-12 GB puede requerir reducir el lote o usar precisión mixta.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere `modeling_babymedgemma.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| FlipLens (este modelo) | 14,1 M (decodificador) + codificador MedSigLIP-448 congelado | no disponible (256 tokens visuales + 1 global) | VQA binaria de radiografía, interpretabilidad | health-ai-developer-foundations | Hugging Face, código y paper en GitHub |
| google/medgemma-4b-it | 4 B | no disponible | VLM médico general, instrucciones | Health AI Developer Foundations | Hugging Face |
| google/medsiglip-448 | no disponible | no disponible | Codificador visión-lenguaje médico | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparables de MedGemma-4B-it ni de MedSigLIP-448 en la información proporcionada, por lo que la comparación numérica directa no está disponible.

## Limitaciones y advertencias

- No es un dispositivo médico ni un modelo de diagnóstico clínico; los autores lo declaran explícitamente como sonda de investigación.
- Solo responde preguntas binarias de presencia sobre 14 hallazgos torácicos; no genera texto libre, informes ni razonamiento multi-turno.
- El vocabulario está podado a 141 piezas de SentencePiece, lo que restringe severamente cualquier uso fuera del corpus de entrenamiento.
- Riesgo de inversión de paráfrasis elevado: en el régimen canónico la tasa de inversión alcanza el 67,1% en las 48 plantillas y hasta el 80,9% en MIMIC-CXR con plantillas no vistas.
- El sesgo de fraseo de entrenamiento es el fenómeno central que el modelo mide, no un defecto corregido; el régimen aumentado reduce la inversión pero no la elimina (25,7% en validación con plantillas no vistas).
- Los splits de validación de NIH se separan por hash de imagen y no por paciente (69,8% de solapamiento de pacientes), por lo que la generalización entre pacientes y hospitales solo se sostiene en MIMIC-CXR y VinDr-CXR.
- El engrosamiento pleural se invierte en VinDr-CXR (AUROC 0,332) por diferencias de criterio de etiquetado, lo que evidencia dependencia de la cohorte.
- La licencia Health AI Developer Foundations impone términos específicos de Google para uso comercial; debe revisarse antes de cualquier despliegue.
- No se documentan sesgos demográficos ni de subgrupos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saillab/FlipLens
- Código y suite de evaluación: https://github.com/thedatasense/FlipLens
- Paper y paquete de reproducibilidad: https://github.com/thedatasense/FlipLens-paper
- Benchmark PSF-Med: https://huggingface.co/datasets/saillab/psf-med
- Artículo interactivo (tesis): https://bineshkumar.me/phd-thesis/causality/
- Demo del detector de inversión en una pasada: https://bineshkumar.me/phd-thesis/explorer/#margin-demo
- Modelo base MedGemma-4B-it: https://huggingface.co/google/medgemma-4b-it
- Modelo base MedSigLIP-448: https://huggingface.co/google/medsiglip-448
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
