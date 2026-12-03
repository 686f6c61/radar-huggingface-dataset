# Omega-Factory/Inkling-2-Mini-Turbo-GGUF

## Resumen

Inkling-2-Mini-Turbo-GGUF es una compresión del modelo base thinkingmachines/Inkling-2-Mini, publicada por Omega-Factory. No se trata de un modelo nuevo entrenado desde cero, sino de un derivado en el que se han podado expertos del modelo original y posteriormente se ha cuantizado a formato GGUF. El resultado es un artefacto de 15,86 GB (frente a los 52,23 GB del base en BF16) que conserva la arquitectura de mezcla de expertos con bucles (inkling2_loop) del modelo original.

El modelo mantiene 23,33 mil millones de parámetros totales (reducidos desde 26,39B tras la poda de 16 de los 128 expertos enrutados por capa) y una ventana de contexto declarada de 1.048.576 tokens, aunque la model card indica que la evaluación se realizó con contexto de 8192. Está pensado para despliegue con llama.cpp y Ollama, y su licencia Apache 2.0 facilita el uso comercial.

La relevancia de esta ficha radica en que el autor documenta de forma explícita los costes de calidad de la compresión: la cuantización Q4_K_M degrada GSM8K en 9,5 puntos porcentuales y MATH-500 en 11 puntos respecto al base. Es un ejemplo de model card honesta que separa lo medido de lo no medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos con bucles (inkling2_loop), 24 capas (núcleo con bucles 6-17 x 3 pasadas) |
| Parametros totales | 23.011.852.416 (23,33B) según safetensors; la model card cita 23,33B comprimido desde 26,39B |
| Parametros activos | Top-8 expertos enrutados por capa (112 retenidos por capa tras poda desde 128); número exacto de parámetros activos no disponible |
| Longitud de contexto | 1.048.576 tokens declarados; evaluación realizada con 8192 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (principal) y GGUF Q8_0 (escalón intermedio); base en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M y Q8_0); base original en BF16 |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos con bucles: 24 capas en total, de las cuales el núcleo (capas 6 a 17) se ejecuta tres veces en pasadas sucesivas, lo que permite reutilizar parámetros y aumentar la profundidad efectiva sin incrementar el recuento. Cada capa enruta a los 8 expertos más relevantes de entre 128 originales; en esta versión comprimida se han podado 16 expertos por capa, quedando 112 retenidos.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card de esta compresión no detalla el proceso de entrenamiento original, solo la derivación por poda y cuantización. La innovación destacable de esta build es precisamente el proceso de compresión documentado con intervalos de confianza y pruebas de McNemar para medir los cambios a nivel de ítem.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento matemático y aritmético (evaluado en GSM8K y MATH-500, con degradación documentada respecto al base).
- Razonamiento de sentido común y preguntas de opción múltiple (ARC-Challenge).
- Modo de razonamiento configurable mediante "reasoning effort" (0 para respuesta directa, o low/medium/high).
- Compatible con endpoints (tag `endpoints_compatible`).
- Uso con llama.cpp, llama-server y Ollama.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según la model card.
- Visión o audio: no disponible.

## Casos de uso

- Evaluación de compresión de modelos MoE: este artefacto sirve para estudiar cómo afecta la poda de expertos y la cuantización Q4_K_M al rendimiento en tareas de razonamiento, gracias a la matriz de precisión y a las pruebas de McNemar publicadas.
- Despliegue en entornos con VRAM limitada: los 15,86 GB del Q4_K_M permiten, en principio, cargar el modelo en GPUs de consumo alto (por ejemplo, RTX 4090 de 24 GB) o en configuraciones con offloading parcial, aunque el autor no ha validado el consumo real de memoria.
- Prototipado rápido con Ollama: el comando `ollama run hf.co/Omega-Factory/Inkling-2-Mini-Turbo-GGUF` permite probar el modelo sin infraestructura dedicada.
- Servicio de generación de texto conversacional en inglés: con temperatura 0,7 y reasoning effort configurable, adecuado para asistentes de chat de un solo idioma.
- Investigación sobre cuantización GGUF: el par Q4_K_M/Q8_0 con hashes SHA-256 permite reproducir experimentos de comparación de precisión.
- Tareas de razonamiento aritmético de dificultad media: a pesar de la caída en GSM8K (54,00%) y MATH-500 (37,00%), sigue siendo utilizable para problemas no críticos donde el coste de error es bajo.
- Base para fine-tuning ligero sobre GGUF: no recomendado directamente, ya que el formato GGUF no es el ideal para reentrenamiento; requeriría volver al base.

## Benchmarks y rendimiento

Resultados publicados en la model card (200 ítems por benchmark, comparación contra el base BF16):

| Benchmark | Base BF16 | Q8_0 | Q4_K_M | Delta Q4_K_M vs base |
|---|---:|---:|---:|---:|
| ARC-MC | 16,00% | 53,00% | 60,50% | +44,50 pp (un solo run, no replicado) |
| GSM8K | 63,50% | 53,50% | 54,00% | -9,50 pp |
| MATH-500 | 48,00% | 42,00% | 37,00% | -11,00 pp |

Pruebas de McNemar a nivel de ítem para Q4_K_M: en arc_challenge, 121 correctos frente a 32 del base, con 91 ítems arreglados y 2 rotos (net +44,50 pp); en gsm8k, 108 correctos frente a 127, con 33 rotos y 14 arreglados (net -9,50 pp); en math500, 74 frente a 96, con 38 rotos y 16 arreglados (net -11,00 pp).

El autor advierte que la mejora en ARC-MC procede de una sola ejecución y no se ha replicado; el intervalo de confianza del 95% es [37,32, 51,68] pp.

## Requisitos de hardware

- VRAM estimada para inferencia: no medida por el autor. El tamaño en disco del Q4_K_M es de 15,86 GB y el del Q8_0 de 24,57 GB; el consumo real de VRAM depende de la arquitectura, el backend, el batch y la longitud de contexto, y debe validarse con perfilado de memoria pico.
- GPU recomendadas: el autor indica que el host de evaluación fue una NVIDIA H200, pero no cualifica el modelo para ningún hardware concreto ("Not qualified").
- ¿Cabe en GPU de consumo? No confirmado. Por tamaño de archivo, el Q4_K_M podría intentarse en GPUs de 24 GB (RTX 4090) con contexto reducido, pero no hay validación publicada.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Inkling-2-Mini-Turbo-GGUF (Q4_K_M) | 23,33B totales | 1.048.576 | Apache 2.0 | GGUF Q4_K_M | Poda + cuantización; GSM8K 54,00%, MATH-500 37,00% |
| Inkling-2-Mini (base BF16) | 26,39B totales | 1.048.576 | Apache 2.0 | BF16 | Referencia de calidad; GSM8K 63,50%, MATH-500 48,00% |
| Inkling-2-Mini-Turbo-GGUF (Q8_0) | 23,33B totales | 1.048.576 | Apache 2.0 | GGUF Q8_0 | GSM8K 53,50%, MATH-500 42,00% |

No se dispone de datos de benchmarks de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- La compresión no añade capacidades: la model card afirma explícitamente que "esto es compresión, no mejora".
- Degradación documentada en razonamiento matemático: -9,50 pp en GSM8K y -11,00 pp en MATH-500 respecto al base.
- La mejora aparente en ARC-MC (+44,50 pp) proviene de una única ejecución no replicada; no debe interpretarse como ganancia real.
- El modelo solo soporta inglés según la model card.
- El contexto declarado es de 1.048.576 tokens, pero la evaluación se hizo con 8192; el rendimiento en contextos largos no está validado.
- No hay medición de VRAM ni cualificación de hardware; el despliegue en producción requiere perfilado propio.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base conserva su propia licencia (también Apache 2.0) y debe respetarse la atribución.
- El campo `base_model_relation` está marcado como `quantized` por limitación del Hub, aunque la derivación real incluye poda de expertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Omega-Factory/Inkling-2-Mini-Turbo-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Página de release de Omega Factory: https://omega-factory.ai/models/inkling-2-mini-turbo-gguf-v1
- Organización Omega Factory: https://huggingface.co/Omega-Factory
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
