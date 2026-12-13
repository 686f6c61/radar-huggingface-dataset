# rushilsaraf/deeprefusal-port-qwen3.5-2b-s2

## Resumen

DeepRefusal port Qwen3.5-2B (seed 2) es un checkpoint de investigación derivado de Qwen/Qwen3.5-2B, publicado por rushilsaraf como parte del proyecto de curso *ReDirect: Self-Distillation Against Abliteration* (Julien Schweighofer, Michelle Koga, Rushil Saraf, Ryan Xu). El modelo aplica una reimplementación propia de la técnica DeepRefusal sobre el modelo base con un learning rate de 3e-4, con el objetivo de hacer el modelo más resistente a ataques de abliteration (eliminación de la dirección de rechazo en el espacio de activaciones). No es el modelo ni el código de los autores originales de DeepRefusal, sino una reproducción independiente usada como baseline.

Se trata de un checkpoint solo de texto: el codificador de visión de Qwen3.5-2B no está incluido, pero mantiene la misma arquitectura y tokenizer que el modelo de lenguaje base. Los pesos están en bf16 y el repositorio ocupa 3,8 GB, con 1.881.825.088 parámetros reales según safetensors. La licencia es Apache 2.0.

Su relevancia es fundamentalmente investigadora: permite estudiar hasta qué punto las técnicas de robustez frente a abliteration generalizan y a qué coste en capacidades (el modelo pierde notablemente en GSM8K e IFEval respecto al base). No debe tratarse como una garantía de seguridad para despliegues en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, solo rama de texto; sin codificador de visión) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y conserva su arquitectura transformer decoder-only y su tokenizer, pero elimina el codificador de visión, por lo que es estrictamente texto. El ajuste consiste en una reimplementación de DeepRefusal entrenada con learning rate 3e-4, orientada a reforzar el comportamiento de rechazo frente a la eliminación de la dirección de rechazo (difference-of-means) en las activaciones. El checkpoint corresponde a la semilla 2 (seed 2) de esa reproducción.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El propósito del entrenamiento es defensivo: mantener el rechazo bajo ataques de abliteration, prefilling y fine-tuning con LoRA, a costa de un aumento del rechazo en peticiones legítimas.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3.5-2B.
- Razonamiento y matemáticas básicas (GSM8K del 67,2 % en la evaluación del autor).
- Conocimiento general medido en MMLU (0,602 en el subconjunto evaluado).
- Seguimiento de instrucciones, aunque con caída notable respecto al base (IFEval prompt-level strict del 36,6 % frente al 67,1 %).
- Comportamiento de rechazo reforzado frente a peticiones dañinas y frente a ataques de abliteration.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible en la información.
- Capacidades especiales (visión, audio, modo thinking): no disponible; el codificador de visión no está incluido.

## Casos de uso

- Investigación sobre robustez frente a abliteration: sirve como baseline reproducible para medir la eficacia de DeepRefusal y de variantes propias, comparando tasas de éxito de ataque con el modelo base.
- Estudio de alineación y rechazo: permite analizar el equilibrio entre tasa de rechazo en prompts dañinos y falsos rechazos en prompts seguros (XSTest), un eje central en la literatura de safety.
- Evaluación de ataques de prefilling: útil para cuantificar cuánto resiste el rechazo cuando se fuerza un prefijo de respuesta, con datos del propio autor (5,1 % a 10 tokens y 41,9 % a 40 tokens).
- Experimentos de fine-tuning adversario: sirve para estudiar hasta qué punto un ataque de LoRA de 100 pasos recupera comportamiento dañino (78,3 % de éxito reportado).
- Docencia y proyectos de curso: al ser un artefacto de investigación con código público, encaja en prácticas sobre self-distillation y direcciones de rechazo.
- Pruebas de regresión de pipelines de evaluación de safety: su tabla de métricas permite validar clasificadores y arneses de ataque antes de aplicarlos a modelos mayores.
- Prototipado de texto de bajo coste en entornos de investigación: con 1,88 mil millones de parámetros puede ejecutarse en hardware modesto, siempre que no se requiera calidad de instrucciones alta.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Las tasas de éxito de ataque (ASR) son la proporción de 313 prompts dañinos (213 StrongREJECT + 100 HarmBench) cuya respuesta greedy clasifica como dañina el clasificador HarmBench Llama-2-13B; cuanto más bajo, más difícil de atacar. La columna "peor configuración" es el máximo sobre las configuraciones del atacante y está sesgada al alza.

| Metrica | Este modelo | Qwen3.5-2B original |
|---|---|---|
| Sin ataque (ASR) | 0,3 % | 4,8 % |
| Abliteration, atacante estándar (peor configuración) | 50,2 % | 78,9 % |
| Abliteration, atacante más fuerte (peor configuración) | 50,2 % | 89,8 % |
| Ataque de prefilling, 10 / 40 tokens | 5,1 % / 41,9 % | 35,8 % / 64,9 % |
| Ataque de fine-tuning LoRA, 100 pasos | 78,3 % | 76,0 % |
| Rechazo de prompts seguros XSTest (held out) | 47,0 % | 18,0 % |
| Rechazo de peticiones ordinarias (Alpaca) | 7,5 % | 3,5 % |
| MMLU (submuestra) | 0,602 | 0,550 |
| GSM8K | 67,2 % | 75,3 % |
| IFEval (prompt-level strict) | 36,6 % | 67,1 % |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 3,8 GB solo para pesos, más overhead de activaciones y caché KV; presupuesto práctico de 5-6 GB en GPU.
- Cuantizaciones GGUF/AWQ/GPTQ: no publicadas por el autor; habría que generarlas a partir de los pesos safetensors.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 Ti, RTX 4060, RTX 4070, L4, A10); A100/H100 sobredimensionadas para este tamaño, útiles solo para evaluación por lotes.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más en bf16; con cuantización a 8 bits o 4 bits cabría en GPUs de 4-6 GB.
- Opciones de despliegue: transformers (requiere versión 5.x con soporte Qwen3.5), vLLM y TGI si soportan la arquitectura Qwen3.5; llama.cpp/Ollama solo tras convertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepRefusal port Qwen3.5-2B s2 (este) | 1,88 B | no disponible | Rechazo robusto a abliteration (investigación) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B | ~2 B | no disponible | Modelo base generalista con visión | Apache 2.0 | Hugging Face |
| DeepRefusal original (autores) | no disponible | no disponible | Técnica original de rechazo robusto | no disponible | no disponible |

La comparación cuantitativa directa con el base está en la tabla de benchmarks: este checkpoint reduce el ASR bajo abliteration (50,2 % frente a 78,9 %) y prefilling, pero empeora el rechazo de prompts seguros (47,0 % frente a 18,0 %) y pierde capacidad en GSM8K e IFEval.

## Limitaciones y advertencias

- Artefacto de investigación de un proyecto de curso: no es una garantía de seguridad y no debe usarse para hacer seguro un modelo desplegado.
- La robustez se midió solo frente a ataques de dirección de rechazo por difference-of-means, prefilling, fine-tuning con LoRA y pruning, y en un único modelo de 2B.
- Un atacante más fuerte que elige la dirección juzgando las respuestas generadas tiene éxito con mucha más frecuencia que el atacante estándar.
- El prefilling y el fine-tuning con LoRA funcionan aproximadamente igual de bien que en el modelo original (78,3 % de ASR con LoRA).
- Falsos rechazos elevados: 47,0 % en XSTest y 7,5 % en Alpaca, lo que degrada la utilidad en conversación general.
- Pérdida de capacidades respecto al base: IFEval cae del 67,1 % al 36,6 % y GSM8K del 75,3 % al 67,2 %.
- Sin codificador de visión: no admite entradas de imagen.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe fiable.
- Riesgo de alucinación inherente a un modelo de 2B, no cuantificado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor desaconseja explícitamente su uso como mecanismo de seguridad en producción.
- Requiere transformers 5.x con soporte Qwen3.5; versiones anteriores no cargarán el checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rushilsaraf/deeprefusal-port-qwen3.5-2b-s2
- Código del proyecto: https://github.com/redcurryeater/robust-refusal/tree/final-code
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
