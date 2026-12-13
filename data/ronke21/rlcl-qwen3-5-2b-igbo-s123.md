# ronke21/rlcl-Qwen3.5-2B-igbo-s123

## Resumen

rlcl-Qwen3.5-2B-igbo-s123 es un ajuste fino del modelo multimodal Qwen/Qwen3.5-2B, publicado por el usuario ronke21 en Hugging Face. El nombre del repositorio indica que se trata de un experimento de aprendizaje continuo (RLCL, presumiblemente *reinforcement learning with continual learning* o similar) orientado al idioma igbo, con un LoRA fusionado en los pesos base y una etiqueta explícita de "forgetting", lo que sugiere que el trabajo estudia la pérdida de capacidades previas tras el ajuste. El modelo conserva el pipeline image-text-to-text del original, por lo que mantiene la capacidad de procesar imágenes y texto.

Se trata de un modelo pequeño (2.274.069.824 parámetros totales según los safetensors, es decir, aproximadamente 2,27 mil millones) con pesos en formato safetensors y compatibilidad con transformers y endpoints. El repositorio ocupa 4,6 GB y fue creado el 13 de diciembre de 2026. El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de poder descargarlo.

Su relevancia es acotada y de carácter experimental: no cuenta con descargas ni likes, no declara licencia ni idiomas soportados, y su interés principal reside en documentar el efecto del ajuste sobre un idioma de bajos recursos (igbo) y el olvido catastrófico asociado, más que en ofrecer un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5; detalles internos no disponibles |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el nombre sugiere igbo, sin confirmacion oficial) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer multimodal de la familia Qwen3.5 que acepta entradas de imagen y texto. Sobre esa base se aplicó un ajuste fino con LoRA que posteriormente se fusionó en los pesos (etiqueta "lora-merged"), de modo que el artefacto publicado es un checkpoint denso estándar cargable con transformers. La nomenclatura "rlcl" y el sufijo "s123" apuntan a una ejecución concreta (semilla o paso 123) dentro de un protocolo de aprendizaje continuo, probablemente con refuerzo o regularización, sobre datos del idioma igbo.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas más allá de la fusión del adaptador LoRA. La etiqueta "forgetting" en el repositorio indica que el autor mide o documenta el olvido de capacidades del modelo base tras el ajuste, pero no se aportan métricas en la información disponible.

## Capacidades

- Generación de texto conversacional en formato chat, heredada del modelo base Qwen3.5-2B.
- Procesamiento de imágenes junto con texto (pipeline image-text-to-text), incluyendo preguntas y respuestas sobre imágenes.
- Razonamiento y respuesta multi-turno, sujeto a las capacidades del modelo base.
- Soporte de tool calling / function calling: no confirmado para este ajuste concreto; depende de si el modelo base lo conserva tras el entrenamiento.
- Capacidades de agente y razonamiento multi-paso: no confirmadas; el ajuste sobre igbo podría degradarlas (efecto de olvido).
- Capacidades multilingües: el modelo base es multilingüe, pero este ajuste está orientado al igbo y no declara idiomas oficialmente.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como artefacto de estudio para medir cuánto pierde un modelo multimodal al ajustarse sobre un idioma de bajos recursos, comparando sus salidas con las del Qwen3.5-2B original en tareas de visión, código y matemáticas.
- Experimentos de adaptación al igbo: útil para evaluar la calidad de generación y comprensión en igbo en un modelo de 2,27 mil millones de parámetros, como línea base frente a ajustes posteriores.
- Evaluación de técnicas de fusión LoRA: al publicarse con el adaptador ya fusionado, permite reproducir y comparar el comportamiento frente a checkpoints con el adaptador separado.
- Docencia y demostraciones de aprendizaje continuo: adecuado para ilustrar en clase cómo un ajuste pequeño altera las capacidades de un modelo multimodal, con un coste de cómputo bajo.
- Pruebas de pipelines de evaluación multilingüe: integrable en arneses que midan retención de capacidades tras ajustes sucesivos (por ejemplo, comparando s123 con otras semillas del mismo protocolo).
- Prototipado de asistentes de imagen y texto para comunidades igbo-parlantes: con las cautelas propias de un modelo experimental, puede servir para validar casos de uso antes de invertir en un ajuste a mayor escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): en torno a 4,5-5 GB solo para pesos, más overhead de activaciones y del codificador visual; presupuesto práctico de 8-10 GB.
- Cuantización a 8 bits: aproximadamente 2,3-3 GB de pesos; a 4 bits, en torno a 1,2-1,5 GB, aunque no se publican ficheros GGUF oficiales y habría que generarlos.
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para inferencia cómoda en bf16; GPUs consumer de 8-12 GB (RTX 3060 12 GB, RTX 4070) suficientes con cuantización.
- Cabe en GPU consumer: sí, especialmente con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (soporte nativo declarado), vLLM y TGI si la arquitectura Qwen3.5 está soportada por esas herramientas; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rlcl-Qwen3.5-2B-igbo-s123 | 2,27 B | no disponible | imagen-texto | no disponible | gated, 0 descargas |
| Qwen/Qwen3.5-2B (base) | ~2 B | no disponible | imagen-texto | según Qwen (no confirmada aquí) | público |
| Otros ajustes del mismo autor (s-series) | ~2 B | no disponible | imagen-texto | no disponible | presumiblemente gated |

La comparación con alternativas de la misma categoría (ajustes de 2 B para idiomas de bajos recursos) no puede completarse con datos verificables en la información disponible.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face; no es descargable de forma anónima.
- Licencia no declarada: no se puede asumir uso comercial; la licencia del modelo base Qwen3.5-2B podría imponer condiciones adicionales que aquí no se detallan.
- Riesgo de olvido: la propia etiqueta "forgetting" advierte de que las capacidades del modelo base (visión, código, matemáticas, multilingüismo general) pueden haberse degradado tras el ajuste.
- Riesgo de alucinación: inherente a modelos de 2 B; no se aportan evaluaciones de fiabilidad.
- Idiomas no declarados: aunque el nombre indica igbo, no hay confirmación oficial ni cobertura documentada de otros idiomas.
- Sin benchmarks ni model card sustantiva: no hay evidencia publicada de calidad, sesgos o robustez.
- Sin descargas ni validación comunitaria: modelo experimental sin señales de uso en producción.
- Contexto desconocido: no se puede planificar su uso en conversaciones largas sin conocer la ventana real.
- Sesgos: no documentados; los datos de ajuste en igbo podrían introducir sesgos específicos no evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen3.5-2B-igbo-s123
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
