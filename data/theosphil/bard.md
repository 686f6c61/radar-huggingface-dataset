# Theosphil/bard

## Resumen

Bard es un repositorio experimental publicado por el usuario Theosphil (vinculado al proyecto de GitHub TomiwaPhilip/bard) que reúne un conjunto heterogéneo de artefactos de investigación en torno a la generación de poesía y drama en inglés. No se trata de un único modelo monolítico, sino de una colección que incluye transformers entrenados desde cero (2,56M y 4,26M de parámetros), adaptadores LoRA sobre SmolLM2-135M y SmolLM2-360M-Instruct, un adaptador alineado mediante GRPO (Group Relative Policy Optimization) y un corpus procesado de 26.912 muestras de poesía y teatro modernos.

El interés del artefacto es fundamentalmente metodológico: documenta un pipeline completo que va desde el preentrenamiento de modelos minúsculos hasta el ajuste fino con LoRA y la alineación por refuerzo con GRPO, con registros de evolución, métricas de perplejidad y un manuscrito de ejemplo generado combinando varios adaptadores. Resulta relevante para quienes investigan alineación de modelos pequeños, entrenamiento desde cero con recursos mínimos y evaluación mediante jueces automáticos.

El repositorio ocupa aproximadamente 0,3 GB y se distribuye bajo licencia MIT. Los artefactos están en formato safetensors y checkpoints PyTorch, con la librería PEFT como dependencia principal. El idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelos from-scratch) y adaptadores LoRA sobre SmolLM2 (transformer decoder-only) |
| Parametros totales | 2,56M (bard_nano), 4,26M (bard_tiny_v2 y bard_tiny_modern); adaptadores LoRA sobre SmolLM2-135M y SmolLM2-360M-Instruct (tamaño del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors y checkpoints .pt; cuantizacion no documentada) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores), best.pt y checkpoints PyTorch (modelos from-scratch), tokenizer.json, JSONL y bin para datos |

## Arquitectura y entrenamiento

El repositorio combina dos linajes. Por un lado, tres transformers decoder-only entrenados desde cero: bard_nano (2,56M parámetros), bard_tiny_v2 (4,26M parámetros, entrenado sobre un corpus clásico, con perplejidad de validación de 92,4) y bard_tiny_modern (4,26M parámetros, entrenado sobre un corpus moderno de 7,0M tokens, con perplejidad de validación de 65,5). Por otro, adaptadores LoRA sobre SmolLM2: lora_all sobre SmolLM2-135M (perplejidad de validación 17,8), y dos especialistas sobre SmolLM2-360M-Instruct, lora_poet (perplejidad 40,3) y lora_playwright (perplejidad 11,2).

La innovación principal es el pipeline de alineación: el adaptador rl_poet se entrena con GRPO (con kl_beta=0,08) y reporta una mejora del 48% en la recompensa de un juez automático. El corpus de entrenamiento es un dataset procesado de 26.912 muestras de poesía y drama modernos, con particiones train/val en txt, jsonl y bin. Los detalles sobre número total de tokens de preentrenamiento, composición exacta del dataset, uso de RLHF/DPO o técnicas de decodificación especulativa no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto creativo en inglés, con especialización en poesía y drama.
- Adaptadores especialistas diferenciados: poeta (lora_poet) y dramaturgo (lora_playwright).
- Alineación por refuerzo con GRPO para mejorar la calidad de las composiciones poéticas según un juez automático.
- Composición multi-adaptador: el manuscrito de ejemplo combina prosa, drama, poema alineado por RL y una tarjeta de puntuación del juez.
- Entrenamiento desde cero de modelos minúsculos (2,56M y 4,26M parámetros) para experimentación educativa y de investigación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en alineación de modelos pequeños: el adaptador rl_poet con GRPO y kl_beta=0,08 sirve como caso de estudio reproducible para comparar ajuste supervisado frente a optimización por refuerzo en tareas creativas.
- Generación de poesía asistida: usar lora_poet sobre SmolLM2-360M-Instruct para producir borradores poéticos en inglés con una perplejidad de validación de 40,3, adecuado para prototipos de herramientas creativas.
- Generación de diálogo dramático: lora_playwright, con perplejidad de validación de 11,2, es el adaptador más ajustado del conjunto y puede emplearse para generar escenas y réplicas teatrales en inglés.
- Docencia y divulgación sobre transformers: los modelos bard_nano y bard_tiny permiten ilustrar el ciclo completo de entrenamiento (tokenizador, corpus, métricas de perplejidad, registros de evolución) con recursos de cómputo mínimos.
- Construcción de corpus de poesía y drama: el dataset de 26.912 muestras en formatos txt, jsonl y bin puede reutilizarse para entrenar o evaluar otros modelos creativos en inglés.
- Evaluación automática de calidad creativa: el pipeline de juez con GRPO y la tarjeta de puntuación del manuscrito de ejemplo sirven de plantilla para montar evaluaciones automáticas de generación literaria.
- Experimentación con PEFT y LoRA: los adaptadores sobre SmolLM2-135M y SmolLM2-360M-Instruct permiten estudiar el efecto de distintos rangos y especializaciones sobre un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. Las únicas métricas reportadas son perplejidades de validación y una mejora relativa de recompensa:

| Artefacto | Metrica | Valor |
|---|---|---|
| bard_tiny_v2 (from-scratch) | Perplejidad de validacion (corpus clasico) | 92,4 |
| bard_tiny_modern (from-scratch) | Perplejidad de validacion (corpus moderno, 7,0M tokens) | 65,5 |
| lora_all (SmolLM2-135M) | Perplejidad de validacion | 17,8 |
| lora_poet (SmolLM2-360M-Instruct) | Perplejidad de validacion | 40,3 |
| lora_playwright (SmolLM2-360M-Instruct) | Perplejidad de validacion | 11,2 |
| rl_poet (GRPO) | Mejora de recompensa del juez | +48% (kl_beta=0,08) |

## Requisitos de hardware

- Los modelos from-scratch (2,56M y 4,26M de parámetros) caben holgadamente en cualquier GPU consumer e incluso en CPU; el checkpoint completo ocupa del orden de decenas de MB.
- Los adaptadores LoRA sobre SmolLM2-135M y SmolLM2-360M-Instruct requieren cargar el modelo base: SmolLM2-135M en fp16 ocupa unos 270 MB y SmolLM2-360M-Instruct unos 720 MB, por lo que caben en GPUs consumer con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.).
- Para entrenamiento o ajuste fino de los adaptadores, se recomienda una RTX 3090, RTX 4090, A100 o H100, aunque por el tamaño del modelo base una RTX 4090 es más que suficiente.
- Opciones de despliegue: transformers con PEFT para cargar los adaptadores; llama.cpp u Ollama si se convierten los pesos a GGUF (no documentado en el repositorio); vLLM y TGI son compatibles con el modelo base SmolLM2, aunque la carga de adaptadores PEFT requiere verificación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bard (este repositorio) | 2,56M–4,26M from-scratch; LoRA sobre 135M/360M | no disponible | Poesia y drama en ingles, GRPO | MIT | Hugging Face (Theosphil/bard) |
| SmolLM2-135M | 135M | no disponible en esta ficha | Modelo base generalista | Apache 2.0 (segun el modelo base) | Hugging Face (HuggingFaceTB) |
| SmolLM2-360M-Instruct | 360M | no disponible en esta ficha | Modelo base instruido generalista | Apache 2.0 (segun el modelo base) | Hugging Face (HuggingFaceTB) |
| TinyStories-style models | del orden de 1M–10M | no disponible | Generacion de cuentos infantiles | variable | Hugging Face |

La comparación directa con alternativas especializadas en poesía y drama en inglés no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El idioma declarado es únicamente inglés; no hay soporte multilingüe documentado.
- Los modelos from-scratch tienen tamaños de 2,56M y 4,26M de parámetros, insuficientes para razonamiento general o instrucciones complejas; están pensados para experimentación, no para producción generalista.
- Las perplejidades reportadas (por ejemplo 40,3 en lora_poet) son relativamente altas y sugieren una calidad de generación limitada fuera del dominio poético y dramático.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.
- Riesgo de alucinación y de sesgos: no evaluado en la información disponible; al entrenarse sobre un corpus literario moderno, puede reproducir sesgos presentes en dicho corpus.
- La licencia MIT permite uso comercial, pero se recomienda verificar las licencias de los modelos base (SmolLM2) antes de redistribuir adaptadores.
- No hay información sobre longitudes de contexto soportadas, lo que impide garantizar conversaciones multi-turno largas.
- El adaptador rl_poet se evalúa con un juez automático propio; la mejora del 48% no está validada con evaluaciones humanas.
- El repositorio mezcla pesos, datos y registros de evolución; conviene revisar cada subdirectorio antes de usar un artefacto concreto en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Theosphil/bard
- Repositorio en GitHub: https://github.com/TomiwaPhilip/bard
- Modelo base SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Modelo base SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Libreria PEFT: https://github.com/huggingface/peft
