# SicheateR99/qwen3-30b-legal

## Resumen

SicheateR99/qwen3-30b-legal es un fine-tune del modelo Qwen3-32B de Alibaba, publicado por el usuario SicheateR99 en Hugging Face el 27 de diciembre de 2026. El nombre del repositorio sugiere una especialización en el dominio legal, aunque la model card no documenta el conjunto de datos de ajuste, el método de entrenamiento ni los objetivos de la especialización. Se entrenó con Unsloth y la librería TRL de Hugging Face, y parte del checkpoint cuantizado en 4 bits de Unsloth (unsloth/Qwen3-32B-bnb-4bit).

El modelo tiene 32.762.123.264 parámetros y un tamaño de repositorio de 65,5 GB, lo que corresponde a pesos en precisión completa o alta (probablemente bfloat16 dado el volumen), no al checkpoint de 4 bits del que deriva. La ventana de contexto y el resto de especificaciones detalladas no están disponibles en la información publicada.

Su relevancia es limitada por el momento: se trata de un modelo recién subido, con cero descargas y cero likes, sin benchmarks publicados. Es útil como ejemplo de fine-tuning rápido con Unsloth sobre un modelo Qwen3 de 32B para desarrolladores que quieran evaluar el pipeline o reutilizar los pesos con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, no disponible el detalle de capas/atención) |
| Parametros totales | 32.762.123.264 (~32,8B) |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repo; el modelo base era bnb-4bit, los pesos publicados son de precisión alta (safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint Qwen3-32B de Alibaba cuantizado en 4 bits con bitsandbytes y empaquetado por Unsloth (unsloth/Qwen3-32B-bnb-4bit). La model card no detalla la arquitectura más allá de pertenecer a la familia Qwen3, ni documenta la longitud de contexto original ni la composición del dataset de entrenamiento. Los pesos publicados suman unos 32,8B parámetros, lo que indica que el resultado del ajuste se guardó en precisión completa (probablemente bfloat16), no en 4 bits.

El único detalle de entrenamiento explícito es el uso de Unsloth junto con TRL de Hugging Face, con el que se logró un entrenamiento 2 veces más rápido según la model card. No se indica número de tokens, método (SFT, DPO, RLHF), datos utilizados ni si se aplicó alguna técnica de alineación. Tampoco se confirma si el fine-tune es solo de atención (LoRA) o de pesos completos; el tamaño del repo sugiere pesos completos o vendored. No hay innovaciones técnicas destacables documentadas aparte de las heredadas de Qwen3 (cuyo detalle no está incluido).

## Capacidades

- Generación de texto conversacional (etiqueta conversational).
- Compatible con text-generation-inference y transformers.
- Especialización orientada al dominio legal según el nombre del repositorio (no documentada).
- Razonamiento y matemáticas: presumiblemente heredados de Qwen3-32B, aunque no se documentan en esta ficha.
- Tool calling / function calling: no documentado en la model card.
- Agentes y razonamiento multi-paso: no documentado; la familia Qwen3 lo soporta pero esta card no lo confirma.
- Capacidades multilingües: la card declara únicamente inglés (en).
- Modo thinking: no documentado; si el modelo base Qwen3 lo soporta, esta card no lo menciona ni aclara el manejo de las etiquetas think.

## Casos de uso

- Asistente legal interno: usar el modelo para redactar borradores de contratos o resúmenes de cláusulas en inglés; el nombre del repo y la base Qwen3-32B lo hacen adecuado como punto de partida, aunque no hay evaluación que lo respalde.
- Búsqueda y Q&A sobre corpus jurídicos: desplegarlo con vLLM o TGI detrás de un RAG para responder preguntas sobre normativa en inglés, aprovechando que es un modelo de 32B con licencia Apache 2.0 sin restricciones comerciales.
- Clasificación y extracción de entidades legales: afinar o enrutar documentos (demandas, contratos, sentencias) mediante prompts estructurados si se confirma soporte de salidas en formato JSON.
- Generación de código auxiliar para herramientas jurídicas: construir scripts de extracción o parsers de documentos legales, apoyándose en las capacidades de código heredadas de Qwen3.
- Evaluación comparativa de fine-tunes: usar este checkpoint como baseline frente a Qwen3-32B original para medir el efecto del ajuste en el dominio legal antes de invertir en entrenamiento propio.
- Docencia y prototipado en local: como ejemplo reproducible de fine-tuning con Unsloth y TRL, sirve para enseñar el flujo completo de adaptación de un Qwen3-32B con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la card. Como referencia, un modelo de ~32,8B en bf16 requiere aproximadamente 65 GB de VRAM (2 bytes/parámetro); con cuantización a 8 bits bajaría a unos 33 GB y a 4 bits (GPTQ/AWQ) a unos 18-20 GB, aunque estas estimaciones no están confirmadas para este checkpoint concreto.
- GPU recomendadas: para bf16 sin cuantizar, A100 80 GB, H100 80 GB o Multi-GPU (2×RTX 4090). Para cuantizado 4/8 bits, una RTX 4090 24 GB podría encajar el 4 bits con poco margen; A6000 48 GB o dos 4090 para mayor holgura.
- Cabe en consumer GPU: sí, si se cuantiza a 4 bits (RTX 4090 24 GB es el mínimo práctico); en bf16 no cabe en una única GPU de consumo.
- Opciones de despliegue: transformers (declarado), text-generation-inference (tag), vLLM (compatible con Qwen3), llama.cpp/Ollama si se exporta a GGUF previamente, y servidores TRL/Unsloth para fine-tuning adicional.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|
| SicheateR99/qwen3-30b-legal | ~32,8B | no disponible | sin benchmarks | Apache 2.0 | fine-tune reciente, 0 descargas |
| Qwen/Qwen3-32B (base original) | ~32,8B | no disponible en esta ficha | benchmarks públicos de Qwen3 | Apache 2.0 | ampliamente usado |
| unsloth/Qwen3-32B-bnb-4bit (base) | ~32,8B | no disponible | no disponible | Apache 2.0 | cuantizado 4 bits para entrenamiento |
| Otros fine-tunes legales de Qwen3 | no disponible | no disponible | no disponible | variable | no disponible |

En ausencia de benchmarks, la comparación se limita a campos objetivos: este modelo comparte licencia y tamaño con su base, pero la base cuenta con documentación y evaluación pública mientras que este fine-tune no las aporta.

## Limitaciones y advertencias

- Sesgos: no documentados; heredados de Qwen3-32B (inglesa, datos web) y del dataset de ajuste desconocido.
- Riesgo de alucinación: alto en el dominio legal si el modelo no está anclado a fuentes; no hay evaluación que lo mida.
- Idioma: la card declara solo inglés; su uso en español u otros idiomas no está garantizado.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las obligaciones de atribución y el modelo base (Qwen3 en Apache 2.0, sin problema).
- Falta de documentación: no se especifica el dataset de fine-tune, el método (SFT/DPO), la longitud de contexto ni los benchmarks; en producción habría que evaluar el modelo antes de confiar en él.
- Tamaño y estado: apenas publicado (0 descargas, 0 likes) y sin revisión comunitaria; puede ser un experimento personal.
- Contexto y longitudes: no confirmados en esta card, aunque Qwen3-32B suele admitir contextos amplios; no asumir valores sin comprobar.
- Si se usa con el modo thinking de Qwen3, manejar correctamente las etiquetas think para evitar fugas de razonamiento en la salida.

## Enlaces

- [Hugging Face: SicheateR99/qwen3-30b-legal](https://huggingface.co/SicheateR99/qwen3-30b-legal)
- [Modelo base: unsloth/Qwen3-32B-bnb-4bit](https://huggingface.co/unsloth/Qwen3-32B-bnb-4bit)
- [Repositorio de Unsloth](https://github.com/unslothai/unsloth)
