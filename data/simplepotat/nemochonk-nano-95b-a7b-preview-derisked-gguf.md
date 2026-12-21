# Simplepotat/NemoChonk-Nano-95B-A7B-Preview-Derisked-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Derisked-GGUF es una recopilación de cuantizaciones GGUF del modelo Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked, publicada por el usuario Simplepotat. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 95.192.439.439 parámetros totales y aproximadamente 7.000 millones de parámetros activos por token (según indica el sufijo A7B), derivado de la familia Mistral-5 y compatible con llama.cpp.

La relevancia de esta ficha radica en que ofrece dos variantes cuantizadas (UD-Q4_K_XL y UD-Q8_K_XL) que preservan sin pérdida los expertos enrutados nativos en formato MXFP4 del modelo original, mientras cuantizan o mantienen en BF16 el resto de pesos. El modelo base ha sido modificado mediante Domain Weight Modification (DWM) para alterar su comportamiento de rechazo, lo que lo hace adecuado para aplicaciones que requieren menos restricciones, pero también exige salvaguardas adicionales en producción.

El modelo soporta más de 40 idiomas, capacidades de visión-lenguaje (mediante un codificador Pixtral externo), razonamiento con etiquetas think, function calling y decodificación especulativa mediante un cabezal MTP (multi-token prediction).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), derivada de Mistral-5 |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~7B (sufijo A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (expertos MXFP4 nativos + pesos no-experto en Q8_0) y UD-Q8_K_XL (expertos MXFP4 nativos + pesos no-experto en BF16, conversión sin pérdida) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF (llama.cpp), dividido en dos shards por variante |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts con 95.192 millones de parámetros totales y aproximadamente 7.000 millones activos por token. Los expertos enrutados se almacenan en formato MXFP4 nativo, lo que reduce el tamaño de los pesos sin necesidad de recuantizarlos. El modelo base es Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked, una variante del modelo original de Mistral (mistralai/NemoChonk-Nano-95B-A7B-Preview) modificada quirúrgicamente mediante Domain Weight Modification (DWM).

Las cuantizaciones GGUF han sido generadas con llama.cpp usando las mismas recetas de tensores, matriz de importancia (imatrix) y plantilla de chat que la versión de Unsloth. La variante UD-Q4_K_XL cuantiza los pesos no-experto a Q8_0 con la matriz de importancia de Unsloth, mientras que UD-Q8_K_XL es una conversión sin pérdida que mantiene los pesos no-experto en BF16. El modelo incluye un cabezal MTP (multi-token prediction) para decodificación especulativa y un codificador de visión Pixtral, ambos idénticos byte a byte a los del checkpoint original y disponibles como GGUFs separados (mmproj y mtp) en el repositorio de Unsloth. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat alineada con mistral_common.
- Razonamiento con modo de esfuerzo configurable (reasoning_effort: high) mediante etiquetas think.
- Capacidades de visión-lenguaje (image-text-to-text) mediante el codificador Pixtral externo (mmproj).
- Soporte de function calling y tool calling.
- Razonamiento multi-paso y uso en agentes.
- Capacidades multilingües en más de 40 idiomas, incluyendo español, inglés, francés, alemán, chino, árabe, hindi y muchos otros.
- Decodificación especulativa mediante cabezal MTP (multi-token prediction).
- Orientación a ciberseguridad y modo "uncensored" (comportamiento de rechazo alterado mediante DWM).
- Compatible con endpoints de la API de Hugging Face (endpoints_compatible).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en más de 40 idiomas gracias a su plantilla de chat alineada con mistral_common y su capacidad conversacional, con la ventaja de que los pesos activos (~7B) permiten una inferencia más rápida que un modelo denso de 95B.
- Generación de código en producción: el soporte de function calling y tool calling permite integrarlo en pipelines de CI/CD para tareas de revisión de código, generación de tests o asistencia en depuración.
- Análisis de imágenes y documentos: mediante el codificador Pixtral (mmproj) externo, el modelo puede procesar entradas de imagen y texto para tareas de descripción, extracción de información o preguntas sobre imágenes.
- Investigación en ciberseguridad: el modelo está orientado a ciberseguridad y su comportamiento de rechazo ha sido modificado (derisked), lo que lo hace útil para análisis de vulnerabilidades, generación de informes de seguridad o simulaciones de ataque controladas.
- Agentes autónomos multi-paso: el razonamiento con etiquetas think y el soporte de agentes permiten construir flujos de trabajo que requieren planificación y ejecución de múltiples pasos con llamadas a herramientas.
- Despliegue en entornos con recursos limitados: la cuantización UD-Q4_K_XL (53,38 GB en dos shards) reduce el requisito de memoria frente al modelo completo en BF16, permitiendo ejecutarlo en GPUs de gama alta con menos VRAM.
- Decodificación especulativa de alto rendimiento: el cabezal MTP permite acelerar la generación de tokens en servidores llama.cpp, reduciendo la latencia en aplicaciones interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: UD-Q4_K_XL ocupa 53,38 GB en disco (48,56 GB + 4,82 GB); UD-Q8_K_XL ocupa 58,03 GB (49,00 GB + 9,03 GB). La VRAM necesaria será similar al tamaño de los pesos más la caché KV y el overhead de llama.cpp.
- GPU recomendadas: para UD-Q4_K_XL se requiere al menos una GPU con 64 GB de VRAM (A100 80GB, H100 80GB, o dos RTX 4090 de 24 GB en configuración multi-GPU). Para UD-Q8_K_XL se recomienda una GPU con 80 GB de VRAM (A100/H100) o dos GPUs de 48 GB.
- No cabe en una única GPU consumer (RTX 4090 de 24 GB) sin offloading a RAM del sistema, dado el tamaño de los shards.
- Opciones de despliegue: llama.cpp (llama-server), con soporte para mmproj (visión) y mtp (decodificación especulativa) mediante GGUFs separados de Unsloth. También compatible con endpoints de Hugging Face.
- Latencia y throughput: no disponible. El uso de decodificación especulativa con MTP puede reducir la latencia, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Derisked-GGUF (este) | 95,2B totales / ~7B activos | no disponible | mistral-5-ecosystem-open-weight-license | GGUF en HF |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / ~7B activos | no disponible | mistral-5-ecosystem-open-weight-license | HF (modelo original) |
| unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF | 95,2B totales / ~7B activos | no disponible | mistral-5-ecosystem-open-weight-license | GGUF en HF (incluye mmproj y mtp) |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked | 95,2B totales / ~7B activos | no disponible | mistral-5-ecosystem-open-weight-license | HF (modelo base derisked) |

No se dispone de datos de rendimiento comparativo (benchmarks) en la información proporcionada.

## Limitaciones y advertencias

- El modelo ha sido modificado mediante Domain Weight Modification (DWM) para alterar su comportamiento de rechazo; esto puede producir respuestas menos restrictivas que el modelo original, por lo que se recomienda implementar salvaguardas adicionales en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad.
- La longitud de contexto no está disponible en la información proporcionada, lo que impide garantizar el rendimiento en ventanas largas.
- La licencia mistral-5-ecosystem-open-weight-license (license: other) puede imponer restricciones para uso comercial; es necesario revisar el archivo LICENSE.md del repositorio.
- El repositorio contiene únicamente los GGUFs del modelo de texto; para visión y decodificación especulativa es necesario descargar los GGUFs mmproj y mtp por separado desde unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF.
- El tamaño del repositorio (111,4 GB) y de los shards individuales (hasta 49 GB) requiere almacenamiento y ancho de banda considerables.
- No se dispone de información sobre sesgos conocidos, datos de entrenamiento ni evaluación en idiomas distintos del inglés.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Simplepotat/NemoChonk-Nano-95B-A7B-Preview-Derisked-GGUF
- Modelo base: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- GGUF de Unsloth (recetas, imatrix, mmproj y mtp): https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Matriz de importancia de Unsloth: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/main/imatrix_unsloth.gguf_file
- llama.cpp: https://github.com/ggml-org/llama.cpp
