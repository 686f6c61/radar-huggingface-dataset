# rootlocalghost/sava-onnx

## Resumen

SAVA ONNX es una exportación autocontenida en formato ONNX del modelo SAVA de Inworld, orientado a detección de actividad de voz (VAD) en flujo continuo y detección de fin de turno (end-of-turn detection). Lo publica el usuario rootlocalghost en Hugging Face como conversión del modelo original `inworld/sava`, con el objetivo declarado de usarlo en AI Studio. El repositorio ocupa aproximadamente 0,1 GB, lo que indica un modelo pequeño pensado para inferencia en tiempo real más que para generación de texto.

El interés práctico de esta ficha radica en que cubre una pieza de infraestructura muy concreta en pipelines de voz: decidir cuándo hay voz y cuándo ha terminado el turno de habla de un usuario, con una ventana de análisis de 16 kHz y un salto (hop) de 40 ms. La model card declara una paridad numérica aproximada de 1e-6 respecto al modelo original, lo que sugiere una conversión cuidadosa de los pesos. No obstante, la información pública disponible es muy escasa: no se documentan licencia, idiomas, parámetros ni benchmarks.

Al tratarse de una conversión y no de un modelo nuevo, todo el mérito de la arquitectura y de los pesos corresponde a los autores originales de `inworld/sava`. Esta ficha se limita a describir lo que consta en la información proporcionada y marca como "no disponible" todo aquello que no aparece.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo original `inworld/sava`; exportado a ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No aplica (modelo de streaming con hop de 40 ms a 16 kHz) |
| Tipos de cuantizacion | No disponible (el repo contiene pesos ONNX; no se detallan precisiones) |
| Idiomas soportados | No disponibles (modelo de audio, independiente del idioma de texto) |
| Licencia | No disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo. Lo único que consta es que se trata de un export ONNX autocontenido del modelo `inworld/sava`, que opera sobre audio a 16 kHz con un hop de 40 ms y que realiza dos tareas: VAD en streaming y detección de fin de turno. La model card indica una paridad aproximada de 1e-6 frente al modelo original, lo que apunta a una conversión fiel de pesos y operaciones, pero no se detallan capas, tipo de red ni estrategia de conversión.

Tampoco se documentan los datos de entrenamiento del modelo original: no consta el volumen de audio, la composición del dataset, ni si hubo etapas de ajuste fino o preferencias. Cualquier afirmación sobre estas cuestiones sería especulativa y no se incluye en esta ficha. Para obtener detalles de arquitectura y entrenamiento habría que consultar la model card de `inworld/sava`, que no forma parte de la información proporcionada.

## Capacidades

- Detección de actividad de voz (VAD) en flujo continuo sobre audio de 16 kHz.
- Detección de fin de turno (end-of-turn detection), es decir, determinar cuándo el hablante ha terminado su intervención.
- Procesamiento en streaming con un hop de 40 ms, adecuado para decisiones de baja latencia.
- Exportación autocontenida en ONNX, pensada para ejecutarse en AI Studio.
- Paridad numérica aproximada de 1e-6 respecto al modelo original `inworld/sava`.
- No consta soporte de generación de texto, tool calling, agentes, visión ni capacidades multilingües de texto.

## Casos de uso

- Segmentación de voz en pipelines de ASR: el modelo marca los tramos con voz antes de enviar el audio a un reconocedor, lo que evita transcribir silencio y reduce coste de cómputo. El hop de 40 ms permite decisiones casi en tiempo real.
- Detección de fin de turno en asistentes conversacionales: al identificar cuándo el usuario ha terminado de hablar, el sistema puede disparar la respuesta del ASR y del LLM sin esperas fijas artificiales, lo que mejora la sensación de fluidez.
- Telefonía y atención al cliente: en llamadas con ruido de fondo, un VAD en streaming filtra tramos sin habla y activa la detección de fin de turno para gestionar el diálogo multi-turno.
- Subtitulado y transcripción en directo: el modelo se usa como etapa previa para trocear el audio en segmentos con voz y alinear la transcripción con los tiempos reales.
- Control por voz en dispositivos embebidos: al ser una exportación ONNX de tamaño reducido (repo de 0,1 GB), puede integrarse en entornos con recursos limitados que ejecutan inferencia ONNX Runtime.
- Filtrado de audio en grabaciones offline: procesar ficheros largos para eliminar silencios y detectar pausas que separan intervenciones de distintos hablantes.
- Evaluación de calidad de audio en producción: medir la proporción de voz y la distribución de pausas en llamadas o grabaciones para detectar problemas de captura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica citada es la paridad aproximada de 1e-6 respecto al modelo original `inworld/sava`, que es una medida de fidelidad de la conversión, no de rendimiento de la tarea.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,1 GB, lo que sugiere que el modelo puede ejecutarse en CPU y en GPUs de gama baja.
- GPU recomendadas: no disponibles. Por el tamaño del repo, es razonable esperar que funcione en cualquier GPU consumer, pero no hay datos que lo confirmen.
- Cabe en GPU consumer: probablemente sí, dado el tamaño de 0,1 GB, aunque no se documenta.
- Opciones de despliegue: al estar en formato ONNX, es compatible con ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son adecuados para este tipo de modelo de audio.
- Latencia y throughput: no disponibles; el hop de 40 ms a 16 kHz marca la granularidad temporal de las decisiones, pero no se publican cifras de latencia ni de throughput.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La alternativa directa es el modelo original `inworld/sava`, del que esta exportación deriva; no se detallan diferencias de rendimiento más allá de la paridad de 1e-6 declarada.

| Modelo | Formato | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| rootlocalghost/sava-onnx | ONNX | VAD y fin de turno en streaming | No disponible | Hugging Face |
| inworld/sava | No disponible | VAD y fin de turno en streaming | No disponible | Hugging Face |

## Limitaciones y advertencias

- La licencia no está documentada en el repositorio, por lo que no puede confirmarse que el uso comercial esté permitido; conviene revisar la licencia del modelo base `inworld/sava` antes de usarlo en producción.
- No se detallan los idiomas ni las condiciones acústicas de entrenamiento, así que no hay garantías sobre el comportamiento en ruido, reverberación o códecs concretos.
- Al ser una conversión, cualquier cambio de precisión en la exportación ONNX puede alterar ligeramente las decisiones de umbral; la paridad de 1e-6 es una cifra declarada por el autor y no verificada de forma independiente.
- No se documentan sesgos conocidos, pero al tratarse de un modelo de audio, es esperable que el rendimiento varíe según acento, edad, género y calidad de micrófono; no hay datos para cuantificarlo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se especifica la versión de ONNX ni las operaciones utilizadas, lo que puede afectar a la compatibilidad con distintos runtimes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rootlocalghost/sava-onnx
- Modelo base: https://huggingface.co/inworld/sava
