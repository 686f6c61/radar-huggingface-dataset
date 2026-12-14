# XXXXRT/GPT-SoVITS-chinese-roberta-wwm-ext-large

## Resumen

`XXXXRT/GPT-SoVITS-chinese-roberta-wwm-ext-large` es un componente compartido del pipeline de síntesis de voz GPT-SoVITS, empaquetado para su uso con SGLang-Omni. No es un modelo generativo de texto: es el codificador de características (feature encoder) del frontend chino de GPT-SoVITS, derivado de `hfl/chinese-roberta-wwm-ext-large`. La conversión conserva los embeddings, las primeras 22 capas y el tokenizador del modelo original, y descarta las dos últimas capas y las cabezas de preentrenamiento, porque la inferencia de GPT-SoVITS utiliza los estados ocultos tras la capa 22.

El repositorio tiene 299.280.384 parámetros en pesos completos y ocupa 0,6 GB, con pesos en formato safetensors y licencia Apache-2.0. Su relevancia es acotada: sirve como pieza de infraestructura para quien despliegue GPT-SoVITS mediante SGLang-Omni, no como modelo autónomo. El cargador lee el commit fijado por el repositorio de entrada y mapea los ficheros a `bert/` en el checkpoint local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (RoBERTa-wwm-ext-large truncado: embeddings + 22 capas) |
| Parametros totales | 299.280.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (frontend chino de GPT-SoVITS) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una conversión de `hfl/chinese-roberta-wwm-ext-large`, un transformer tipo BERT con enmascaramiento de palabras completas (whole word masking) preentrenado en chino. La conversión mantiene los embeddings, las 22 primeras capas y el tokenizador, y elimina las dos últimas capas y las cabezas de preentrenamiento, siguiendo el layout de inferencia de SGLang-Omni (PR 5263). El origen declarado es `chinese-roberta-wwm-ext-large/pytorch_model.bin` del repositorio `lj1995/GPT-SoVITS`, con SHA-256 `e53a693acc59ace251d143d068096ae0d7b79e4b1b503fa84c9dcf576448c1d8`.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste posterior (RLHF/DPO). La innovación técnica relevante es únicamente el recorte de capas para ajustar el coste de inferencia al punto de extracción de características que necesita GPT-SoVITS.

## Capacidades

- Extracción de estados ocultos de la capa 22 para el frontend chino de GPT-SoVITS.
- Tokenización de texto chino mediante el tokenizador heredado de `hfl/chinese-roberta-wwm-ext-large`.
- Integración como componente compartido en el pipeline SGLang-Omni GPT-SoVITS (`sgl-omni serve --model-path`).
- No es un modelo de generación de texto, razonamiento, código ni matemáticas.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de razonamiento (etiquetas think), visión ni audio.
- Capacidad multilingüe: no disponible; el uso declarado es chino.

## Casos de uso

- Síntesis de voz en chino con GPT-SoVITS: el modelo aporta las características textuales que el pipeline de TTS consume para generar habla; es adecuado porque reproduce exactamente el punto de extracción (capa 22) que espera el modelo original.
- Despliegue de GPT-SoVITS con SGLang-Omni: se pasa un repositorio de entrada completo a `sgl-omni serve --model-path` y el cargador mapea estos ficheros a `bert/`; encaja porque el repositorio está preparado para ese layout.
- Compatibilidad con checkpoints v2Pro, v2ProPlus, v5turbo y v5dev: el componente se comparte entre esas variantes, lo que simplifica mantener un único frontend chino.
- Reproducibilidad de pipelines de TTS: los digests listados en `SHA256SUMS` permiten verificar la integridad de los ficheros distribuidos en entornos de producción.
- Evaluación de modelos TTS en investigación: sirve como frontend fijo al comparar variantes de GPT-SoVITS sin variar el codificador de texto.
- Empaquetado de servicios de voz en contenedores: al ocupar 0,6 GB y usar safetensors, se integra con facilidad en imágenes de despliegue junto al resto del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 299.280.384 parámetros en fp32 el peso ronda 1,2 GB, y en fp16/bf16 unos 0,6 GB (estimación a partir del número de parámetros, no publicada por el autor).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos, aunque el autor no lo declara.
- Opciones de despliegue: SGLang-Omni (`sgl-omni serve --model-path`) como vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| XXXXRT/GPT-SoVITS-chinese-roberta-wwm-ext-large | 299.280.384 | no disponible | Apache-2.0 | Hugging Face |
| hfl/chinese-roberta-wwm-ext-large | no disponible | no disponible | no disponible | Hugging Face |
| lj1995/GPT-SoVITS (chinese-roberta-wwm-ext-large) | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los orígenes declarados en la model card; no hay datos de rendimiento para comparar.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el resto del pipeline GPT-SoVITS y SGLang-Omni no produce salida útil.
- El recorte de las dos últimas capas y las cabezas de preentrenamiento impide usarlo como encoder BERT completo para otras tareas.
- Uso declarado en chino; no hay información sobre otros idiomas.
- No hay datos publicados de sesgos, alucinación ni evaluación de calidad.
- La licencia Apache-2.0 del repositorio convive con las licencias de los ficheros de origen, que se conservan según la model card; conviene revisarlas antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción por parte de la comunidad.
- Fecha de creación y actualización registradas en 2026-12-14; verificar la vigencia de los enlaces y commits fijados.

## Enlaces

- https://huggingface.co/XXXXRT/GPT-SoVITS-chinese-roberta-wwm-ext-large
- https://huggingface.co/hfl/chinese-roberta-wwm-ext-large
- https://huggingface.co/lj1995/GPT-SoVITS/blob/8f8857563c040d542de108a2c18b0425abd6c9c5/chinese-roberta-wwm-ext-large/pytorch_model.bin
- https://github.com/sgl-project/sglang-omni/pull/5263
- https://huggingface.co/XXXXRT/GPT-SoVITS-v2Pro
- https://huggingface.co/XXXXRT/GPT-SoVITS-v2ProPlus
- https://huggingface.co/XXXXRT/GPT-SoVITS-v5turbo
- https://huggingface.co/XXXXRT/GPT-SoVITS-v5dev
