# Pentium95/Swift-Inkling-2-Mini-W4A16-g128-gptq

## Resumen

Swift-Inkling-2-Mini-W4A16-g128-gptq es una recuantización en INT4 GPTQ de ukisai/Swift-Inkling-2-Mini, el ajuste post-entrenamiento de UkisAI sobre Inkling 2 Mini de Thinking Machines Lab orientado a reducir la longitud del razonamiento. El checkpoint lo publica Pentium95 como proyecto personal y su objetivo es que el modelo quepa en una única GPU Ampere de 24 GB, en concreto una RTX 3090 o 3090 Ti, sin renunciar a la torre de visión ni al drafter de decodificación especulativa.

Arquitectura MoE con 26.770.847.232 parámetros totales según los safetensors del repositorio, pipeline image-text-to-text y etiquetas que apuntan a un modo de razonamiento eficiente. La recuantización actúa solo sobre los expertos enrutados: las capas 0-19 pasan de NVFP4 a INT4 grupo 128 asimétrico calibrado con GPTQ, y las capas 20-23 pasan de MXFP8 al mismo INT4. Atención, LM head y embeddings se mantienen en bf16, y el vision tower, el drafter DSpark, routers, norms y controladores de bucle quedan intactos.

Su relevancia es doble: por un lado demuestra que un MoE multimodal con drafter especulativo puede servirse en hardware consumer Ampere, y por otro cuantifica el coste de esa compresión (KL mediana de 0.0024 y 93.0% de acuerdo top-1 frente al original) y el beneficio del post-entrenamiento de Swift en tokens de salida. Requiere el parche de HyperInkling para cargar, porque vLLM estándar no reconoce el formato de los expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) con drafter de decodificacion especulativa DSpark |
| Parametros totales | 26.770.847.232 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 grupo 128 asimetrico GPTQ (empaquetado AWQ para Marlin) en expertos enrutados; bf16 en atencion, LM head y embeddings; INT8 g128 en atencion, head y embeddings y FP8 KV aplicados en carga por HyperInkling |
| Idiomas soportados | no disponible (la calibracion incluye italiano e ingles) |
| Licencia | apache-2.0 (bajo los terminos de licencia de Inkling 2 Mini) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 24 capas, torre de visión y un drafter DSpark para decodificación especulativa. En el checkpoint original los expertos enrutados de las capas 0-19 están en NVFP4 y los de las capas 20-23 en MXFP8; esta recuantización los lleva todos a INT4 grupo 128 asimétrico calibrado con GPTQ, empaquetado al estilo AWQ para que los kernels Marlin puedan ejecutarlo. Atención, LM head y embeddings permanecen en bf16, y en tiempo de carga HyperInkling los convierte a INT8 g128 y activa KV en FP8. Vision tower, drafter, routers, norms y controladores de bucle no se tocan. El resultado ocupa 17 GB en disco frente a los aproximadamente 20 GB del origen.

La calibración usó 275.000 tokens en dos rondas a partir de NousResearch/hermes-function-calling-v1, pixparse/docvqa-single-page-questions, ise-uiuc/Magicoder-Evol-Instruct-110K, wikimedia/wikipedia 20231101.it y HuggingFaceH4/ultrachat_200k, con respuestas generadas por el propio Swift y captura de entradas y routing del MoE antes de aplicar GPTQ experto a experto mediante el directorio `prepare/` de HyperInkling. El proceso se ejecutó sobre los pesos NVFP4/MXFP8 dequantizados, de modo que la referencia de calidad es el checkpoint fuente y no el modelo original sin cuantizar. El post-entrenamiento de Swift, por su parte, es un ajuste de UkisAI sobre Inkling 2 Mini orientado a acortar el razonamiento y las respuestas.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`low`, `medium`, `high` y `max`), con respuestas notablemente más cortas que el modelo original.
- Comprensión de imágenes y documentos: pipeline image-text-to-text, evaluado en DocVQA con salida JSON estricta.
- Tool calling y function calling, con parser dedicado en el servidor (`--tool-call-parser inkling`) y evaluación exacta sobre Hermes.
- Razonamiento matemático de varios pasos, medido en GSM8K.
- Generación de código, con calibración sobre Magicoder-Evol-Instruct-110K.
- Salida estructurada en JSON estricto para extracción de documentos.
- Capacidad multilingüe parcial: la calibración incluye italiano además de inglés, aunque no se detalla la cobertura completa.
- Decodificación especulativa mediante el drafter DSpark incluido en el checkpoint.
- Etiquetas think para separar razonamiento y respuesta, con parser de razonamiento en el servidor (`--reasoning-parser inkling`).

## Casos de uso

- Extracción de datos de documentos en producción: el modelo procesa páginas DocVQA con prompts de unas 5.800 tokens y devuelve JSON estricto o resúmenes en italiano. En la prueba de carga del autor completó 283 peticiones frente a 196 del original en 10 minutos con 6 peticiones en vuelo, gracias a sus 1.110 tokens de salida por petición frente a 1.679.
- Agente con tool calling: el parser `inkling` y la ventana multimodal permiten encadenar llamadas a funciones con argumentos preservados incluso en esfuerzo bajo; la evaluación exacta en Hermes sube al 58,5% frente al 52,5% del original.
- Asistente matemático con respuestas concisas: en GSM8K alcanza 97,5% generando 182 tokens de salida frente a 240 del original, lo que reduce coste por consulta en entornos de alto volumen.
- Automatización de código en pipelines: la calibración con Magicoder y el soporte de tool calling permiten integrarlo en flujos de revisión o generación de parches, con respuestas más breves que abaratan el bucle agéntico.
- Despliegue en estación de trabajo con una sola RTX 3090: al ocupar 17 GB en disco y caber en 24 GB de VRAM, sirve como backend OpenAI-compatible local para prototipos multimodales sin depender de la nube.
- Procesamiento de documentación multilingüe: combinación de extracción estructurada y resumen en italiano sobre lotes de documentos, con menor latencia por petición al reducir tokens de respuesta.
- Evaluación comparativa de cuantizaciones: sirve como referencia reproducible para medir el impacto de INT4 GPTQ en un MoE multimodal con drafter, con métricas KL y batería de calidad incluidas en HyperInkling.

## Benchmarks y rendimiento

Calidad frente al checkpoint fuente, KL forzado por profesor sobre 22 transcripciones reservadas (imágenes, tool calls, código, italiano, chat), una petición a la vez:

| Configuracion | KL mediana | KL media | Acuerdo top-1 |
|---|---|---|---|
| INT4 GPTQ en expertos (este checkpoint) | 0.0024 | 0.098 | 93.0% |
| + INT8 atencion, head, embeddings y FP8 KV (defaults de HyperInkling) | 0.0026 | 0.112 | 92.4% |

Comparativa frente a Inkling 2 Mini original, ambos cuantizados y servidos por HyperInkling a esfuerzo de razonamiento bajo, greedy, 200 elementos por prueba (ruido aproximado de ±1 a 3,5 puntos):

| Metrica | Inkling 2 Mini | Swift (este checkpoint) |
|---|---|---|
| GSM8K | 98.5% | 97.5% |
| Hermes tool calls (exacto) | 52.5% | 58.5% |
| DocVQA como JSON estricto (ANLS) | 94.4% | 93.6% |
| Tokens de salida GSM8K / tools / DocVQA | 240 / 876 / 149 | 182 / 820 / 116 |

Ahorro de longitud sobre los prompts de calibración (73 pares con las mismas preguntas respondidas por el original, en caracteres):

| Esfuerzo de razonamiento | Razonamiento, Swift / original | Respuesta, Swift / original |
|---|---|---|
| low | 0.88 | 0.35 |
| medium | 0.77 | 0.40 |
| default (high) | 0.43 | 0.41 |

## Requisitos de hardware

- VRAM: el checkpoint ocupa 17 GB en disco y está pensado para caber en 24 GB; con INT8 en atención, head y embeddings más FP8 KV aplicados en carga, el margen se reduce pero sigue siendo viable en una RTX 3090 o 3090 Ti.
- GPU soportadas: exclusivamente RTX 3090 y 3090 Ti (Ampere). El autor indica explícitamente que no hay soporte para otras generaciones ni para multi-GPU.
- GPU no soportadas: no se contemplan A100, H100 ni RTX 4090; los kernels y el parche de HyperInkling están orientados a Ampere.
- Despliegue: HyperInkling (clonar el repositorio, ejecutar `scripts/wizard.py` respondiendo la opción c) a la primera pregunta, y `docker compose up -d`). El servidor es compatible con OpenAI (`/v1`, modelo `inkling-2-mini`) con parsers de tool calls y razonamiento.
- vLLM estándar no puede cargar el modelo: requiere el parche de HyperInkling, apoyado en los PRs #69028, #69165 y #70581 de vLLM.
- Throughput: en la prueba de extracción de documentos (~5.800 tokens de prompt, esfuerzo bajo, 6 peticiones en vuelo durante 10 minutos) completó 283 peticiones frente a 196 del original, a la misma velocidad por paso.
- Latencia por paso: no disponible de forma absoluta; el autor remite a la model card del checkpoint hermano y al README de HyperInkling.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Inkling-2-Mini-W4A16-g128-gptq (este) | 26,77 B | no disponible | GSM8K 97,5%; Hermes 58,5%; DocVQA 93,6% | apache-2.0 | Hugging Face, requiere HyperInkling |
| ukisai/Swift-Inkling-2-Mini (fuente) | no disponible | no disponible | Referencia de calidad; salidas mas largas | apache-2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (original) | no disponible | no disponible | GSM8K 98,5%; Hermes 52,5%; DocVQA 94,4% | licencia Inkling 2 Mini | Hugging Face |
| Pentium95/Inkling-2-Mini-W4A16-g128-gptq (hermano) | no disponible | no disponible | Misma receta sobre el modelo sin post-entrenamiento Swift | apache-2.0 | Hugging Face, requiere HyperInkling |

No se dispone de datos de benchmarks de modelos de otros autores en la información proporcionada, por lo que la comparación se limita a los checkpoints de la misma familia.

## Limitaciones y advertencias

- Proyecto personal sin compromiso de soporte; el propio autor lo declara así.
- Solo funciona en RTX 3090 y 3090 Ti: no hay soporte para otras generaciones de GPU ni para multi-GPU.
- No carga en vLLM estándar; necesita el parche de HyperInkling y los PRs de vLLM indicados.
- La cuantización introduce degradación medible: KL media de 0.098 y acuerdo top-1 del 93,0% frente al fuente, con caídas de 1,0 punto en GSM8K y 0,8 en DocVQA respecto al original.
- El post-entrenamiento de Swift prioriza brevedad: a esfuerzo bajo la respuesta se reduce al 35% en caracteres, lo que puede eliminar matices o justificaciones que el usuario espere.
- Riesgo de alucinación inherente a los modelos generativos, no cuantificado en la información disponible.
- Idiomas soportados no documentados; la calibración solo cubre inglés e italiano, por lo que el rendimiento en castellano no está verificado.
- Longitud de contexto no disponible en la información proporcionada.
- La licencia apache-2.0 aplica a la contribución de UkisAI, pero el modelo queda sujeto a los términos de licencia de Inkling 2 Mini; conviene revisarlos antes de un uso comercial.
- El repositorio tiene 17 descargas y 0 likes en el momento de la consulta, señal de adopción muy temprana y poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Pentium95/Swift-Inkling-2-Mini-W4A16-g128-gptq
- Modelo base: https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint hermano: https://huggingface.co/Pentium95/Inkling-2-Mini-W4A16-g128-gptq
- Repositorio de despliegue: https://github.com/Pento95/HyperInkling
- PR de vLLM #69028: https://github.com/vllm-project/vllm/pull/69028
- PR de vLLM #69165: https://github.com/vllm-project/vllm/pull/69165
- PR de vLLM #70581: https://github.com/vllm-project/vllm/pull/70581
- Enfoque de portado HyperQwen: https://github.com/syv-ai/HyperQwen
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- UkisAI: https://ukisai.com
