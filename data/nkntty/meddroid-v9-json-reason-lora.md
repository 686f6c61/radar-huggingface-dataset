# nkntty/meddroid-v9-json-reason-lora

## Resumen

meddroid-v9-json-reason-lora es un adaptador LoRA publicado por el usuario nkntty en Hugging Face. No se trata de un modelo completo, sino de un conjunto de pesos de ajuste fino (adapter) que debe cargarse sobre el modelo base unsloth/medgemma-4b-it-unsloth-bnb-4bit, una version cuantizada a 4 bits del modelo MedGemma 4B de Google, orientado al dominio medico. El adaptador se ha entrenado mediante SFT (supervised fine-tuning) con las librerias TRL y Unsloth, segun las etiquetas del repositorio.

El nombre del repositorio sugiere un ajuste orientado a producir razonamiento estructurado en formato JSON, probablemente para extraccion de informacion clinica o generacion de respuestas con justificacion paso a paso. Sin embargo, la model card es una plantilla sin rellenar: el autor no ha documentado el dataset de entrenamiento, los hiperparametros, la licencia ni los idiomas soportados. Cualquier uso en produccion requiere validacion propia.

El modelo es relevante para desarrolladores que quieran experimentar con ajuste fino de MedGemma en tareas de razonamiento estructurado, pero su estado de documentacion es practicamente nulo y su adopcion es inexistente (0 descargas, 0 likes en el momento de la consulta). Debe tratarse como un artefacto experimental, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (MedGemma 4B) con adaptador LoRA sobre el modelo base |
| Parametros totales | 4 000 millones (modelo base MedGemma 4B); parametros del adaptador LoRA no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base MedGemma 4B soporta contexto nativo de 128 000 tokens, segun la documentacion de Google; verificar contra el modelo base) |
| Tipos de cuantizacion | el modelo base esta cuantizado a 4 bits (bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft 0.22.0 (compatible con transformers, trl, unsloth) |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MedGemma 4B, un modelo de la familia Gemma 3 de Google ajustado para el dominio medico. La arquitectura subyacente es un transformer decoder-only con atencion multi-cabeza y ventana de contexto larga (128 000 tokens en el modelo base original). El adaptador LoRA introduce matrices de bajo rango en las capas del transformer, lo que permite un ajuste eficiente en memoria y computo.

El entrenamiento se realizo mediante SFT (supervised fine-tuning) con TRL y Unsloth, segun las etiquetas del repositorio. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni los hiperparametros empleados. El nombre "json-reason" sugiere que los datos de entrenamiento contienen ejemplos de razonamiento estructurado en JSON, probablemente para tareas de extraccion de entidades clinicas o generacion de informes con campos definidos. No se ha documentado ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto en el dominio medico, heredada del modelo base MedGemma 4B.
- Razonamiento estructurado en formato JSON, segun el nombre del repositorio y la orientacion aparente del ajuste.
- Comprension de imagenes medicas y texto clinico (capacidad multimodal del modelo base MedGemma; no confirmada en el adaptador).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el formato JSON podria facilitar pipelines de extraccion, pero no hay evidencia publicada.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no documentado.

## Casos de uso

- Extraccion estructurada de informacion clinica: el adaptador podria convertir notas de texto libre en JSON con campos como diagnostico, medicacion y constantes vitales, gracias al ajuste orientado a formato JSON sobre un modelo entrenado en dominio medico.
- Generacion de resumenes de informes radiologicos: MedGemma 4B tiene capacidad multimodal; el adaptador podria usarse para producir resumenes estructurados a partir de hallazgos, aunque la capacidad multimodal del adaptador no esta verificada.
- Prototipado de asistentes clinicos con salida JSON: util para integrar respuestas del modelo en sistemas que requieren esquemas estrictos (FHIR, HL7), siempre con validacion humana.
- Investigacion en ajuste fino eficiente: el repositorio sirve como ejemplo de pipeline LoRA + SFT + Unsloth sobre MedGemma, replicable para otros dominios.
- Clasificacion de texto medico con justificacion: el formato JSON permitiria incluir un campo de razonamiento y otro de etiqueta, facilitando auditoria de decisiones.
- Evaluacion comparativa de adaptadores medicos: util para investigadores que quieran medir el impacto de un ajuste LoRA sobre MedGemma en tareas de razonamiento estructurado, dado el bajo coste de despliegue (0,1 GB de adaptador).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base cuantizado a 4 bits ocupa aproximadamente 2,5-3 GB; con el adaptador LoRA y overhead de activaciones, se estiman 4-6 GB de VRAM para contexto moderado.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100. Cabe en GPUs de consumo con 8 GB o mas, especialmente con cuantizacion adicional del adaptador fusionado.
- Cabe en consumer GPU: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060, RTX 4060 Ti, RTX 4070).
- Opciones de despliegue: transformers + PEFT (carga del adaptador), vLLM (tras fusionar el adaptador con el modelo base), llama.cpp / Ollama (requiere conversion a GGUF del modelo fusionado), TGI (con soporte de adaptadores LoRA).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| meddroid-v9-json-reason-lora | 4B (base) + LoRA | no disponible | no disponible | Hugging Face, 0 descargas | Adaptador experimental sin documentacion |
| MedGemma 4B (Google) | 4B | 128 000 tokens | Gemma Terms of Use | Hugging Face, ampliamente usado | Modelo base multimodal medico |
| Meditron 7B | 7B | 4 096 tokens | Llama 2 license | Hugging Face | Modelo medico basado en Llama 2 |
| BioMistral 7B | 7B | 8 192 tokens | Apache 2.0 | Hugging Face | Modelo medico basado en Mistral |

## Limitaciones y advertencias

- La model card es una plantilla sin rellenar: no hay informacion sobre dataset, hiperparametros, evaluacion ni licencia.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Riesgo de alucinacion elevado en dominio medico; cualquier salida debe ser revisada por profesionales sanitarios.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no se pueden evaluar sesgos demograficos, linguisticos o clinicos.
- Idiomas soportados no documentados; probablemente herede el multilingueismo de Gemma 3, pero sin confirmacion.
- El adaptador depende del modelo base cuantizado a 4 bits de Unsloth; la calidad puede degradarse respecto al modelo original en fp16/bf16.
- Sin adopcion ni validacion comunitaria (0 descargas, 0 likes): no hay evidencia de robustez en produccion.
- El nombre sugiere salida JSON, pero no hay garantia de que el modelo respete esquemas estrictos sin post-procesado.
- No apto para uso clinico directo sin validacion regulatoria y supervision medica.

## Enlaces

- Hugging Face: https://huggingface.co/nkntty/meddroid-v9-json-reason-lora
- Modelo base: https://huggingface.co/unsloth/medgemma-4b-it-unsloth-bnb-4bit
- MedGemma (Google): https://huggingface.co/google/medgemma-4b-it
- Paper de referencia sobre impacto ambiental (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
