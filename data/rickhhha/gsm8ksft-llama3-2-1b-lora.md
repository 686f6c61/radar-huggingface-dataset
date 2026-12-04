# Rickhhha/gsm8ksft-llama3.2-1B-lora

## Resumen

Este repositorio contiene un adaptador LoRA entrenado sobre el modelo base Llama-3.2-1B, no los pesos completos del modelo. Lo desarrolla Zihang Li (usuario Rickhhha) en el contexto de la asignatura COMS W4705 (Universidad de Columbia), como parte de un ejercicio académico de ajuste supervisado (SFT) sobre el conjunto de datos GSM8K, un benchmark de problemas matemáticos de primaria. El objetivo es evaluar cuánto puede mejorar un modelo pequeño de 1.000 millones de parámetros en razonamiento aritmético mediante un ajuste fino ligero con LoRA.

El adaptador se entrenó en Google Colab sobre una GPU Tesla T4 con precisión float16 y semilla 4705, durante 2 épocas (936 pasos). El resultado medido es una precisión exacta (exact-match) en modo greedy de 36 sobre 200 preguntas del conjunto de test de GSM8K, frente a 0 sobre 200 del modelo base sin ajustar, con un máximo de 300 tokens nuevos por respuesta. Se trata, por tanto, de un artefacto de investigación educativa, no de un modelo orientado a producción.

La relevancia de esta ficha es doble: por un lado, documenta un caso de estudio reproducible de SFT con LoRA sobre un modelo de 1B; por otro, sirve de advertencia sobre las limitaciones de los adaptadores académicos (bajo número de descargas, ausencia de validación externa, licencia heredada de Llama 3.2 y rendimiento todavía muy lejos de un uso fiable en matemáticas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptador LoRA (PEFT) |
| Parametros totales | 1.000 millones en el modelo base; el adaptador LoRA ocupa un espacio reducido (repo de 0,0 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Llama-3.2-1B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion, pero no se documenta aqui) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adaptador LoRA) + tokenizer; requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base coms4705-hewitt/Llama-3.2-1B, una variante de la familia Llama 3.2 de Meta con arquitectura transformer decoder-only de 1.000 millones de parámetros. El ajuste se realiza mediante LoRA (Low-Rank Adaptation) a través de la librería PEFT, lo que congela los pesos del base e inyecta matrices de bajo rango entrenables. El entrenamiento se llevó a cabo en una Tesla T4 de Google Colab con precisión float16 y semilla fija 4705, durante 2 épocas equivalentes a 936 pasos de optimización sobre GSM8K.

El conjunto de datos GSM8K contiene problemas matemáticos de nivel escolar con soluciones paso a paso. La model card menciona además un experimento de RL (0,1 época, 12 pasos) que alcanzó 35/200, ligeramente por debajo del SFT (36/200). No se documentan detalles sobre la composición exacta del dataset de entrenamiento, hiperparámetros de LoRA (rango, alpha, dropout) ni estrategias de RLHF/DPO más allá de la mención al RL. Tampoco se indica si se aplicó decodificación especulativa u otras optimizaciones de inferencia.

## Capacidades

- Generación de texto en inglés, con foco en la resolución de problemas matemáticos de tipo GSM8K.
- Razonamiento aritmético de varios pasos, aunque con precisión limitada (36/200 en exact-match).
- Ajuste fino específico para el formato de respuesta de GSM8K; no se documenta soporte de tool calling ni function calling.
- No se documentan capacidades de agente, multi-step reasoning general ni planificación.
- Capacidades multilingües limitadas al inglés (tag `en`).
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito.
- El adaptador requiere cargar el modelo base Llama-3.2-1B por separado; no es autónomo.

## Casos de uso

- Investigación educativa sobre SFT con LoRA: sirve como referencia reproducible para comparar el efecto de un ajuste ligero sobre un modelo de 1B en una tarea de razonamiento matemático, usando la configuración documentada (T4, float16, semilla 4705).
- Reproducción de experimentos académicos: permite replicar el resultado 36/200 en GSM8K y contrastarlo con la variante RL (35/200) para estudiar la eficiencia de cada enfoque.
- Evaluación de técnicas de ajuste eficiente: útil para medir el coste (936 pasos, 2 épocas) frente a la ganancia en precisión en un modelo pequeño.
- Docencia y formación: ejemplo práctico de carga de un adaptador PEFT con `PeftModel.from_pretrained` y del flujo base + adaptador en Hugging Face.
- Prototipado de asistentes matemáticos de bajo coste: puede integrarse como componente de demostración en un cuaderno o demo, siempre con expectativas de precisión moderadas.
- Análisis de limitaciones de modelos de 1B: útil para estudiar por qué un modelo pequeño sigue fallando en la mayoría de problemas (164/200 sin acierto exacto) pese al ajuste.

## Benchmarks y rendimiento

| Benchmark | Metrica | Base | SFT (este adaptador) | RL |
|---|---|---|---|---|
| GSM8K (primeras 200 preguntas de test) | Exact-match greedy, max 300 tokens nuevos | 0/200 | 36/200 | 35/200 |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1B en float16 requiere aproximadamente 2 GB de pesos; con overhead de activaciones y KV cache, se estima en torno a 3-4 GB, aunque no se documenta oficialmente.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; el entrenamiento se realizó en una Tesla T4.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, siempre que se disponga de suficiente VRAM para el base más el adaptador.
- Opciones de despliegue: transformers + PEFT (flujo documentado); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI con este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rickhhha/gsm8ksft-llama3.2-1B-lora | 1B (base) + LoRA | no disponible | 36/200 (exact-match greedy) | llama3.2 | Hugging Face (9 descargas) |
| coms4705-hewitt/Llama-3.2-1B (base) | 1B | no disponible | 0/200 | llama3.2 | Hugging Face |
| Llama-3.2-1B-Instruct (Meta) | 1B | 128K (según documentación oficial de Meta) | no disponible en esta información | llama3.2 | Hugging Face |

No se dispone de datos comparativos adicionales con otros adaptadores GSM8K de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Precisión muy baja: 36/200 en exact-match implica que falla en el 82 % de los problemas evaluados; no es apto para uso en producción matemática.
- Es un adaptador LoRA, no un modelo completo: requiere cargar el base Llama-3.2-1B por separado y no funciona de forma autónoma.
- Entrenado únicamente en inglés (tag `en`); no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo elevado de alucinación en pasos intermedios de razonamiento, dado el tamaño del modelo y el limitado número de pasos de ajuste.
- Sesgos: no documentados explícitamente, pero heredados del modelo base Llama 3.2 y del dataset GSM8K.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta para Llama 3.2, que incluyen restricciones y obligaciones de atribución.
- Artefacto académico con muy baja adopción (9 descargas, 0 likes) y sin validación externa; no se recomienda su uso en entornos productivos.
- No se documentan hiperparámetros de LoRA ni detalles del dataset, lo que dificulta la reproducibilidad exacta.
- El resultado RL (35/200) se obtuvo con solo 12 pasos, por lo que la comparación con SFT no es concluyente.

## Enlaces

- Hugging Face: https://huggingface.co/Rickhhha/gsm8ksft-llama3.2-1B-lora
- Modelo base: https://huggingface.co/coms4705-hewitt/Llama-3.2-1B
- Documentación de PEFT: https://huggingface.co/docs/peft
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Familia Llama 3.2 de Meta: https://huggingface.co/meta-llama/Llama-3.2-1B
