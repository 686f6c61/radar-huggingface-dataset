# wellCh4n/beat-quantizer

## Resumen

BeatQuantizer (`BeatQuantizerForRhythm`) es un modelo neuronal especializado en la cuantización rítmica de melodías y voces. Desarrollado por el usuario wellCh4n y publicado bajo licencia Apache 2.0, resuelve un problema muy concreto del procesamiento simbólico de música: convertir tiempos de nota continuos (en segundos o en unidades de beat) en una rejilla de partitura discreta de 12 subdivisiones por pulso, de modo que las notas queden alineadas con valores musicales reales (negra, corchea, semicorchea y tresillos).

A diferencia de los modelos de lenguaje, no genera texto: es un modelo de extracción de características y decodificación estructurada. Combina un transformer Pre-LN de 8 capas con sesgo relativo (`d_model=384`, 8 cabezas, `dim_feedforward=1536`) con un decodificador de programación dinámica Viterbi monótono que impone restricciones musicales sobre la salida. Con 15,01 millones de parámetros y un peso en FP32 de unos 57 MiB, está pensado para ejecutarse en CPU con una latencia de aproximadamente 50 ms por canción completa.

Su relevancia actual radica en que automatiza una tarea que tradicionalmente requería heurísticas frágiles o corrección manual: la transcripción rítmica de interpretaciones vocales humanas, que rara vez caen exactamente sobre la rejilla. Soporta los compases 4/4, 3/4, 2/4, 6/8 y 12/8, y distingue entre sensación binaria ("straight") y de tresillo ("triplet").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Pre-LN de 8 capas con sesgo relativo (`d_model=384`, `nhead=8`, `dim_feedforward=1536`) + decodificador Viterbi DP monótono |
| Parametros totales | 15.012.619 (15,01 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa secuencias de notas, no texto) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | no disponible (modelo musical, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (57,28 MiB en FP32) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo Pre-LN con sesgo relativo, de 8 capas y dimensión oculta 384, con 8 cabezas de atención y una capa feed-forward de 1536 unidades. Sobre las representaciones que produce el transformer se aplica un decodificador de programación dinámica de Viterbi con restricción de monotonía, que busca la secuencia de posiciones en la rejilla de 12 subdivisiones por pulso que maximiza una puntuación compuesta. Esa puntuación combina la verosimilitud del modelo con una serie de penalizaciones musicales configurables (transiciones de intervalo entre onsets, sesgo contra semicorcheas espurias, penalización de mezcla de subdivisiones binarias y ternarias en el mismo pulso, penalización de desviación de duración física, entre otras).

La rejilla de resolución es de 12 subdivisiones por pulso. Para compases binarios (4/4, 3/4, 2/4) se usan las posiciones 0, 3, 4, 6, 8 y 9; para compases compuestos (6/8, 12/8) se usan 0, 2, 4, 6, 8 y 10. El modelo expone dos APIs: `quantize_sequence`, que trabaja directamente en unidades de beat continuas, y `quantize_notes`, que convierte tiempos físicos en segundos usando una lista de timestamps de pulso y devuelve fracciones exactas (`fractions.Fraction`).

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos no figuran en la model card. La evaluación publicada se realizó sobre el conjunto de test retenido de GTSinger-CN (993 clips, 4.094 compases no vistos).

## Capacidades

- Cuantización rítmica de melodías y voces sobre una rejilla de 12 subdivisiones por pulso.
- Soporte de valores musicales de negra, corchea, semicorchea y tresillos.
- Soporte de compases 4/4, 3/4, 2/4, 6/8 y 12/8.
- Distinción entre sensación binaria ("straight") y de tresillo ("triplet").
- Manejo de notas ligadas y legato mediante umbral de probabilidad (`legato_thr=0.45`).
- Entrada en dos formatos: coordenadas de beat continuas o tiempos físicos en segundos con timestamps de pulso.
- Salida en unidades enteras de rejilla de 12 o en fracciones exactas de beat.
- Procesamiento por lotes de secuencias completas de notas (una canción entera en una sola pasada).
- No soporta tool calling, function calling, agentes, visión, audio ni generación de texto: es un modelo de extracción de características y decodificación estructurada.

## Casos de uso

- Transcripción rítmica de voces cantadas: dado un conjunto de notas con tiempos de inicio y fin detectados por un separador de fuentes o un pitch tracker, el modelo las ajusta a la partitura, corrigiendo la desviación natural de la interpretación humana.
- Edición y limpieza de MIDI: en un pipeline de producción musical, se puede usar para "cuantizar" takes grabados en vivo y alinearlos a la rejilla sin perder el fraseo, gracias a las penalizaciones configurables de duración y legato.
- Generación de partituras a partir de audio: combinado con un transcripción de pitch y un beat tracker, convierte interpretaciones vocales en notación rítmica legible, con soporte de compases compuestos como 6/8 y 12/8.
- Sincronización de letras y karaoke: al alinear los onsets de cada nota con la rejilla, facilita la generación de subtítulos sincronizados y animaciones de karaoke que respetan los valores rítmicos reales.
- Preprocesamiento para modelos de generación musical simbólica: normaliza la entrada rítmica antes de pasarla a un modelo de generación de melodía, mejorando la coherencia métrica del condicionamiento.
- Investigación en musicología computacional: permite analizar estadísticamente la desviación rítmica de intérpretes respecto a la partitura, cuantificando swing, rubato y precisión métrica sobre corpus vocales.
- Herramientas de práctica musical: un editor o aplicación de aprendizaje puede mostrar al usuario en qué subdivisiones se desvía su interpretación respecto a la rejilla, usando la salida `g_on`/`g_off` como referencia.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de test retenido de GTSinger-CN (993 clips, 4.094 compases no vistos):

| Metrica | Resultado |
|---|---:|
| Bar Rhythm Exact Match (Bar EM) | 75,65% (3.097 / 4.094) |
| Strict Onset F1 (`tol=0`) | 91,51% |
| Loose Onset F1 (`tol=1`) | 91,58% |
| Tasa de falsos positivos de semicorchea | 5,77% |

No se han publicado comparaciones con modelos alternativos en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 (pesos de 57,28 MiB más overhead de activaciones para secuencias de notas).
- Ejecutable en CPU: la model card indica una latencia de aproximadamente 50 ms por canción completa en CPU.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada pueden ejecutarlo sin problema.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060 en adelante, o incluso sin GPU).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere `torch` y `numpy`); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Throughput: no disponible más allá de la latencia indicada por canción.

## Comparativa con modelos similares

No se dispone de modelos comparables en la información proporcionada. La model card no incluye comparaciones con otras herramientas de cuantización rítmica (como las funciones de cuantización de DAWs, librerías de música simbólica como music21 o madmom). Se indica "no disponible".

## Limitaciones y advertencias

- Modelo especializado exclusivamente en ritmo: no procesa pitch, timbre ni contenido armónico; el MIDI de entrada se usa como contexto, pero no se predice.
- Rango de pitch limitado a MIDI 36–88 según la API; notas fuera de ese rango pueden no manejarse correctamente.
- Tempo limitado al rango [30, 240] BPM (se recorta fuera de ese intervalo).
- Solo soporta cinco compases (4/4, 3/4, 2/4, 6/8, 12/8); otros compases no están cubiertos.
- La evaluación se realizó únicamente sobre GTSinger-CN (corpus vocal en chino); el rendimiento en otros géneros, idiomas o instrumentos no está documentado.
- Riesgo de errores en pasajes con rubato extremo, síncopas complejas o cambios de tempo no lineales.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; conviene auditar el código antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las obligaciones de atribución.
- No se documentan sesgos específicos más allá de los derivados del corpus de entrenamiento (voz cantada en chino).
- El modelo tiene 0 likes y 77 descargas en el momento de la consulta; es un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wellCh4n/beat-quantizer
- No se han encontrado enlaces adicionales (papers, blogs, repositorios o demos) en la información disponible.
