# Puddings22/Liltavia-TTS

## Resumen

Liltavia TTS es un sistema experimental de síntesis de voz en inglés desarrollado por el usuario Puddings22, publicado bajo licencia MIT. A diferencia de los modelos TTS neuronales convencionales, no contiene parámetros aprendidos mediante entrenamiento: el grafo ONNX y todos sus valores fijos se generan a partir de código fuente, tablas de fonemas, fórmulas de procesado de señal y ruido con semilla. El modelo pesa 441 kB y produce audio mono a 24 kHz y 16 bits.

La arquitectura es de síntesis por formantes controlada por reglas escritas a mano, que determinan pronunciación, temporización, tono y forma de la voz. El grafo almacena aproximadamente 77.300 valores fijos, de los cuales 61.400 son muestras de ruido generadas para consonantes. El sistema se ejecuta en CPU sin necesidad de GPU, conjunto de datos de voz ni checkpoint preentrenado, lo que lo convierte en una propuesta reproducible y de huella mínima.

Su relevancia radica en el enfoque: demuestra que es posible construir un sintetizador de voz completo, verificable y regenerable desde código, con implicaciones para entornos con recursos muy limitados, investigación en síntesis clásica y auditoría de modelos. No obstante, el propio autor advierte de que se trata de una voz inglesa experimental con calidad audiblemente limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Síntesis por formantes basada en reglas (grafo ONNX con valores fijos generados) |
| Parámetros totales | 0 parámetros aprendidos; ~77,3k valores fijos en el grafo (61,4k muestras de ruido para consonantes) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa una frase por invocación del grafo) |
| Tipos de cuantización | No disponible (el grafo ONNX se distribuye tal cual, 441 kB) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (liltavia.onnx) + config.json, vocab.json y scripts Python |

## Arquitectura y entrenamiento

Liltavia TTS no emplea una red neuronal entrenada. El pipeline consta de tres etapas. Primero, `english.py` expande números y formas comunes de palabras y, mediante un pequeño diccionario de pronunciación y reglas ortográficas, genera símbolos fonéticos, estrés y puntuación. Segundo, `tokenizer.py` divide el texto en frases y mapea los símbolos a enteros usando `vocab.json`; `synth.py` ejecuta la inferencia y escribe el WAV, mientras que `adjusted.py` permite modificar opcionalmente las duraciones de los fonemas antes de la síntesis. Tercero, el grafo `liltavia.onnx` calcula temporización, tono, pulsos de pliegue vocal y resonancias móviles del tracto vocal, mezcla ruido filtrado para las consonantes y limita la forma de onda resultante.

La interfaz ONNX expone dos tensores: `phoneme_ids` (int64, forma `[1, L]`) y `audio` (float32, forma `[1, N]`, muestras mono a 24.000 Hz). El grafo procesa una frase cada vez. Los pesos no se aprenden: se construyen con `build.py` a partir de tablas de fonemas, fórmulas de procesado de señal y ruido con semilla, en un entorno Python 3.12 sin GPU ni dataset de voz. La numeración de símbolos sigue la convención de Chotu-TTS y Kokoro, cuyas voces se usaron para comparaciones de desarrollo, aunque el sintetizador funciona sin esos modelos, sin voz grabada, sin eSpeak y sin servicios externos. La verificación se realiza con `verify.py`, que valida el ONNX, compara sus salidas con una construcción en memoria y prueba ambos modos de temporización; `SHA256SUMS` lista los hashes de la release, probada en Linux con Python 3.12.

## Capacidades

- Generación de voz en inglés a partir de texto plano, con salida WAV mono de 24 kHz y 16 bits PCM.
- Entrada directa de símbolos fonéticos mediante `--phones`, usando el alfabeto definido en `tokenizer.py` y `vocab.json`; las mayúsculas A, I, O, W e Y representan los diptongos de *day*, *my*, *go*, *now* y *boy*.
- Dos modos de temporización: nativo del grafo y ajustado (`--adjusted`), que aplica una programación de duraciones más rápida y consciente de la frase.
- Tokenizador en Python puro (solo biblioteca estándar) con `tokenizer.encode(text)` para obtener los IDs por frase.
- Expansión de números y formas comunes de palabras antes de la fonetización.
- Ejecución completamente offline en CPU tras la instalación de dependencias (NumPy y ONNX Runtime para la ruta nativa; ONNX también para la ruta ajustada, verificación y construcción).
- Reproducibilidad total: el modelo se puede regenerar desde código sin entrenamiento.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento.

## Casos de uso

- Síntesis de voz en dispositivos embebidos y sistemas con recursos mínimos: al ocupar 441 kB y ejecutarse en CPU sin GPU, encaja en microcontroladores con Python, Raspberry Pi o entornos contenedorizados donde no cabe un TTS neuronal.
- Generación de avisos y alertas en aplicaciones de línea de comandos o scripts: el modelo puede convertir mensajes cortos en audio WAV de forma local y determinista, sin llamadas a servicios externos ni conexión a internet.
- Prototipado de interfaces de voz y pruebas de accesibilidad: permite generar audio de prueba reproducible en pipelines de CI sin depender de checkpoints ni licencias adicionales.
- Investigación y docencia en síntesis de voz clásica: el código y el grafo sirven como material didáctico para estudiar síntesis por formantes, temporización y modelado de tracto vocal con reglas explícitas.
- Auditoría y verificación de modelos: al construirse desde fuente y con hashes publicados (`SHA256SUMS`), es adecuado para entornos que exigen trazabilidad total del artefacto y ausencia de datos de entrenamiento opacos.
- Generación de audio de relleno o marcadores en pruebas de software: para tests de reproductores, pipelines de audio o validación de formatos WAV, donde la naturalidad no es crítica y se prioriza el tamaño y la reproducibilidad.
- Experimentación con entrada fonética directa: investigadores pueden alimentar símbolos fonéticos y comparar duraciones y contornos de tono sin pasar por el front-end de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que una prueba correcta de la forma de onda no establece inteligibilidad ni naturalidad, y que la evaluación acústica se realizó mediante pruebas de escucha manuales y mediciones de señal, sin métricas publicadas (MOS, WER, etc.).

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo con CPU y Python 3.12, incluidos dispositivos de bajo consumo.
- Opciones de despliegue: ONNX Runtime (ruta nativa) y ONNX (ruta ajustada, verificación y construcción); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Dependencias: NumPy y ONNX Runtime para inferencia; ONNX adicional para la ruta ajustada y la construcción.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Liltavia TTS | Síntesis por formantes basada en reglas (ONNX) | 0 aprendidos; ~77,3k valores fijos | No disponible (una frase por invocación) | MIT | Hugging Face, 441 kB |
| Chotu-TTS | TTS neuronal (referencia de convención de símbolos) | No disponible | No disponible | No disponible | No disponible |
| Kokoro | TTS neuronal (referencia de convención de símbolos) | No disponible | No disponible | No disponible | No disponible |

Los únicos modelos comparables mencionados en la model card son Chotu-TTS y Kokoro, citados como referencia para la numeración de símbolos y para comparaciones de desarrollo; no se aportan datos de parámetros, contexto, rendimiento ni licencia de esos modelos en la información disponible. No se dispone de más alternativas comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Es una voz inglesa experimental única; el autor advierte de zumbidos audibles, consonantes ásperas y fraseo irregular.
- Las reglas ortográficas pueden pronunciar mal palabras poco familiares, nombres propios y homógrafos como *read*.
- La inteligibilidad y la naturalidad no están garantizadas; se recomienda revisar el audio generado antes de confiar en su pronunciación.
- Solo soporta inglés; no hay capacidades multilingües.
- El grafo procesa una frase cada vez, por lo que el texto debe dividirse en frases antes de la síntesis.
- No hay datos publicados de benchmarks objetivos (MOS, WER) ni de latencia o throughput.
- La licencia MIT permite uso comercial, pero la calidad limitada y la naturaleza experimental hacen aconsejable una validación previa en producción.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo se reporta como 0,0 GB, lo que puede indicar que los artefactos no están subidos o que la métrica no está actualizada.

## Enlaces

- Hugging Face: https://huggingface.co/Puddings22/Liltavia-TTS
- Archivos referenciados en la model card (rutas relativas al repositorio): `build.py`, `vocab.json`, `config.json`, `synth.py`, `tokenizer.py`, `english.py`, `adjusted.py`, `verify.py`, `SHA256SUMS`, `requirements.txt`, `liltavia.onnx`, `sample.wav`, `LICENSE`
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
