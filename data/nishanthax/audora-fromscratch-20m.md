# Nishanthax/Audora-FromScratch-20M

## Resumen

Audora-FromScratch-20M es un modelo de lenguaje decoder-only de 20.426.496 parámetros entrenado desde inicialización aleatoria por el autor Nishanthax, sin pesos preentrenados ni destilación. Es el hermano mayor de Audora-FromScratch (1.872.640 parámetros) y se publica como experimento educativo de entrenamiento desde cero en una única GPU Tesla T4 gratuita de Google Colab.

El modelo se entrenó sobre 91.750.400 tokens procedentes de IndicCorpV2 (hindi, licencia CC-0) y un pequeño conjunto de filas en Hinglish escritas por el autor. La arquitectura es un transformer decoder-only implementado en PyTorch plano, con un tokenizador BPE de 16k. Su función real es la continuación de texto: no es un asistente que siga instrucciones ni responde preguntas.

Su relevancia es pedagógica: documenta de forma transparente el coste, el rendimiento y las limitaciones reales de entrenar un modelo pequeño desde cero (98 minutos de entrenamiento, loss de validación en hindi de 1,7644), sirviendo como referencia reproducible para quien quiera entender el pipeline completo de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (implementación en PyTorch plano) |
| Parametros totales | 20.426.496 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (hi), inglés (en), Hinglish |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`), tokenizador BPE en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 20,4 millones de parámetros implementado en PyTorch sin dependencias de frameworks de alto nivel (archivo `model.py`). La configuración exacta de capas, dimensiones y cabezas de atención se encuentra en `config.json`, pero no se detalla en la model card. El tokenizador es un BPE de 16.000 tokens.

El entrenamiento se realizó desde inicialización aleatoria durante 5.600 pasos, procesando 91.750.400 tokens en 5.862,2 segundos (aproximadamente 98 minutos) sobre una Tesla T4 de Colab, con un throughput de 15.651 tokens por segundo. La loss final de entrenamiento fue 1,7355. Los datos provienen de IndicCorpV2 Hindi (CC-0) más un conjunto reducido de filas Hinglish escritas por el autor (274.772 tokens de entrenamiento en esa porción). No se menciona uso de RLHF, DPO ni ninguna técnica de alineación. La validación se dividió por sistema de escritura: la loss de validación en hindi fue 1,7644 y en las filas Hinglish 6,9662.

## Capacidades

- Continuación de texto en hindi y Hinglish: el modelo ha aprendido ortografía, orden de palabras y puntuación de ambos.
- Generación de texto autoregresiva con muestreo configurable (los ejemplos usan temperatura 0,8 y top-k 40).
- No es un modelo de instrucciones: no responde preguntas ni sigue comandos.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento ni etiquetas think.
- No tiene capacidades de visión, audio ni multimodalidad.
- Capacidad multilingüe limitada a hindi, inglés y Hinglish, con calidad muy desigual entre ellos.

## Casos de uso

- Estudio de pipelines de entrenamiento desde cero: el repositorio incluye `train.py`, `log.csv` y `loss_curve.png`, lo que permite reproducir y analizar el proceso completo de entrenamiento de un transformer pequeño en hardware gratuito.
- Docencia en cursos de NLP: sirve como ejemplo didáctico de qué aprende y qué no aprende un modelo de 20M parámetros tras 98 minutos de entrenamiento, con métricas transparentes de loss de entrenamiento y validación.
- Experimentación con tokenizadores BPE de 16k para hindi y Hinglish: el `tokenizer.json` puede reutilizarse en otros proyectos de análisis morfológico o segmentación de texto en esos idiomas.
- Generación de continuaciones de texto en hindi para tareas de autocompletado experimental o análisis de fluidez ortográfica, siempre que no se espere coherencia semántica.
- Benchmark de referencia para comparar arquitecturas pequeñas: al publicar todos los hiperparámetros y logs, permite contrastar el efecto de cambios arquitectónicos frente a esta línea base de 20M parámetros.
- Investigación sobre memorización en datasets pequeños: la diferencia entre la loss de validación en hindi (1,7644) y en Hinglish (6,9662) documenta un caso real de sobreajuste a filas muestreadas repetidamente, útil para estudiar dinámicas de memorización.
- Prototipado educativo de inferencia local en PyTorch: el modelo cabe en cualquier GPU consumer y permite enseñar el ciclo completo de carga de pesos, tokenización y generación sin infraestructura compleja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de entrenamiento y validación:

| Metrica | Valor |
|---|---|
| Loss final de entrenamiento | 1,7355 |
| Loss de validación (hindi) | 1,7644 |
| Loss de validación (Hinglish) | 6,9662 |
| Tokens vistos | 91.750.400 |
| Pasos | 5.600 |
| Throughput | 15.651 tokens/s |
| Tiempo de entrenamiento | 5.862,2 s (~98 min) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (20,4M de parámetros a FP32 ocupan unos 82 MB de pesos); el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; se entrenó en una Tesla T4, pero la inferencia funciona en GPUs integradas o incluso en CPU.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.) y también en CPU.
- Opciones de despliegue: carga directa con PyTorch mediante `model.py` y `model.pt`; no se proporcionan pesos en GGUF ni integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible para inferencia; el throughput de entrenamiento reportado es de 15.651 tokens/s en Tesla T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Audora-FromScratch-20M | 20,4M | no disponible | MIT | Entrenado desde cero en T4, hindi y Hinglish |
| Audora-FromScratch | 1,87M | no disponible | no disponible | Hermano menor del mismo autor, mismo enfoque |
| Modelos tiny de referencia (p. ej. GPT-2 small) | 124M | 1.024 tokens | MIT | Preentrenado en inglés a gran escala; no comparable en idioma ni en metodología from-scratch |

No se dispone de datos de benchmarks ni de otros modelos directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un asistente: no sigue instrucciones ni responde preguntas; solo continúa texto.
- Sesgos conocidos: no disponibles explícitamente, pero al entrenarse sobre IndicCorpV2 y filas escritas por el autor, hereda los sesgos de esas fuentes.
- Riesgo de alucinación: alto en el sentido de que genera continuaciones plausibles sin comprensión semántica; los ejemplos de la model card muestran que repite el prompt o produce texto incoherente.
- Sobreajuste en Hinglish: la loss de validación en Hinglish (6,9662) frente a hindi (1,7644) indica memorización de las 274.772 filas de entrenamiento en Hinglish; la salida en Hinglish debe leerse como reproducción de las filas semilla, no como comprensión.
- Limitación de idioma: solo hindi, inglés y Hinglish; no hay evaluación en otros idiomas.
- Longitud de contexto: no documentada en la información disponible, lo que impide planificar usos con ventanas largas.
- Restricciones de licencia: MIT para pesos y código, permisiva para uso comercial; los datos de IndicCorpV2 son CC-0. No hay registros de chat, mensajes privados ni datos personales raspados según el autor.
- Caveat para producción: el modelo no está destinado a producción; es un experimento educativo con métricas honestas pero capacidades muy limitadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nishanthax/Audora-FromScratch-20M
- Modelo hermano menor: https://huggingface.co/Nishanthax/Audora-FromScratch
- Modelo con adaptador ajustado: https://huggingface.co/Nishanthax/Audora
- Dataset IndicCorpV2: https://huggingface.co/datasets/ai4bharat/IndicCorpV2
