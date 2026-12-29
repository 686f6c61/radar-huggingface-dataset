# reaperdoesntknow/Qwen3.5-4B-Coder

## Resumen

Qwen3.5-4B-Coder es un checkpoint afinado de Qwen3.5 4B publicado por el usuario reaperdoesntknow sobre el modelo base unsloth/Qwen3.5-4B, distribuido en pesos Safetensors fragmentados para su uso con Transformers. El repositorio registra 4.659.865.088 parametros totales y una arquitectura Qwen3_5ForConditionalGeneration con configuracion de texto y vision, lo que lo convierte en un modelo multimodal image-text-to-text de aproximadamente 4,7 mil millones de parametros.

El nombre del repositorio sugiere un enfoque hacia programacion, pero la model card no documenta dataset de entrenamiento, receta de ajuste fino ni informe de benchmarks, por lo que no hay evidencia publicada de mejora en tareas de codigo respecto al modelo base. Su relevancia actual es como artefacto de experimentacion local: un checkpoint pequeno, con licencia Apache-2.0, compatible con endpoints y con 1.754 descargas registradas en el Hub.

La ficha se limita a los datos verificables del repositorio y de la model card. Cualquier afirmacion sobre rendimiento, calidad de generacion de codigo o capacidades multimodales efectivas queda marcada como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer condicional con configuracion de texto y vision) |
| Parametros totales | 4.659.865.088 (aprox. 4,7 B) |
| Parametros activos | No aplica (no es un modelo MoE segun los metadatos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para este repo; existe un repositorio GGUF separado (qwen3.5-4B-Code-GGUF) cuyo origen de conversion no esta documentado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (dos shards con indice de pesos), tokenizer, processor y chat template incluidos |

## Arquitectura y entrenamiento

El config.json declara la arquitectura Qwen3_5ForConditionalGeneration con subconfiguraciones de texto y vision, lo que indica un modelo multimodal de tipo image-text-to-text. El dtype configurado para el texto es bfloat16; la model card advierte explicitamente de que esto es un valor de configuracion y no una afirmacion de que todos los tensores almacenados tengan ese dtype, ya que la plantilla de exportacion original lo etiquetaba como FP16. El repositorio ocupa 18,7 GB.

En cuanto al entrenamiento, la model card original identifica Unsloth y Hugging Face TRL como herramientas, pero no documenta composicion del dataset, preprocesado, hiperparametros, duracion del entrenamiento ni criterios de seleccion de checkpoint. Tampoco se reporta si hubo RLHF o DPO. El modelo base registrado es unsloth/Qwen3.5-4B, y la configuracion guardada apunta a Transformers 5.3.0, dato que la card presenta como procedencia y no como version minima probada.

## Capacidades

- Generacion de texto en ingles segun los metadatos del repositorio.
- Capacidad de vision declarada por configuracion (pipeline image-text-to-text), sin evaluacion publicada.
- El nombre del repositorio sugiere asistencia a la programacion; no hay evidencia reproducible que lo respalde.
- Compatibilidad con endpoints y con text-generation-inference segun las etiquetas del Hub.
- Uso conversacional mediante el chat template incluido en el repositorio.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Experimentacion local con modelos de 4,7 B: el checkpoint cabe en GPU de consumo y permite probar el flujo completo de Transformers y la arquitectura Qwen3.5 con cuantizaciones de la comunidad.
- Evaluacion comparativa frente al modelo base: util para medir, con harness propio, si el ajuste fino aporta o degrada calidad en generacion de codigo.
- Asistencia de codigo en entornos aislados: dado el aviso de la model card, se plantea para sugerencias que pasan revision humana antes de integrarse, sin ejecucion automatica.
- Generacion de snippets y pruebas unitarias en pipelines de desarrollo internos, siempre con revision y sin acceso a secretos ni sistemas de produccion.
- Prototipado de interfaces image-text-to-text: la configuracion de vision permite explorar el pipeline, aunque no hay rendimiento multimodal publicado que lo respalde.
- Base para ajuste fino posterior: el repo incluye tokenizer, processor y chat template, lo que facilita reentrenar con TRL o Unsloth sobre un modelo de 4,7 B.
- Chat conversacional en ingles en entornos de bajo presupuesto de VRAM, usando el chat template suministrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se suministra ningun benchmark de codigo reproducible, comparacion con baselines ni evaluacion de seguridad, y que la declaracion generica de velocidad de entrenamiento de la plantilla original no se considera un resultado medido para esta release.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 9-10 GB solo para pesos (4,66 B parametros), mas memoria de activaciones y cache KV que dependen del contexto; no disponible un dato oficial.
- GPU recomendadas: no disponible en la model card; por tamano, una GPU de 12-16 GB es el minimo razonable en bfloat16.
- Cabe en GPU de consumo: si en cuantizacion de 4 bits (del orden de 3-4 GB de pesos), aunque no hay datos oficiales de la version cuantizada en este repo.
- Opciones de despliegue: Transformers, text-generation-inference y endpoints compatibles segun las etiquetas; existe un repositorio GGUF separado (qwen3.5-4B-Code-GGUF) para llama.cpp u Ollama, con origen de conversion no documentado.
- Latencia y throughput: no disponible. La model card declara que no afirma que la inferencia, el comportamiento multimodal ni una configuracion de hardware concreta hayan sido probados para esta exportacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reaperdoesntknow/Qwen3.5-4B-Coder | 4,66 B | No disponible | No disponible | Apache-2.0 | Hub, Safetensors |
| unsloth/Qwen3.5-4B (base) | No disponible en la informacion | No disponible | No disponible | No disponible en la informacion | Hub |
| reaperdoesntknow/qwen3.5-4B-Code-GGUF | No disponible | No disponible | No disponible | No disponible en la informacion | Hub, GGUF |

La comparativa con alternativas de la misma categoria no se puede completar con los datos proporcionados; no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; no hay evaluacion de sesgos ni de seguridad.
- Riesgo de alucinacion: la card advierte de que las salidas pueden ser incorrectas, inseguras o incompatibles con las dependencias del proyecto.
- Idioma: solo ingles segun los metadatos; no hay datos de rendimiento en castellano.
- Contexto: la longitud de contexto no esta documentada.
- Vision: la presencia de configuracion de vision no implica rendimiento probado en comprension de imagenes.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base y el derivado no incluyen garantias de calidad; revisar los avisos de uso de Qwen3.5.
- Seguridad en produccion: no ejecutar comandos ni codigo generado con acceso a secretos o sistemas de produccion sin revision previa.
- Trazabilidad: no hay receta de entrenamiento, dataset ni evaluacion; el nombre "Coder" no debe interpretarse como evidencia de mejora en programacion.
- El repo GGUF separado no registra la revision fuente de conversion, por lo que no se puede asumir correspondencia exacta con este checkpoint.
- La version de Transformers (5.3.0) es procedencia, no minimo verificado; comprobar compatibilidad con la version instalada de la arquitectura Qwen3.5.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-4B-Coder
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Repositorio GGUF relacionado: https://huggingface.co/reaperdoesntknow/qwen3.5-4B-Code-GGUF
