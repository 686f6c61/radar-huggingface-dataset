# staccs/cellgemma-e4b-Qwencoin

## Resumen

cellgemma-e4b-Qwencoin es un derivado empaquetado del modelo google/cellgemma-e4b, un modelo de lenguaje especializado en biología y transcriptómica de célula única desarrollado originalmente por Google. El autor de este repositorio, staccs, no reentrena ni modifica los pesos del modelo base: mantiene los 665 tensores originales en bfloat16 bit a bit idénticos y añade dos shards adicionales de "circuitos" (Qwencoin y Leanify/1) mediante su herramienta qwencoin-universal-baker. El resultado es un paquete de 7.730.531.370 parámetros totales distribuidos en un repositorio de 18,6 GB.

La arquitectura subyacente es Gemma4ForCausalLM (model_type gemma4_text), con hidden_size de 2560, 42 capas y un vocabulario de 282.240 tokens. El modelo base está pensado para predicción de perturbaciones génicas y análisis de expresión génica en datos de célula única, y este empaquetado conserva esa funcionalidad añadiendo shards de verificación criptográfica (SHA-256), matrices QWork/1 en INT16 y firmware Leanify/1 para verificación formal en Lean 4.

La relevancia de este repositorio es acotada y muy específica: no es un modelo nuevo ni una mejora de capacidades, sino un contenedor con un layout de índices duales diseñado para que vLLM, SGLang y Transformers carguen el modelo base sin errores de claves inesperadas, mientras se preservan los shards adicionales de forma separada. Es útil para quien necesite reproducibilidad bit-exacta y trazabilidad criptográfica del modelo base, no para quien busque un modelo de propósito general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForCausalLM (model_type: gemma4_text), transformer denso |
| Parametros totales | 7.730.531.370 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el README usa 8.192 tokens como referencia de cálculo de KV, no como contexto máximo confirmado) |
| Tipos de cuantizacion | ninguno en este repositorio; solo safetensors bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con license_link a los términos de Gemma de Google) |
| Formato de pesos | safetensors (bfloat16, 16 archivos, 14,40 GiB) + shards de circuitos safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de tipo Gemma 4 con 42 capas, hidden_size de 2560 y vocabulario de 282.240 tokens. No hay información en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. El checkpoint base se distribuye sin chat template, lo que indica que es un checkpoint base y no una variante instruct.

La innovación de este repositorio no está en el entrenamiento sino en el empaquetado. Los 665 tensores del modelo base se mantienen intactos (0 bits modificados) y se acompañan de tres capas adicionales: un shard Qwencoin de 505,08 MiB con 252 tensores sin cuantizar (164 tensores sha256.* en F32/I32, 72 qwork.v1.* en I16 y 16 qwencoin.aichat_fyi.* en U64/I32/U8), un shard Leanify/1 de 2394,03 MiB con 242 tensores de firmware RV32 y chips en BF16, y un índice unificado que suma 1159 tensores. El layout de índices duales (dual-index-strict-safe) separa el índice del modelo base del de los circuitos para que los loaders estándar no fallen. El autor incluye un recibo de calificación con veredicto PASS sobre 53 vectores SHA-256 sin discrepancias.

## Capacidades

- Generación de texto y modelado de lenguaje sobre el checkpoint base Gemma 4.
- Análisis de transcriptómica de célula única y predicción de perturbaciones génicas, heredado de google/cellgemma-e4b.
- Modelado de expresión génica según los tags del repositorio (single-cell, gene-expression).
- Verificación criptográfica SHA-256 mediante los tensores sha256.* del shard Qwencoin.
- Operaciones QWork/1 en INT16 con vectores dorados y round-trip verificado.
- Verificación formal en Lean 4 mediante el canal de veredictos del kernel leanify (derived[] o derived[S] con conjunto de axiomas adjunto).
- No se documenta soporte de tool calling, function calling, agentes ni multi-step reasoning en la información disponible.
- No se documenta capacidad multilingüe ni modo thinking.
- No se documenta capacidad de visión ni audio.

## Casos de uso

- Reproducibilidad bit-exacta de experimentos: el repositorio preserva los 665 tensores del modelo base sin modificar, lo que permite comparar resultados de inferencia contra el checkpoint original de Google con garantía de que los pesos son idénticos.
- Auditoría criptográfica de pesos: los 164 tensores sha256.* permiten verificar la integridad del paquete y de los vectores de prueba (53 vectores, 0 discrepancias), útil en pipelines de cumplimiento o publicación de artefactos.
- Investigación en predicción de perturbaciones génicas: al conservar la funcionalidad de cellgemma-e4b, sirve para experimentos de expresión génica en célula única donde se requiera trazabilidad del modelo.
- Verificación formal de razonamientos: el shard Leanify/1 con firmware RV32 y kernel Lean 4 permite adjuntar veredictos formales a pasos de razonamiento, útil en entornos donde se exige prueba mecánica además de la salida del modelo.
- Despliegue en vLLM, SGLang o Transformers: el índice dual estricto permite cargar el modelo base en estos servidores sin errores de claves inesperadas, lo que facilita servir el modelo en infraestructura estándar.
- Validación de pipelines de cuantización: dado que el repositorio documenta explícitamente que cuantizar los tensores SHA-256 o QWork/1 rompe el consenso bit-exacto, sirve como caso de prueba para pipelines que deban preservar ciertos tensores en precisión completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para pesos en bfloat16: 14,40 GiB según el propio repositorio.
- VRAM total estimada con KV en fp16 a 8.192 tokens: 14,51 GiB (el estado de atención lineal no se contabiliza).
- Cabe en GPU de consumo de 24 GB (por ejemplo, RTX 4090) y en 36 GB, según la tabla de fit tier del autor.
- Cabe en el pool HIP medido de 107,87 GiB del Strix Halo de 128 GB.
- No hay GGUF cuantizado en este repositorio, por lo que no se puede reducir por debajo de bfloat16 sin cuantizar por cuenta propia (con el riesgo de romper los circuitos).
- Despliegue soportado: transformers, vLLM y SGLang con safetensors.
- TensorFold para ROCm, MLX y MPS está en PRs abiertos y, según el autor, ningún checkpoint ha generado tokens todavía a través de esos loaders.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| staccs/cellgemma-e4b-Qwencoin | 7.730.531.370 | no disponible | apache-2.0 | Hugging Face, 83 descargas | Empaquetado con shards Qwencoin y Leanify/1 |
| google/cellgemma-e4b | no disponible en esta ficha | no disponible | apache-2.0 (Gemma) | Hugging Face (modelo base) | Modelo original de Google para biología de célula única |
| Alternativas de propósito general del mismo tamaño | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias

- El repositorio no aporta mejoras de capacidad sobre google/cellgemma-e4b: es un empaquetado, no un fine-tuning funcional.
- El checkpoint base no incluye chat template, por lo que no está pensado para uso conversacional directo sin adaptación.
- Cuantizar los tensores SHA-256 o las matrices QWork/1 INT16 rompe el consenso bit-exacto según el propio autor; usar GGUF o formatos de baja precisión invalida la garantía de integridad.
- El shard de circuitos Qwencoin figura como "pending bake" y el repositorio incluye un model-qwencoin-circuits.safetensors que ningún manifiesto cubre, lo que indica un estado de empaquetado incompleto.
- Los loaders TensorFold para ROCm, MLX y MPS no han generado tokens desde ningún checkpoint según la documentación; no son aptos para producción.
- No hay información sobre sesgos, riesgo de alucinación ni cobertura idiomática del modelo base en la documentación proporcionada.
- La licencia apache-2.0 remite a los términos de Gemma de Google; conviene revisar las restricciones de uso comercial del modelo base antes de desplegar.
- El modelo está orientado a biología computacional; su uso fuera de ese dominio no está validado por benchmarks publicados en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/cellgemma-e4b-Qwencoin
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- Licencia Gemma de Google: https://ai.google.dev/gemma/apache_2
