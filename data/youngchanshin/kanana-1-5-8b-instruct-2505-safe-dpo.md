# YoungchanShin/kanana-1.5-8b-instruct-2505-Safe-DPO

## Resumen

Kanana-1.5-8B-Instruct-2505-Safe-DPO es un modelo de lenguaje de 8.030.285.824 parámetros publicado por el usuario YoungchanShin en Hugging Face, distribuido bajo licencia Apache 2.0. Se trata de un ajuste fino (fine-tuning) realizado sobre el propio modelo YoungchanShin/kanana-1.5-8b-instruct-2505-Safe-DPO, que a su vez deriva de la familia Kanana 1.5 de 8B en su variante instruct. La model card indica que el entrenamiento se llevó a cabo con Unsloth y la librería TRL de Hugging Face, lo que sugiere un proceso de ajuste supervisado o preferencias (el sufijo "Safe-DPO" apunta a DPO orientado a seguridad) ejecutado con técnicas de entrenamiento acelerado.

El modelo está etiquetado como arquitectura llama, con pipeline de text-generation y pesos en formato safetensors, y es compatible con text-generation-inference y endpoints. Su relevancia radica en ser un ejemplo de ajuste fino ligero sobre un modelo instruct de 8B con foco declarado en seguridad, aunque la información pública disponible es muy limitada: la model card no documenta datos de entrenamiento, benchmarks ni detalles de la arquitectura más allá de la etiqueta llama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | llama (según etiquetas del Hub) |
| Parametros totales | 8.030.285.824 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantización posterior vía herramientas estándar) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada en las etiquetas del repositorio es llama, un transformer decoder-only. No se dispone de información sobre el número de capas, dimensiones ocultas, mecanismo de atención (MHA/GQA), función de activación ni vocabulario. El tamaño del repositorio es de 16,1 GB, coherente con pesos en precisión bf16/fp16 para 8.030 millones de parámetros (aproximadamente 16 GB).

El entrenamiento documentado se limita a una mención de que el modelo fue ajustado con Unsloth y TRL, lo que indica un fine-tuning eficiente en memoria. El nombre del repositorio incluye "Safe-DPO", lo que sugiere una etapa de optimización directa de preferencias (DPO) orientada a reducir respuestas inseguras, pero no se detallan el dataset, el número de tokens, la composición de los datos ni si hubo etapas adicionales de RLHF o supervisión. El modelo base declarado es el propio repositorio, lo que apunta a una publicación derivada de un checkpoint previo del mismo autor.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta conversational y el pipeline text-generation.
- Ajuste orientado a seguridad (según el sufijo "Safe-DPO" del nombre), presumiblemente para reducir contenido dañino.
- Compatibilidad con text-generation-inference y endpoints de Hugging Face.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: solo inglés declarado.
- No se documenta soporte de etiquetas think ni modos de razonamiento explícito.

## Casos de uso

- Asistente conversacional en inglés: el modelo puede emplearse como chatbot de propósito general en aplicaciones donde el idioma de interacción sea inglés, aprovechando su formato instruct y su ajuste orientado a seguridad.
- Filtrado y moderación de contenido: el ajuste "Safe-DPO" sugiere que puede usarse como componente para generar respuestas más seguras o como base para clasificación de riesgo en pipelines de moderación.
- Generación de texto en aplicaciones de bajo requisito de contexto: para tareas de redacción, resumen o reescritura en inglés donde no se necesite una ventana de contexto extensa (no documentada).
- Base para fine-tuning posterior: al ser un modelo de 8B con licencia Apache 2.0 y pesos safetensors, es adecuado como punto de partida para ajustes específicos de dominio con Unsloth o TRL.
- Experimentación académica en alineación y seguridad: útil como referencia para estudiar el efecto de DPO sobre modelos instruct de 8B.
- Despliegue en entornos con GPUs de gama alta o media: su tamaño permite servirlo con vLLM o TGI en una única GPU de 24 GB o superior (ver requisitos de hardware).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 16 GB solo para pesos, más overhead de KV cache; se recomienda al menos 24 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 8-9 GB; en 4 bits: alrededor de 5-6 GB (estimaciones basadas en el tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090/4080 o superiores para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16 con contexto limitado, y en GPUs de 12-16 GB con cuantización de 4 u 8 bits.
- Opciones de despliegue: text-generation-inference (etiqueta explícita), transformers, vLLM, llama.cpp/Ollama mediante conversión a GGUF, y endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kanana-1.5-8B-Instruct-2505-Safe-DPO (este) | 8,03 B | no disponible | Apache 2.0 | Fine-tuning con Unsloth/TRL, foco en seguridad |
| Llama 3.1 8B Instruct | 8,03 B | 128 K | Llama 3.1 Community License | Modelo de referencia de 8B, ampliamente evaluado |
| Qwen2.5 7B Instruct | 7,6 B | 128 K | Apache 2.0 | Alternativa Apache 2.0 con buen rendimiento multilingüe |
| Mistral 7B Instruct v0.3 | 7,2 B | 32 K | Apache 2.0 | Alternativa Apache 2.0 de tamaño similar |

La comparativa se basa en características públicas de los modelos alternativos; no hay datos de rendimiento del modelo evaluado para comparar empíricamente.

## Limitaciones y advertencias

- Información muy escasa: la model card no documenta datos de entrenamiento, contexto, benchmarks ni evaluaciones de seguridad, lo que dificulta validar su comportamiento en producción.
- Sesgos conocidos: no documentados; al ser un fine-tuning sobre un modelo base no identificado públicamente, los sesgos heredados son desconocidos.
- Riesgo de alucinación: no evaluado; sin benchmarks ni pruebas de fidelidad, debe asumirse riesgo estándar de un modelo de 8B.
- Limitaciones de idioma: solo inglés declarado; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base declarado es el propio repositorio, lo que genera ambigüedad sobre la cadena de licencias original (posiblemente derivado de Kanana 1.5, cuyos términos no se detallan aquí).
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación comunitaria; se recomienda evaluar exhaustivamente antes de usarlo en entornos reales.
- La etiqueta "Safe-DPO" sugiere un ajuste de seguridad, pero no se aportan métricas que lo respalden.

## Enlaces

- Hugging Face: https://huggingface.co/YoungchanShin/kanana-1.5-8b-instruct-2505-Safe-DPO
- Unsloth: https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
