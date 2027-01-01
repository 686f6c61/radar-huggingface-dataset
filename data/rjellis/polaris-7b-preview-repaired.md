# rjellis/Polaris-7B-Preview-Repaired

## Resumen

Polaris-7B-Preview-Repaired es un checkpoint derivado de POLARIS-Project/Polaris-7B-Preview, publicado por el usuario rjellis. Se trata de una edición quirúrgica de pesos en formato BF16 realizada en unos 60 segundos, sin reentrenamiento, sin ajuste fino adicional y sin pasos extra de aprendizaje por refuerzo. El objetivo es corregir la deriva de distribución introducida por el entrenamiento de refuerzo (RLVR) en el modelo original, acercando de nuevo su comportamiento al del modelo base DeepSeek-R1-Distill-Qwen-7B.

El modelo mantiene la arquitectura Qwen2 con 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) y está orientado a generación de texto con razonamiento en cadena de pensamiento y conversación. Su relevancia actual reside en que demuestra una técnica de reparación post hoc (post-hoc repair) capaz de recuperar hasta un 95,5 % de la divergencia KL frente al base en WikiText-2 y un 90 % del rendimiento en IFEval-541, sin necesidad de repetir el coste de entrenamiento por refuerzo.

El modelo se publica bajo licencia Apache-2.0 y solo declara soporte para inglés. El repositorio ocupa 15,2 GB y contiene pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita en la documentación; en evaluaciones se usaron ventanas de hasta 32.768 tokens para AIME |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; cuantizaciones comunitarias no confirmadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen2, heredada de la cadena DeepSeek-R1-Distill-Qwen-7B → Polaris-7B-Preview. El modelo base es una destilación de razonamiento de DeepSeek-R1 sobre Qwen2-7B. El checkpoint Polaris-7B-Preview aplicó entrenamiento de refuerzo con recompensas verificables (RLVR) sobre ese punto de partida, lo que introdujo deriva respecto al modelo original.

La "reparación" de este checkpoint se realizó mediante una edición quirúrgica de pesos en BF16 con una duración de unos 60 segundos, según el autor. No hubo reentrenamiento, ajuste fino ni pasos adicionales de RL. Como calibración se usaron 512 prompts públicos retenidos, disjuntos de todos los benchmarks de evaluación: 192 de instruction-following de entrenamiento (instruction-following train), 192 de UltraChat (UltraChat train), 64 de prosa general y 64 de WikiText-2 (WikiText-2 train). El método intenta restaurar la distribución de salida original del modelo base mientras preserva la capacidad de razonamiento adquirida durante el RL.

El modelo admite dos modos de decodificación relevantes: modo direct-chat (rellenando un bloque vacío de etiquetas think al inicio del prompt para desactivar el razonamiento en cadena, con temperatura 0.0 y hasta 1024 tokens) y modo de razonamiento nativo con generación abierta de etiquetas think hasta 4096 tokens.

## Capacidades

- Generación de texto instructivo y conversacional en inglés.
- Razonamiento en cadena de pensamiento con dos modos: direct-chat (sin razonamiento) y nativo con etiquetas think (hasta 4096 tokens en las evaluaciones).
- Razonamiento matemático de competición: evaluaciones AIME 2024 y 2025 con generación hasta 32.768 tokens.
- Seguimiento de instrucciones verificables: evaluado con IFEval-541.
- Evaluación de conocimiento general en formato direct-chat con MMLU-Pro.
- Capacidad de "reparación" selectiva: el checkpoint mantiene las capacidades del RL mientras reduce la divergencia de distribución frente al base.
- Soporte de tool calling: no disponible de forma explícita en la documentación.
- Capacidades multimodales, audio o visión: no disponibles.
- Multilingüismo: solo inglés declarado.

## Casos de uso

- Razonamiento matemático en producción: procesos de resolución de problemas de tipo competición con ventanas de hasta 32k tokens, usando modo nativo con etiquetas think. Adecuado porque el modelo conserva el 96 % del rendimiento AIME del checkpoint RL (59,58 % frente a 62,08 %).
- Asistentes conversacionales rápidos: usando el modo direct-chat (con bloque vacío de etiquetas think) con temperatura 0.0 y 1024 tokens, se obtiene una respuesta sin cadena de pensamiento con menor latencia, útil para atención al cliente o asistentes de soporte interno.
- Seguimiento de instrucciones en pipelines automatizados: el modelo recupera el 90 % de IFEval-541 respecto al checkpoint RL (288/541 frente a 279/541), lo que lo hace válido para tareas de generación controlada con formatos estrictos.
- Investigación en reparación post hoc: comparar la divergencia KL frente al modelo base (0,00338 frente a 0,07563 en WikiText-2) permite estudiar técnicas de corrección de deriva tras RLVR sin reentrenar.
- Evaluación de la deriva de alineamiento: útil para estudiar cuánto comportamiento se pierde al aplicar RLVR y cuánto se puede restaurar mediante edición de pesos.
- Generación de código: el modelo es base Qwen2 y la variante R1-Distill-Qwen-7B se usa habitualmente para código, pero no hay benchmarks de código específicos en la documentación; úsalo solo tras validación propia.

## Benchmarks y rendimiento

| Benchmark | Base (R1-Distill-Qwen-7B pre-RL) | RL (Polaris-7B-Preview) | Repaired | Nota |
|---|---:|---:|---:|---|
| WikiText-2 KL (FP32 vs Base) | 0,00000 | 0,07563 | 0,00338 | 22,4× menor (-95,5 %) |
| WikiText-2 Perplexity | 35,52 | 50,18 | 36,35 | 94,4 % recuperado |
| UltraChat-200 KL (FP32 vs Base) | 0,00000 | 0,01734 | 0,00133 | 13,0× menor |
| IFEval-541 (direct-chat) | 289/541 (53,4 %) | 279/541 (51,6 %) | 288/541 (53,2 %) | 90,0 % recuperado |
| MMLU-Pro (294) (direct-chat) | 55/294 (18,7 %) | 58/294 (19,7 %) | 54/294 (18,4 %) | -4 vs RL |
| AIME 24+25 (32k, avg@4) | no disponible | 62,08 % (149/240) | 59,58 % (143/240) | 96,0 % conservado (Δ = -2,50 pp) |

Notas de evaluación aportadas por el autor: todas las evaluaciones se ejecutaron en BF16 con prompts canónicos de BOS único y decodificación fija. En AIME se usó vLLM BF16, `max_tokens=32768`, `temperature=0.6`, `top_p=0.95`, `avg@4` (60 problemas × 4 muestras = 240 muestras). En IFEval-541 en modo de razonamiento nativo con generación abierta de etiquetas think hasta 4096 tokens: Base 304 → RL 307 (mediana 850 tokens) → Repaired 293 (mediana 786 tokens).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB de pesos, por lo que se necesita un hardware con al menos ~16-18 GB de VRAM para cargar el modelo en BF16 con margen para la caché KV.
- GPUs recomendadas: A100 40/80 GB, H100 80 GB para producción con contexto largo y throughput alto; RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3090 (24 GB) como alternativa consumer.
- En consumer GPU: cabe en RTX 4090 y RTX 3090 en BF16 con contextos moderados; en GPUs de 16 GB solo cabe si se cuantiza a FP8/INT8 o inferior.
- Opciones de despliegue: Transformers con `device_map="auto"` (mostrado en el quickstart), vLLM (usado por el autor para AIME en BF16), llama.cpp y Ollama mediante conversión a GGUF (no confirmado en la documentación del modelo), TGI (no confirmado).
- Latencia y throughput: no disponibles en la documentación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Polaris-7B-Preview-Repaired (este) | 7,6B | hasta 32k en evaluaciones | AIME 59,58 %; IFEval 288/541 | Apache-2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-7B | 7,6B | no disponible | Base de referencia; IFEval 289/541 en direct-chat | MIT | Hugging Face |
| POLARIS-Project/Polaris-7B-Preview | 7,6B | no disponible | AIME 62,08 %; IFEval 279/541 | no disponible | Hugging Face |
| Qwen2-7B (original) | 7,6B | 32k | Rendimiento general sin RLVR | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos: no disponibles en la documentación; siendo un modelo base Qwen2 en inglés, es previsible que herede sesgos del corpus original.
- Riesgo de alucinación: no se han publicado métricas de fidelidad de atribución; el modo de generación de razonamiento con etiquetas think no garantiza corrección.
- Idiomas: solo inglés declarado; el uso en castellano u otros idiomas no está validado.
- Licencia: Apache-2.0 permite uso comercial, pero es necesario consultar `LICENSE` y `NOTICE` del repositorio para las atribuciones ascendentes de POLARIS y DeepSeek.
- Producción: el repositorio tiene 0 descargas y 0 likes en el momento de la ficha, está recién creado (2027-01-01) y carece de validación comunitaria; trátese como checkpoint experimental.
- Varios resultados de benchmark (MMLU-Pro -4 vs RL; AIME -2,50 pp vs RL) indican que la reparación no recupera completamente las capacidades del RL, aunque sí reduce la deriva de distribución.
- Nota técnica del autor: los prompts de chat deben renderizarse con `add_special_tokens=False` para evitar BOS duplicados con tokenizadores upstream de R1-Distill / Qwen.
- El método de reparación (60 segundos, sin reentrenamiento) no está respaldado por un paper revisado por pares en la información disponible; los resultados deben validarse de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rjellis/Polaris-7B-Preview-Repaired
- Modelo base (Polaris-7B-Preview): https://huggingface.co/POLARIS-Project/Polaris-7B-Preview
- Modelo de partida (DeepSeek-R1-Distill-Qwen-7B): https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Ficheros de licencia y atribución del repositorio: `LICENSE` y `NOTICE` (relativos al repositorio del modelo)
