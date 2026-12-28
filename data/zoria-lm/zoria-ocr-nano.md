# zoria-lm/Zoria-OCR-Nano

## Resumen

Zoria-OCR-Nano es un modelo vision-language de tipo image-text-to-text especializado en OCR y reconocimiento de texto manuscrito (HTR) en ucraniano, desarrollado por zoria-lm. Se obtiene mediante ajuste fino completo de Qwen/Qwen3.5-4B sobre el conjunto de datos RUKOPYS (Universidad Católica Ucraniana), con un total de 4.539.265.536 parámetros en pesos safetensors y un repositorio de 9,1 GB.

El modelo forma parte del conjunto Zoria OCR Trio y resuelve una tarea concreta: recibir una fotografía o escaneo de una página y devolver, en una sola pasada, los regiones de la página con su tipo (`handwritten`, `printed`, `formula`, `table`, `annotation`, `image`, `graph`), sus coordenadas normalizadas 0..999 y el texto transcrito. Su relevancia ahora radica en que combina detección de layout, clasificación de regiones y transcripción en una única salida estructurada, algo que tradicionalmente requiere varios modelos encadenados, y lo hace con licencia Apache-2.0 y pesos abiertos.

En el benchmark RUKOPYS test (382 páginas, presupuesto de imagen de 4,19 MP, consenso MBR con 6 muestras) obtiene un composite de 0,858, por debajo de los otros miembros del trío (0,951 en conjunto) pero como modelo individual es el mejor del grupo en el conjunto dev (0,920 sin dictados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language multimodal (image-text-to-text), derivada de Qwen3.5-4B; no se detalla si es densa o MoE |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el límite de generación observado en evaluación es de 16 384 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio de 9,1 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Qwen/Qwen3.5-4B con la librería `transformers`, orientado a la salida en formato `x1 y1 x2 y2 <tipo> texto`, un registro por región, con coordenadas en rango 0..999 y el símbolo `↵` para indicar saltos de línea internos. El decodificador es de tipo carácter a carácter (cada carácter es un token propio) y la decodificación está restringida al conjunto de caracteres presentes en los datos de entrenamiento, listado en `zoria_vocab.json`.

El entrenamiento se hizo sobre el split `train` de RUKOPYS, depurándolo de las líneas `silver` de dev y de páginas sintéticas de cuadernos, durante 4 épocas, la última a resolución completa y solo sobre `train`. Los pesos finales son el promedio de tres checkpoints. El recetario sigue de cerca al de Karb-4B: salida compacta "una línea por región", vocabulario reducido (aquí por carácter), token dropout en la entrada durante teacher forcing, penalización por letras visualmente parecidas e Interline CutMix, que mezcla líneas de páginas distintas. El presupuesto de imagen durante el entrenamiento y la evaluación fue de 4,19 MP. La selección de hiperparámetros se hizo sobre 48 páginas de dev apartadas del entrenamiento; las páginas de test no se usaron.

## Capacidades

- Detección de regiones sobre una página escaneada o fotografiada y devolución de sus coordenadas normalizadas 0..999.
- Clasificación de cada región en `handwritten`, `printed`, `formula`, `table`, `annotation`, `image` o `graph`.
- Reconocimiento de texto manuscrito en ucraniano (HTR) y de texto impreso (OCR).
- Salida estructurada en una sola pasada, convertible a JSON de regiones RUKOPYS mediante la función `parse()` de `zoria_mini/train_v2.py`.
- Decodificación restringida por vocabulario de caracteres del conjunto de entrenamiento.
- Evaluación con consenso MBR sobre múltiples muestras y escalas (`--samples 4 --scales 1.0,0.85`), o modo greedy (unas 6 veces más rápido y algo peor).
- Soporte de `pipeline_tag: image-text-to-text` y uso con endpoints compatibles.
- No se documentan capacidades de tool calling, agentes, visión general, audio o razonamiento multi-paso fuera del dominio OCR documental.

## Casos de uso

- Digitalización de archivos históricos ucranianos: el modelo devuelve por cada página las regiones con coordenadas y el texto, lo que permite reconstruir un corpus buscable sin segmentación previa; conviene aplicar consenso MBR (varias muestras) para mitigar bucles de generación en páginas con puntillados o líneas repetitivas.
- Procesado de ejercicios escolares y universitarios: la clasificación en `handwritten`, `formula`, `printed` y `table` permite separar enunciados impresos de respuestas manuscritas y alimentar sistemas de corrección automática.
- Dictados y apuntes de aula: en RUKOPYS obtiene recuerdo alto en la fuente de dictados (0,962 en el composite por fuente en el marco del trío), lo que encaja con transcripción de cuadernos de clase en serie.
- Extracción de layout para pipelines de Document AI: el formato `x1 y1 x2 y2 <tipo> texto` y la función `parse()` permiten convertir la salida en JSON de regiones para integrarla en motores de búsqueda documental o bases de datos estructuradas.
- Análisis de formularios y tablas manuscritas: la etiqueta `table` y las coordenadas de región sirven para localizar tablas dentro de la página antes de un post-procesado tabular.
- Procesado por lotes con vLLM: con `vllm==0.33.0` y ejecución greedy (aproximadamente 6 veces más rápida) es viable transcribir volúmenes grandes de escaneos donde se prioriza throughput sobre exactitud máxima.
- Etiquetado asistido de nuevos corpus: su salida estructurada y su vocabulario cerrado permiten generar anotaciones preliminares de regiones y texto para un posterior juez humano, como se refleja en las páginas `silver` del propio RUKOPYS.

## Benchmarks y rendimiento

Evaluación oficial con el scorer `rukopys-eval`, 382 páginas de test, presupuesto de imagen 4,19 MP, consenso MBR sobre 6 variantes de reconocimiento:

| Modelo | Composite ↑ | DetF1 ↑ | ClassAcc ↑ | RegionCER ↓ | PageCER ↓ |
|---|---|---|---|---|---|
| Zoria-OCR-Nano | 0,858 | 0,938 | 0,986 | 0,056 | 0,231 |
| Zoria OCR Trio (conjunto) | 0,951 | 0,942 | 0,989 | 0,041 | 0,056 |

Desglose por fuente para Zoria-OCR-Nano: archivo 0,472, dictados 0,962, escuela 0,918, universidad 0,918. Según la model card, el valor de archivo se debe a una única página con líneas de puntos en la que el modelo entró en bucle repitiendo puntos hasta el límite de 16 384 tokens; en el resto de fuentes el modelo está al nivel de Nano BPE. En dev, Nano fue la mejor de las modelos individuales, con composite 0,920 sin dictados.

## Requisitos de hardware

- VRAM estimada: no se publica. Con 4,54 mil millones de parámetros, una inferencia en bf16/fp16 de los pesos requiere del orden de 9 GB solo en pesos; el tamaño del repositorio (9,1 GB) es coherente con ello. Con cuantización de 4 bits las estimaciones de los pesos caen aproximadamente a un cuarto, pero no se documentan formatos de cuantización disponibles.
- GPU recomendadas: no disponible en la información proporcionada; el ejemplo oficial usa vLLM, por lo que el despliegue canónico está pensado para GPU de clase datacenter o workstation con soporte de atención eficiente para modelos de visión-lenguaje.
- Cabeza en GPU de consumo: no confirmado explícitamente; el tamaño de los pesos (unos 9 GB en bf16) está dentro del rango de tarjetas de 16-24 GB de VRAM solo en esa modalidad, sin contar activaciones ni buffers de imagen.
- Opciones de despliegue: `vllm==0.33.0` (indicado en la model card), más `transformers` y `rapidfuzz` como dependencias; no se ofrecen GGUF ni instrucciones para llama.cpp u Ollama.
- Latencia y throughput: no se publican cifras absolutas. La model card indica únicamente que la ejecución greedy (sin `--samples` ni `--scales`) es aproximadamente 6 veces más rápida que el modo con consenso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Composite RUKOPYS test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zoria-OCR-Nano | 4,54 B | no disponible (límite de generación 16 384 tokens observado) | 0,858 | Apache-2.0 | Hugging Face, pesos safetensors |
| Zoria OCR Trio | no disponible (conjunto de tres modelos, Nano entre ellos) | no disponible | 0,951 | Apache-2.0 | Hugging Face |
| Zoria-OCR-Mini | no disponible | no disponible | no disponible | Apache-2.0 (según repositorio zoria-lm) | Hugging Face |
| Zoria-OCR-Nano-BPE | no disponible | no disponible | no disponible | Apache-2.0 (según repositorio zoria-lm) | Hugging Face |

La model card recomienda usar la variante Mini o Nano-BPE en lugar de Nano cuando se despliega un único modelo fuera del trío. No se han especificado en la información disponible comparativas con modelos externos de OCR.

## Limitaciones y advertencias

- Idioma: el único idioma declarado es ucraniano; no hay soporte documentado de otros idiomas.
- Bucles de generación: en una página de archivo con líneas de puntos el modelo repitió puntos hasta agotar el límite de 16 384 tokens, lo que hunde el composite en la fuente de archivo (0,472). Fuera del trío conviene fijar límites de generación y validar salida.
- Calidad inferior a la del conjunto: PageCER de 0,231 frente a 0,056 del trío; el consenso MBR con varias muestras y escalas mejora el resultado, pero multiplica el coste.
- Rendimiento dependiente del modo: el modo greedy es unas 6 veces más rápido pero "algo peor" según el autor; no se cuantifica la degradación.
- Vocabulario cerrado: la decodificación está restringida a los caracteres vistos en entrenamiento, por lo que cualquier símbolo inédito (otros alfabetos, glifos raros, notación especial) no puede generarse.
- Sesgos: no se documenta análisis de sesgos en la información disponible; el rendimiento varía de forma sustancial por fuente (archivo frente a dictados), lo que implica sesgo hacia registros escolares y universitarios contemporáneos.
- Riesgo de alucinación: en OCR, el riesgo se materializa como transcripciones plausibles pero incorrectas o bucles; la model card no reporta tasas de alucinación más allá del caso mencionado.
- Licencia: Apache-2.0, lo que permitiría uso comercial, pero la licencia no exime de verificar el modelo base Qwen/Qwen3.5-4B ni los términos del dataset RUKOPYS de la Universidad Católica Ucraniana.
- Producción: el repositorio es reciente (creado en diciembre de 2026) y con poca tracción (51 descargas, 0 me gusta); no hay datos de estabilidad a largo plazo ni de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zoria-lm/Zoria-OCR-Nano
- Conjunto Zoria OCR Trio (card con detalles de entrenamiento y evaluación): https://huggingface.co/zoria-lm/Zoria-OCR-Trio
- Variante Mini: https://huggingface.co/zoria-lm/Zoria-OCR-Mini
- Variante Nano BPE: https://huggingface.co/zoria-lm/Zoria-OCR-Nano-BPE
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/UkrainianCatholicUniversity/rukopys
- Scorer oficial: https://huggingface.co/UkrainianCatholicUniversity/rukopys-eval
- Receta de entrenamiento de referencia (Karb-4B): https://huggingface.co/Deelle/Karb-4B
