# oreriano/qwen3.5-9b-gaia-test5

## Resumen

`oreriano/qwen3.5-9b-gaia-test5` es un ajuste fino experimental del modelo base Qwen/Qwen3.5-9B, publicado por el usuario oreriano en Hugging Face. El modelo se presenta como un estudio de adaptación sobre el benchmark GAIA (General AI Assistants) con un arnés de herramientas propio denominado Pi 1.4.0, orientado a tareas de agentes y conversación multimodal (entrada de imagen y texto). Con 9.653.104.368 parámetros (unos 9,65 mil millones) y un repositorio de 19,4 GB, se distribuye bajo licencia Apache 2.0 y en formato safetensors compatible con la librería `transformers`.

El interés de esta publicación es metodológico más que de rendimiento: documenta de forma transparente un proceso de adaptación mediante LoRA de rango 4 y selección de candidatos guiada por un modelo supervisor (GLM-5.3), incluyendo protocolo, contadores agregados y reglas de promoción. Los resultados, sin embargo, son muy bajos y el propio autor advierte que las mismas preguntas de GAIA se emplean en entrenamiento, selección y evaluación, por lo que no permiten establecer generalización fuera de muestra ni equivalen a puntuaciones oficiales del leaderboard de GAIA.

Por su naturaleza (adaptación en muestra, sin datos de idiomas publicados y con un pipeline image-text-to-text), esta ficha debe leerse como un artefacto de investigación reproducible antes que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers multimodal (pipeline image-text-to-text); familia Qwen3.5; detalles internos no disponibles |
| Parametros totales | 9.653.104.368 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repositorio en safetensors; no se publican cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-9B, de aproximadamente 9,65 mil millones de parámetros, y mantiene capacidades multimodales de entrada (imagen y texto). La publicación no desglosa la arquitectura interna (número de capas, cabezas, tipo de atención ni contexto máximo), por lo que esos datos figuran como no disponibles.

El ajuste descrito en la model card es un LoRA de rango 4 entrenado durante dos épocas con tasa de aprendizaje 0,0001, alpha 8 en entrenamiento y alpha 1 al fusionar. El proceso se organiza en rondas: la ronda 0 parte del checkpoint base con el arnés Pi, y en rondas posteriores GLM-5.3 recibe solo estadísticas de diagnóstico y categorías genéricas de error para asesorar sobre reintentos de preguntas fallidas; únicamente las llamadas a herramientas de ejecuciones exitosas pueden usarse para entrenar. Las respuestas de referencia permanecen locales y solo se emplean para puntuar. La promoción de un candidato exige los 492 resultados emparejados, un cambio neto positivo global y en al menos dos semillas, y un cambio neto no negativo en 41 anclas fijadas con SHA-256 antes del scoring. Tras dos caídas de inferencia, la entrada visual de imágenes de más de 1,6 megapíxeles se limitó a una caja de 1280 × 1280. La decisión de selección fue mantener la línea base y la etiqueta `incumbent0` apunta a `round0`.

## Capacidades

- Generación de texto y razonamiento multimodal (imagen + texto) según el pipeline image-text-to-text del Hub.
- Soporte de tool calling / function calling compatible con Qwen, requerido por el arnés Pi.
- Uso orientado a agentes: el arnés Pi orquesta llamadas a herramientas, reintentos y ejecución de comandos (bash en entorno aislado).
- Lectura de documentos adjuntos mediante `pypdf` en el arnés (extracción de PDF).
- Conversación multi-turno en el contexto del arnés de agentes.
- Capacidades multilingües: no disponible (no se publican idiomas soportados).
- Transcripción de audio y reproducción de vídeo: desactivadas explícitamente en el arnés de la release.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Investigación reproduciva de agentes: el repositorio incluye protocolo, contadores y un `scorer.py` local que sigue las reglas oficiales de GAIA, por lo que sirve para reproducir el experimento de adaptación y auditar el proceso de selección de candidatos.
- Evaluación metodológica de LoRA: permite estudiar cómo un ajuste LoRA de rango 4 afecta el comportamiento de un modelo multimodal de 9,65 mil millones de parámetros sobre una tarea de agentes con herramientas.
- Desarrollo de arneses de herramientas (tool calling): la release describe cómo servir los pesos en `http://127.0.0.1:8000/v1` con alias `Qwen/Qwen3.5-9B`, entrada multimodal y llamadas a herramientas compatibles con Qwen, útil como base para probar integraciones con Pi 1.4.0.
- Pruebas de lectura de documentos: el flujo `--attachment FILE` con `pypdf` permite validar extracción de texto de PDF dentro de un bucle de agentes.
- Experimentos de selección guiada por otro modelo: la metodología (GLM-5.3 asesorando reintentos con estadísticas agregadas) es reutilizable en proyectos que entrenen agentes con supervisión indirecta.
- Base para confirmar capacidades del modelo base: al estar etiquetado como ajuste de Qwen/Qwen3.5-9B, sirve como referencia para comparar el efecto del fine-tuning frente a los pesos originales.

## Benchmarks y rendimiento

Los únicos resultados publicados son del arnés GAIA del propio autor, adjudicados expresamente como "in-sample adaptation study" (las mismas preguntas se usan en entrenamiento, selección y evaluación) y no comparables con puntuaciones oficiales de GAIA.

| Panel | Semilla | Ejecutadas | Correctas | Correctas / ejecutadas | Correctas / total |
|---|---|---|---|---|---|
| Overall | 17 | 164 | 15 | 9,15 % | 9,09 % |
| Overall | 43 | 164 | 13 | 7,93 % | 7,88 % |
| Overall | 89 | 164 | 19 | 11,59 % | 11,52 % |
| Overall | pooled | 492 | 47 | 9,55 % | 9,49 % |
| Level 1 | pooled | 159 | 21 | 13,21 % | 13,21 % |
| Level 2 | pooled | 255 | 23 | 9,02 % | 8,91 % |
| Level 3 | pooled | 78 | 3 | 3,85 % | 3,85 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La comparación entre el checkpoint ajustado y la línea base no se presenta de forma desglosada más allá de indicar que la decisión de selección fue mantener la línea base.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Para un modelo multimodal de 9,65 mil millones de parámetros en BF16 y para el repositorio de 19,4 GB, el requisito típico de VRAM ronda 20 GB en precisión completa o FP16; en cuantización de 8 bits o 4 bits cabe en configuraciones más reducidas, pero no hay cuantizaciones publicadas ni mediciones del autor.
- GPU recomendadas: no especificadas. Por tamaño, encajaría en GPUs de 24 GB o superiores (A5000, L4, RTX 4090) en cuantización y en A100/H100 para precisión completa; no se documenta.
- ¿Cabe en GPU de consumo? No confirmado; es plausible en RTX 3090/4090 (24 GB) con cuantización, pero no hay datos del autor.
- Opciones de despliegue: servicio compatible con OpenAI en `http://127.0.0.1:8000/v1`, con alias de modelo `Qwen/Qwen3.5-9B`, entrada multimodal y llamadas a herramientas compatibles con Qwen. El arnés Pi corre en Linux x86-64 sin credenciales y requiere `pypdf==4.3.1` y `typing_extensions==4.13.2`, así como namespaces de usuario no privilegiados, seccomp y rutas específicas de Python 3.8. También es utilizable con `transformers`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento en GAIA |
|---|---|---|---|---|---|
| oreriano/qwen3.5-9b-gaia-test5 | 9,65 mil millones | No disponible | Apache 2.0 | Hugging Face | 9,55 % (in-sample, arnés propio) |
| Qwen/Qwen3.5-9B (modelo base) | ~9,65 mil millones | No disponible | No disponible en la información | Hugging Face | No disponible |
| Otros agentes multimodales de ~9B | No disponible | No disponible | No disponible | No disponible | No disponible |

La única alternativa directamente comparable es el modelo base, al ser un ajuste LoRA sobre Qwen/Qwen3.5-9B; no hay datos de licencia ni de benchmarks del base en la información proporcionada.

## Limitaciones y advertencias

- Riesgo crítico de generalización: el propio autor declara que las preguntas de GAIA se reutilizan en entrenamiento, selección y evaluación; las cifras miden desempeño en preguntas reutilizadas y no generalización fuera de muestra.
- No son puntuaciones oficiales del leaderboard de GAIA.
- Rendimiento muy bajo: 9,55 % agregado; en el nivel 3, solo 3,85 %.
- La decisión de selección fue mantener la línea base, lo que implica que el ajuste no demostró mejora sobre el checkpoint original.
- Se desactivó la transcripción de audio y la reproducción de vídeo en el arnés; la entrada visual de imágenes grandes se limita a 1280 × 1280.
- La búsqueda y fetch usan fuentes públicas en vivo restringidas; su acceso y resultados pueden cambiar.
- El flujo bash requiere namespaces de usuario no privilegiados, seccomp y rutas específicas de Python 3.8; el entorno debe ser Linux x86-64 sin credenciales.
- La release excluye ejemplos de benchmarks, etiquetas, adjuntos, puntuaciones individuales y trazas.
- Sesgos: no documentados.
- Idioma y contexto: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base debería verificarse por su cuenta; aquí no se publicó información de licencia del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oreriano/qwen3.5-9b-gaia-test5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset GAIA (validación): https://huggingface.co/datasets/gaia-benchmark/GAIA
- Scorer oficial de GAIA: https://huggingface.co/spaces/gaia-benchmark/leaderboard
- Ficheros de referencia de la release (citados en la model card): `results.json`, `protocol.json`, `harness/scorer.py`, `SHA256SUMS`
