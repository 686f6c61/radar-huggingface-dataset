# zoria-lm/Zoria-OCR-Nano

## Resumen

Zoria-OCR-Nano es una de las tres variantes que componen Zoria OCR Trio, un conjunto de modelos de reconocimiento óptico de caracteres (OCR) y de texto manuscrito (HTR) especializados en documentos en ucraniano y desarrollados por zoria-lm. El modelo toma la imagen de una página (foto o escaneo) y devuelve, en una sola pasada, la localización de cada región detectada, su tipo (`handwritten`, `printed`, `formula`, `table`, `annotation`, `image` o `graph`) y el texto que contiene. Es un «Nano» porque emplea una tokenización carácter a carácter: cada carácter se corresponde con un token individual, lo que permite una transcripción muy precisa del alfabeto ucraniano.

Se trata de un ajuste completo (finetune) del modelo multimodal Qwen/Qwen3.5-4B sobre el dataset RUKOPYS (Ukrainian Catholic University), con aproximadamente 4.539 millones de parámetros (4.54 B) y pesos en formato safetensors. Su relevancia práctica radica en que, combinado con las otras dos variantes de la trilogía (Mini y Nano BPE), alcanza un composite de 0.951 en el benchmark RUKOPYS test, el mejor resultado publicado entre sistemas abiertos para OCR de manuscrito ucraniano en el momento de redactar esta ficha. Por sí solo, obtiene un composite de 0.858.

El modelo está orientado a pipelines de document AI donde se requiere localización + clasificación + transcripción en un único modelo y en un solo modelo de pesos, sin necesidad de cascadas de detección, clasificación y reconocimiento independientes. Su licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen/Qwen3.5-4B finetune, imagen-texto a texto) |
| Parametros totales | 4.539.265.536 (≈4,54 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card menciona un límite de generación de 16384 tokens) |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors son aplicables las cuantizaciones estándar de Qwen3.5 (GGUF, AWQ, GPTQ) pero no se documenta soporte oficial |
| Idiomas soportados | Ucraniano (`uk`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Tamano del repo | 9,1 GB |
| Dataset de entrenamiento | UkrainianCatholicUniversity/rukopys |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo de lenguaje multimodal con entrada de imagen y texto y salida de texto. Sobre esa base, zoria-lm realizó un ajuste completo sobre el split `train` del dataset RUKOPYS, excluyendo el split `dev` y eliminando tanto filas `silver` derivadas de `dev` como páginas sintéticas de cuaderno. El entrenamiento duró 4 épocas, con la última realizada únicamente sobre `train` a resolución completa; los pesos finales son el promedio de tres snapshots.

La salida del modelo es una línea por región con el formato `x1 y1 x2 y2 <tipo> texto`, donde las coordenadas van de 0 a 999 y el símbolo `↵` marca un salto de línea dentro de una región. La tokenización carácter a carácter es la innovación técnica principal de esta variante «Nano»: cada carácter equivale a un token y la decodificación se restringe al vocabulario de caracteres observado en los datos de entrenamiento (lista en `zoria_vocab.json`, aplicada por `eval_v2.py`). Este diseño mejora la precisión en la transcripción de alfabeto ucraniano frente a tokenizaciones BPE, a coste de mayor longitud de secuencia. La model card indica que en `dev` fue la mejor de las variantes individuales (composite 0.920 sin dictados).

## Capacidades

- Reconocimiento óptico de texto impreso y manuscrito en ucraniano.
- Detección de regiones de texto con coordenadas normalizadas (0-999) y clasificación en siete tipos: `handwritten`, `printed`, `formula`, `table`, `annotation`, `image`, `graph`.
- Transcripción de texto por región con marcado de saltos de línea internos (`↵`).
- Salida en formato parseable a JSON de regiones RUKOPYS mediante la función `parse()` de `zoria_mini/train_v2.py`.
- Inferencia de una sola pasada para localización, clasificación y transcripción, sin cascadas de modelos.
- Decodificación con muestreo y multi-escala opcional (`--samples 4 --scales 1.0,0.85`) para mejorar la precisión a cambio de reducir el throughput.
- Decodificación restringida por vocabulario de caracteres ucranianos (`zoria_vocab.json`).
- Soporte de cuantización estándar mediante safetensors + transformers (no se documenta soporte de herramienta de agente o tool calling).
- No se documenta visión más allá de la lectura de la imagen de página, ni audio, ni soporte multilingüe distinto del ucraniano.

## Casos de uso

- Digitalización de archivos históricos: el modelo procesa escaneos de manuscritos de archivo ucranianos y devuelve las regiones y sus transcripciones. Conviene usar la variante Trio o Mini cuando haya páginas con líneas de puntos, ya que esta variante presentó un bucle degenerativo en una página de archivo (escribiendo puntos hasta el límite de 16384 tokens).
- Procesamiento de exámenes y dictados escolares: la ventaja del modelo sobre los datasets de dictados (0.962 de composite parcial) lo hace apto para corrección automática de transcripciones manuscritas de alumnos.
- Reconocimiento en documentos universitarios: apto para exámenes y apuntes (0.918 en el subset «universidad»), en escenarios de gestión documental de instituciones educativas.
- Extracción estructurada de tablas y fórmulas: al clasificar las regiones en `table` y `formula`, permite derivar pipelines específicos para cada tipo de contenido sin un detector adicional.
- Integración en sistemas OCR de página completa: al devolver bounding boxes normalizados y texto, se puede convertir a JSON RUKOPYS con `parse()` y guardar en una base documental o indexar para búsqueda.
- Pipeline de OCR en servidor con vLLM: la model card documenta un script `zoria_mini/eval_v2.py` que sirve de esqueleto para procesar lotes de carpetas con escaneos propios (`--label-dir my_scans`), útil en procesamiento por lotes de archivos administrativos.
- Evaluación comparativa de sistemas OCR en ucraniano: uso como referencia en benchmarks sobre RUKOPYS con el scorer `rukopys-eval`.
- Reconocimiento asistido en cuadernos y notas de clase: pese a que los datos sintéticos de cuaderno se eliminaron del entrenamiento, la variante Nano es apta para documentos escolares y universitarios con regiones mixtas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre la evaluación RUKOPYS test (scorer oficial `rukopys-eval`, 382 páginas, presupuesto de imagen 4.19 MP, consenso MBR sobre 6 variantes de reconocimiento):

| Modelo | Composite ↑ | DetF1 ↑ | ClassAcc ↑ | RegionCER ↓ | PageCER ↓ |
|---|---|---|---|---|---|
| **Zoria OCR Nano** | 0,858 | 0,938 | 0,986 | 0,056 | 0,231 |
| Zoria OCR Trio | 0,951 | 0,942 | 0,989 | 0,041 | 0,056 |

Por fuente (model card): archivo 0.472, dictados 0.962, escuela 0.918, universidad 0.918. La model card achaca el bajo resultado en archivo a que en una página de archivo con líneas de puntos el modelo entró en un bucle y escribió puntos hasta el límite de tokens (16 384), lo que arrastra el composite. En el resto de fuentes la variante Nano se encuentra en niveles comparables a Nano BPE. En `dev`, sin dictados, el composite fue de 0.920.

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada en inferencia (no disponible de forma oficial; estimación basada en el tamaño de los pesos): aproximadamente 9-10 GB en FP16/BF16; ≈5 GB en int8; ≈3 GB en 4 bits. Al aunar visión y texto, el pico de memoria puede superar estas cifras según la resolución de página y el presupuesto de imagen usado.
- GPU recomendadas: A100/H100 para evaluación RUKOPYS a tamaño completo con 6 muestras; en consumer destacan RTX 4090 (24 GB), RTX 3090 (24 GB), A6000 (48 GB) y L40S. En GPUs por debajo de 8 GB solo sería viable con cuantización 4 bits y presupuesto de imagen reducido.
- Opciones de despliegue: la model card usa vLLM 0.33.0 junto con `rapidfuzz`, y scripts propios `eval_v2.py`. No se documenta soporte oficial de llama.cpp, Ollama ni TGI, aunque por el formato safetensors son herramientas potencialmente compatibles pero no verificadas.
- Latencia y throughput: no disponibles de forma oficial. La model card indica que sin `--samples` y `--scales` la inferencia es aproximadamente 6 veces más rápida, a cambio de peor calidad (modo greedy). El límite de generación observado en la página problemática fue de 16 384 tokens, lo que marca un techo de longitud por página.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado RUKOPYS test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zoria OCR Nano | ≈4,54 B | No disponible (límite de generación 16 384 tokens) | Composite 0,858 | Apache 2.0 | Hugging Face |
| Zoria OCR Mini | No disponible | No disponible | No disponible en esta ficha | Apache 2.0 (por herencia de la trilogía) | Hugging Face |
| Zoria OCR Nano BPE | No disponible | No disponible | No disponible en esta ficha | Apache 2.0 (por herencia de la trilogía) | Hugging Face |
| Zoria OCR Trio | No disponible | No disponible | Composite 0,951 | Apache 2.0 | Hugging Face |

Todas las variantes comparten el dataset RUKOPYS y la arquitectura base Qwen3.5-4B. La diferencia principal entre Nano y Nano BPE está en la tokenización (carácter a carácter frente a BPE), con ventaja de Nano en `dev` sin dictados (composite 0.920). La comparativa con sistemas OCR cerrados (Google Vision, Azure Document Intelligence, Tesseract entrenado para ucraniano) no está disponible en la información consultada.

## Limitaciones y advertencias

- **Sesgo de idioma**: el modelo está entrenado exclusivamente para ucraniano (`uk`). Su uso en castellano, ruso u otros idiomas no está documentado y es probable que produzca transcripciones erróneas.
- **Riesgo de bucle degenerativo**: se documenta un caso real en una página de archivo con líneas de puntos donde el modelo escribió puntos hasta el límite de 16 384 tokens, degradando el composite de archivo hasta 0.472. En producción conviene aplicar un detector de repetición o un límite de tokens por página.
- **PageCER alto en solitario**: 0.231 de PageCER es considerablemente peor que el 0.056 de Zoria OCR Trio. Si la precisión de página es crítica, se recomienda usar la trilogía o la variante Mini.
- **Resolución de página**: el resultado oficial se obtiene con presupuesto de imagen de 4.19 MP; resoluciones inferiores pueden degradar la precisión sin aviso.
- **Decodificación**: sin muestreo multi-escala, la inferencia es ~6 veces más rápida pero peor en calidad. El coste de la decodificación con 6 muestras (MRB) es alto.
- **Dependencia del ecosistema vLLM**: la guía de ejecución fija `vllm==0.33.0`; versiones distintas pueden no ser compatibles. No se documenta soporte de llama.cpp, Ollama ni TGI.
- **Licencia**: Apache 2.0 permite uso comercial siempre que se mantengan los avisos de atribución. No obstante, el dataset RUKOPYS subyacente tiene sus propias condiciones que conviene revisar antes de redistribuir derivados.
- **Falta de documentación de cuantizaciones**: la model card no proporciona pesos GGUF, AWQ ni GPTQ; las estimaciones de memoria son derivadas.
- **Contexto**: no se publica la longitud de contexto total, solo el límite de generación (16 384 tokens); esto condiciona la máxima longitud de transcripción por página.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zoria-lm/Zoria-OCR-Nano
- Repositorio de la trilogía Zoria OCR Trio: https://huggingface.co/zoria-lm/Zoria-OCR-Trio
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante Nano BPE: https://huggingface.co/zoria-lm/Zoria-OCR-Nano-BPE
- Variante Mini: https://huggingface.co/zoria-lm/Zoria-OCR-Mini
- Dataset RUKOPYS: https://huggingface.co/datasets/UkrainianCatholicUniversity/rukopys
- Scorer rukopys-eval: https://huggingface.co/UkrainianCatholicUniversity/rukopys-eval
- Script de eval y parse: https://huggingface.co/zoria-lm/Zoria-OCR-Trio/blob/main/zoria_mini/train_v2.py
