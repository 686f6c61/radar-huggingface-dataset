# xkucht04/backprop-occasionally

## Resumen

AF-124M es un checkpoint de investigación de un modelo de lenguaje de 124 millones de parámetros desarrollado por Ondrej Kuchta (xkucht04) para estudiar una técnica de entrenamiento distribuido denominada "anticipated feedback" (AF). El objetivo del experimento es comprobar si un modelo puede seguir aprendiendo entre pasos de retropropagación ocasionales, en lugar de aplicar backpropagation en cada paso. El modelo se entrenó sobre 7.790 millones de tokens y se publica junto a un control entrenado con backpropagation ordinaria sobre exactamente el mismo texto, lo que permite comparar directamente ambas metodologías.

El resultado principal del trabajo es que, aplicando backpropagation completa cada diez pasos (K = 10), la pérdida final de predicción de AF-124M fue un 5,09 % superior a la del control con backpropagation ordinaria (1,20411 BPB frente a 1,14575 BPB en el hito de 100×). No se trata, por tanto, de un modelo destinado a producción, sino de un artefacto reproducible para experimentos de entrenamiento. El autor indica explícitamente que estos checkpoints están pensados para experimentos de entrenamiento y remite a un modelo mayor, AF-3B, publicado en otro repositorio.

La relevancia actual del artefacto es metodológica: publica pesos nativos de PyTorch, mediciones intermedias (CSV y JSON), figuras y sumas de comprobación SHA256, de modo que cualquier investigador puede reproducir la curva de validación y auditar la comparación entre AF y backpropagation clásica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 12 capas (según la referencia a "12-layer K = 10 experiment" en la model card; no se detalla el resto de hiperparámetros) |
| Parametros totales | 124 millones (denominación AF-124M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se publican en precisión nativa PyTorch y la evaluación se hizo en float32 sobre CPU |
| Idiomas soportados | Inglés (etiqueta `language: en` en la model card) |
| Licencia | No disponible |
| Formato de pesos | Checkpoints nativos de PyTorch (`.pt`/`.pth` cargados con `torch.load(path, map_location="cpu", weights_only=True)`); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card describe un transformer de 12 capas entrenado en un entorno distribuido con ocho réplicas; los cuatro ficheros de etapa de AF contienen los parámetros promediados de esas ocho réplicas y deben ensamblarse en orden, usando el peso de salida de la etapa final como embedding de tokens atado (tied token embedding). El checkpoint principal de 100× corresponde al paso 59.400. No se detallan en la información disponible el número de cabezas de atención, la dimensión del modelo, la función de activación ni el tokenizador.

El entrenamiento cubre 7.785.676.800 tokens y se compara con un control de backpropagation ordinaria sobre el mismo texto. La innovación técnica es el esquema "anticipated feedback": la retropropagación completa se aplica solo cada diez pasos (K = 10), con feedback anticipado en los pasos intermedios. Se publican además hitos intermedios (40×, 100× y 110×), una continuación con tasa de aprendizaje constante (110×, también con K = 10) y comparaciones con un enfoque de estilo ProxyProp en dos semillas nuevas (incluida la semilla 101). Dos intentos con K = 1 se detuvieron antes de la validación. No se menciona RLHF, DPO ni ajuste por instrucciones: es un modelo base de investigación.

## Capacidades

- Modelado de lenguaje autoregresivo en inglés, evaluado en bits por byte (BPB) sobre 250 documentos reservados.
- No se documentan capacidades de razonamiento, código, matemáticas o visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe: no disponible; la única lengua declarada es el inglés.
- Capacidad especial: ninguno de los modos habituales (thinking, visión, audio) está documentado; el interés del checkpoint es exclusivamente el estudio del esquema de entrenamiento.

## Casos de uso

- Reproducción de experimentos de entrenamiento distribuido: cargar los cuatro ficheros de etapa de AF-124M/100x, ensamblarlos en orden y evaluar BPB en float32 sobre los 250 documentos reservados para comprobar el valor de 1,20411 BPB publicado.
- Estudio comparativo de esquemas de retropropagación: usar AF-124M y Backprop-124M/100x como par controlado para medir el coste en pérdida de aplicar backpropagation cada K pasos frente a cada paso.
- Análisis de la evolución del gap a lo largo del entrenamiento: los ficheros `measurements/af124-100x.csv` (diez hitos emparejados) y `measurements/af124-feedback.json` permiten trazar la curva de pérdida de validación por paso, semilla y método.
- Validación de implementaciones propias de feedback anticipado: comparar la curva de validación obtenida con una reimplementación frente a las mediciones publicadas y detectar desviaciones antes de escalar a modelos mayores.
- Auditoría de reproducibilidad: verificar la integridad de los pesos descargados con `SHA256SUMS` y contrastar el BPB recalculado en CPU con el reportado (la model card cita una comprobación en Mac con 1,2095544 BPB frente a 1,20956 BPB, dentro de 0,00001 BPB).
- Estudio de continuación con tasa de aprendizaje constante: emplear los pesos de 110× para analizar si el gap frente al control se mantiene o se amplía tras el hito de 100×, usando `measurements/af124-110x.csv`.
- Punto de partida para experimentos de escalado: usar AF-124M como referencia pequeña antes de reproducir el protocolo en AF-3B, publicado en el repositorio de checkpoints de investigación del autor.

## Benchmarks y rendimiento

Los únicos resultados publicados son de pérdida de validación en bits por byte (BPB) sobre 250 documentos reservados, evaluados en CPU en float32. Menor es mejor.

| Hito de entrenamiento | AF-124M | Backprop-124M (control) | Diferencia |
|---|---|---|---|
| 100× · resultado principal (7.785.676.800 tokens) | 1,20411 BPB | 1,14575 BPB | +5,09 % en pérdida de predicción |
| 40× · brecha medida más pequeña | 1,25554 BPB | 1,24936 BPB | +0,49 % |
| 110× · continuación con LR constante (K = 10) | 1,20956 BPB | 1,15137 BPB | +5,05 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 124 millones de parámetros, en float32 los pesos ocupan aproximadamente 0,5 GB y en float16 aproximadamente 0,25 GB, a lo que habría que sumar activaciones y caché KV, cuyo tamaño no se puede calcular sin la longitud de contexto.
- GPU recomendadas: no disponibles; la model card solo documenta evaluación en CPU en float32 y una comprobación en un Mac.
- Cabe en GPU de consumo: por tamaño de parámetros sí sería viable en cualquier GPU consumer moderna, pero no hay datos publicados de ejecución en GPU ni de requisitos de memoria.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El único procedimiento publicado es cargar los checkpoints con `torch.load(..., map_location="cpu", weights_only=True)` y ensamblar las cuatro etapas en orden.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparaciones con modelos de la misma categoría en la información proporcionada. El único punto de comparación publicado es el control interno Backprop-124M, entrenado con el mismo texto y el mismo presupuesto de tokens:

| Modelo | Parámetros | Contexto | BPB (100×) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AF-124M | 124 M | No disponible | 1,20411 | No disponible | Pesos en Hugging Face (4 etapas) |
| Backprop-124M (control) | 124 M | No disponible | 1,14575 | No disponible | Pesos en Hugging Face (snapshot único) |
| AF-3B | No disponible | No disponible | No disponible | No disponible | Repositorio `xkucht04/AF-3B-research-checkpoints` |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se ha publicado ninguna evaluación de sesgos ni de seguridad.
- Riesgo de alucinación: no evaluado. Es un modelo base de investigación sin ajuste por instrucciones, por lo que no debe usarse como asistente conversacional.
- Limitaciones de contexto e idioma: solo se declara inglés y la longitud de contexto no está documentada.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede asumir uso comercial permitido; conviene contactar con el autor antes de cualquier uso fuera de investigación.
- El propio autor indica que estos checkpoints están destinados a experimentos de entrenamiento, no a despliegue en producción.
- Los pesos no están en safetensors ni GGUF y requieren ensamblar manualmente cuatro etapas con nombres de parámetro propios del proyecto, lo que impide cargarlos directamente en frameworks estándar de inferencia.
- La evaluación se realizó en CPU en float32; no hay datos de comportamiento en float16, bfloat16 o cuantizado.
- El resultado principal es negativo para la técnica propuesta (5,09 % más de pérdida que el control), de modo que el modelo no debe interpretarse como una mejora de calidad, sino como evidencia experimental sobre el coste de retropropagar de forma ocasional.
- En los experimentos con K = 1, dos intentos se detuvieron antes de la validación, y el almacenamiento de checkpoints se llenó antes de que AF alcanzara los 100.000 pasos; estos detalles limitan la cobertura de los resultados publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xkucht04/backprop-occasionally
- Pesos AF-124M 100×: https://huggingface.co/xkucht04/backprop-occasionally/tree/main/AF-124M/100x
- Pesos control Backprop-124M 100×: https://huggingface.co/xkucht04/backprop-occasionally/tree/main/Backprop-124M/100x
- Pesos AF-124M 40×: https://huggingface.co/xkucht04/backprop-occasionally/tree/main/AF-124M/40x
- Pesos control 40×: https://huggingface.co/xkucht04/backprop-occasionally/tree/main/Backprop-124M/40x
- Pesos AF-124M 110×: https://huggingface.co/xkucht04/backprop-occasionally/tree/main/AF-124M/110x
- Pesos control 110×: https://huggingface.co/xkucht04/backprop-occasionally/tree/main/Backprop-124M/110x
- Sumas de comprobación SHA256: https://huggingface.co/xkucht04/backprop-occasionally/resolve/main/SHA256SUMS
- Modelo AF-3B (checkpoints de investigación): https://huggingface.co/xkucht04/AF-3B-research-checkpoints
- Artículo: https://ondrejkuchta.github.io/backprop-occasionally/
- PDF del artículo: https://ondrejkuchta.github.io/backprop-occasionally/backprop-occasionally.pdf
- Repositorio GitHub: https://github.com/OndrejKuchta/backprop-occasionally
- Guía del entrenador de red: https://github.com/OndrejKuchta/backprop-occasionally/blob/main/core/README.md#running
- Guía de RunPod: https://github.com/OndrejKuchta/backprop-occasionally/blob/main/deploy/README.md#runpod
- BibTeX: https://ondrejkuchta.github.io/backprop-occasionally/backprop-occasionally.bib
- Figura 3 (gap en el experimento de 12 capas, K = 10, dos semillas): https://huggingface.co/xkucht04/backprop-occasionally/resolve/main/figures/af124-k10-gap.svg
- Figura 8 (AF y backprop a lo largo de 7,79 mil millones de tokens): https://huggingface.co/xkucht04/backprop-occasionally/resolve/main/figures/af124-100x.svg
- Figura 5 (comparación con ProxyProp, semilla 101): https://huggingface.co/xkucht04/backprop-occasionally/resolve/main/figures/af48-seed101.svg
- Mediciones de pérdida de validación por paso, semilla y método: https://huggingface.co/xkucht04/backprop-occasionally/resolve/main/measurements/af124-feedback.json
- Diez hitos emparejados: https://huggingface.co/xkucht04/backprop-occasionally/resolve/main/measurements/af124-100x.csv
- Semillas nuevas y su media: https://huggingface.co/xkucht04/backprop-occasionally/resolve/main/measurements/af48-projected.csv
- Continuación separada de la semilla 101: https://huggingface.co/xkucht04/backprop-occasionally/resolve/main/measurements/af48-recovery-101.csv
- AF-124M y control hasta 110×: https://huggingface.co/xkucht04/backprop-occasionally/resolve/main/measurements/af124-110x.csv
- Mediciones de la Figura 11: https://huggingface.co/xkucht04/backprop-occasionally/resolve/main/measurements/finish.json
