# Scicom-intl/semantic-vad-eot-whisper-tiny

## Resumen

Semantic-VAD whisper-tiny es un detector de fin de turno (end-of-turn detection) diseñado específicamente para agentes de voz. Desarrollado por Scicom-intl, el modelo recibe los últimos 8 segundos de audio del interlocutor a 16 kHz y devuelve la probabilidad de que este haya terminado de hablar. A diferencia de los detectores de actividad de voz (VAD) tradicionales, que solo miden energía o silencio, este modelo analiza la semántica del audio para distinguir una pausa de duda de un turno realmente finalizado, sin necesidad de transcripción.

Técnicamente es un encoder de Whisper-tiny (aproximadamente 8 millones de parámetros) con una cabeza de clasificación añadida, exportado como ONNX int8 de unos 10 MB y pensado para ejecutarse en un único hilo de CPU. Esto lo convierte en la variante más ligera de la familia Semantic-VAD del autor y en la opción adecuada para integrarse directamente dentro del proceso del agente, sin GPU ni dependencias de PyTorch.

Su relevancia actual radica en el problema del *endpointing* en agentes conversacionales: esperar demasiado antes de responder genera latencia percibida, mientras que responder demasiado pronto interrumpe al usuario. El modelo ofrece un compromiso explícito entre latencia media y tasa de interrupciones, con métricas publicadas sobre el conjunto de 14 idiomas de LiveKit y sobre un conjunto de prueba de telefonía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de Whisper-tiny con cabeza de clasificación binaria (end-of-turn) |
| Parametros totales | Aproximadamente 8 M |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Ventana de audio de 8 s a 16 kHz (128 000 muestras); acepta audio de cualquier duración y usa los últimos 8 s |
| Tipos de cuantizacion | int8 (ONNX) y pesos PyTorch sin cuantizar |
| Idiomas soportados | ms (malayo), en (inglés); evaluado además en los 14 idiomas de eot-bench-data |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX (model.int8.onnx) |
| Tarea | audio-classification (clasificación binaria de fin de turno) |
| Entrada | Audio PCM float32 en [-1, 1] a 16 kHz, mono |
| Salida | Probabilidad de fin de turno (float) |
| Tamano del repositorio | 0,1 GB |
| Modelo base | openai/whisper-tiny |
| Fecha de creacion | 2026-09-07 (revisión actual 2026-10-03) |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de Whisper-tiny como extractor de características acústicas y añade una cabeza ligera que produce una probabilidad de fin de turno. La extracción de características sigue el esquema de Whisper (80 bins mel, ventana de 8 s, 16 kHz), lo que permite reutilizar `WhisperFeatureExtractor` sin modificaciones. La innovación principal no está en la arquitectura, sino en el enfoque: se trata de un VAD semántico que aprende patrones acústicos asociados al final de un enunciado (entonación descendente, cierre silábico, pausas de respiración) en lugar de depender únicamente de umbrales de energía.

El entrenamiento se realizó sobre el dataset `Scicom-intl/semantic-vad-eot`. No se especifican en la información disponible el número de tokens de audio, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; al tratarse de una tarea de clasificación supervisada, lo habitual sería entrenamiento con etiquetas de fin de turno, pero este extremo no se confirma en la model card. La revisión del 2026-10-03 sustituye a la del 2026-09-07 (conservada en la rama `release-2026-09-07`) y mejora todos los números en ambos conjuntos de prueba, tanto en int8 como en PyTorch. El autor señala que el checkpoint anterior se seleccionó mediante early stopping sobre una muestra del split de test de telefonía, mientras que el modelo actual nunca vio ese split antes de ser evaluado.

## Capacidades

- Detección de fin de turno en audio de voz: devuelve una probabilidad calibrada de que el hablante haya terminado.
- Funcionamiento sin transcripción: responde en el momento en que comienza la pausa, sin esperar a un ASR.
- VAD semántico: distingue pausas internas del discurso de finales reales de turno.
- Entrada de audio de duración arbitraria: internamente recorta o rellena a una ventana de 8 s.
- Inferencia en CPU con un solo hilo mediante ONNX Runtime int8.
- Soporte de pesos PyTorch para integración con la librería transformers.
- Compatibilidad con endpoints de Hugging Face.
- Idiomas declarados: malayo e inglés; evaluación adicional en 14 idiomas.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio generativo ni modo de razonamiento explícito: es un clasificador de audio, no un modelo generativo.

## Casos de uso

- Agentes de voz en producción (contact center): integrar el modelo en el bucle del agente para decidir cuándo ceder el turno al usuario. Su coste de 10 MB en int8 y una sola hebra de CPU permite ejecutarlo junto al orquestador sin afectar al presupuesto de latencia.
- Telefonía y VoIP: el conjunto de prueba de telefonía del autor (44,7 % de cortes a 300 ms de presupuesto) lo valida para audio de banda estrecha y ruidoso, típico de llamadas.
- Endpointing en pipelines de ASR en streaming: sustituir o complementar el temporizador de silencio por una señal semántica, reduciendo la latencia media tras un turno finalizado (896 ms en eot-bench-data a un 5 % de interrupciones).
- Agentes desplegados en el edge o en dispositivos con recursos limitados: al no requerir GPU ni torch, cabe en entornos embebidos y contenedores pequeños.
- Barge-in y gestión de interrupciones: usar la probabilidad como señal para decidir si el usuario ha terminado o solo está haciendo una pausa, reduciendo interrupciones del agente.
- Enrutado y temporización en asistentes multilingües: el modelo se evaluó en los 14 idiomas de eot-bench-data, lo que permite usarlo como capa común de detección de turno en despliegues con varios idiomas, con especial foco en inglés y malayo.
- Investigación en interacción voz-máquina: servir de baseline ligero y reproducible para comparar políticas de endpointing con las métricas de eot-bench.

## Benchmarks y rendimiento

Resultados publicados en la model card (revisión 2026-10-03). Menor es mejor en cortes y latencia; mayor es mejor en AUC.

| Modelo | Telefonía: cortes a 300 ms | Telefonía: latencia a 5 % | Telefonía AUC | eot-bench-data: cortes a 300 ms | eot-bench-data: latencia a 5 % | eot-bench-data AUC |
|---|---:|---:|---:|---:|---:|---:|
| Este modelo, int8 ONNX | 44,7 % | 1 836 ms | 0,841 | 28,4 % | 896 ms | 0,867 |
| Este modelo, PyTorch | 45,3 % | 1 834 ms | 0,842 | 27,9 % | 894 ms | 0,870 |
| Release anterior, int8 ONNX | 50,7 % | 2 000 ms | 0,808 | 33,2 % | 919 ms | 0,837 |
| Release anterior, PyTorch | 50,0 % | 1 983 ms | 0,811 | 32,3 % | 904 ms | 0,846 |
| LiveKit Turn Detector v1 | no ejecutado | no disponible | no disponible | 14,8 % | 688 ms | 0,941 |
| LiveKit Turn Detector v1-mini, audio | 61,6 % | 2 043 ms | 0,748 | 29,9 % | 924 ms | 0,840 |
| SmartTurn v3.2, CPU int8 | 69,6 % | 2 274 ms | 0,670 | 39,0 % | 914 ms | 0,789 |
| Scicom Semantic VAD large, GPU | 40,7 % | 1 779 ms | 0,861 | 15,8 % | 718 ms | 0,937 |
| Solo temporizador de silencio | 77,6 % | 2 020 ms | no disponible | 54,9 % | 1 100 ms | no disponible |

Definiciones según LiveKit eot-bench: cortes a 300 ms es la proporción de pausas intra-turno que el agente interrumpiría si puede esperar 300 ms de media tras un turno finalizado; latencia a 5 % es la espera media tras un turno finalizado si se permite interrumpir como máximo el 5 % de las pausas; AUC se mide a 0,2 s del inicio de cada pausa. eot-bench-data corresponde al conjunto de validación de 14 idiomas de LiveKit (`livekit/eot-bench-data`). No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) por tratarse de un clasificador de audio.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; inferencia en CPU. El modelo int8 ocupa unos 10 MB en disco y una huella de memoria muy reducida en ejecución.
- GPU recomendadas: no aplica. Cualquier CPU moderna es suficiente; opcionalmente puede ejecutarse en GPU con ONNX Runtime o PyTorch, pero no aporta ventaja práctica.
- GPU de consumo: irrelevante; el modelo está pensado para CPU. Cabe en cualquier dispositivo con unos pocos cientos de MB de RAM libre.
- Despliegue: ONNX Runtime (un solo hilo, `intra_op_num_threads = 1`), PyTorch con transformers, y potencialmente exportación a otros runtimes ONNX. No se documenta soporte específico para vLLM, TGI, llama.cpp u Ollama, que no son adecuados para un clasificador de audio de este tamaño.
- Latencia y throughput: el autor no publica cifras de latencia de inferencia por llamada; sí publica la latencia de política (espera media tras fin de turno) de 896 ms en eot-bench-data y 1 836 ms en telefonía con un presupuesto del 5 % de interrupciones. El diseño de una sola hebra y 10 MB sugiere un coste por inferencia del orden de milisegundos en CPU, aunque esta cifra no se confirma en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Licencia | Enfoque | Rendimiento destacado |
|---|---|---|---|---|---|
| Semantic-VAD whisper-tiny (este) | ~8 M | 8 s | Apache 2.0 | VAD semántico sobre encoder Whisper-tiny | 28,4 % cortes a 300 ms y AUC 0,867 en eot-bench-data |
| LiveKit Turn Detector v1 | no disponible | no disponible | no disponible | Detector de turno de LiveKit | 14,8 % cortes a 300 ms y AUC 0,941 en eot-bench-data |
| LiveKit Turn Detector v1-mini (audio) | no disponible | no disponible | no disponible | Variante ligera de LiveKit | 29,9 % cortes a 300 ms y AUC 0,840 en eot-bench-data |
| SmartTurn v3.2 (CPU int8) | no disponible | no disponible | no disponible | Detector de turno open source | 39,0 % cortes a 300 ms y AUC 0,789 en eot-bench-data |
| Scicom Semantic VAD large (GPU) | no disponible | no disponible | no disponible | Variante grande de la misma familia | 15,8 % cortes a 300 ms y AUC 0,937 en eot-bench-data |

El modelo se sitúa en un punto intermedio de la familia: mejor que SmartTurn v3.2 y que v1-mini en eot-bench-data, pero por detrás de LiveKit Turn Detector v1 y de la variante large de Scicom, que requieren más recursos. Su ventaja es el coste: 10 MB en int8 y una sola hebra de CPU. En telefonía, sin embargo, queda por detrás de la variante large (40,7 % frente a 44,7 % de cortes a 300 ms) y de LiveKit v1-mini en AUC (0,748 frente a 0,841), aunque con menor latencia que esta última.

## Limitaciones y advertencias

- Modelo especializado y no generativo: no produce texto, código ni razonamiento; solo una probabilidad de fin de turno.
- Idiomas declarados limitados a malayo e inglés; la evaluación en 14 idiomas es comparativa, pero no hay garantía de rendimiento uniforme fuera de los idiomas de entrenamiento.
- Ventana fija de 8 s: turnos con pausas muy largas o contextos acústicos que excedan esa ventana no se consideran.
- Riesgo de falsos cortes: en telefonía interrumpe el 44,7 % de las pausas intra-turno con un presupuesto de 300 ms, un valor alto en términos absolutos; requiere ajuste del umbral según la aplicación.
- Sensibilidad al audio: asume PCM float32 a 16 kHz; muestras en escala int16 deben normalizarse (el código de ejemplo lo hace automáticamente).
- Sin datos publicados sobre sesgos demográficos, acentos o condiciones de ruido extremas más allá del conjunto de telefonía del autor.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de atribución y verificar las obligaciones derivadas del modelo base Whisper-tiny (también permisivo).
- Advertencia de reproducibilidad: el release anterior se seleccionó con early stopping sobre una muestra del test de telefonía; las comparaciones con ese checkpoint pueden estar infladas. El modelo actual corrige esta práctica.
- No se documentan latencias de inferencia por llamada ni consumo de memoria en producción; deben medirse en el entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Scicom-intl/semantic-vad-eot-whisper-tiny
- Dataset de entrenamiento: https://huggingface.co/datasets/Scicom-intl/semantic-vad-eot
- Modelo base: https://huggingface.co/openai/whisper-tiny
- LiveKit eot-bench (herramienta de evaluación): https://github.com/livekit/eot-bench
- Conjunto de evaluación eot-bench-data: https://huggingface.co/datasets/livekit/eot-bench-data
- Rama del release anterior: https://huggingface.co/Scicom-intl/semantic-vad-eot-whisper-tiny/tree/release-2026-09-07
- Gráficas de resultados: https://huggingface.co/Scicom-intl/semantic-vad-eot-whisper-tiny/tree/main/assets
