# Neurips-2026-MLIntern-Repro/neurips26-matt-gemma-3-4b-de-embeddings

## Resumen

Este artefacto es una reproducción experimental del trabajo de transferencia de tokenizer al alemán sobre el modelo base google/gemma-3-4b-pt, publicado por el colectivo Neurips-2026-MLIntern-Repro. No se trata de un modelo nuevo entrenado desde cero, sino de un paquete que contiene un tokenizer alemán reconstruido junto con las filas de embeddings de entrada y salida añadidas para cuatro variantes del experimento. El cargador descarga los pesos originales de Gemma desde el repositorio base fijado y re-engancha la cabeza de salida tras insertar las filas nuevas.

La relevancia del artefacto es metodológica: documenta un intento de reproducir un paper sobre extensión de vocabulario y transferencia de tokenizer (identificado en el espacio del proyecto como 2510.21954), comparando cuatro estrategias de inicialización de embeddings con métricas de precisión en elección múltiple y BLEU alemán→inglés. La variante `matt` obtiene los mejores resultados reportados (61,67 % de precisión y 22,79 de BLEU), mientras que las variantes de destilación de tokens muestran un comportamiento desigual.

El repositorio ocupa 1,6 GB y solo cubre alemán e inglés. Está pensado para investigadores que quieran auditar o reutilizar el procedimiento de transferencia de tokenizer, no como un modelo listo para producción. La licencia es la Gemma Terms of Use, con las restricciones de la sección 3.2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-3-4b-pt); el artefacto añade tokenizer y filas de embeddings |
| Parámetros totales | 4B (modelo base); el artefacto no especifica el número exacto de filas añadidas |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos empaquetados en safetensors; el modelo base admite las cuantizaciones habituales de Gemma) |
| Idiomas soportados | alemán (de), inglés (en) |
| Licencia | Gemma Terms of Use (etiqueta `gemma`) |
| Formato de pesos | safetensors, con cargador Python propio (`load_adapter.py`) |

## Arquitectura y entrenamiento

El artefacto no entrena un transformer nuevo: parte de google/gemma-3-4b-pt y añade un tokenizer alemán reconstruido más filas de embeddings de entrada y salida para los tokens nuevos. El cargador verifica el tokenizer y los pesos contra un manifiesto del artefacto, preserva todos los IDs de token originales y vuelve a enlazar la cabeza de salida de Gemma después de cargar las filas añadidas. Se requieren `transformers==4.57.6`, PyTorch, `huggingface_hub` y `safetensors`.

Se documentan cuatro variantes: `focus`, `matt`, `token-distillation` y `token-distillation-ntp`. La última es un seguimiento que añade entropía cruzada de siguiente token con escalado automático durante 3.000 pasos de continuación. El autor indica explícitamente que el tokenizer alemán exacto y las entradas de entrenamiento del paper original no estaban disponibles, por lo que se trata de una reconstrucción y no de una réplica exacta. No se detalla la composición del corpus de entrenamiento ni el número de tokens utilizados.

## Capacidades

- Generación de texto en alemán e inglés sobre el modelo base Gemma 3 4B.
- Extensión de vocabulario para alemán mediante tokenizer transfer, con preservación de los IDs originales.
- Comparación controlada de cuatro estrategias de inicialización de embeddings nuevos.
- Evaluación de precisión en tareas de elección múltiple y de traducción alemán→inglés (BLEU).
- Punto de partida para experimentos de destilación de tokens y continuación con objetivos NTP.
- No se documentan tool calling, capacidades de agente, visión ni audio en la información disponible.

## Casos de uso

- Reproducción y auditoría de resultados: cargar cada variante con `load_adapter` y replicar las métricas de precisión y BLEU reportadas para verificar el procedimiento del paper.
- Investigación en tokenizer transfer: usar las cuatro variantes como línea base para probar nuevas estrategias de inicialización de embeddings en alemán.
- Estudio de destilación de tokens: comparar `token-distillation` y `token-distillation-ntp` para aislar el efecto del objetivo de siguiente token en la calidad de la traducción.
- Evaluación de preservación de IDs: validar que la inserción de filas no rompe los tokens originales de Gemma, útil para pipelines que dependen de IDs estables.
- Experimentos de continuación con NTP: reutilizar el checkpoint `token-distillation-ntp` como punto de partida para ajustes cortos con entropía cruzada escalada.
- Docencia y formación: material reproducible para explicar cómo se extiende el vocabulario de un modelo abierto sin reentrenar desde cero.
- Análisis de compromiso precisión/BLEU: estudiar por qué `token-distillation` mantiene precisión (59,84 %) pero cae en BLEU (5,42) frente a `matt`.

## Benchmarks y rendimiento

Resultados reportados por el autor para la reconstrucción (no del paper original):

| Variante | Precisión media en elección múltiple | BLEU alemán→inglés |
|---|---:|---:|
| `focus` | 48,75 % | 18,57 |
| `matt` | 61,67 % | 22,79 |
| `token-distillation` | 59,84 % | 5,42 |
| `token-distillation-ntp` | 59,71 % | 21,37 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; para un modelo de 4B en precisión completa se sitúa habitualmente en el entorno de 8-10 GB, y menos con cuantización, pero el artefacto no lo especifica.
- GPU recomendadas: no disponible; el ejemplo del cargador usa `device="cuda"` sin especificar modelo de GPU.
- GPU de consumo: no confirmado por el autor; por tamaño del modelo base (4B) es plausible en GPUs de consumo con suficiente VRAM, pero no hay dato oficial.
- Despliegue: cargador propio `load_adapter.py` con `transformers==4.57.6`, PyTorch, `huggingface_hub` y `safetensors`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (Gemma 3 4B + tokenizer DE) | 4B (base) | no disponible | Tokenizer transfer alemán | Gemma Terms of Use | Hugging Face, requiere acceso al base |
| google/gemma-3-4b-pt | 4B | no disponible en esta ficha | Modelo base multilingüe | Gemma Terms of Use | Hugging Face |
| Otras reproducciones del mismo paper | no disponible | no disponible | Variantes del experimento | no disponible | no disponible |

No se dispone de información sobre modelos comparables adicionales en la documentación proporcionada.

## Limitaciones y advertencias

- Es una reconstrucción, no una réplica exacta: el tokenizer alemán y los datos de entrenamiento originales no estaban disponibles.
- Solo cubre alemán e inglés; no hay evidencia de comportamiento en otras lenguas.
- El rendimiento en BLEU de `token-distillation` (5,42) es muy inferior al resto, lo que sugiere inestabilidad en esa variante.
- Riesgo de alucinación y sesgos heredados del modelo base Gemma 3 4B, no evaluados en el artefacto.
- Uso comercial sujeto a la sección 3.2 de las Gemma Terms of Use; es necesario revisarlas antes de desplegar.
- Requiere aceptar el acceso al modelo base y autenticarse en Hugging Face; el cargador depende de una versión concreta de `transformers` (4.57.6).
- Sin datos publicados de benchmarks estándar (MMLU, HumanEval, GSM8K), latencia ni requisitos de hardware.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/neurips26-matt-gemma-3-4b-de-embeddings
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Project Space: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/neurips26-repro-2510.21954
- Training logs y métricas: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/neurips26-repro-2510.21954/tree/main/training-logs
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
