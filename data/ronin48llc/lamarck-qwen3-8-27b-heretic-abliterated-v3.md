# Ronin48LLC/Lamarck-Qwen3.8-27B-Heretic-abliterated-v3

## Resumen

Lamarck-Qwen3.8-27B-Heretic-abliterated-v3 es un adaptador LoRA (rango 32, alpha 64) publicado por Ronin48LLC sobre el modelo base 0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored, una variante "abliterated" (sin censura) de Qwen3.8-27B. El adaptador se obtuvo mediante un "smoke run" V3 de entrenamiento continuado (continued-pretraining) en tres GPU V100, con el modelo base cuantizado en 4 bits NF4 y cálculo en fp16. Los pesos publicados corresponden al checkpoint-600 de la ejecución `full-smoke`.

El interés de esta ficha es doble: por un lado, documenta un adaptador de dominio muy específico orientado a ciberseguridad y razonamiento temporal; por otro, la propia model card incluye una evaluación honesta y detallada que advierte de que las grandes mejoras aparentes en benchmarks de opción múltiple se deben sobre todo a que el adaptador aprende a responder en formato corto, no a una ganancia real de conocimiento. En la única prueba de formato libre (razonamiento novedoso juzgado por un modelo), el adaptador rinde ligeramente peor que el base (-0,047).

No se dispone de información sobre la arquitectura interna, el tamaño real de parámetros del base, la longitud de contexto ni la licencia. El repositorio ocupa 0,9 GB y contiene únicamente los pesos del adaptador (`adapter_model.safetensors`, 933.959.152 bytes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre un transformer Qwen3.8-27B; detalles del base no disponibles) |
| Parametros totales | no disponible (el base se denomina 27B; el adaptador LoRA es de rango 32, alpha 64) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | entrenado sobre base en 4-bit NF4 con computo fp16; cuantizaciones de inferencia no documentadas |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA); `adapter_model.safetensors` de 933.959.152 bytes, SHA256 `0944637dd8651b5a72704b511ff046321d014b4eff2e38c4c82082b0b857ce6e` |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 y alpha 64 que no modifica los pesos del modelo base. Se entrenó con QLoRA (base en 4 bits NF4, cómputo fp16) mediante un proceso de continued-pretraining ejecutado en tres NVIDIA V100, y el checkpoint liberado es el paso 600 de la ejecución `full-smoke`. El adaptador es específico del base 0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored y, según el autor, no debe cargarse sobre la variante Huihui ni sobre el Qwen/Qwen3.8-27B original.

La model card documenta que el entrenamiento empuja al modelo hacia respuestas cortas y en formato (letras de opción múltiple, respuestas finales tras `####`), lo que explica gran parte de las diferencias observadas en el arnés de evaluación. No se detallan la composición del corpus de entrenamiento, el número de tokens vistos ni si se empleó RLHF o DPO. Tampoco se describe ninguna innovación arquitectónica más allá del propio esquema LoRA/QLoRA.

## Capacidades

- Generación de texto en inglés (idiomas no documentados; los benchmarks están en inglés).
- Razonamiento de formato libre: evaluado con el juez hy4 con "thinking" desactivado sobre 500 sondas de holdout independientes del profesor.
- Conocimiento y preguntas de ciberseguridad: CyberMetric (0,882 sobre 500 ítems) y MMLU de seguridad informática (0,770 sobre 100 ítems).
- Razonamiento temporal: conjuntos de holdout "pre" y "post" (0,445 y 0,563 respectivamente).
- Matemáticas y razonamiento cuantitativo: GSM8K (0,290 sobre 1319 ítems) y subconjuntos de MATH (0,152 y 0,138).
- Seguimiento de formato corto: el adaptador responde en el formato esperado por el arnés (letra de opción múltiple o respuesta final tras `####`), a diferencia del base, que tiende a abrir razonamiento extendido.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multimodales (visión, audio): no documentadas; el pipeline es text-generation.
- Modo "thinking": la model card menciona que el juez hy4 se ejecutó con etiquetas think desactivadas; no se documenta si el adaptador preserva o altera el modo de razonamiento del base.

## Casos de uso

- Evaluación de adaptadores LoRA en investigación: el repositorio incluye `benchmark_base_only.json` con la ejecución emparejada sin adaptador, lo que permite reproducir el análisis de delta base vs. adaptador con el mismo arnés, prompts y decodificación greedy. Es útil como caso de estudio metodológico sobre cómo el formato de evaluación puede inflar deltas aparentes.
- Clasificación y respuesta a preguntas de ciberseguridad en formato de opción múltiple: el adaptador obtiene 0,882 en CyberMetric y 0,770 en MMLU computer security, por lo que puede emplearse en pipelines internos de triaje de preguntas de seguridad donde se requiera respuesta corta y formateada. Conviene verificar que los ítems no solapen con el corpus de entrenamiento.
- Razonamiento temporal sobre eventos con fecha de corte: los conjuntos de holdout pre/post (0,445 y 0,563) sugieren uso en tareas de pregunta-respuesta con referencia temporal, siempre que se valide contra datos no vistos.
- Generación de respuestas matemáticas de formato corto: GSM8K en 0,290 y MATH en torno a 0,14-0,15 lo hacen apto solo para tareas de aritmética sencilla o como componente de un pipeline con verificación externa, no para matemáticas avanzadas.
- Estudio de "abliteration" y alineación: al estar construido sobre una variante abliterated, sirve para investigar cómo el entrenamiento continuado con LoRA interactúa con pesos previamente modificados para eliminar rechazos, y para medir el coste en razonamiento abierto (-0,047 en novel reasoning).
- Base para experimentos de continued-pretraining en hardware limitado: el flujo QLoRA en tres V100 con checkpoint intermedio es replicable para ajustar adaptadores de dominio sobre modelos de ~27B sin GPUs de gama alta.

## Benchmarks y rendimiento

Resultados publicados en la model card (arnés congelado, repartido en tres V100; decodificación greedy; prompts de texto plano sin plantilla de chat):

| Benchmark | Base solo | + adaptador | Delta | n |
|---|---:|---:|---:|---:|
| Novel reasoning, juez hy4 | 0,469 | 0,422 | -0,047 | 500 |
| CyberMetric | 0,484 | 0,882 | +0,398 | 500 |
| MMLU computer security | 0,530 | 0,770 | +0,240 | 100 |
| MMLU security studies | 0,057 | 0,380 | +0,322 | 245 |
| Time holdout, post | 0,279 | 0,563 | +0,284 | 169 |
| Time holdout, pre | 0,225 | 0,445 | +0,220 | 180 |
| GSM8K | 0,031 | 0,290 | +0,259 | 1319 |
| MATH subset500 | 0,050 | 0,152 | +0,102 | 500 |
| MATH clean428 | 0,030 | 0,138 | +0,107 | 428 |

El autor advierte explícitamente de que los deltas positivos no deben leerse como ganancias de capacidad: el arnés concede 8 tokens nuevos a las respuestas de opción múltiple y corta en el primer salto de línea, y trunca las generaciones de GSM8K en la primera línea en blanco. El base tiende a iniciar razonamiento extenso o un bloque think, por lo que se corta antes de emitir una letra o una respuesta final; de ahí que puntúe por debajo del azar en MMLU security studies (0,057 frente a 0,25). En la única prueba de formato libre (novel reasoning, 1024 tokens nuevos, juez hy4 con thinking desactivado), el base supera al adaptador en 0,047 (IC 95% emparejado de -0,079 a -0,015). SecQA-v2 (n=100) se excluyó de las afirmaciones puntuadas por estar confundido con memorización. Tres de los 500 veredictos del juez sobre el base fallaron al parsearse y se volvieron a juzgar con el mismo juez y ajustes.

## Requisitos de hardware

- El adaptador pesa 933.959.152 bytes (aproximadamente 0,87 GiB) en safetensors, más el modelo base completo, cuyos requisitos no se documentan.
- Entrenamiento: tres NVIDIA V100 con base en 4 bits NF4 y cómputo fp16, según la model card.
- VRAM de inferencia: no disponible de forma explícita; depende del base (denominado 27B) y de la cuantización elegida.
- GPU recomendadas: no disponibles; el autor solo documenta V100 para el entrenamiento.
- ¿Cabe en GPU de consumo? No disponible; no se documenta.
- Opciones de despliegue: la model card muestra carga con `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`) y `peft` (`PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lamarck-Qwen3.8-27B-Heretic-abliterated-v3 | Adaptador LoRA (rango 32, alpha 64) | 0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored | no disponible | no disponible | Hugging Face, 39 descargas, 0 likes |
| 0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored | Modelo base abliterated | no disponible | no disponible | no disponible | Hugging Face (referenciado) |
| Ronin48LLC/Lamarck-Qwen3.8-27B-abliterated-v2 | Adaptador LoRA (experimento distinto, checkpoint-1000) | Huihui abliterated | no disponible | no disponible | Hugging Face (referenciado) |
| Qwen/Qwen3.8-27B | Modelo original | — | no disponible | no disponible | Hugging Face (referenciado) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a identidad de base, tipo de artefacto y disponibilidad.

## Limitaciones y advertencias

- El autor califica el artefacto como "research adapter" y no ofrece garantía de idoneidad para ningún propósito; hay que verificar las salidas.
- Las mejoras aparentes en benchmarks de opción múltiple están confundidas por el formato del arnés (corte en el primer salto de línea, 8 tokens para respuestas), no por conocimiento añadido.
- En razonamiento abierto (novel reasoning) el adaptador rinde 0,047 por debajo del base, con IC 95% emparejado de -0,079 a -0,015.
- Los conjuntos de seguridad OOD que solapan con el corpus de entrenamiento están confundidos con memorización; no deben interpretarse como generalización limpia.
- El adaptador es específico del base Heretic: cargarlo sobre la variante Huihui o sobre Qwen/Qwen3.8-27B no está soportado.
- El modelo base es una variante "abliterated" sin censura; no hay información sobre sesgos, seguridad de contenido ni filtros de salida.
- Licencia no disponible: no se puede confirmar el uso comercial ni las obligaciones de atribución.
- Idiomas soportados no disponibles; toda la evaluación publicada está en inglés.
- Riesgo de alucinación no cuantificado; GSM8K en 0,290 y MATH en torno a 0,14 indican fiabilidad matemática baja.
- La arquitectura, el contexto y el tamaño real de parámetros del base no están documentados en esta ficha.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Ronin48LLC/Lamarck-Qwen3.8-27B-Heretic-abliterated-v3
- Modelo base: https://huggingface.co/0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored
- Experimento previo v2: https://huggingface.co/Ronin48LLC/Lamarck-Qwen3.8-27B-abliterated-v2
- Modelo original referenciado: https://huggingface.co/Qwen/Qwen3.8-27B
