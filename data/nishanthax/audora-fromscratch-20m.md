# Nishanthax/Audora-FromScratch-20M

## Resumen

Audora-FromScratch-20M es un modelo de lenguaje de 20.426.496 parámetros entrenado desde cero (inicialización aleatoria, sin pesos preentrenados ni destilación) por el desarrollador Nishanthax, dentro de la familia de modelos pequeños Audora orientada al hindi y al hinglish. Resuelve la generación de texto en dos sistemas de escritura —devanagari para hindi y alfabeto latino para hinglish— con un modelo lo bastante pequeño para ejecutarse en CPU en menos de un segundo por generación.

Su relevancia práctica no está en el rendimiento absoluto, sino en la trazabilidad y reproducibilidad: todo el entrenamiento (5.600 pasos, 91.750.400 tokens vistos) se completó en 5.862 segundos sobre una única Tesla T4 del nivel gratuito de Colab, a 15.651 tokens/s, y el repositorio publica `train.py`, `config.json`, el log de entrenamiento y el código del modelo en aproximadamente 150 líneas de PyTorch. Es un caso de estudio útil para quien quiera replicar un pipeline completo de preentrenamiento en hardware mínimo y evaluar qué capacidades emerge a 20M de parámetros.

El checkpoint publicado corresponde al paso 3.900 (63.897.600 tokens vistos) de una ejecución de 5.600 pasos. La ventana de contexto es de solo 256 tokens, por lo que el modelo está pensado como continuación de texto corto, no como asistente conversacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT (8 capas, 6 cabezas de atención, dimensión 384, embeddings atados) |
| Parámetros totales | 20.426.496 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantización | no disponible (los pesos se publican en `model.pt` sin variantes cuantizadas; ejecuta en CPU con PyTorch) |
| Idiomas soportados | hindi (devanagari) e inglés/hinglish (escritura latina) |
| Licencia | MIT (pesos y código) |
| Formato de pesos | PyTorch (`model.pt` con pesos, config y número de paso); tokenizador en `tokenizer.json` (BPE de 16.000 tokens) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 8 capas, 6 cabezas de atención, dimensión de embedding 384 y embeddings de entrada/salida atados, con una longitud de secuencia de 256 tokens. El tokenizador es un BPE de 16.000 tokens entrenado sobre el mismo corpus que el modelo. La implementación está en `model.py`, en PyTorch sin dependencias sofisticadas, y la carga completa requiere además la librería `tokenizers`.

El entrenamiento partió de inicialización aleatoria y recorrió 5.600 pasos con 32 secuencias por paso, 2 pasos de acumulación de gradiente y 256 tokens por secuencia, lo que supone 16.384 tokens por paso. Se usó tasa de aprendizaje 6e-4 con warmup de 200 pasos y decaimiento coseno hasta 6e-5, weight decay 0.1, recorte de gradiente 1.0 y precisión bf16. El corpus combina una porción de IndicCorpV2 (CC-0) en hindi, con 93.298.344 tokens disponibles en el segmento, y filas de hinglish escritas por el autor (274.772 de entrenamiento y 26.468 reservadas para validación); en los lotes de entrenamiento el hindi representa el 98 % y el hinglish el 2 %. No se menciona RLHF, DPO ni ajuste por instrucciones: es un modelo de preentrenamiento puro. El checkpoint publicado es el del paso 3.900, y el log publicado cubre los pasos 0 a 3.400.

## Capacidades

- Generación de texto por continuación: dada una línea en hindi (devanagari) o en hinglish (latino), continúa en el mismo sistema de escritura.
- Modelado de morfología y orden de palabras en hindi, con puntuación y marcas de caso presentes en las muestras publicadas.
- Imitación del registro coloquial y la mezcla de idiomas del autor en la parte de hinglish.
- Texto de salida corto: con contexto de 256 tokens, la generación práctica se limita a decenas de tokens tras el prompt.
- Sin tool calling, sin function calling, sin capacidad de agentes ni razonamiento multi-paso: no consta soporte en la model card ni en los archivos publicados.
- Sin capacidades de visión, audio ni modo de razonamiento (etiquetas think no presentes).
- Ejecución en CPU sin GPU: el autor indica que ambos idiomas generan en menos de un segundo por respuesta.

## Casos de uso

- Completado de texto hindi para experimentación académica: con prompts de una línea en devanagari se generan continuaciones que preservan puntuación y marcas de caso, útil como línea base de 20M parámetros en comparaciones de escalado.
- Normalización y estudio de hinglish: el modelo reproduce la mezcla de escrituras latina y devanagari del autor, por lo que sirve para generar ejemplos sintéticos de registro coloquial en tareas de anotación y aumento de datos.
- Docencia sobre preentrenamiento: el repositorio incluye `train.py`, `config.json`, `log.csv` y la curva de pérdida, de modo que el modelo se puede reproducir en una T4 gratuita en aproximadamente 1 hora y 38 minutos como práctica de laboratorio.
- Autocompletado de bajo consumo en demostraciones: los 20,4M de parámetros y la ejecución en CPU en menos de un segundo permiten integrarlo en demos sin GPU, por ejemplo notebooks o prototipos locales.
- Pruebas de pipelines de tokenización BPE para hindi: el tokenizador de 16.000 tokens entrenado sobre IndicCorpV2 y las filas de hinglish se puede evaluar de forma aislada en tareas de segmentación.
- Evaluación de contaminación y trazabilidad de datos: al provenir el 98 % de los lotes de IndicCorpV2 (CC-0) y el 2 % de texto propio, es una referencia práctica para estudiar licencias y procedencia de datos en modelos pequeños.
- Generación de borradores para decodificación especulativa: por su tamaño y por estar entrenado sobre distribución algo similar a modelos mayores de hindi, puede usarse como modelo borrador en experimentos de decodificación especulativa, aunque el autor no lo documenta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de entrenamiento y cuatro muestras de generación (temperatura 0,8, top-k 40, seed 0).

| Métrica de entrenamiento | Valor |
|---|---|
| Tokens vistos (ejecución completa) | 91.750.400 en 5.600 pasos |
| Tokens vistos (checkpoint publicado, paso 3.900) | 63.897.600 |
| Throughput | 15.651 tokens/s |
| Tiempo de pared | 5.862 s (1 h 38 min) |
| Hardware de entrenamiento | 1x Tesla T4 (Colab gratuito) |

## Requisitos de hardware

- Inferencia en CPU: viable y recomendada por el autor; el modelo pesa aproximadamente 0,1 GB en el repositorio y genera menos de un segundo por salida de decenas de tokens.
- VRAM en GPU: no disponible de forma explícita; por tamaño de pesos (unos 82 MB en fp32, aproximadamente 41 MB en 16 bits) cabe en cualquier GPU consumer, incluidas GTX 1660, RTX 3060 o superiores.
- No requiere cuantización: los pesos se publican sin variantes GGUF ni quantizadas.
- Opciones de despliegue: PyTorch puro con `model.py` y la librería `tokenizers`; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y el formato `model.pt` con código incluido no es直接 compatible con esos servidores.
- Latencia y throughput de inferencia: no disponibles; el único throughput documentado es el de entrenamiento (15.651 tokens/s en T4).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Audora-FromScratch-20M | 20.426.496 | 256 tokens | hindi, inglés/hinglish | MIT | Hugging Face, PyTorch |
| Audora FromScratch 1.8M | no disponible (1,8M según el nombre) | no disponible | no disponible | no disponible | Hugging Face (`Nishanthax/Audora-FromScratch`) |
| Voltron 64M | no disponible (64M según el nombre) | no disponible | no disponible | no disponible | Hugging Face (`Nishanthax/voltron-64m`) |
| Modelos hindi del ecosistema abierto (p. ej. variantes pequeñas de IndicBERT/AI4Bharat) | no disponible | no disponible | hindi/índico | no disponible | no disponible |

La comparación con modelos de terceros no está soportada por datos en la información disponible: no hay benchmarks publicados ni fichas de los modelos hermanos con especificaciones verificables. Dentro de la propia familia Audora, este modelo ocupa la posición intermedia entre el Audora FromScratch 1.8M y el Voltron 64M.

## Limitaciones y advertencias

- Contexto de 256 tokens: no admite conversaciones multi-turno largas ni documentos; cualquier caso de uso debe limitarse a continuación de texto corto.
- Capacidad de cómputo muy limitada: 20,4M de parámetros y 63,9M de tokens vistos producen continuaciones que degradan rápido; en las muestras publicadas aparecen repeticiones («padha hi nahi hai») y frases incoherentes en devanagari.
- Idiomas restringidos: solo hindi y hinglish; no se documenta rendimiento en castellano ni en otros idiomas.
- Desajuste de tareas: es un modelo de preentrenamiento sin ajuste por instrucciones, RLHF ni DPO; no responde preguntas ni sigue instrucciones de forma fiable.
- Riesgo de alucinación: aunque el modelo no tiene conocimiento factual suficiente para alucinar hechos complejos, sí puede generar continuaciones plausibles pero falsas sobre contenido del corpus (por ejemplo, resultados de cálculo como la muestra de «500 ka 18%»), que no deben tomarse como respuestas correctas.
- Sesgos: el 98 % de los lotes procede de IndicCorpV2 (texto web en hindi) y el 2 % de la escritura personal del autor, por lo que el modelo hereda los sesgos y el estilo de ambas fuentes sin mitigación documentada.
- Datos no redistribuidos: las filas de hinglish son del autor y no se publican, lo que impide reproducir exactamente el conjunto de entrenamiento aunque sí el pipeline.
- Licencia MIT en pesos y código, sin restricciones conocidas para uso comercial; sin embargo, el modelo no está orientado a producción y no se han publicado evaluaciones de seguridad ni de robustez.
- Sin soporte de cuantización ni de servidores de inferencia estándar: requiere cargar el código Python incluido, con la superficie de confianza que ello implica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nishanthax/Audora-FromScratch-20M
- Modelo hermano Audora FromScratch 1.8M: https://huggingface.co/Nishanthax/Audora-FromScratch
- Modelo hermano Voltron 64M: https://huggingface.co/Nishanthax/voltron-64m
- Dataset IndicCorpV2 (AI4Bharat, CC-0): https://huggingface.co/datasets/ai4bharat/IndicCorpV2
