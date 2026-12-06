# voodooquant/Eval-Ar4ikov-Inkling-2-Mini-AWQ-W4A16-ASYM-INT4

## Resumen

Inkling-2-Mini es un modelo multimodal de tipo image-text-to-text desarrollado originalmente por Thinking Machines Lab. Esta ficha concreta, publicada por el usuario voodooquant bajo el identificador `Eval-Ar4ikov-Inkling-2-Mini-AWQ-W4A16-ASYM-INT4`, es una copia de evaluación que fija los pesos ya cuantizados por Ar4ikov en formato AWQ asimétrico W4A16 sobre los expertos enrutados. El propósito declarado de esta copia es servir de referencia reproducible en comparaciones del registro de experimentos PTQR.

El modelo emplea una arquitectura de mezcla de expertos (MoE) con un total de 26.388.641.280 parámetros según los pesos en safetensors, lo que lo sitúa en la categoría de modelos "mini" dentro de las familias MoE actuales. La cuantización INT4 de 4 bits con activaciones en 16 bits (W4A16) reduce el peso del repositorio a 17,3 GB, un tamaño manejable para despliegues en una sola GPU de gama alta o en configuraciones multi-GPU de consumo.

La relevancia de esta ficha es doble: por un lado documenta un checkpoint cuantizado listo para inferencia con la librería transformers y compatibilidad con endpoints; por otro, al ser una copia de evaluación con cero descargas y cero likes, debe tratarse como material de referencia técnica más que como un artefacto de producción consolidado. La licencia Apache 2.0 se mantiene desde el modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, pipeline image-text-to-text |
| Parámetros totales | 26.388.641.280 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | AWQ asimétrico W4A16 (INT4 en pesos, FP16 en activaciones) sobre expertos enrutados |
| Idiomas soportados | inglés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

La información disponible confirma que se trata de un modelo de mezcla de expertos (MoE) con expertos enrutados cuantizados en AWQ asimétrico a 4 bits, manteniendo las activaciones en 16 bits. El pipeline declarado es image-text-to-text, lo que implica capacidad de procesar imágenes junto con texto, aunque la model card no detalla el codificador visual ni la estrategia de fusión multimodal.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El modelo base es `Ar4ikov/Inkling-2-Mini-AWQ-W4A16-ASYM-INT4`, a su vez derivado del original `thinkingmachines/Inkling-2-Mini`. La etiqueta `inkling2_loop` sugiere algún mecanismo de bucle o iteración interna, pero su funcionamiento no está descrito en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento conjunto de imagen y texto (image-text-to-text): descripción de imágenes, respuesta a preguntas visuales y tareas que combinan entrada visual con instrucciones en lenguaje natural.
- Soporte multilingüe, con inglés como idioma principal declarado.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Integración con la librería transformers y pesos en formato compressed-tensors.
- Capacidades de tool calling, agentes o razonamiento multi-paso: no disponible en la información.
- Modo thinking explícito: no disponible en la información.

## Casos de uso

- Descripción automática de imágenes en catálogos de producto: el modelo recibe una imagen y genera descripciones textuales en inglés o en otros idiomas soportados, aprovechando su pipeline image-text-to-text para etiquetado a escala.
- Asistentes conversacionales con entrada visual: integración en interfaces de chat donde el usuario adjunta una captura o fotografía y formula preguntas sobre ella, manteniendo el contexto de la conversación multi-turno.
- Moderación de contenido visual asistida por texto: el modelo puede analizar una imagen junto con una política textual y generar una evaluación en lenguaje natural, útil en pipelines de revisión.
- Extracción de información de documentos escaneados: combinando OCR previo con la entrada de imagen, el modelo responde preguntas sobre el contenido del documento en formato conversacional.
- Evaluación comparativa de cuantizaciones: al ser una copia de evaluación del registro PTQR, sirve para medir el impacto de la cuantización AWQ W4A16 frente al modelo original en tareas de imagen-texto.
- Prototipado de aplicaciones multimodales en investigación: con 17,3 GB de pesos, cabe en una GPU de 24 GB y permite experimentar con inferencia local sin infraestructura de datacenter.
- Generación de texto multilingüe en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su incorporación en productos comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 17,3 GB en INT4; con overhead de activaciones y caché KV, se recomienda un mínimo de 24 GB de VRAM para contextos moderados.
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX 4090 (24 GB) para contextos cortos.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y modelos con 24 GB o más; en GPUs de 16 GB requeriría reducir contexto o aplicar cuantización adicional del caché KV.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; el formato compressed-tensors facilita su carga con vLLM en versiones que soporten AWQ. No se confirma soporte de llama.cpp u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini (original, Thinking Machines) | no disponible | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| Inkling-2-Mini AWQ W4A16 (Ar4ikov) | 26,4 mil millones (según esta copia) | no disponible | Apache 2.0 | safetensors AWQ | Checkpoint cuantizado del que deriva esta ficha |
| Esta copia de evaluación (voodooquant) | 26,4 mil millones | no disponible | Apache 2.0 | safetensors compressed-tensors | Réplica fijada para comparación PTQR |

No se dispone de datos de rendimiento ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización AWQ W4A16 introduce pérdida de precisión respecto al modelo original; no se han publicado métricas de degradación en esta ficha.
- Es una copia de evaluación con cero descargas y cero likes; no debe asumirse mantenimiento ni soporte por parte del publicador.
- No se documentan sesgos conocidos ni evaluaciones de seguridad del modelo cuantizado.
- Riesgo de alucinación inherente a los modelos generativos; sin datos específicos de evaluación en tareas de imagen-texto.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con conversaciones largas o documentos extensos.
- El soporte multilingüe está declarado pero no cuantificado; el inglés es el idioma principal.
- La licencia Apache 2.0 permite uso comercial, pero sigue aplicando la política de uso aceptable del modelo original de Thinking Machines Lab.
- La fecha de creación (2026-12-05) y la ausencia de validación externa aconsejan tratar el artefacto con cautela en producción.

## Enlaces

- [Ficha en Hugging Face de esta copia](https://huggingface.co/voodooquant/Eval-Ar4ikov-Inkling-2-Mini-AWQ-W4A16-ASYM-INT4)
- [Modelo base en Hugging Face](https://huggingface.co/Ar4ikov/Inkling-2-Mini-AWQ-W4A16-ASYM-INT4)
- [Model card del publicador](https://huggingface.co/Ar4ikov/Inkling-2-Mini-AWQ-W4A16-ASYM-INT4/blob/cefb5471184f37ce459877174e234b651f1d4773/README.md)
- [Archivos originales en la revisión cefb547118](https://huggingface.co/Ar4ikov/Inkling-2-Mini-AWQ-W4A16-ASYM-INT4/tree/cefb5471184f37ce459877174e234b651f1d4773)
- [Registro de experimentos PTQR](https://github.com/curvedinf/ptqr/tree/main/experiments)
- [Modelo original de Thinking Machines](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [Política de uso aceptable](https://thinkingmachines.ai/model-acceptable-use-policy/)
