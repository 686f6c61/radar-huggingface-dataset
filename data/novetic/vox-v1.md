# novetic/vox-v1

## Resumen

Novetic Vox V1 es un modelo experimental de investigación publicado por novetic en diciembre de 2026, diseñado para estimar secuencias de fonemas del inglés a partir de la grafía de una palabra. No es un modelo generativo de texto ni un LLM: es un "front end" de conversión grafema-fonema (G2P) que predice fonemas sin marcas de acento a partir de contextos ortográficos aprendidos, entrenado sobre datos derivados de CMUdict.

El modelo se distribuye en formato SafeTensors con pesos de 189.334 parámetros (según los metadatos del Hub), lo que lo sitúa en la categoría de modelo minúsculo ejecutable en CPU. Su relevancia es limitada y acotada al ámbito de la investigación en G2P y procesamiento fonético del inglés: la model card reporta una coincidencia exacta de 2.944 de 5.981 entradas de diccionario reservadas y una tasa de error de fonemas (PER) del 11,7 %.

La información disponible es escasa: no se documentan arquitectura interna, datos de entrenamiento detallados ni benchmarks comparativos estándar, y el propio autor indica que se requiere evaluación independiente antes de cualquier despliegue.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 189.334 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (tarea de palabra aislada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (pronunciación de palabras en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura del modelo (no se indica si es un transformer, una red recurrente, un modelo basado en n-gramas o un clasificador secuencial). Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. El único dato de entrenamiento disponible es la fuente de datos: los parámetros se derivaron de CMUdict (Carnegie Mellon University Pronouncing Dictionary), en el commit `74790861f652b15e4ac49015a90074ad62a27690`, con las marcas de acento eliminadas.

La innovación técnica declarada es la estimación de secuencias de fonemas "libres de acento" (stress-free) mediante contextos ortográficos aprendidos. El paquete incluye parámetros de inferencia en SafeTensors, un archivo `SHA256SUMS` para verificación de integridad y un script `example.py` ejecutable en CPU con Python 3.12. Se omite el estado del optimizador.

## Capacidades

- Conversión grafema-fonema (G2P) para palabras individuales en inglés: genera una secuencia de fonemas a partir de la ortografía.
- Predicción sin marcas de acento (stress markers eliminados).
- Inferencia en CPU sin GPU, mediante el ejemplo incluido en el repositorio.
- Verificación de integridad de pesos mediante SHA256SUMS.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües más allá del inglés.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Normalización fonética en pipelines de texto a voz (TTS): el modelo puede convertir palabras de un léxico en secuencias de fonemas antes de alimentar un sintetizador, siempre que el vocabulario esté cubierto por el diccionario de entrenamiento.
- Investigación en G2P: sirve como línea base experimental para comparar enfoques de conversión grafema-fonema sobre el conjunto de evaluación derivado de CMUdict.
- Análisis lingüístico y estudios de pronunciación: permite obtener transcripciones fonéticas aproximadas de entradas de diccionario para corpus de investigación.
- Preprocesado en sistemas de reconocimiento de voz (ASR): puede generar transcripciones fonéticas de referencia para alinear o validar léxicos.
- Evaluación de robustez ortográfica: al ser un modelo pequeño y ejecutable en CPU, permite experimentar rápidamente con palabras y variantes ortográficas para medir tasas de error.
- Docencia y prototipado: su tamaño (189.334 parámetros) y su dependencia mínima (Python 3.12 y requirements.txt) lo hacen adecuado para demostraciones locales de conversión fonética sin infraestructura GPU.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los de la model card:

| Metrica | Valor |
|---|---|
| Coincidencia exacta (exact match) | 2.944 de 5.981 entradas reservadas |
| Tasa de error de fonemas (PER) | 11,7 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es ejecutable en CPU según la model card.
- GPU recomendadas: no aplica; no se requieren GPU.
- Cabe en cualquier GPU consumer y también en CPU, dado el tamaño de 189.334 parámetros.
- Opciones de despliegue: ejecución local con Python 3.12 mediante `example.py` y `requirements.txt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo es un G2P experimental de 189.334 parámetros derivado de CMUdict; no se han publicado comparativas con otras herramientas de conversión grafema-fonema (como las basadas en reglas o en redes neuronales) en la información disponible.

## Limitaciones y advertencias

- El modelo solo produce fonemas; no genera texto ni otras modalidades.
- Los nombres propios y las grafías poco familiares pueden fallar, según la model card.
- La evaluación se limita a 5.981 entradas reservadas de diccionario; el autor indica explícitamente que se requiere una prueba independiente adicional antes del despliegue.
- No se documentan sesgos conocidos, pero el entrenamiento sobre CMUdict implica una cobertura sesgada hacia el inglés estadounidense y hacia el vocabulario del diccionario.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de predicciones fonéticas incorrectas en palabras fuera de distribución.
- Licencia Apache 2.0 para el código y los parámetros; se deben conservar los avisos de atribución de CMUdict (CMUdict-LICENSE) y las notas de derechos de autor upstream.
- Es una versión experimental de investigación ("First public research snapshot"); no debe considerarse lista para producción sin validación adicional.
- No se especifican los idiomas soportados en los metadatos del Hub; la model card solo menciona inglés.

## Enlaces

- Hugging Face: https://huggingface.co/novetic/vox-v1
- CMUdict (fuente de datos): https://github.com/cmusphinx/cmudict/tree/74790861f652b15e4ac49015a90074ad62a27690
