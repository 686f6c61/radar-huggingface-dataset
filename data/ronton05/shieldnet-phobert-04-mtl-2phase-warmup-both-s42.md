# RonTon05/shieldnet-phobert-04-mtl-2phase-warmup-both-s42

## Resumen

SHIELDNet-PhoBERT-04-MTL es un modelo de clasificación de texto en vietnamita desarrollado por el usuario RonTon05 sobre el checkpoint base `vinai/phobert-base-v2`. Está orientado a seguridad de dominios (domain-security), una tarea en la que se busca detectar si un dominio concreto presenta indicios de riesgo, como phishing, malware u otros usos maliciosos. El modelo resuelve dos tareas simultáneas en un esquema de aprendizaje multitarea (MTL): una clasificación binaria a nivel de segmento y dominio, y una categorización en siete clases.

Técnicamente es un RoBERTa/PhoBERT encoder-only de 136.385.033 parámetros, entrenado con dos cabezas de clasificación sobre datos segmentados con una longitud máxima de contenido de 256 tokens. La relevancia del modelo radica en su enfoque multitarea con métricas de calibración (Brier, ECE) y agregación a nivel de dominio, lo que lo orienta a pipelines reales de análisis de dominios más que a una demo académica. No obstante, se trata de un modelo con 0 descargas y 0 likes, sin licencia declarada ni documentación extensa en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only tipo RoBERTa/PhoBERT (base `vinai/phobert-base-v2`) con cabezas de clasificación multitarea |
| Parametros totales | 136.385.033 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (max_content_length en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tareas | Clasificación binaria de seguridad a nivel de segmento y dominio + categorización en 7 clases |
| Modelo base | `vinai/phobert-base-v2` |
| Repositorio | Tamaño aproximado de 0,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `vinai/phobert-base-v2`, un transformer encoder-only entrenado para vietnamita, y añade cabezas de clasificación para dos tareas simultáneas. El entrenamiento se realizó en modo multitarea (`mtl`) durante 10 épocas con learning rate 2e-05, batch size 64 y acumulación de gradiente 2 (batch efectivo de 256). Se congeló el encoder durante la primera época (`freeze_epochs: 1`, `freeze_mode: encoder_only`) y se aplicó un warmup específico en las cabezas con learning rate 0.0005. Los pesos de las dos tareas fueron w1=1.0 y w2=1.0, sin incertidumbre ni learning rates diferenciales, y sin label smoothing.

El conjunto de datos se dividió por dominio (domain-disjoint), con 61.654 filas de entrenamiento sobre 5.381 dominios, 9.322 de validación sobre 1.152 dominios y 9.160 de test sobre 1.159 dominios. El tiempo total de entrenamiento fue de 16.448,5 segundos (unas 4,57 horas) y se alcanzó un mejor Macro-F1 de validación de 0,8474. El identificador de experimento es `M2_2phase_heads_warmup` y la semilla es 42. La configuración no incluye RLHF, DPO ni técnicas de alineación adicionales; tampoco se documentan innovaciones como decodificación especulativa o atención lineal, al ser un encoder-only sin generación.

## Capacidades

- Clasificación binaria a nivel de segmento para detección de dominios peligrosos (danger vs. no danger).
- Agregación a nivel de dominio mediante `max`, `top2_mean` y `mean` para producir una puntuación final por dominio.
- Categorización en 7 clases a nivel de segmento (clases 0 a 6) para tipificar el contenido o el riesgo.
- Salida probabilística con métricas de calibración documentadas (Brier y ECE), adecuada para umbrales ajustables.
- Modelo encoder-only: no genera texto ni soporta tool calling, function calling, razonamiento multi-paso ni agentes.
- Capacidades multilingües limitadas al vietnamita; no se documenta soporte para otros idiomas.
- No se documenta modo thinking, visión, audio ni capacidad conversacional.

## Casos de uso

- Detección de dominios maliciosos en un pipeline de threat intelligence: el modelo clasifica segmentos de texto asociados a un dominio y, mediante agregación `top2_mean`, produce una puntuación de riesgo por dominio con PR-AUC documentado de 0,9594 en test.
- Filtrado previo de URLs y dominios en navegadores o gateways corporativos: la salida probabilística y el Brier de 0,0161 a nivel de segmento permiten fijar umbrales operativos con baja desviación de calibración.
- Triaje de reportes de phishing: la categorización en 7 clases permite enrutar cada segmento hacia el equipo correspondiente (phishing, malware, infraestructura sospechosa, etc.) usando el Macro-F1 de 0,8085 como referencia de calidad.
- Clasificación de contenido de páginas web en vietnamita: con longitud máxima de 256 tokens por segmento, el modelo analiza fragmentos de HTML o texto extraído (títulos, meta descripciones, bloques de texto) para señalizar contenido peligroso antes de su exposición al usuario.
- Monitorización de abuso en plataformas con contenido en vietnamita: detección a nivel de segmento con Accuracy de 0,9811 y Macro-F1 de 0,9317 en la tarea binaria.
- Enriquecimiento de alertas SOC: el modelo añade una etiqueta de clase y una probabilidad calibrada (ECE de 0,0147) a alertas existentes, ayudando a priorizar incidentes.
- Investigación sobre aprendizaje multitarea y robustez domain-disjoint: la partición por dominio (domain-disjoint) permite evaluar generalización a dominios no vistos, útil para estudios académicos sobre detección de phishing en vietnamita.

## Benchmarks y rendimiento

Resultados en el conjunto de test domain-disjoint documentados por el autor:

| Tarea y metrica | Valor |
|---|---|
| T1 binaria, segmento: Accuracy | 0,9811 |
| T1 binaria, segmento: Macro F1 | 0,9317 |
| T1 binaria, segmento: Danger Precision | 0,8617 |
| T1 binaria, segmento: Danger Recall | 0,8859 |
| T1 binaria, segmento: Danger F1 | 0,8736 |
| T1 binaria, segmento: PR-AUC | 0,9406 |
| T1 binaria, segmento: Brier | 0,0161 |
| T1 binaria, segmento: ECE | 0,0147 |
| T1 dominio, agregacion `max`: PR-AUC / Danger F1 / Macro F1 | 0,9588 / 0,8817 / 0,9328 |
| T1 dominio, agregacion `top2_mean`: PR-AUC / Danger F1 / Macro F1 | 0,9594 / 0,8973 / 0,9421 |
| T1 dominio, agregacion `mean`: PR-AUC / Danger F1 / Macro F1 | 0,9418 / 0,8475 / 0,9151 |
| T2 7 clases, segmento: Accuracy | 0,9610 |
| T2 7 clases, segmento: Macro F1 | 0,8085 |
| T2 7 clases, segmento: Weighted F1 | 0,9596 |

F1 por clase en la tarea de 7 clases: clase 0 = 0,3750; clase 1 = 0,6035; clase 2 = 0,8846; clase 3 = 0,9571; clase 4 = 0,9225; clase 5 = 0,9387; clase 6 = 0,9780.

No se han publicado comparaciones con otros modelos ni resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, que además no aplican a un encoder-only de clasificación.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,55 GB de pesos, más activaciones; en fp16/bf16 alrededor de 0,27 GB de pesos.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, así como en CPU para lotes pequeños, dado el tamaño de 136 millones de parámetros y la ventana de 256 tokens.
- GPU recomendadas para entrenamiento o lotes grandes: A100, H100, L4 o similares; el entrenamiento completo documentado llevó unas 4,57 horas.
- Opciones de despliegue: inferencia directa con `transformers`; exportación a ONNX o TorchScript para producción; para CPU o entornos ligeros, cuantización INT8 mediante `optimum`. No se documentan soporte específico con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo y la conversión a GGUF no suele ser el flujo habitual para encoders de clasificación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. Como referencia estructural, el modelo comparte base con cualquier finetuning de `vinai/phobert-base-v2` (mismos 136 millones de parámetros y tokenizador vietnamita), pero no hay datos en la ficha para comparar rendimiento frente a otros detectores de phishing en vietnamita.

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RonTon05/shieldnet-phobert-04-mtl-2phase-warmup-both-s42 | 136.385.033 | 256 tokens | Seguridad de dominios (vi) | no disponible | Hugging Face |
| `vinai/phobert-base-v2` (modelo base) | ~135 millones | 256 tokens | Lenguaje general (vi) | no disponible en esta busqueda | Hugging Face |
| Otros detectores de phishing en vietnamita | no disponible | no disponible | Seguridad | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: no se exponen análisis de sesgos demográficos ni de fuentes; el entrenamiento sobre dominios específicos puede inducir sesgo hacia el tipo de sitios incluidos en el corpus.
- Alucinación: al ser un clasificador, no genera texto, pero sus probabilidades pueden estar sobreconfiadas en clases erróneas; conviene usar ECE y Brier como guía de calibración.
- Desequilibrio de clases: el F1 de la clase 0 (0,3750) y de la clase 1 (0,6035) indican un rendimiento notablemente menor en esas categorías; no se recomienda su uso sin revisión para esas clases.
- Idioma: el modelo solo está orientado a vietnamita; su uso con otros idiomas no está respaldado.
- Longitud: la ventana es de 256 tokens; documentos o páginas más largos requieren segmentación previa, y la agregación a nivel de dominio debe replicar el esquema `max`/`top2_mean`/`mean` usado en evaluación.
- Licencia: no disponible. Esto impide asumir permisos de uso comercial, redistribución o derivados; es un bloqueante para producción sin aclaración del autor.
- Madurez: 0 descargas y 0 likes, creado y actualizado el mismo día, sin pipeline declarado ni documentación detallada; se debe considerar como un checkpoint experimental.
- Evaluación: los resultados provienen del propio autor y de un conjunto de test domain-disjoint; no hay validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/RonTon05/shieldnet-phobert-04-mtl-2phase-warmup-both-s42
- Modelo base: https://huggingface.co/vinai/phobert-base-v2
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
