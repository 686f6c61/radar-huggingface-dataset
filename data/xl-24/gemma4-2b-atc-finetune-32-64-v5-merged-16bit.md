# xl-24/gemma4-2b-atc-finetune-32-64-v5-merged-16bit

## Resumen

El modelo `xl-24/gemma4-2b-atc-finetune-32-64-v5-merged-16bit` es un ajuste fino (finetune) del modelo base `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`, desarrollado por el usuario xl-24 y publicado bajo licencia Apache 2.0. Se trata de un modelo multimodal de tipo image-text-to-text derivado de la familia Gemma 4 de Google, orientado a generación de texto conversacional y tareas que combinan imagen y texto. El nombre del repositorio sugiere un ajuste orientado a control de tráfico aéreo (ATC), aunque la model card no documenta explícitamente el dataset ni el objetivo del entrenamiento.

El modelo cuenta con 5.123.178.051 parámetros totales según los pesos en safetensors, lo que lo sitúa en la gama de 5 mil millones de parámetros, a pesar de la etiqueta "2b" en el nombre del repositorio. El ajuste se realizó con Unsloth y la librería TRL de Hugging Face, lo que según el autor permitió un entrenamiento 2 veces más rápido. Los pesos se distribuyen en formato safetensors de 16 bits (merged), con un tamaño de repositorio de 10,3 GB.

La relevancia de este modelo es limitada y de nicho: se publicó en diciembre de 2026, no tiene descargas ni likes, y la documentación es mínima. Resulta útil como ejemplo de finetune multimodal ligero sobre Gemma 4 con Unsloth, pero carece de benchmarks, de descripción del dataset y de detalles sobre el proceso de entrenamiento, lo que limita su evaluación rigurosa para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Gemma 4 |
| Parametros totales | 5.123.178.051 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos merged en 16 bits; el modelo base se distribuye en bnb-4bit (no se documentan otras cuantizaciones para este finetune) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal de la familia Gemma 4, con capacidad de procesar entradas de imagen y texto (pipeline image-text-to-text). El modelo base es `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`, una versión instruct ya cuantizada a 4 bits por Unsloth. El finetune se realizó con Unsloth y TRL, y posteriormente los pesos se fusionaron (merged) y se exportaron en 16 bits, lo que explica que el repositorio ocupe 10,3 GB para 5,12 mil millones de parámetros.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales. La model card únicamente indica que el entrenamiento fue 2 veces más rápido gracias a Unsloth. No se documentan innovaciones técnicas específicas del finetune (decodificación especulativa, atención lineal, etc.) más allá de las propias del modelo base Gemma 4.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo instruct base.
- Procesamiento conjunto de imagen y texto (image-text-to-text), con capacidad de responder a partir de imágenes.
- Razonamiento multi-turno en formato conversacional.
- No se documenta soporte explícito de tool calling o function calling en la model card.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá de lo heredado del base.
- Capacidades multilingües limitadas al inglés según el campo `language`.
- No se documentan modos especiales (thinking mode, audio) en la información disponible.

## Casos de uso

- Asistente conversacional en inglés sobre Gemma 4: el modelo puede mantener diálogos multi-turno en inglés apoyándose en su naturaleza instruct, adecuado para prototipos de chatbots.
- Procesamiento de documentación técnica con imágenes: al ser image-text-to-text, puede describir o responder preguntas sobre capturas, diagramas o figuras en inglés.
- Experimentación académica con finetunes multimodales: sirve como referencia para reproducir pipelines de Unsloth + TRL sobre Gemma 4.
- Base para nuevos finetunes de dominio específico: al estar en 16 bits y en safetensors, es un punto de partida razonable para ajustes posteriores con LoRA o QLoRA.
- Evaluación comparativa de finetunes comunitarios: útil para estudiar el efecto del merged en 16 bits frente al base en 4 bits.
- Demostraciones locales de multimodalidad: con 5,12 mil millones de parámetros y pesos en 16 bits, puede desplegarse en GPUs de gama alta para pruebas puntuales.
- No se recomienda su uso en producción crítica sin benchmarks ni documentación del dataset, dado el vacío de información.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 10-11 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 16 GB.
- VRAM estimada en cuantización 4 bits (si se genera a partir del merged): aproximadamente 3-4 GB para pesos, más overhead; alrededor de 8 GB en total.
- GPU recomendadas: A100, H100 o L40S para 16 bits con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para 16 bits con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 a 16 bits con margen limitado; en RTX 4080 (16 GB) o superiores si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM; llama.cpp/Ollama requerirían conversión a GGUF, no documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| xl-24/gemma4-2b-atc-finetune-32-64-v5-merged-16bit | 5,12 B | no disponible | Apache 2.0 | Sí (image-text-to-text) | Hugging Face, 0 descargas |
| unsloth/gemma-4-E2B-it-unsloth-bnb-4bit (base) | no disponible | no disponible | Apache 2.0 | Sí | Hugging Face |
| Gemma 4 E2B-it (original de Google) | no disponible | no disponible | Gemma license (no confirmada) | Sí | Hugging Face |

La comparación cuantitativa con alternativas de la misma categoría no está disponible por falta de benchmarks publicados y de datos de contexto del modelo base en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Gemma 4, hereda los sesgos del base, no evaluados en este finetune.
- Riesgo de alucinación: no evaluado; sin benchmarks ni dataset documentado, el riesgo es desconocido y potencialmente alto en dominios especializados.
- Limitaciones de contexto e idioma: solo se declara inglés; la longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Gemma 4, que puede imponer condiciones adicionales no reflejadas en este repositorio.
- Caveats para producción: ausencia total de documentación sobre el dataset de entrenamiento, el proceso de evaluación y los benchmarks; 0 descargas y 0 likes indican falta de validación comunitaria.
- El nombre del repositorio sugiere un dominio ATC (control de tráfico aéreo) sin que la model card lo confirme; no debe asumirse un rendimiento específico en ese dominio.
- El tamaño real (5,12 B) no coincide con la etiqueta "2b" del nombre, lo que puede inducir a error en la planificación de recursos.

## Enlaces

- Hugging Face: https://huggingface.co/xl-24/gemma4-2b-atc-finetune-32-64-v5-merged-16bit
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: no disponible en la información proporcionada
- Paper de Gemma 4: no disponible en la información proporcionada
- Demos: no disponibles
