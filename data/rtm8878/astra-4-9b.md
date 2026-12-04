# RTM8878/Astra-4-9B

## Resumen

Astra-4-9B es un ajuste fino (finetune) del modelo Gemma 2 9B instruct de Google, publicado por el usuario RTM8878 en Hugging Face. Se ha entrenado partiendo de la versión cuantizada a 4 bits de Unsloth (`unsloth/gemma-2-9b-it-bnb-4bit`), lo que indica un flujo de trabajo orientado a entrenamiento eficiente en memoria con la librería Unsloth y TRL. El autor no documenta el conjunto de datos de ajuste, el objetivo del entrenamiento ni los hiperparámetros utilizados.

El modelo hereda la arquitectura transformer decoder-only de Gemma 2, con aproximadamente 9.000 millones de parámetros y una ventana de contexto de 8.192 tokens en su configuración original. Al estar basado en la variante instruct, incorpora el formato de chat de Gemma 2 y el vocabulario multilingüe del modelo original, aunque la model card declara únicamente el inglés como idioma soportado.

La relevancia de esta ficha es limitada: se trata de una publicación con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentación sobre el proceso de entrenamiento. Resulta útil como ejemplo de finetune ligero con Unsloth sobre Gemma 2, pero no como modelo listo para producción sin una evaluación previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) |
| Parametros totales | ~9.000 millones (heredados de Gemma 2 9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (configuración de Gemma 2 9B; no confirmado en la model card) |
| Tipos de cuantizacion | El modelo base está en bnb-4bit; el repo contiene safetensors (0,5 GB, probablemente adaptadores o pesos parciales) |
| Idiomas soportados | en (declarado en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 2 9B: un transformer decoder-only con atención por ventanas alternada (alternating local/global attention), normalización RMSNorm, activaciones GeGLU y embeddings de atención agrupada (GQA). El modelo base es la variante instruct, ya alineada por Google mediante instrucción y RLHF.

El ajuste fino se realizó con Unsloth y TRL, partiendo de la versión cuantizada a 4 bits del modelo base. La model card indica que el entrenamiento fue "2x más rápido" gracias a Unsloth, pero no especifica el número de tokens de entrenamiento, la composición del dataset, si se aplicó DPO o RLHF adicional, ni la duración del entrenamiento. El tamaño del repositorio (0,5 GB) sugiere que los pesos publicados podrían ser adaptadores LoRA o una versión cuantizada, no el modelo completo en precisión completa.

## Capacidades

- Generación de texto en inglés, heredada de Gemma 2 9B instruct.
- Razonamiento y respuesta a instrucciones en formato de chat de Gemma 2.
- Generación de código y resolución de problemas matemáticos básicos (capacidades del modelo base, no verificadas tras el finetune).
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base no lo declara de forma nativa.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: limitadas al inglés según la model card, aunque el vocabulario de Gemma 2 es multilingüe.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Prototipado de asistentes conversacionales en inglés: el modelo puede gestionar diálogos multi-turno con el formato de chat de Gemma 2, útil para validar flujos antes de pasar a un modelo mayor.
- Experimentación con finetunes ligeros: sirve como referencia para reproducir el pipeline de Unsloth + TRL sobre Gemma 2 9B en 4 bits.
- Generación de texto creativo y resúmenes: adecuado para tareas de redacción en inglés donde no se requiera una precisión factual estricta.
- Educación e investigación: útil para estudiar el efecto de un finetune no documentado sobre un modelo base conocido.
- Base para nuevos ajustes: al estar bajo licencia Apache 2.0, puede reutilizarse como punto de partida para experimentos propios.
- Evaluación comparativa de finetunes comunitarios: permite contrastar el comportamiento de un finetune sin benchmarks frente al Gemma 2 9B original.
- No recomendado para producción sin evaluación previa: la ausencia de datos de entrenamiento y benchmarks impide garantizar calidad o seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: ~18 GB para los 9.000 millones de parámetros.
- VRAM estimada en cuantización 4 bits (GGUF Q4): ~6-7 GB.
- VRAM estimada en cuantización 8 bits: ~10-11 GB.
- GPU recomendadas: A100 40 GB o H100 para FP16; RTX 4090 (24 GB) para FP16 con margen; RTX 3090/4080 para 8 bits.
- Cabe en GPU de consumo: sí, en 4 bits cabe en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 4060, etc.).
- Opciones de despliegue: transformers, text-generation-inference (TGI), llama.cpp, Ollama (previa conversión a GGUF), vLLM.
- Latencia y throughput: no disponibles; dependen del hardware y la cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Astra-4-9B | ~9B | 8.192 (heredado) | Apache 2.0 | Hugging Face, 0 descargas |
| Gemma 2 9B IT (Google) | ~9B | 8.192 | Gemma Terms of Use | Hugging Face, ampliamente usado |
| Llama 3.1 8B Instruct (Meta) | ~8B | 128.000 | Llama 3.1 Community License | Hugging Face, ampliamente usado |
| Mistral 7B Instruct (Mistral AI) | ~7B | 32.000 | Apache 2.0 | Hugging Face, ampliamente usado |

Astra-4-9B comparte arquitectura y tamaño con Gemma 2 9B, pero carece de la documentación, benchmarks y soporte de la versión oficial. Frente a Llama 3.1 8B y Mistral 7B, ofrece menor contexto y ningún dato de rendimiento publicado.

## Limitaciones y advertencias

- Sin benchmarks ni datos de entrenamiento: no es posible evaluar su calidad frente al modelo base.
- Riesgo de alucinación: inherente a los modelos de 9B y no mitigado de forma documentada.
- Sesgos: heredados de Gemma 2 y potencialmente amplificados por un finetune no documentado.
- Idioma: solo se declara inglés; el rendimiento en castellano no está garantizado.
- Contexto limitado a 8.192 tokens, inferior a alternativas como Llama 3.1 8B.
- Licencia Apache 2.0 declarada por el autor, pero el modelo base Gemma 2 está sujeto a los Gemma Terms of Use; conviene verificar la compatibilidad para uso comercial.
- Publicación con 0 descargas y 0 likes: sin validación por parte de la comunidad.
- El repositorio de 0,5 GB sugiere que no contiene los pesos completos; verificar antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/RTM8878/Astra-4-9B
- Modelo base: https://huggingface.co/unsloth/gemma-2-9b-it-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
- Gemma 2 (Google): https://huggingface.co/google/gemma-2-9b-it
