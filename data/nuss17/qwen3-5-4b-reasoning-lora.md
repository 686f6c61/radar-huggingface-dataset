# nusS17/qwen3.5-4b-reasoning-lora

## Resumen

`nusS17/qwen3.5-4b-reasoning-lora` es un adaptador LoRA (r=16, alpha=32) desarrollado por el usuario nusS17 sobre el modelo base Qwen/Qwen3.5-4B, orientado a mejorar el razonamiento matemático. Se entrenó mediante SFT con TRL y PEFT sobre 5.000 trazas de razonamiento destiladas de openai/gpt-oss-120b, filtrando únicamente respuestas correctas, con datos derivados de openai/gsm8k y HuggingFaceH4/MATH-500.

El adaptador ocupa 0,2 GB y se distribuye en formato safetensors compatible con PEFT, lo que permite cargarlo sobre el modelo base sin duplicar pesos completos. Según la model card, aporta +3,7 puntos en MATH-500 (de 69,0 a 72,7) y alcanza 95,2 en GSM8K, manteniendo el rendimiento en MMLU (72,3 frente a 70,5 del base), con evaluación en modo "thinking off".

Su relevancia radica en ser un ejemplo de ajuste eficiente de bajo coste (una H100 durante unos 20 minutos) que mejora capacidades matemáticas de un modelo de 4B sin degradar otras tareas, y en documentar de forma transparente los resultados y las limitaciones del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-4B; adaptador de rango r=16, alpha=32, aplicado a todas las capas lineales |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (longitud máxima de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); tamano del repo 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base Qwen/Qwen3.5-4B mediante LoRA con rango 16, alpha 32 y todas las capas lineales adaptadas. El entrenamiento fue un SFT con TRL 1.20 y PEFT 0.22, con longitud máxima de 3072 tokens, batch de 4 con acumulación de gradiente de 4 y tasa de aprendizaje de 1e-4. Se ejecutó en una única H100 (Modal) en aproximadamente 20 minutos.

Los datos consisten en 5.000 trazas de razonamiento (razonamiento más respuesta) destiladas de openai/gpt-oss-120b, conservando solo las respuestas correctas, con origen en los conjuntos openai/gsm8k y HuggingFaceH4/MATH-500. Se probó una etapa adicional de GRPO que no aportó ganancia medible (MATH-500 72,9 ± 1,0), por lo que no se incluyó en la versión publicada. El prompt recomendado por el autor es: "Solve the problem step by step. Put the final answer in \boxed{}."

## Capacidades

- Razonamiento matemático paso a paso, con respuestas finales en formato LaTeX (`\boxed{}`).
- Resolución de problemas de aritmética y matemáticas de nivel escolar y de competición (GSM8K, MATH-500).
- Generación de texto general heredada del modelo base Qwen3.5-4B.
- Capacidad multimodal potencial: la model card usa `AutoModelForImageTextToText` para cargar el base, lo que sugiere soporte de entrada de imagen en el modelo base, aunque no se documenta en el adaptador.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente para el adaptador.
- Capacidades multilingües: no disponibles.
- Modo thinking: el adaptador se evaluó con el modo de razonamiento desactivado ("thinking off"); no hay resultados con thinking activado.

## Casos de uso

- Tutoría matemática automatizada: el adaptador mejora la resolución paso a paso de problemas de aritmética y álgebra, adecuado para plataformas educativas que necesitan explicaciones razonadas con la respuesta final en `\boxed{}`.
- Generación de soluciones en pipelines de evaluación: al integrarse sobre Qwen3.5-4B con PEFT, permite desplegar un modelo de 4B con mejor precisión en MATH-500 (72,7) para benchmarks internos de matemáticas.
- Asistentes de cálculo en aplicaciones de productividad: para hojas de cálculo o herramientas de análisis, el modelo puede resolver problemas verbales y devolver la respuesta en formato estructurado.
- Investigación en destilación de razonamiento: sirve como referencia reproducible de cómo destilar trazas de un modelo grande (gpt-oss-120b) a un modelo de 4B con LoRA de bajo coste.
- Prototipado rápido en entornos con recursos limitados: el adaptador de 0,2 GB se carga sobre el base en una sola GPU, útil para experimentar con ajuste fino sin reentrenar el modelo completo.
- Evaluación comparativa de técnicas de ajuste: el repo documenta que GRPO no aportó mejora sobre SFT, lo que lo convierte en un caso de estudio para decidir estrategias de entrenamiento en modelos pequeños.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluación con thinking off):

| Modelo | MATH-500 (3 seeds) | GSM8K (3 seeds) | MMLU (subconjunto de 1k) |
|---|---|---|---|
| Qwen3.5-4B base | 69,0 ± 0,3 | no disponible | 70,5 |
| + este adaptador | 72,7 ± 0,6 | 95,2 ± 0,2 | 72,3 |

El adaptador mejora MATH-500 en +3,7 puntos (+5,4 % relativo, 12 % menos errores) y no muestra olvido en MMLU. La etapa GRPO adicional alcanzó 72,9 ± 1,0 en MATH-500, sin ganancia medible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para un modelo base de 4B en bfloat16 se requiere aproximadamente 8-10 GB, más el adaptador (0,2 GB). Cifra orientativa, no confirmada por el autor.
- GPU recomendadas: el entrenamiento se realizó en 1× H100 (Modal). Para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: no confirmado; un modelo de 4B en cuantización de 4 bits podría caber en GPUs de 8-12 GB, pero no hay datos publicados.
- Opciones de despliegue: carga mediante `transformers` + `peft` (`PeftModel.from_pretrained`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-4B base | 4B | no disponible | 69,0 ± 0,3 | no disponible | apache-2.0 | Hugging Face |
| Qwen3.5-4B + este LoRA | 4B + adaptador r=16 | no disponible | 72,7 ± 0,6 | 95,2 ± 0,2 | apache-2.0 | Hugging Face (PEFT) |
| Alternativas de 4B con razonamiento matemático | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada; la única comparación documentada es frente al modelo base Qwen3.5-4B.

## Limitaciones y advertencias

- Evaluado únicamente con el modo thinking desactivado; el rendimiento con razonamiento activado no está medido.
- MMLU se evaluó sobre un subconjunto fijo de 1.000 preguntas, no sobre el conjunto completo.
- Los datos de entrenamiento son trazas destiladas de gpt-oss-120b filtradas por respuesta correcta; pueden heredar sesgos y errores del modelo profesor.
- Riesgo de alucinación en problemas matemáticos fuera de la distribución de GSM8K y MATH-500 no cuantificado.
- Idiomas soportados no declarados; el comportamiento multilingüe no está verificado.
- Licencia apache-2.0, permisiva para uso comercial, pero el adaptador depende del modelo base Qwen3.5-4B, cuyas condiciones deben respetarse también.
- Número de descargas muy bajo (12) y sin likes, lo que indica poca validación comunitaria.
- El repositorio tiene 0,2 GB y solo contiene el adaptador; no es un modelo autónomo y requiere el base para funcionar.
- No se documentan soporte de tool calling, agentes ni cuantizaciones específicas.

## Enlaces

- Hugging Face: https://huggingface.co/nusS17/qwen3.5-4b-reasoning-lora
- Repositorio de código: https://github.com/nuss171201/Owen-finetune
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
