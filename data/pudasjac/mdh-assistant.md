# Pudasjac/mdh-assistant

## Resumen

MDH Assistant es un ajuste fino mediante LoRA del modelo `unsloth/Qwen2.5-0.5B-Instruct`, desarrollado por Jagadish Pudasaini en el marco del curso Senior IT Project de la Mediadesign Hochschule (MDH). Se trata de un ejercicio didáctico de laboratorio, no de un servicio oficial de la institución, cuyo objetivo es demostrar el flujo completo de entrenamiento con Unsloth, PEFT y despliegue en llama.cpp/LM Studio sobre un modelo base muy pequeno.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-0.5B-Instruct, con 494.032.768 parámetros totales y una ventana de contexto de 32.768 tokens en el modelo base. El ajuste se realizó con LoRA de rango 16 y alpha 16, supervisado (SFT), sobre datos no documentados en la model card. Se distribuye en dos formatos: el adaptador LoRA en safetensors y una versión fusionada cuantizada en GGUF Q8_0.

Su relevancia es limitada fuera del ámbito docente: el rendimiento declarado es de 9/13 en el conjunto de desarrollo, lo que refleja un ajuste ligero sobre una base de 0,5B parámetros. Resulta útil como referencia para quienes quieran replicar un pipeline de fine-tuning con Unsloth y desplegar en hardware de consumo, pero no está pensado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | GGUF Q8_0 publicado; el adaptador LoRA en safetensors admite cuantizacion posterior |
| Idiomas soportados | en, de |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA) y GGUF (modelo fusionado Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only con atención completa y 494 millones de parámetros. Sobre esa base se aplicó un adaptador LoRA con rango 16 y alpha 16, entrenado con SFT (supervised fine-tuning) utilizando la librería Unsloth, que optimiza el entrenamiento de adaptadores mediante kernels fusionados y reducción de memoria. El repositorio incluye `trainer_state.json` con el registro de entrenamiento, pero la model card no detalla el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO.

No se documentan innovaciones técnicas propias más allá del uso de LoRA y Unsloth. El despliegue se plantea en dos vías: cargar el adaptador sobre el modelo base con PEFT o Unsloth, o usar directamente la versión fusionada en GGUF Q8_0 con llama.cpp o LM Studio. No se mencionan técnicas de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Comprensión y generación en inglés y alemán, según los idiomas declarados.
- Razonamiento básico y respuesta a instrucciones, limitado por el tamaño de 0,5B parámetros.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Qwen2.5-Instruct lo soporta, pero no se confirma que el ajuste lo preserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Capacidades multilingües: limitadas a en y de según los metadatos.

## Casos de uso

- Docencia y replicación de pipelines de fine-tuning: sirve como ejemplo completo de entrenamiento LoRA con Unsloth y despliegue en GGUF, útil en cursos de IA aplicada.
- Prototipado rápido en local: al caber en cualquier GPU de consumo e incluso en CPU con llama.cpp, permite experimentar con asistentes conversacionales sin infraestructura.
- Pruebas de integración con LM Studio: la versión Q8_0 permite validar flujos de chat en escritorio antes de invertir en modelos mayores.
- Evaluación comparativa de adaptadores: el adaptador LoRA puede cargarse sobre el modelo base para medir el impacto del ajuste frente al original.
- Asistente de demostración en alemán e inglés: para entornos educativos donde se requiera un chatbot ligero en ambos idiomas.
- Base para experimentos de cuantización: al publicarse en safetensors y GGUF, permite comparar calidad y latencia entre formatos en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente declara una puntuación de desarrollo de 9/13, sin detallar el conjunto de evaluación ni las métricas empleadas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en Q8_0 (0,5B parámetros), y en torno a 1-1,5 GB en FP16 para el adaptador más la base.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060 o superiores son suficientes. También funciona en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en iGPU con llama.cpp.
- Opciones de despliegue: llama.cpp, LM Studio (GGUF Q8_0), PEFT o Unsloth para cargar el adaptador sobre el modelo base; vLLM y TGI son compatibles con el modelo fusionado si se convierte a safetensors.
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera latencia de milisegundos por token en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MDH Assistant | 494 M | 32.768 | no disponible | Hugging Face (adaptador + GGUF) |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 360 M | 8.192 | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1,1 B | 2.048 | Apache 2.0 | Hugging Face |

Frente al modelo base, MDH Assistant añade un ajuste específico sin documentar ganancias medibles. Frente a SmolLM2-360M y TinyLlama-1.1B, ofrece mayor contexto que TinyLlama pero menor tamaño que este, y no compite en licencia ni en documentación con las alternativas.

## Limitaciones y advertencias

- Modelo de 0,5B parámetros: capacidad de razonamiento y conocimiento factual muy limitada; propenso a errores en tareas complejas.
- Riesgo elevado de alucinación, especialmente en dominios especializados.
- Conjunto de evaluación reducido (13 ejemplos) y no publicado; el 9/13 no es comparable con benchmarks estándar.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de usarlo en producción.
- Idiomas limitados a inglés y alemán; no se garantiza calidad en castellano.
- Es un ejercicio docente, no un servicio oficial de la MDH; no hay soporte ni mantenimiento garantizado.
- El soporte de tool calling y agentes no está verificado en el ajuste, aunque el modelo base lo soporte.
- No se documenta el dataset de entrenamiento, lo que impide evaluar sesgos y calidad de los datos.

## Enlaces

- Hugging Face: https://huggingface.co/Pudasjac/mdh-assistant
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-0.5B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai
