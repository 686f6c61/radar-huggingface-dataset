# randooooo/Muse-Glimmer-1.5-30B-Uncensored-Abliterated

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Abliterated es una cuantización GGUF de un modelo multimodal de tipo image-text-to-text de 30B (27.854.794.240 parámetros en los metadatos del Hub), derivado de `meta-models/Muse-Glimmer-1.5-30B`. La publicación la firma el usuario `randooooo`, mientras que la model card enlaza ficheros y documentación alojados en la cuenta `aimlapi`. El modelo aplica una edición de la dirección de rechazo ("abliteration") directamente sobre los pesos, de modo que el modelo base deja de rehusar peticiones que normalmente rechazaría.

La distribución es únicamente en formato GGUF para `llama.cpp`, con 18 variantes de cuantización que van desde Q8_0 (29,61 GB) hasta IQ2_XXS (7,96 GB), más un proyector de visión (3,85 GB) y un LoRA de 8,62 MB que aplica la edición sobre un GGUF estándar. El repositorio ocupa 240,4 GB en total. Es relevante para desarrolladores que quieran ejecutar un modelo multimodal de ~28B en hardware de consumo con distintos compromisos de calidad y velocidad.

La model card incluye métricas de acuerdo top-1 frente al BF16 original y de velocidad generada con `llama-bench` en una H100 de 80 GB, además de mediciones de perplejidad/KL en A100 para las variantes RCO y GSQ-RCO. No se publican datos sobre arquitectura interna, longitud de contexto, idiomas ni proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; arquitectura interna no documentada) |
| Parametros totales | 27.854.794.240 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ2_XXS_RL, IQ2_XXS_RM, IQ2_XXS_RXS, GSQ-RCO IQ2_XXS_S, RCO IQ3_S_RCO; LoRA GGUF de 8,62 MB; proyectores de visión BF16 y F16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); LoRA en GGUF; proyectores de visión en GGUF BF16/F16 |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura en la información disponible. Los tags indican un pipeline `image-text-to-text`, lo que implica un codificador de visión acoplado a un modelo de lenguaje mediante un proyector multimodal (los ficheros `mmproj-...-BF16.gguf` y `mmproj-...-F16.gguf`, de 3,85 GB cada uno). El modelo base es `meta-models/Muse-Glimmer-1.5-30B` y la relación declarada es `quantized`.

La modificación respecto al base consiste en una edición de la dirección de rechazo incrustada en los pesos ("abliterated"), distribuida también como LoRA de 8,62 MB aplicable a un GGUF estándar. La cuantización emplea `imatrix` (según los tags) y, en las variantes de menor tamaño, técnicas adicionales etiquetadas como RCO y GSQ-RCO con presupuestos de parámetros variables (por ejemplo, RCO-10650M, RCO-9800M, GSQ-RCO-7950M). No hay información sobre tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Comprensión de imágenes y texto combinados (pipeline `image-text-to-text`), mediante proyector de visión separado.
- Ejecución local con `llama.cpp` y compatibilidad con endpoints (tag `endpoints_compatible`).
- Comportamiento "uncensored": la edición de abliteration reduce los rechazos del modelo base ante peticiones sensibles.
- Capacidad de razonamiento, código y matemáticas: no documentada de forma explícita en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo "thinking" o etiquetas think: no disponible.

## Casos de uso

- Asistente conversacional local con entrada de imágenes: el modelo acepta texto e imagen mediante el proyector `mmproj`, por lo que puede describir capturas, diagramas o documentos escaneados en un equipo con GPU de consumo usando Q4_K_M (16,94 GB) o inferiores.
- Investigación sobre alineación y seguridad: la variante abliterated permite estudiar cómo la eliminación de la dirección de rechazo afecta a la tasa de rechazos y a la calidad general, comparando sus métricas top-1 (75,6%-95,7%) frente al BF16 original.
- Evaluación de cuantizaciones extremas: las variantes RCO y GSQ-RCO (7,46-8,70 GB) incluyen mediciones de KL y top-1 en texto y código sobre A100, útiles para estudiar el compromiso calidad/tamaño en modelos multimodales de ~28B.
- Despliegue en estaciones de trabajo sin GPU de datacenter: con IQ4_XS (15,22 GB) o IQ3_S (12,52 GB) el modelo cabe en GPUs de 16-24 GB, y con IQ2_XXS (7,96 GB) en GPUs de 8-12 GB, a costa de una caída de acuerdo top-1 hasta el 75,6%.
- Generación de contenido sin filtros editoriales: para aplicaciones creativas o de ficción donde el modelo base rechazaría peticiones legítimas, la edición abliterated evita respuestas evasivas; requiere revisión humana por la ausencia de salvaguardas.
- Integración en pipelines de `llama.cpp` con API compatible: el tag `endpoints_compatible` permite servirlo detrás de un endpoint HTTP y consumirlo desde aplicaciones existentes sin adaptadores propietarios.
- Ajuste fino ligero sobre el modelo base: el LoRA de 8,62 MB permite reproducir la edición sobre cualquier GGUF estándar del modelo base, útil para mantener una única copia de pesos y aplicar o retirar la modificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye métricas de fidelidad de cuantización (acuerdo top-1 frente al BF16 original en 16 fragmentos de 2.048 tokens) y velocidad con `llama-bench` en una H100 de 80 GB:

| Cuantizacion | Tamano | Acuerdo top-1 | Tok/s generacion |
|---|---:|---:|---:|
| Q8_0 | 29,61 GB | 95,7% | 73,6 |
| Q6_K | 22,87 GB | 95,7% | 78,2 |
| Q5_K_M | 19,81 GB | 95,2% | 80,6 |
| Q4_K_M | 16,94 GB | 94,0% | 91,9 |
| IQ4_XS | 15,22 GB | 93,9% | 110,1 |
| Q3_K_M | 13,68 GB | 90,3% | 98,9 |
| IQ3_S | 12,52 GB | 91,6% | 80,1 |
| IQ3_XXS | 11,14 GB | 89,1% | 88,8 |
| Q2_K | 10,69 GB | 86,0% | 119,8 |
| RCO IQ3_S_RCO | 10,65 GB | 90,0% | 90,8 |
| IQ2_M | 9,85 GB | 85,6% | 89,6 |
| RCO IQ2_XXS_RL | 9,80 GB | 88,5% | 90,3 |
| IQ2_S | 9,13 GB | 82,6% | 91,3 |
| IQ2_XS | 8,71 GB | 80,6% | 94,4 |
| RCO IQ2_XXS_RM | 8,70 GB | 84,8% | 94,1 |
| IQ2_XXS | 7,96 GB | 75,6% | 102,4 |
| GSQ-RCO IQ2_XXS_S | 7,95 GB | 80,7% | 96,2 |
| RCO IQ2_XXS_RXS | 7,46 GB | 76,9% | 98,6 |

Mediciones en A100 de las variantes RCO y GSQ-RCO (LoRA 1.1 integrado), con acuerdo top-1 y divergencia KL en texto y código:

| Cuantizacion | Tamano | Texto top-1 | Texto KL | Codigo top-1 | Codigo KL |
|---|---:|---:|---:|---:|---:|
| RCO IQ2_XXS_RXS | 7,46 GB | 76,882% | 0,463859 | 79,399% | 0,433517 |
| GSQ-RCO IQ2_XXS_S | 7,95 GB | 80,663% | 0,330077 | 81,953% | 0,326984 |
| RCO IQ2_XXS_RM | 8,70 GB | 84,806% | 0,197388 | 85,264% | 0,220786 |

El autor advierte de que estas cifras acompañaron al build y no se han vuelto a ejecutar.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente el tamaño del fichero GGUF más el proyector de visión (3,85 GB) si se usa entrada de imagen. Q4_K_M ocupa 16,94 GB; IQ4_XS, 15,22 GB; IQ3_S, 12,52 GB; IQ2_XXS, 7,96 GB. Hay que añadir la memoria de la caché KV, de tamaño no disponible.
- GPU de datacenter: las métricas de velocidad se midieron en una H100 de 80 GB; las mediciones de KL en A100.
- GPU de consumo: Q4_K_M cabe en GPUs de 24 GB (RTX 4090) con margen ajustado; IQ4_XS e IQ3_S caben en GPUs de 16 GB; IQ2_XXS y GSQ-RCO IQ2_XXS_S caben en GPUs de 8-12 GB.
- Opciones de despliegue: `llama.cpp` (formato nativo), `llama-bench` para pruebas de rendimiento, y servidores compatibles con endpoints según el tag `endpoints_compatible`. Para CPU, el proyector F16 debe usarse con `--no-mmproj-offload`; en CUDA, el proyector BF16.
- Throughput medido en H100 80 GB: entre 73,6 tok/s (Q8_0) y 119,8 tok/s (Q2_K), con 91,9 tok/s en Q4_K_M. La latencia no se ha publicado.
- Verificación de integridad: la model card enlaza un fichero `SHA256SUMS` para comprobar las descargas.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Los únicos puntos de referencia son el modelo base `meta-models/Muse-Glimmer-1.5-30B` en BF16 (usado como referencia de las métricas top-1 y KL) y las propias variantes de cuantización entre sí. No hay datos sobre modelos alternativos de la misma categoría (multimodales de ~28-30B) en el material proporcionado.

## Limitaciones y advertencias

- Sesgos: la edición de abliteration elimina la dirección de rechazo, por lo que el modelo puede producir contenido sensible, ofensivo o inseguro que el base rechazaría. No se documenta ninguna evaluación de sesgos.
- Alucinación: no hay mediciones de veracidad; las cuantizaciones de 2-3 bits (IQ2_XXS, IQ2_XS, IQ2_S) muestran un acuerdo top-1 de solo 75,6%-82,6% frente al BF16, lo que implica degradación notable de la calidad.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no están documentados, por lo que no se puede garantizar el comportamiento multilingüe ni conversaciones largas.
- Licencia: apache-2.0 según los metadatos, pero la model card no incluye el texto de la licencia ni condiciones específicas sobre el uso de la versión modificada; conviene verificar la licencia del modelo base antes de uso comercial.
- Caveat de producción: las cifras de rendimiento y fidelidad son las publicadas con el build y no se han reverificado; el autor indica explícitamente que no las ha vuelto a ejecutar. El repositorio tiene 0 descargas y 0 likes, y el build se describe como "first experimental".
- Dependencia del proyector: las capacidades de visión requieren descargar además un fichero `mmproj` de 3,85 GB, y el modo de carga difiere entre CUDA (BF16) y CPU (F16 con `--no-mmproj-offload`).
- Trazabilidad: el autor del repositorio (`randooooo`) y la cuenta que aloja los ficheros enlazados (`aimlapi`) no coinciden, y la model card incluye un enlace promocional a una API de pago; conviene verificar la procedencia de los pesos antes de desplegarlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/randooooo/Muse-Glimmer-1.5-30B-Uncensored-Abliterated
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checksums SHA-256: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/blob/main/SHA256SUMS
- Mediciones GSQ-RCO en A100: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/blob/main/gsq-results.json
- LoRA de la edición: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/resolve/main/Muse-Glimmer-1.5-30B-Uncensored-LoRA.gguf
- Proyector de visión BF16: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/resolve/main/mmproj-Muse-Glimmer-1.5-30B-Uncensored-BF16.gguf
- Proyector de visión F16: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/resolve/main/mmproj-Muse-Glimmer-1.5-30B-Uncensored-F16.gguf
- API promocionada en la model card: https://aimlapi.com/uncensored-ai?utm_source=huggingface&utm_medium=model_card&utm_campaign=hf_muse_glimmer_1_5_30b_uncensored
