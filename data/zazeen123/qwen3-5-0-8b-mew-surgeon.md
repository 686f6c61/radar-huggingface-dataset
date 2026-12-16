# zazeen123/Qwen3.5-0.8B-Mew-Surgeon

## Resumen

Qwen3.5-0.8B-Mew-Surgeon es una variante modificada del modelo multimodal Qwen/Qwen3.5-0.8B, publicada por el usuario zazeen123 en Hugging Face. El modelo base es un transformer de 0,8 mil millones de parámetros con capacidad de entrada imagen-texto y salida de texto, orientado a conversación y razonamiento. La modificación consiste en dos intervenciones sin entrenamiento ("model-surgery"): un recorte del vocabulario a tailandés e inglés (de 248.320 a 83.172 tokens) y una corrección de pesos para eliminar el bucle de repetición que el modelo original presenta al activar el modo de razonamiento (thinking).

La relevancia de esta ficha radica en que documenta una técnica de edición directa de pesos (sin fine-tuning ni RLHF) para corregir un fallo de generación en un modelo pequeño, con mediciones empíricas detalladas por parte del autor. El modelo está pensado para despliegue en entornos con recursos limitados, con cuantizaciones GGUF disponibles (Q8_0 de 616 MB tras el recorte), y mantiene la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 0,8 mil millones (según el modelo base Qwen/Qwen3.5-0.8B; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (Q8_0 documentado, 616 MB tras el recorte de vocabulario); safetensors; ONNX |
| Idiomas soportados | Tailandés (th) e inglés (en) únicamente, tras el recorte de vocabulario |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, ONNX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer multimodal de 0,8B parámetros con pipeline image-text-to-text. No se ha realizado entrenamiento adicional: las modificaciones son ediciones directas de pesos ("model-surgery") verificadas empíricamente contra el modelo original.

La primera intervención recorta el vocabulario de 248.320 a 83.172 tokens mediante conteo sobre un corpus de Wikipedia en tailandés e inglés (frecuencia mínima 20). Los pesos de los tokens conservados no se modifican, por lo que la tokenización de tailandés e inglés es idéntica a la del original. La segunda intervención elimina la dirección del residual stream que separa el razonamiento que entra en bucle del que termina (identificada en la capa 9 con prompts propios de la herramienta, nunca con los conjuntos de test) de los 48 escritores residuales (`o_proj`, `out_proj`, `down_proj`) con fuerza 1,1: `W ← W − 1,1·r(rᵀW)`. Las formas, tamaño y velocidad no cambian.

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think) activable o desactivable.
- Resolución de problemas matemáticos (gsm8k en inglés, mgsm-th en tailandés) con tasas de acierto limitadas pero documentadas.
- Generación de código Python (HumanEval) y cumplimiento de instrucciones de formato (JSON, listas, límites de palabras).
- Soporte de tool calling / function calling: 85-91% de acierto en 55 peticiones tailandés/inglés con 7 herramientas.
- Capacidad multimodal de entrada imagen-texto (pipeline image-text-to-text del modelo base).
- Capacidades multilingües restringidas a tailandés e inglés tras el recorte de vocabulario.
- Reconocimiento de preguntas no respondibles (dice "no sé" en parte de los casos, con tasas documentadas).

## Casos de uso

- Asistente conversacional en tailandés e inglés para entornos con recursos limitados: el modelo cabe en cuantización Q8_0 de 616 MB y puede ejecutarse en CPU o GPU consumer, gestionando conversaciones multi-turno con tool calling integrado.
- Atención al cliente automatizada con function calling: el 85-91% de acierto en tool calls permite integrarlo en flujos de consulta de estado, reservas o soporte con herramientas externas, aunque con supervisión humana recomendada.
- Generación de código en pipelines de CI/CD: con un 27,5% de pass en HumanEval (80 problemas) sirve para autocompletado de funciones cortas o borradores, no para código crítico sin revisión.
- Tutoría matemática con verificación por votación: el autor documenta que preguntar 5 veces con temperatura 0,7 y votar reduce los errores de 49 a 9 en gsm8k y de 61 a 11 en mgsm-th, a costa de 5 veces más cómputo; útil en aplicaciones educativas donde la precisión importa más que la latencia.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer información de capturas o formularios en contextos tailandeses/ingleses con modelos de 0,8B.
- Clasificación y extracción estructurada: el 65% de cumplimiento en instrucciones de formato (JSON con claves dadas, listas exactas) permite usarlo como extractor de campos en pipelines de bajo coste.
- Detección de preguntas no respondibles: en conjuntos con datos faltantes o inventados, dice "no sé" en 14/24, 12/24 y 12/16 de los casos, útil como filtro previo en sistemas de QA.

## Benchmarks y rendimiento

Datos publicados por el autor (Q8_0 en llama.cpp, greedy, hasta 4.096 tokens, verificación por regla):

| Benchmark | Resultado | Referencia / comparación |
|---|---|---|
| HumanEval (80 problemas) | 27,5% pass | 8,75% antes del arreglo de bucle; 25% con thinking off; 32,5% del recorte de vocabulario vs. 35% del Qwen3.5-0.8B original |
| gsm8k (100, thinking on) | 49 correctas / 2 "no sé" / 49 incorrectas | — |
| mgsm-th (100, thinking on) | 37 correctas / 2 "no sé" / 61 incorrectas | — |
| Tool calls (55 peticiones, 7 herramientas) | 85-91% correctas | Sin diferencia fiable frente a antes del arreglo |
| Preguntas no respondibles (80) | Acierta "no sé" en 14/24, 12/24 y 12/16; 12/16 controles respondibles | — |
| Instrucciones de formato (26) | 65% | — |
| Dev con thinking on (200 gsm8k + 100 mgsm-th + 70 tools) | Mejor: +55 / −3 frente a sin arreglo (p < 0,001 en test: +90 / −5) | Bucles restantes: 38/200 gsm8k, 10/100 mgsm-th |
| Dev con thinking off | Peor: +32 / −64 (p 0,0014) | El arreglo empeora el modo sin thinking |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por tamaño de pesos en Q8_0 (616 MB) y 0,8B parámetros, la inferencia cabe en menos de 2 GB de VRAM en cuantizaciones bajas.
- GPU recomendadas: no hay recomendaciones oficiales; por tamaño, cualquier GPU consumer con ≥4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; en servidor, A100/H100 no son necesarias.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con ≥4 GB de VRAM, y en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (usado por el autor para las mediciones), Ollama (mencionado como compatible con thinking por defecto), transformers, ONNX, endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Mew-Surgeon | 0,8B | no disponible | HumanEval 27,5%; gsm8k 49/100 | Apache 2.0 | Hugging Face (606 descargas) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | HumanEval 35% (documentado en la ficha) | Apache 2.0 | Hugging Face |
| Versión recortada sin arreglo (th-en-c20, commits previos a 2026-11-20) | 0,8B | no disponible | HumanEval 32,5%; matemáticas mejor con thinking off | Apache 2.0 | Historial de commits del repo |

No se dispone de comparativas con otros modelos de 0,8B en la información proporcionada.

## Limitaciones y advertencias

- El modelo responde mal con confianza: en matemáticas, aproximadamente la mitad de las respuestas son incorrectas y el modelo no suele decir "no sé" por iniciativa propia.
- El modo thinking con el arreglo no supera al modo sin thinking en inglés (gsm8k +22 / −46, p 0,005); solo lo hace usable.
- El modo thinking off empeora con el arreglo (+32 / −64 en dev); si se necesita thinking off, el autor recomienda los archivos previos al 2026-11-20.
- El recorte de vocabulario elimina idiomas distintos del tailandés y el inglés; no es apto para otros idiomas.
- El arreglo de bucle no elimina todos los bucles: con thinking on quedan 38/200 en gsm8k y 10/100 en mgsm-th.
- El prompt de sistema "Never make up facts..." reduce respuestas incorrectas en matemáticas pero empeora el código (26% → 14%) por agotamiento de tokens; no está integrado.
- La votación 5 veces reduce errores pero multiplica el cómputo por 5 y empeora los argumentos de tool calling en respuestas muestreadas.
- El recuento de parámetros no está verificado; no inferir tamaño de pesos ni VRAM a partir de él.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y las modificaciones deben conservar la atribución correspondiente.
- El modelo es una edición no oficial del autor zazeen123; no cuenta con respaldo del equipo de Qwen.
- Riesgo de alucinación documentado en preguntas con datos faltantes o inventados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zazeen123/Qwen3.5-0.8B-Mew-Surgeon
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
