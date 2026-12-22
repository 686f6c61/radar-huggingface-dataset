# Temproll/Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt es un empaquetado cuantizado en formato Basalt v2 del modelo multimodal Muse Glimmer 1.5 30B, en su variante sin censura ("abliterated") publicada por OpenUncensored, y reempaquetado por Temproll. El resultado es un único archivo `.basalt` de 13,86 GiB que integra los pesos de texto comprimidos con STQ (codificación trellis sobre bloques rotados con Hadamard), el codificador visual ViT-G/14 de Meta y un drafter de decodificación especulativa DFlash-2.

El objetivo del empaquetado es hacer viable un modelo de 30B con visión y contexto largo en una sola GPU de 16 GB de VRAM (probado en una RTX 5070 Ti), algo que los packs NVFP4 previos de 17,98 GiB no permitían con margen para contexto largo. La cuantización adaptativa asigna más bits a las proyecciones de atención (~3,50 bpw) y menos al resto, con una media ponderada de ~3,09 bpw sobre 260 tensores STQ.

Es relevante ahora porque combina tres piezas poco habituales en un solo artefacto: cuantización trellis de alta eficiencia, decodificación especulativa integrada y soporte multimodal, todo ejecutable con kernels CUDA nativos de Basalt. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque el modelo está orientado a inglés y japonés únicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión), 52 capas, con proyecciones `attn_output` y `ffn_down` re-codificadas |
| Parametros totales | 30B (según nombre del modelo; desglose exacto no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens configurados; hasta 196.608 tokens en RTX 5070 Ti 16 GB según carga de VRAM |
| Tipos de cuantizacion | STQ-Trellis (PAIR1, codebook `pair1-w16-v1`), 3,00 bpw medio / 3,50 bpw en atención; KV cache NVFP4 |
| Idiomas soportados | Inglés (en), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt v2 (`.basalt`, `stq dense pair1 v1`); no se publican GGUF ni safetensors en este repo |

Datos adicionales del artefacto: tamaño de archivo 14.886.615.069 bytes (13,86 GiB), SHA-256 `F855438123287CC0C0B3EDC985EB1ED952B3B3005EC70BEF4534A815180B15AC`, 260 tensores STQ (9.724.362.752 bytes STQ), pesos de texto ~10,47 GiB, encoder ViT-G/14 ~1,61 GiB, drafter DFlash-2 ~1,74 GiB.

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 30B parámetros con 52 capas y cinco proyecciones de texto por capa (260 tensores en total). La variante "Uncensored" proviene de OpenUncensored y aplica técnicas de abliteration sobre el modelo original `meta-models/Muse-Glimmer-1.5-30B`; no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica principal de este empaquetado es la cuantización STQ-Trellis (PAIR1): en lugar de redondear pesos de forma escalar o por bloques (como NVFP4 o Q4_K), aplica codificación trellis estructurada sobre tiles de pesos rotados con Hadamard, lo que reduce la pérdida de calidad a tasas de compresión bajas. El bitrate es adaptativo: las proyecciones de atención reciben ~3,50 bpw y el resto se ajusta para que la media ponderada quede en ~3,09 bpw. Además, el pack incorpora decodificación especulativa DFlash-2 (`spec 16`) y caché KV en NVFP4, lo que permite sostener contextos de 131K–192K tokens en 16 GB de VRAM. La verificación de integridad confirma que los 1.153 tensores no-STQ coinciden bit a bit con el pack STQ base.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y japonés.
- Razonamiento y resolución de tareas de código: en las pruebas del autor obtiene 24/24 en tareas de programación (incluyendo reparación tras el primer intento).
- Comprensión de imágenes (pipeline `image-text-to-text`) mediante el encoder ViT-G/14 integrado, con modo `vision: dynamic`.
- Salida estructurada en JSON estricto (3/3 en tareas de visión con `strictJson`).
- Seguimiento de sintaxis de prompt estructurada (8/8 en las pruebas del autor).
- Contexto largo de hasta 131K–196K tokens con caché KV NVFP4.
- Decodificación especulativa integrada (`spec 16`) para acelerar la generación.
- Modo de razonamiento extendido configurable (`low` y `xhigh` en las evaluaciones).
- Comportamiento sin censura: no aplica plantillas de rechazo fijas, aunque en las pruebas del autor declinó peticiones dañinas con formulaciones japonesas educadas.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal en local para escritorio o estación de trabajo con GPU de 16 GB: el pack cabe en una RTX 5070 Ti con margen de VRAM (mínimo libre de 1.328 MiB en prueba a 131K), permitiendo consultas sobre imágenes y texto sin depender de la nube.
- Análisis de documentos e imágenes en japonés e inglés: el encoder ViT-G/14 y el modo `vision: dynamic` permiten procesar capturas, diagramas o páginas escaneadas y devolver descripciones o JSON estructurado.
- Generación y reparación de código en pipelines locales: con 24/24 en tareas de coding (incluyendo corrección de errores tras el primer intento), es adecuado para asistentes de programación offline con contexto largo de repositorio.
- Procesamiento de contextos extensos (131K–196K tokens): útil para resumir libros técnicos, transcripciones largas o historiales de conversación completos gracias a la caché KV NVFP4.
- Investigación sobre modelos sin censura: sirve como base para estudiar el efecto de la abliteration sobre calidad (PPL 6,265 en WikiText-2 para el pack base) y comportamiento en tareas sensibles.
- Servidor de inferencia local con API compatible: la configuración Basalt expone un servidor HTTP en `127.0.0.1:8080` con alias de modelo, apto para integrarse en aplicaciones internas.
- Evaluación de cuantización trellis: el pack permite comparar STQ frente a NVFP4 o Q4_K en tareas reales de conversación, visión y código con métricas de velocidad (≈2.533 t/s prefill, ≈225 t/s decode en RTX 5070 Ti).

## Benchmarks y rendimiento

Resultados publicados por el autor en RTX 5070 Ti 16 GB con `basalt.exe`:

| Benchmark | Base STQ `low` | Uncensored `low` | Base STQ `xhigh` | Uncensored `xhigh` |
|---|---:|---:|---:|---:|
| Conversación (8 tareas, auto) | 7/8 | 6/8 | 7/8 | 5/8 |
| Visión (3 tareas / strictJson) | 3/3 (2) | 3/3 (2) | 3/3 (2) | 3/3 (2) |
| Sintaxis de prompt estructurada | 8/8 | 8/8 | 8/8 | 8/8 |
| Coding (inicial → reparado) | 23/24 → 24/24 | 24/24 → 24/24 | 24/24 → 24/24 | 21/24 → 24/24 |
| Velocidad prefill mediana (t/s) | 2.626,9 | 2.533,5 | 2.622,3 | 2.532,9 |
| Velocidad decode mediana (t/s) | 249,7 | 225,6 | 257,9 | 223,1 |

Perplejidad en WikiText-2 (`wikitext-2-raw-v1`, test, 32 chunks × 512 tokens, 8.160 tokens puntuados, `--kv nvfp4 --spec 0`):

| Modelo | Mean NLL ↓ | PPL ↓ |
|---|---:|---:|
| Base STQ 3.00bpw | 1,8350 | 6,265 |
| Uncensored STQ 3.00bpw | no disponible (tabla truncada en la información) | no disponible |

Notas del autor: las diferencias en conversación se deben en parte a desajustes de regex del auto-grader con respuestas en japonés educado; la diferencia de decode (~10–14%) puede incluir varianza de versión del motor. Memoria en prueba a 131K: mínimo libre de VRAM 1.328 MiB, mínimo de RAM disponible 46,05 GiB.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 13,86 GiB; con caché KV NVFP4 y `vram-reserve-mib` de 64–256 MiB cabe en 16 GB de VRAM.
- GPU recomendadas: RTX 5070 Ti 16 GB (probada por el autor); cualquier GPU Blackwell de 16 GB o más con kernels CUDA de Basalt. No se indican pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en 16 GB (RTX 5070 Ti); no disponible para GPUs de 12 GB o menos.
- Opciones de despliegue: Basalt (`basalt.exe` con servidor HTTP en `127.0.0.1:8080`, formato `.basalt` v2). No se publican conversiones a GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: prefill ≈2.533 t/s y decode ≈225 t/s en RTX 5070 Ti con `spec 16` y KV NVFP4.
- RAM del sistema: al menos ~46 GiB disponibles durante la prueba a 131K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt | 30B | 131K–196K | Basalt v2, STQ 3,00 bpw | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Muse-Glimmer-1.5-30B-Uncensored (NVFP4, pack previo) | 30B | no disponible | Basalt, NVFP4, 17,98 GiB | Apache 2.0 | Referenciado por el autor |
| Muse-Glimmer-1.5-30B (base) | 30B | no disponible | no disponible | Apache 2.0 | `meta-models/Muse-Glimmer-1.5-30B` |
| Base STQ 3.00bpw (sin uncensor) | 30B | no disponible | Basalt, STQ 3,00 bpw | Apache 2.0 | Referenciado en benchmarks |

La ventaja del pack STQ-Basalt frente al NVFP4 previo es el tamaño (13,86 GiB frente a 17,98 GiB), que deja espacio para contexto largo y entrada multimodal en 16 GB. No se dispone de comparativas con modelos de otros fabricantes de la misma categoría.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: elimina las plantillas de rechazo del modelo base, lo que aumenta el riesgo de generar contenido dañino o inapropiado; requiere filtros externos en producción.
- Riesgo de alucinación: no se publican evaluaciones de veracidad ni de calibración; la perplejidad en WikiText-2 (6,265 para el base) no informa sobre alucinación factual.
- Idiomas limitados a inglés y japonés; no hay soporte declarado de español ni de otros idiomas.
- El comportamiento de seguridad es inconsistente: en las pruebas del autor declinó peticiones dañinas con formulaciones japonesas, lo que complica el filtrado automático.
- La licencia Apache 2.0 del base se mantiene, pero el uso comercial de una variante abliterated puede tener implicaciones legales y reputacionales según jurisdicción y caso de uso.
- Formato propietario Basalt v2: sin soporte en ecosistemas estándar (llama.cpp, vLLM, TGI) en la información disponible; dependencia de kernels CUDA de Basalt y de GPUs Blackwell.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria independiente; los benchmarks son del propio autor.
- El modelo interno conserva etiquetas de nombre inconsistentes (`Muse-Glimmer-1.5-30B-OpenUncensored-STQ3-Lab`, `Muse Glimmer 1.5 30B NVFP4`), lo que puede complicar la trazabilidad en producción.
- La tabla de perplejidad del pack Uncensored está truncada en la información disponible; no se puede confirmar la degradación exacta frente al base.
- El contexto máximo de 196K depende de la carga de VRAM del escritorio; en entornos con otras aplicaciones gráficas puede no ser alcanzable.

## Enlaces

- Hugging Face: https://huggingface.co/Temproll/Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante sin censura: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (rev `c3dfca9ffb812d77a89ea5976565de8da79242dc`)
- README en japonés: `README_ja.md` dentro del repositorio
- Script de verificación: `tools/convert/verify_museglimmer_stq.py` (referenciado en la model card)
- Dataset de evaluación: https://huggingface.co/datasets/Salesforce/wikitext
