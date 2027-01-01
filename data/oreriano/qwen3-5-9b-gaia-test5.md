# oreriano/qwen3.5-9b-gaia-test5

## Resumen
`oreriano/qwen3.5-9b-gaia-test5` es un ajuste fino experimental de `Qwen/Qwen3.5-9B` orientado a tareas de agente multimodal sobre el benchmark GAIA. Lo publica el usuario oreriano en Hugging Face bajo licencia Apache 2.0 y en formato compatible con `transformers`. El checkpoint pesa 9.409.813.744 parámetros, con un repositorio de 38,2 GB que incluye pesos fusionados en BF16 e infraestructura de ejecución (harness propio y utilidades de evaluación).

Su relevancia es limitada y de carácter metodológico: se trata de un estudio de adaptación in-sample en el que las mismas preguntas de GAIA se usan para entrenar, seleccionar candidatos y evaluar. El resultado declarado es de 12 aciertos sobre 164 preguntas ejecutadas (7,32%) con la semilla 17, sin aciertos en el nivel 3. La propia model card advierte que estas cifras no sirven para medir generalización fuera de muestra ni equivalen a puntuaciones oficiales del leaderboard.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base `Qwen/Qwen3.5-9B`, librería `qwen3_5` en transformers) |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se publican pesos fusionados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3.5-9B` y se presenta como un ajuste fino multimodal de tipo image-text-to-text, con soporte de tool calling compatible con Qwen y un harness propio denominado Pi 1.4.0 (entorno Linux x86-64). El entrenamiento se realizó con LoRA de rango 4, dos épocas, tasa de aprendizaje 0,0001, alpha 8 durante el entrenamiento y alpha 1 en la fusión. Los pesos resultantes se publican fusionados en BF16. El linaje arranca en "round0" y la decisión de selección documentada fue `retain_parent`, con la etiqueta `incumbent1` apuntando a round0.

El proceso de adaptación incorpora un componente externo (GLM-5.3) que recibe estadísticas de diagnóstico y categorías genéricas de error sobre intentos fallidos y asesora al modelo local sobre reintentos. Solo las llamadas a herramientas de ejecuciones exitosas se usan para entrenamiento, y las respuestas de referencia permanecen en local solo para puntuación. La regla de promoción exige 164 pares completos en la semilla 17, cambio neto positivo y ninguna pérdida neta en 41 anclas fijadas mediante un criterio de hash SHA-256. Durante la ronda 1 se pasó a un único rollout por pregunta; además, tras dos caídas de inferencia, la entrada visual para imágenes mayores de 1,6 megapíxeles se limitó a un recorte de 1280×1280.

## Capacidades
- Generación de texto conversacional multimodal (image-text-to-text).
- Razonamiento de tipo agente con tool calling compatible con Qwen.
- Ejecución multi-paso dentro de un harness con herramientas de shell, búsqueda y recuperación web restringida.
- Lectura de documentos locales mediante adjuntos (`--attachment`) y extracción de PDF (pypdf 4.3.1).
- Capacidades multilingües: no detalladas en la información disponible.
- Modo thinking: no disponible; la model card no menciona etiquetas think.
- Audio y vídeo: deshabilitados en el harness publicado.

## Casos de uso
- Estudio metodológico de adaptación sobre GAIA: el checkpoint sirve para reproducir y auditar el protocolo descrito (semilla 17, 164 preguntas, scorer local) y validar decisiones de selección de candidatos en un entorno controlado.
- Evaluación de harness de agentes: el pipeline Pi 1.4.0 con aislamiento (namespaces de usuario no privilegiados, seccomp) permite probar comportamiento de tool calling y gestión de errores en tareas de razonamiento multi-paso.
- Investigación sobre selección de candidatos y "anchors": los 41 identificadores fijados por hash sirven como caso de estudio reproducible de reglas de promoción con criterios anti-degradación.
- Análisis de impacto de restricciones de entrada visual: la limitación de imágenes a 1280×1280 ofrece un escenario para medir el efecto de recortes en tareas con adjuntos de alta resolución.
- Reproducción de pipelines de evaluación con scorer local: el `harness/scorer.py` y el protocolo publicado permiten comparar resultados con las reglas oficiales del leaderboard de GAIA.
- Benchmarking interno de agentes en entornos aislados sin credenciales: el harness está diseñado para ejecutarse en Linux x86-64 dedicado, con rutas y dependencias de Python 3.8 explícitas.

## Benchmarks y rendimiento
Resultados declarados en la model card (estudio in-sample, semilla 17, panel GAIA Validation):

| Panel | Semilla | Ejecutadas | Correctas | Incorrectas | Sin puntuar | Omitidas | Reintentos | Correctas / puntuadas | Correctas / ejecutadas | Correctas / total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Overall | 17 | 164 | 12 | 152 | 0 | 1 | 0 | 7,32% | 7,32% | 7,27% |
| Level 1 | 17 | 53 | 5 | 48 | 0 | 0 | 0 | 9,43% | 9,43% | 9,43% |
| Level 2 | 17 | 85 | 7 | 78 | 0 | 1 | 0 | 8,24% | 8,24% | 8,14% |
| Level 3 | 17 | 26 | 0 | 26 | 0 | 0 | 0 | 0,00% | 0,00% | 0,00% |

No se han publicado resultados de benchmarks oficiales ni comparaciones con modelos similares en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. Con 9,41 mil millones de parámetros, en BF16 se puede estimar en torno a 19 GB solo de pesos, pero la mitad de la información es una estimación del editor, no un dato del repositorio.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers`; el harness asume servicio local en `http://127.0.0.1:8000/v1` con alias `Qwen/Qwen3.5-9B`, entrada multimodal y tool calling compatible con Qwen. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GAIA | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `oreriano/qwen3.5-9b-gaia-test5` | 9,41 B | No disponible | 7,32% (in-sample, semilla 17) | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3.5-9B` (base) | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face |
| Alternativas de 9B para agentes | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa rigurosa con modelos de la misma categoría.

## Limitaciones y advertencias
- Estudio in-sample: las mismas preguntas de GAIA impulsan entrenamiento, selección y evaluación. Las cifras no indican generalización fuera de muestra ni equivalen a resultados oficiales del leaderboard.
- Cero aciertos en Level 3 y solo 12 correctas sobre 164 ejecutadas: el rendimiento absoluto es muy bajo.
- La selección de candidatos se realizó después de observar resultados parciales; la decisión documentada es `retain_parent`.
- La model card señala que la experimentación cambió a un único rollout por pregunta durante la ronda 1 por motivos de tiempo.
- Se deshabilitaron transcripción de audio y reproducción de vídeo en el harness.
- La búsqueda y recuperación web usan fuentes públicas restringidas con resultados variables.
- Requisitos de ejecución estrictos: entorno Linux x86-64 aislado, namespaces no privilegiados, seccomp, rutas concretas de Python 3.8 y paquetes externos no incluidos.
- El repositorio excluye ejemplos de benchmark, etiquetas, adjuntos, puntuaciones individuales y trazas.
- Licencia Apache 2.0: compatible con uso comercial, pero la naturaleza experimental del ajuste y la falta de validación fuera de muestra aconsejan no desplegarlo en producción.
- No se documentan sesgos, idiomas cubiertos ni riesgo de alucinación medido.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/oreriano/qwen3.5-9b-gaia-test5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset GAIA Validation: https://huggingface.co/datasets/gaia-benchmark/GAIA/tree/682dd723ee1e1697e00360edccf2366dc8418dd9
- Reglas de puntuación oficiales del leaderboard: https://huggingface.co/spaces/gaia-benchmark/leaderboard/blob/1349a17979f0aca0ee9c46cd7ec26eb2fb41102e/scorer.py
- Ficheros referenciados en la model card (rutas relativas al repositorio): `training_method.json`, `lineage.json`, `results.json`, `protocol.json`, `SHA256SUMS`, `harness/scorer.py`, `harness/run.sh`, `harness/isolated.py`, `harness/runtime/pi-runtime-linux-x86_64.tar.gz`
