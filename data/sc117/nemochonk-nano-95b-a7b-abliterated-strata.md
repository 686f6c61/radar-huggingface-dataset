# SC117/NemoChonk-Nano-95B-A7B-abliterated-Strata

## Resumen

NemoChonk-Nano-95B-A7B-abliterated-Strata es una variante "abliterated" (sin censura aplicada mediante edición de pesos) del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario SC117 en Hugging Face. Se trata de un modelo de mezcla de expertos (MoE) de la familia Mistral, con 95.000 millones de parámetros totales y aproximadamente 7.000 millones activos por token, capacitado para tareas de imagen-texto-a-texto (pipeline image-text-to-text) y con soporte declarado de contexto largo y visión.

La edición se realiza en el marco de "Strata v3.1": solo se reescriben 45 tensores densos no expertos de los 805 totales, sin tocar los bloques de expertos enrutados MXFP4. Esto significa que el tamaño de los ficheros, las seis secciones del formato y los bytes no objetivo permanecen idénticos al modelo base, sin doble cuantización. El objetivo es eliminar los mecanismos de rechazo del modelo original para usos de red-teaming y desbloqueo de contenido, manteniendo la arquitectura y el rendimiento base.

Es relevante porque combina tres tendencias actuales: modelos MoE eficientes en inferencia, capacidades multimodales (visión) y ediciones de pesos quirúrgicas que preservan el formato y el tamaño original. No obstante, es una publicación de escasa tracción (0 descargas, 1 like en la fecha de consulta) y con licencia restringida, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con soporte multimodal (image-text-to-text) |
| Parametros totales | 95B |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | no disponible (etiquetado como long-context; valor numérico no especificado) |
| Tipos de cuantizacion | Pesos de expertos enrutados en MXFP4; edición in-place sin doble cuantización; pack GSQ-RCO-GGUF disponible |
| Idiomas soportados | zh, en |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (repo de 93,1 GB); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95B parámetros totales con 7B activos por token, de la familia Mistral, orientado a tareas multimodales (image-text-to-text). La variante aquí descrita aplica una edición "abliterated" con la técnica Strata v3.1, que reescribe únicamente 45 tensores densos no expertos (writers) de los 805 tensores del modelo. Los bloques de expertos enrutados, cuantizados en MXFP4, no se modifican, por lo que las seis secciones del formato y el tamaño de los ficheros coinciden con el modelo original.

La edición se realiza en dos packs principales (Ultra y Compact) y emplea un esquema denominado S8_K+FWHT128 sobre los tensores reescritos. No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni detalles adicionales de la arquitectura (por ejemplo, número de expertos, tamaño de la ventana de contexto o mecanismos de atención). El modelo base declara soporte de "mtp" (multi-token prediction) en sus etiquetas, pero no se especifica su implementación en la información disponible.

## Capacidades

- Generación de texto en inglés y chino (zh, en).
- Capacidades multimodales de imagen-texto-a-texto (visión): el pipeline declarado es image-text-to-text.
- Contexto largo (etiqueta long-context; longitud numérica no disponible).
- Inferencia cuantizada a MXFP4 en los expertos enrutados, orientada a reducir consumo de memoria.
- Edición "abliterated" que elimina los mecanismos de rechazo del modelo base, orientada a red-teaming y contenido sin restricciones.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidad de thinking mode, audio u otras: no disponible en la información proporcionada.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo está explícitamente orientado a red-teaming; se usaría para generar prompts adversarios y medir la robustez de otros sistemas frente a contenido no filtrado, aprovechando la edición abliterated para eliminar rechazos.
- Investigación sobre alineación y censura: permite estudiar cómo la edición de 45 tensores densos afecta al comportamiento del modelo frente al base, comparando respuestas con y sin abliteration en el mismo formato y tamaño.
- Procesamiento de documentos con imagen y texto: al ser un modelo image-text-to-text, puede extraer y resumir información de capturas, escaneos o diagramas acompañados de instrucciones textuales en inglés o chino.
- Generación de texto bilingüe inglés-chino: útil para tareas de traducción, resumen o redacción en esos dos idiomas, aunque no hay datos de calidad multilingüe publicados.
- Despliegue en entornos con memoria limitada: con 7B parámetros activos y expertos en MXFP4, es adecuado para servir en GPU de gama alta con cuantización, reduciendo el coste frente a un modelo denso de 95B.
- Experimentación con formatos cuantizados GGUF: el repositorio GSQ-RCO-GGUF permite probar inferencia local con llama.cpp o motores compatibles con GGUF, útil para prototipos en estaciones de trabajo.
- Evaluación comparativa de variantes abliterated: sirve como referencia para comparar técnicas de edición de pesos (Strata v3.1 frente a otras) sin alterar el tamaño ni el formato del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 93,1 GB en safetensors. Con 95B parámetros totales y expertos en MXFP4, el peso en memoria se sitúa en torno a decenas de GB, pero no se ha confirmado una cifra oficial.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del repo (93,1 GB), se requiere hardware de gama alta con al menos ~100 GB de VRAM para cargar el modelo completo en safetensors.
- ¿Cabe en GPU de consumo? No disponible; con 93,1 GB de pesos, no cabe en una RTX 4090 (24 GB) sin cuantización adicional o descarga parcial de expertos.
- Opciones de despliegue: existe un repositorio GGUF (GSQ-RCO-GGUF) compatible con llama.cpp; para safetensors no se especifican motores recomendados (vLLM, TGI, Ollama: no disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-abliterated-Strata | 95B | 7B | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (SC117) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B | 7B | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |
| NemoChonk-Nano-95B-A7B-abliterated-GSQ-RCO-GGUF | 95B | 7B | no disponible | no disponible | Hugging Face (SC117) |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con otros modelos MoE de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- La edición abliterated elimina los mecanismos de rechazo: el modelo puede generar contenido dañino, ilegal o inseguro; debe usarse con supervisión y en contextos controlados.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks; al ser una edición de pesos sin reentrenamiento, el comportamiento factual puede degradarse respecto al base.
- Idiomas limitados a chino e inglés (zh, en); no hay soporte declarado de español.
- Longitud de contexto no especificada numéricamente, pese a la etiqueta long-context.
- Licencia mistral-5-ecosystem-open-weight-license: restringe el uso comercial y exige cumplir sus términos; revisar LICENSE.md antes de producción.
- Publicación con muy poca tracción (0 descargas, 1 like en la fecha de consulta): no hay evidencia comunitaria de estabilidad ni de calidad.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.
- El modelo base es una "Preview": puede no ser una versión final estable.

## Enlaces

- Hugging Face: https://huggingface.co/SC117/NemoChonk-Nano-95B-A7B-abliterated-Strata
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio GGUF: https://huggingface.co/SC117/NemoChonk-Nano-95B-A7B-abliterated-GSQ-RCO-GGUF
- Documentación técnica: https://huggingface.co/SC117/NemoChonk-Nano-95B-A7B-abliterated-Strata/blob/main/TECHNICAL.md
- Checksums: https://huggingface.co/SC117/NemoChonk-Nano-95B-A7B-abliterated-Strata/blob/main/SHA256SUMS.txt
- Model card en chino: https://huggingface.co/SC117/NemoChonk-Nano-95B-A7B-abliterated-Strata/blob/main/README.zh-CN.md
- Licencia: https://huggingface.co/SC117/NemoChonk-Nano-95B-A7B-abliterated-Strata/blob/main/LICENSE.md
