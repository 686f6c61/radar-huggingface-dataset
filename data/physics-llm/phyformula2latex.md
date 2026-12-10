# Physics-LLM/PhyFormula2LaTeX

## Resumen

PhyFormula2LaTeX es un modelo de reconocimiento de fórmulas físicas que convierte imágenes de expresiones matemáticas en su representación LaTeX. Lo desarrolla el colectivo Physics-LLM como un fine-tune del modelo UniRec-0.1B (`topdu/unirec-0.1b`), un reconocedor de texto de escena de 0,1 mil millones de parámetros, al que se le ha especializado en el dominio de la física mediante entrenamiento supervisado sobre 10,2 millones de pares imagen-LaTeX extraídos de artículos de arXiv.

El modelo parte de la arquitectura de UniRec, un transformer visión-lenguaje con encoder visual y decoder autorregresivo, y tras el fine-tune se aplicó una poda de vocabulario que redujo el tokenizador de 56.371 a 11.692 tokens, rebajando el peso del repositorio de 0,54 GB a 0,40 GB sin pérdida apreciable de calidad. No requiere adaptadores: los pesos resultantes son autónomos y se cargan directamente sobre el código de UniRec en OpenOCR.

Su relevancia radica en la digitalización de literatura científica en física: permite recuperar LaTeX editable a partir de capturas de fórmulas en PDF, algo útil para pipelines de minería de papers, reconstrucción de ecuaciones y conversión de documentos escaneados. Es un modelo pequeño y especializado, no un modelo de propósito general, y su uso está pensado para integrarse en aplicaciones de conversión de documentos más amplias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (encoder visual + decoder autorregresivo), basada en UniRec-0.1B |
| Parametros totales | 0,1 mil millones (100 M), segun el modelo base UniRec-0.1B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `model.pth`, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (la salida es LaTeX, independiente del idioma natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.pth` (PyTorch) + `config.json`, `unirec_tokenizer_mapping.json`, `keepmap.json` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de UniRec-0.1B, un reconocedor de texto de escena compuesto por un encoder visual y un decoder de lenguaje autorregresivo. Durante el fine-tune se entrenaron el encoder visual y el decoder, mientras que los embeddings de palabra, la cabeza de salida y las capas BatchNorm permanecieron congelados. El entrenamiento consistió en una sola pasada de 268.411 pasos con learning rate de 3e-5 para el decoder y 1e-5 para el encoder, 2.000 pasos de warm-up, decaimiento coseno hasta el 10 %, label smoothing de 0,1 y aumento de imagen aplicado al 30 % de las muestras.

Los datos de entrenamiento son recortes de fórmulas extraídos de PDF de artículos de física de arXiv, etiquetados con el LaTeX original de los autores: 10.209.505 pares de entrenamiento, 1.458.501 de validación y 2.917.001 de test. La partición es estricta por artículo (un paper pertenece a un único conjunto) y está estratificada por año, campo, longitud y complejidad. Se descartaron imágenes mayores de 960 x 1408 píxeles. Tras el fine-tune se aplicó una poda de vocabulario de 56.371 a 11.692 tokens; en una prueba con 200.000 fórmulas, el texto generado coincidió antes y después de la poda en todos los casos salvo cinco (cuatro eran la misma fórmula tras normalización y uno era erróneo en ambos casos).

## Capacidades

- Reconocimiento óptico de fórmulas matemáticas y físicas a partir de imágenes, con salida en LaTeX.
- Generación de LaTeX en la forma en que los autores lo escriben en artículos de arXiv, incluyendo comandos definidos por clases de revistas.
- Manejo de fórmulas de distinta longitud y complejidad (una línea o varias líneas), aunque con rendimiento decreciente en las más largas.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene modo de pensamiento (thinking mode), visión general, audio ni otras capacidades multimodales más allá del reconocimiento de fórmulas.
- Capacidades multilingües: no disponibles como tales; la salida es código LaTeX, no lenguaje natural.

## Casos de uso

- Digitalización de literatura científica: convertir capturas de fórmulas de PDF de física en LaTeX editable para reconstruir ecuaciones en un editor o en un repositorio de código, aprovechando que el modelo fue entrenado con LaTeX real de autores de arXiv.
- Minería de papers y bases de conocimiento: extraer automáticamente las fórmulas de un corpus de artículos y almacenarlas en formato estructurado para búsqueda semántica o análisis de contenido matemático.
- Conversión de apuntes y libros escaneados: procesar imágenes de fórmulas manuscritas o impresas en material docente y generar LaTeX listo para compilar, siempre que las imágenes no superen 960 x 1408 píxeles.
- Integración en pipelines de publicación: dentro de una aplicación tipo PHYStruct, normalizar la salida del modelo con un encoder de formas canónicas para obtener una coincidencia exacta del 65,7 % frente al 5,4 % del modelo solo, lo que permite validación automática de ecuaciones.
- Asistencia a investigadores: pegar una captura de una fórmula de un paper y obtener el LaTeX para reutilizarlo en un manuscrito propio, reduciendo el tiempo de transcripción manual.
- Preprocesado para modelos mayores: usar este modelo ligero como primer paso para convertir fórmulas a LaTeX y alimentar después a un LLM de razonamiento matemático o a un sistema de resolución simbólica.
- Archivado y accesibilidad: generar descripciones LaTeX de fórmulas en documentos para hacerlos accesibles a lectores de pantalla o para indexación full-text.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 2.915.719 fórmulas de test, con las métricas propias de UniRec (`RecMetric`, `CMERMetric`). La columna "modelo solo" compara la salida contra el LaTeX tal como lo escribió el autor; "con el encoder" aplica una normalización común a salida y referencia (el encoder forma parte de la aplicación PHYStruct, no de estos pesos).

| Medida | Modelo solo | Con el encoder |
|---|---|---|
| Accuracy | 28,1 % | 65,9 % |
| Exact match | 5,4 % | 65,7 % |
| Edit similarity | 88,3 % | 94,9 % |
| BLEU | 80,0 | 94,0 |
| ROUGE-L | 92,1 | 97,2 |
| Edit distance (caracteres, menor es mejor) | 22,3 | 10,0 |

Desglose de accuracy con el encoder por tipo de fórmula:

| Categoría | Accuracy |
|---|---|
| Fórmulas cortas / medias / largas | 80,8 % / 61,9 % / 37,9 % |
| Una línea / varias líneas | 70,4 % / 38,9 % |

Comparación con la versión anterior del repositorio (UniRec-0.1B podado con adaptador LoRA), sobre las mismas 120.000 fórmulas de test: accuracy del 57,4 % antes frente al 65,6 % ahora.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 0,1 mil millones de parámetros con pesos de aproximadamente 0,40 GB, la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más de VRAM; el cuello de botella real es el encoder visual y el tamaño de la imagen de entrada.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060, RTX 4060 o superior ofrece margen de sobra. Para procesamiento por lotes a gran escala se pueden usar A100 o H100, aunque el modelo no las necesita.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU dedicada reciente e incluso en algunas integradas con suficiente memoria compartida.
- Opciones de despliegue: el modelo se carga con el código de UniRec en OpenOCR (`openocr-python`), construyendo la arquitectura desde `config.json`, cargando `model.pth` y decodificando los ids de token con `unirec_tokenizer_mapping.json`. No hay versiones publicadas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Advertencia de carga: es imprescindible comprobar las claves faltantes e inesperadas al cargar; una carga no estricta que no coincida con ningún peso deja pesos aleatorios sin lanzar error.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PhyFormula2LaTeX | 0,1 mil millones | no disponible | Apache-2.0 | Hugging Face, pesos `model.pth` | Especializado en fórmulas de física, fine-tune de UniRec-0.1B |
| UniRec-0.1B (`topdu/unirec-0.1b`) | 0,1 mil millones | no disponible | Apache-2.0 | Hugging Face, OpenOCR | Modelo base de reconocimiento de texto de escena, no especializado en fórmulas |
| Versión anterior del repositorio (UniRec podado + LoRA) | 0,1 mil millones | no disponible | Apache-2.0 | Hugging Face | Accuracy del 57,4 % frente al 65,6 % del modelo actual |

No se dispone de datos de benchmarks de otros modelos comparables de reconocimiento de fórmulas en la información proporcionada, por lo que la comparativa se limita a las variantes del propio linaje UniRec.

## Limitaciones y advertencias

- El modelo aprendió el LaTeX tal como lo escriben los autores: puede generar formas de plain-TeX como `\pmatrix{...\cr ...}` que `amsmath` no acepta sin normalización, así como comandos definidos por clases de revistas.
- No fue entrenado con imágenes mayores de 960 x 1408 píxeles; las entradas de mayor tamaño pueden degradar el resultado.
- El rendimiento cae notablemente en fórmulas largas (37,9 % de accuracy con el encoder) y en fórmulas de varias líneas (38,9 %), frente al 80,8 % en fórmulas cortas.
- La accuracy sin normalización es baja (28,1 %), por lo que en producción conviene aplicar una normalización de formas canónicas como la del encoder de PHYStruct para obtener resultados utilizables.
- Riesgo de alucinación: al ser un modelo generativo autorregresivo, puede producir comandos LaTeX sintácticamente plausibles pero incorrectos para la fórmula de entrada.
- Sesgos conocidos: el corpus proviene exclusivamente de arXiv, con sobrerrepresentación de ciertos campos de la física y estilos de escritura de determinadas comunidades y épocas; fórmulas de otras disciplinas o de libros de texto pueden estar peor cubiertas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base UniRec-0.1B y del código OpenOCR del que depende la carga.
- Caveat de producción: la carga no estricta sin verificación de claves puede dejar pesos aleatorios sin error; es obligatorio comprobar las claves faltantes e inesperadas.
- El dataset de entrenamiento no forma parte del repositorio, lo que limita la reproducibilidad del fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Physics-LLM/PhyFormula2LaTeX
- Modelo base UniRec-0.1B: https://huggingface.co/topdu/unirec-0.1b
- Repositorio OpenOCR: https://github.com/Topdu/OpenOCR
