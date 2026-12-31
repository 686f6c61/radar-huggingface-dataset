# vanshnawander/LLaDA-8B-Instruct-SparseGPT-20

## Resumen

LLaDA-8B-Instruct-SparseGPT-20 es un checkpoint podado del modelo de difusión de texto LLaDA-8B-Instruct, desarrollado por GSAI-ML, y publicado por el usuario vanshnawander en Hugging Face. Se trata de un ejercicio de poda estructurada con patrón 2:10 y objetivo de reducción del 20 %, aplicado mediante la técnica SparseGPT sobre los pesos del modelo base en la revisión `08b83a6feb34df1a6011b80c3c00c7563e963b07`.

El modelo conserva la arquitectura de difusión de texto de LLaDA con 8.015.581.184 parámetros en total, y su interés radica en evaluar cómo afecta la poda estructurada 2:10 al rendimiento de un modelo de difusión en tareas de razonamiento y comprensión del lenguaje. El autor ha publicado métricas de perplexity y de benchmarks estándar (ARC, BoolQ, OpenBookQA, PIQA, Winogrande, tinyGSM8k) sobre el checkpoint podado, lo que permite cuantificar la degradación respecto al modelo original.

Es relevante para investigadores en eficiencia de modelos y en modelos de difusión de texto que quieran analizar la tolerancia a la poda estructurada en este tipo de arquitecturas, aunque no debe considerarse un modelo listo para producción dado que el propio autor indica que la evaluación de benchmarks no se ha ejecutado con los pesos finales y que la licencia no está declarada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión de texto (transformer de difusión) con poda estructurada 2:10 |
| Parametros totales | 8.015.581.184 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (LLaDA 8B usa bloques de generación de 512 tokens según la model card) |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors, presumiblemente BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es LLaDA-8B-Instruct de GSAI-ML, un modelo de lenguaje basado en difusión de texto en lugar de una arquitectura autorregresiva clásica. En este checkpoint concreto se ha aplicado una poda estructurada con patrón 2:10 y un objetivo del 20 % sobre los pesos, mediante SparseGPT. Las estadísticas medidas de la poda se recogen en `pruning_statistics.json` del repositorio. Tras la poda, el autor verificó los pesos y el tokenizer mediante una pasada forward después de recargar el modelo.

No se dispone de información sobre datos de entrenamiento adicionales ni sobre el proceso de poda más allá de lo indicado en la model card. El checkpoint debe cargarse con `transformers.AutoModel.from_pretrained(repo_id, trust_remote_code=True)`, lo que implica código personalizado para la arquitectura de difusión.

## Capacidades

- Generación de texto mediante muestreo por difusión (desnoising iterativo), no autorregresivo.
- Razonamiento y comprensión del lenguaje en inglés, evaluado en ARC, BoolQ, OpenBookQA, PIQA y Winogrande.
- Resolución de problemas aritméticos de primaria en tinyGSM8k (5-shot, 512 tokens de generación con 512 pasos de desnoising).
- Generación de código evaluable con HumanEval (no se han reportado resultados finales en la información disponible).
- Soporte de instrucciones heredado del modelo base LLaDA-8B-Instruct.
- Soporte de tool calling y agentes: no disponible o no verificado en este checkpoint.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación sobre poda estructurada en modelos de difusión: este checkpoint permite analizar cuánto se degrada la perplexity y el rendimiento en benchmarks al aplicar un patrón 2:10, comparando con el modelo original y con otras variantes de poda.
- Estudio de viabilidad de despliegue en entornos con restricciones de memoria: la poda 2:10 puede aprovecharse con kernels dispersos para reducir la huella de memoria y el coste computacional en inferencia, útil para prototipos en GPU de gama media.
- Evaluación de la robustez de arquitecturas de difusión: permite comprobar si los modelos de difusión de texto mantienen capacidades de razonamiento tras una reducción del 20 % de parámetros, algo relevante para decidir estrategias de compresión en futuros modelos.
- Benchmarking comparativo de técnicas de poda: sirve como punto de referencia frente a otras técnicas (magnitude pruning, Wanda, SparseGPT con distintos ratios) para medir qué método preserva mejor las capacidades del modelo base.
- Análisis de perplexity en datos de dominio general: los valores reportados en C4 (20,42) y WikiText-2 (11,21) permiten usar el modelo como baseline en estudios de compresión lingüística.
- Prototipado educativo de modelos de difusión de texto: permite experimentar con la API de `trust_remote_code` y el muestreo por difusión en un entorno de investigación.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint podado con revisión de pesos `f56c3dc9ba0e`, en BF16, seed 42, MC=128, batch size 32, zero-shot salvo tinyGSM8k (5-shot).

| Benchmark | Metrica | Valor |
|---|---|---|
| ppl:c4 | perplexity | 20,415250 |
| ppl:wikitext2 | perplexity | 11,214401 |
| arc_challenge | acc | 0,525597 |
| arc_challenge | acc_norm | 0,550341 |
| arc_easy | acc | 0,793350 |
| arc_easy | acc_norm | 0,770623 |
| boolq | acc | 0,871560 |
| openbookqa | acc | 0,338000 |
| openbookqa | acc_norm | 0,466000 |
| piqa | acc | 0,749728 |
| piqa | acc_norm | 0,752448 |
| tinyGSM8k | exact_match, strict-match | 0,184863 |
| tinyGSM8k | exact_match, flexible-extract | 0,220453 |
| winogrande | acc | 0,677979 |

No se han publicado resultados de HumanEval finales ni comparativas directas con el modelo base o con otros modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8.015.581.184 parámetros en BF16 se requieren aproximadamente 16 GB de VRAM solo para pesos, más overhead de activaciones y del proceso de denoising. No se dispone de datos de cuantización a 8 o 4 bits en el repo.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer de 24 GB (RTX 4090, RTX 3090) para BF16 con margen ajustado. En GPUs de 16 GB no cabe en BF16 sin cuantización.
- Cabe en consumer GPU: sí, en RTX 4090/3090 (24 GB) en BF16; no en GPUs de 16 GB sin cuantización. No se dispone de versiones GGUF publicadas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (método indicado por el autor). vLLM, llama.cpp, Ollama y TGI no están verificados para este checkpoint de difusión.
- Latencia y throughput: no disponible. El muestreo por difusión con 512 pasos de denoising en HumanEval/tinyGSM8k implica un coste computacional alto frente a la generación autorregresiva equivalente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Poda | Licencia | Estado |
|---|---|---|---|---|---|
| vanshnawander/LLaDA-8B-Instruct-SparseGPT-20 | 8.015.581.184 | no disponible | 2:10, 20 % | no disponible | checkpoint de investigación |
| GSAI-ML/LLaDA-8B-Instruct (modelo base) | 8B aprox. | no disponible | no aplica | no disponible | referencia original |
| Otras variantes de poda de LLaDA-8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables con las mismas características de poda estructurada 2:10 sobre LLaDA-8B en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que la evaluación de benchmarks no se ha ejecutado con los pesos finales; los resultados publicados corresponden a una revisión de pesos concreta (`f56c3dc9ba0e`), por lo que pueden no reflejar exactamente el estado actual del repo.
- La licencia no está declarada en el Hub; no se puede garantizar el uso comercial sin consultar la licencia del modelo base GSAI-ML/LLaDA-8B-Instruct.
- Al ser un modelo de difusión de texto, el muestreo requiere múltiples pasos de denoising, lo que incrementa la latencia frente a modelos autorregresivos comparables.
- La poda 2:10 con objetivo del 20 % puede degradar la calidad de generación y el razonamiento; la perplexity en C4 (20,42) y WikiText-2 (11,21) es el único dato objetivo de calidad disponible.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; es un riesgo de seguridad en entornos de producción.
- No se dispone de información sobre idiomas soportados, sesgos, ni robustez frente a alucinaciones.
- El rendimiento en tareas de matemáticas (tinyGSM8k strict-match 0,185) es bajo, lo que sugiere escaso razonamiento matemático tras la poda o propia del modelo base en este formato de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-SparseGPT-20
- Modelo base: https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct
- Datos de poda (referencia en el repo): `pruning_statistics.json`
- Resultados de evaluación (referencia en el repo): directorio `eval/` con JSON por benchmark
