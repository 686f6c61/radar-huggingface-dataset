# tysirai/TPS-ResNet-BiLSTM-CTC-STR

## Resumen

TPS-ResNet-BiLSTM-CTC-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face. No es un modelo de lenguaje: es un sistema de vision por computador especializado en convertir recortes de imagen que contienen texto en la cadena de caracteres correspondiente. Sigue el paradigma clasico TPS-ResNet-BiLSTM-CTC, ampliamente usado en la literatura de STR desde el trabajo de Baek et al. (2019).

El modelo combina un modulo de transformacion de perspectiva delgada (Thin Plate Spline, TPS) que rectifica la imagen de entrada, un extractor de caracteristicas ResNet, una capa recurrente BiLSTM para modelar la secuencia y una cabeza CTC para la decodificacion sin necesidad de alineamiento caracter a caracter. Con 48.958.910 parametros totales y un repositorio de apenas 0,2 GB, es un modelo compacto pensado para inferencia rapida y despliegue en entornos con recursos limitados.

Es relevante para pipelines de OCR que necesiten un reconocedor de linea de texto ligero y con licencia Apache-2.0, sin las restricciones de modelos comerciales. El autor declara resultados en diez benchmarks estandar de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom) y en los subconjuntos de dificultad de Union14M-L, aunque estos resultados no estan verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TPS + ResNet + BiLSTM + CTC (reconocimiento de texto en escena) |
| Parametros totales | 48.958.910 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto; procesa una linea de texto por imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre MJSynth y SynthText, de alfabeto latino) |
| Licencia | Apache-2.0 (codigo y pesos; datos de entrenamiento con licencia desconocida) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,2 GB |
| Pipeline | image-to-text |
| Libreria | tysirai (libreria propia del autor) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno canonico de STR basado en CTC descrito en el paper arXiv:1904.01906 ("What is wrong with scene text recognition model comparisons?"). La entrada pasa primero por una red TPS que aprende una transformacion de perspectiva delgada para corregir texto curvado o inclinado. A continuacion, un backbone ResNet extrae un mapa de caracteristicas que se reduce a una secuencia de vectores por columna. Una BiLSTM bidireccional modela el contexto secuencial en ambos sentidos y, finalmente, una capa lineal con decodificacion CTC produce la transcripcion, permitiendo longitudes variables sin alineamiento explicito.

Segun los metadatos de la model card, el entrenamiento se realizo sobre los datasets sinteticos MJSynth y SynthText, habituales en la literatura de STR por su gran volumen y cobertura de fuentes, colores y fondos. No se especifica el numero de tokens ni de imagenes, la composicion exacta del dataset, ni si hubo etapas de refinamiento supervisado o ajuste fino sobre datos reales. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal; el modelo se limita al esquema TPS-ResNet-BiLSTM-CTC estandar.

## Capacidades

- Reconocimiento de texto en escena a partir de recortes de imagen que contienen una linea de texto.
- Rectificacion geometrica implicita de texto curvado o inclinado gracias al modulo TPS.
- Transcripcion de secuencias de longitud variable mediante decodificacion CTC, sin necesidad de segmentacion previa por caracter.
- Manejo de alfabeto latino (minusculas, mayusculas y digitos, segun los datos sinteticos de entrenamiento).
- Inferencia ligera: 48,9 M de parametros permiten ejecucion en CPU y GPU de gama baja.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo generativo de lenguaje.
- No dispone de modo thinking, vision general, audio ni capacidades multilingues documentadas.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo reconoce lineas de texto recortadas de facturas, formularios o libros, y puede encadenarse tras un detector de texto para construir un pipeline OCR completo.
- Lectura de matriculas y senalizacion: con su modulo TPS, rectifica texto inclinado o curvado en fotografias de vehiculos o carteles y devuelve la cadena de caracteres.
- Extraccion de texto en capturas de pantalla y UI: reconocimiento de etiquetas, menus y campos en imagenes de interfaz para automatizacion de pruebas o accesibilidad.
- Preprocesado para busqueda documental: transcripcion de recortes de texto en repositorios de imagenes para indexar contenido y habilitar busqueda full-text.
- Procesamiento por lotes en CPU: al ser un modelo de 0,2 GB y 48,9 M de parametros, puede ejecutarse en servidores sin GPU para tareas de OCR masivo de bajo coste.
- Modulo de reconocimiento en pipelines moviles o embebidos: su tamano reducido permite integrarlo en aplicaciones donde un OCR comercial no es viable por licencia o privacidad.
- Reconocimiento de texto en imagenes de calle o carteles: adecuado para escenas con texto horizontal o ligeramente inclinado, con rendimiento declarado alto en IC03 e IIIT5K.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). Se reportan dos metricas: exactitud de palabra (word accuracy) y 1 - NED (distancia normalizada de edicion invertida).

| Dataset | Word accuracy (%) | 1 - NED (%) |
|---|---|---|
| IIIT5K (test) | 86,53 | 95,90 |
| SVT (test) | 86,09 | 95,44 |
| IC03 (test) | 90,72 | 95,03 |
| IC13 (test) | 86,48 | 94,19 |
| IC15 (test) | 70,00 | 86,65 |
| SVTP (test) | 76,74 | 90,73 |
| CUTE80 (test) | 71,18 | 87,28 |
| SVHN (test) | 58,60 | 60,43 |
| COCO-Text-V2 (valid) | 56,48 | 73,45 |
| TextZoom (test) | 82,38 | 91,57 |
| Union14M-L curve | 10,51 | 43,02 |
| Union14M-L multi-oriented | 0,88 | 9,68 |
| Union14M-L artistic | 30,33 | no disponible en el extracto |

Los resultados en benchmarks clasicos son competitivos para un modelo de este tamano, mientras que el rendimiento cae drasticamente en los subconjuntos dificiles de Union14M-L (texto curvado, multi-orientado y artistico), lo que refleja las limitaciones del paradigma CTC ante geometrias complejas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (48,9 M de parametros, aproximadamente 196 MB de pesos), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta sobredimensionado para estas ultimas.
- CPU: viable para inferencia en produccion dado el reducido numero de parametros; se recomienda paralelizar por lotes.
- Opciones de despliegue: la libreria indicada es `tysirai`, propia del autor; no se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no aplicables a este modelo de vision).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas directas en la informacion disponible. Como referencia cualitativa, el modelo se encuadra en la familia TPS-ResNet-BiLSTM-CTC descrita en arXiv:1904.01906, cuyos resultados son comparables a los de arquitecturas como Rosetta, STAR-Net o CRNN en los mismos benchmarks. No obstante, no se dispone de datos verificados de parametros, contexto ni licencia de esas alternativas en el material proporcionado, por lo que no se incluye una tabla comparativa con cifras.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y no han sido verificados de forma independiente (`verified: false` en la model card).
- Rendimiento muy bajo en texto curvado, multi-orientado y artistico (Union14M-L), lo que limita su uso en escenas no controladas.
- Entrenado sobre datos sinteticos (MJSynth, SynthText); puede degradarse ante dominios visuales muy distintos (documentos historicos, caligrafia, baja resolucion).
- Idiomas soportados no documentados; presumiblemente limitado a alfabeto latino, sin garantias para otros alfabetos.
- Licencia Apache-2.0 para codigo y pesos, pero la licencia de los datos de entrenamiento figura como desconocida, lo que conviene revisar antes de un uso comercial estricto.
- No es un modelo de lenguaje: no genera texto libre, no soporta tool calling ni razonamiento; usarlo fuera de tareas de reconocimiento de texto no tiene sentido.
- Riesgo de alucinacion en el sentido de transcripciones incorrectas plausibles, especialmente con texto borroso o de baja calidad.
- La libreria `tysirai` es propia del autor y no es un estandar ampliamente adoptado; la integracion puede requerir trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/TPS-ResNet-BiLSTM-CTC-STR
- Paper de referencia: https://arxiv.org/abs/1904.01906
- Resultados del leaderboard del autor: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Dataset IIIT5K usado en la evaluacion: https://huggingface.co/datasets/tysirai/IIIT5K-STR
- Dataset Union14M-L usado en la evaluacion: https://huggingface.co/datasets/tysirai/Union14M-L-STR
