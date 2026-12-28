# stegsoph/llama-3.1-8b-gsm8k-unik-0.1-lora

## Resumen

`stegsoph/llama-3.1-8b-gsm8k-unik-0.1-lora` es un adaptador LoRA (PEFT) publicado por el usuario stegsoph sobre el modelo base `meta-llama/Llama-3.1-8B`. Se trata de un ajuste fino orientado a la resolución de problemas aritméticos de GSM8K, realizado durante 200 pasos de optimización con tokenizaciones Uniform-K (UniK) a un valor de α = 0,1. El adaptador se distribuye en formato safetensors y ocupa 0,1 GB, lo que confirma que se trata únicamente de los pesos del adaptador y no del modelo completo.

Su relevancia radica en que acompaña al artículo "Stochasticity in Tokenization Improves Robustness" (arXiv 2604.16037), que estudia cómo la variabilidad introducida en la tokenización (UniK) puede mejorar la robustez del modelo en tareas matemáticas. El adaptador está pensado para cargarse sobre Llama 3.1 8B y evalúa el efecto de esa estrategia de tokenización en un conjunto concreto como GSM8K, por lo que su interés es principalmente experimental y de investigación más que de producción generalista.

El modelo se ofrece con la misma licencia que el base (`llama3.1`), sin datos declarados de idiomas y con un uso previsto muy acotado: generar la respuesta a problemas GSM8K siguiendo el formato `Question: <problema>\nAnswer:` y leer el número final tras `####`. No se han publicado resultados de benchmarks ni detalles sobre la composición exacta del dataset de entrenamiento más allá de su origen en `openai/gsm8k`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Llama 3.1 8B |
| Parametros totales | No disponible (solo se distribuye el adaptador LoRA de 0,1 GB; los del base son ~8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del base Llama 3.1 8B: hasta 128K tokens, no confirmado en esta ficha) |
| Tipos de cuantizacion | No disponible para el adaptador; el base admite cuantizaciones estándar de Llama 3.1 (no confirmado) |
| Idiomas soportados | No disponible |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | peft |
| Modelo base | meta-llama/Llama-3.1-8B |
| Repositorio | 0,1 GB |
| Datasets | openai/gsm8k |
| Pipeline | text-generation |
| Articulo asociado | arXiv 2604.16037 |
| Descargas / likes | 0 / 0 |
| Creado / actualizado | 2026-12-28 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-llama/Llama-3.1-8B`, un transformer decoder-only con atención estándar. La model card no detalla qué módulos internos se adaptan ni el rango y alpha de las matrices LoRA, más allá de indicar que se entrenó con Uniform-K (UniK) tokenizations con α = 0,1.

El entrenamiento consistió en 200 pasos de optimización sobre ejemplos de GSM8K, según la model card. No se especifican hiperparámetros (learning rate, batch size, número exacto de tokens, método de optimización como RLHF o DPO), ni la composición del dataset más allá de `openai/gsm8k`. La innovación técnica declarada es el uso de tokenizaciones estocásticas Uniform-K durante el entrenamiento, en línea con el artículo arXiv 2604.16037, que estudia cómo la estocasticidad en la tokenización mejora la robustez. No se incluya información adicional sobre procesos de decodificación especulativa, atención lineal u otros mecanismos.

## Capacidades

- Generación de texto en inglés (idiomas no declarados en la model card).
- Resolución de problemas aritméticos de estilo GSM8K mediante razonamiento paso a paso.
- Formato de prompt específico: `Question: <problema>\nAnswer:` y lectura del número final tras `####`.
- No hay evidencia declarada de soporte de tool calling, function calling, agentes o razonamiento multi-paso fuera del formato GSM8K.
- No se declaran capacidades multimodales (visión, audio) ni modo de pensamiento.
- Capacidades multilingües no disponibles.

## Casos de uso

- Investigación sobre robustez en tokenización: cargar el adaptador sobre Llama 3.1 8B para reproducir experimentos del artículo y comparar con tokenizaciones deterministas.
- Evaluación de adaptadores LoRA en tareas aritméticas: usar el modelo como punto de partida para estudiar el efecto de UniK en GSM8K en entornos controlados.
- Prototipado académico de pipelines de evaluación matemática: emplear el adaptador para generar respuestas con el formato GSM8K y medir consistencia.
- Comparación de métodos de ajuste fino: servir como baseline LoRA de 200 pasos para comparar con otros adaptadores entrenados en el mismo dataset.
- Generación de demostraciones de razonamiento aritmético en entornos de laboratorio: únicamente con el prompt y formato indicados por el autor.
- Reproducibilidad de resultados: al ocupar 0,1 GB y depender del modelo base, permite replicar fácilmente el setup en máquinas con un solo GPU moderado, siempre que se cargue primero Llama 3.1 8B.
- No se recomienda su uso en producción generalista dado el alcance limitado (GSM8K, 200 pasos, sin benchmarks publicados).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la model card. Depende del modelo base Llama 3.1 8B (aproximadamente 16 GB en FP16 y 5-6 GB en cuantizaciones de 4 bits, valores generales del base, no declarados aquí).
- GPU recomendadas: no disponible para el adaptador; el base se despliega típicamente en A100, H100, L40S o RTX 4090 (según cuantización), sin confirmación específica en esta ficha.
- Cabe en GPU de consumo: no confirmado; el adaptador en sí (0,1 GB) cabe en cualquier GPU, pero el base 8B requiere al menos una GPU de 16 GB en FP16 o cuantización de 4 bits en GPUs de 8-12 GB.
- Opciones de despliegue: PEFT + transformers; vLLM, llama.cpp, Ollama o TGI no están declarados como soportados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stegsoph/llama-3.1-8b-gsm8k-unik-0.1-lora (este) | Adaptador LoRA sobre 8B | No disponible | No publicado | llama3.1 | HF |
| meta-llama/Llama-3.1-8B (base) | ~8B | Hasta 128K (según documentación oficial del base) | No disponible en esta ficha | llama3.1 | HF |
| Otros adaptadores LoRA sobre Llama 3.1 8B para GSM8K | ~8B base | No disponible | No disponible | Variable (según autor) | HF |
| Modelos de 7-8B ajustados en matemáticas (p. ej. variantes fine-tuned de Llama/Mistral) | ~7-8B | Variable | No disponible | Variable | Variable |

No se dispone de datos comparativos de benchmarks en la información proporcionada para establecer diferencias cuantitativas fiables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card; al derivar de Llama 3.1 8B hereda los sesgos del base (no detallados aquí).
- Riesgo de alucinación: el modelo está ajustado en GSM8K y puede producir razonamientos incorrectos fuera de ese dominio; no hay evaluación publicada de fiabilidad.
- Limitaciones de contexto e idioma: los idiomas no están declarados; el formato de prompt está fijado a inglés y al esquema `Question:` / `Answer:` con número tras `####`.
- Restricciones de licencia: licencia `llama3.1`, que impone condiciones de uso (incluidos requisitos de atribución y política de uso aceptable de Llama), lo que puede limitar usos comerciales sin revisión previa.
- Caveats para producción: solo 200 pasos de optimización, sin benchmarks, sin métricas de latencia y con un propósito experimental; no está pensado para uso generalista ni para aplicaciones sensibles.
- Cualquier uso requiere cargar primero el modelo base `meta-llama/Llama-3.1-8B`, con los requisitos de hardware y aceptación de licencia correspondientes.

## Enlaces

- Hugging Face: https://huggingface.co/stegsoph/llama-3.1-8b-gsm8k-unik-0.1-lora
- Artículo: https://arxiv.org/abs/2604.16037 (Stochasticity in Tokenization Improves Robustness)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
