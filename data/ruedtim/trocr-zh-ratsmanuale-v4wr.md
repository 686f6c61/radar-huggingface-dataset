# ruedtim/trocr-zh-ratsmanuale-v4wr

## Resumen

trocr-zh-ratsmanuale-v4wr es un modelo de reconocimiento de texto manuscrito (HTR) especializado en los Ratsmanuale de Zúrich (StAZH B II, 1484-1798), los libros de actas del consejo de la ciudad de Zúrich. Lo desarrolla el Staatsarchiv des Kantons Zürich (Archivo Estatal del Cantón de Zúrich) como parte de una familia de fine-tunes de TrOCR base (334M parámetros) sobre el checkpoint `dh-unibe/trocr-kurrent-XVI-XVII`. Resuelve el problema de transcribir escritura Kurrent de cancillería alemana en documentos históricos, una tarea para la que los modelos OCR convencionales rinden mal.

La versión v4wr deriva de `trocr-zh-ratsmanuale-v3` mediante un entrenamiento adicional sobre el ground truth del *Weisses Register* (siglo XVIII) y del StAZH B VI. Está pensada específicamente para el período 1700-1798, donde funciona como una de las voces de un voto por línea (ROVER) junto a `trocr-zh-ratsmanuale-e6` y el texto de Transkribus. Para el siglo XVII los modelos v5 y v3 leen mejor.

Es relevante porque demuestra que un fine-tune relativamente pequeño (334M) entrenado en hardware de consumo (Apple M2 Max con MPS) puede alcanzar un CER del 4,88 % en un corpus histórico real, y porque documenta con rigor la metodología de evaluación (volúmenes completos reservados, muestras ciegas, intervalos de confianza por bootstrap).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VisionEncoderDecoder (TrOCR base: encoder ViT + decoder transformer) |
| Parámetros totales | 333.921.792 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: una línea de imagen; salida: hasta 56 caracteres de etiqueta, `max_new_tokens=64`) |
| Tipos de cuantización | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | de (alemán, escritura Kurrent de cancillería) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,3 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de TrOCR base, un `VisionEncoderDecoderModel` con encoder de visión tipo ViT y decoder transformer autorregresivo. Parte de `dh-unibe/trocr-kurrent-XVI-XVII` y se entrena a partir de `trocr-zh-ratsmanuale-v3`. El entrenamiento de esta versión consistió en 1 época, learning rate 1e-5, batch 16 × 2, precisión fp32, aumento de datos activado, semilla 42 y longitud de etiqueta 56, ejecutado en un Apple M2 Max con backend MPS.

El conjunto de entrenamiento suma 73.860 líneas: 29.244 líneas del *Weisses Register* (ground truth del StAZH en Transkribus, con 1.726 reservadas), 6.072 líneas del StAZH B VI del dataset `dh-unibe/image-text_rats-und-richtebuecher_xv-xvi` (solo páginas con estado GT, 360 reservadas), la mitad del ground truth de los Ratsmanuale para evitar olvido catastrófico (31.137 líneas) y un cuarto de las pseudo-etiquetas de v3 (7.407). El CER de validación fue del 4,52 % (Ratsmanuale, decodificación greedy). El autor documenta una peculiaridad técnica: usa su propia pérdida de entropía cruzada porque transformers 4.57 desplaza las etiquetas de `VisionEncoderDecoderModel` una segunda vez por defecto.

La entrada esperada es un recorte de una línea, construido como en el dataset de referencia: el polígono de la línea unido a una banda alrededor de la línea base (0,8 × el interlineado de la página por arriba, 0,4 × por abajo), porque cerca del 10 % de los polígonos de Transkribus son bandas finas por defecto que cortan ascendentes y descendentes.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre recortes de línea de documentos históricos en escritura Kurrent alemana.
- Transcripción con convención diplomática del proyecto: ortografía y mayúsculas originales, `uͦ`, `¬` al final de línea con guion, abreviaturas tal como aparecen escritas.
- Especialización temporal en el período 1700-1798 de los Ratsmanuale de Zúrich.
- Funciona como una voz del voto por línea (ROVER) junto a `trocr-zh-ratsmanuale-e6` y el texto de Transkribus.
- Salida de texto plano por línea; sin tool calling, sin capacidades de agente, sin razonamiento multi-paso.
- Multilingüe: no; solo alemán histórico (Kurrent).
- No dispone de modo thinking, visión general, audio ni otras capacidades más allá de image-to-text de líneas.

## Casos de uso

- Digitalización de actas municipales históricas: procesar línea a línea los volúmenes de los Ratsmanuale de 1700-1798 para generar transcripciones buscables, usando el modelo como una de las voces del voto ROVER que reduce el CER frente a un único transcriptor.
- Enriquecimiento de fondos de archivo con metadatos: combinar la transcripción con los modelos de cabeceras de sesión (`trocr-zh-ratsmanuale-heads-v1`) y de números de página (`trocr-zh-ratsmanuale-pagenumbers-v1`) de la misma familia para indexar fechas, presidentes de sesión y consejos.
- Investigación histórica y lingüística: obtener texto normalizado en NFC con ortografía original para estudios de léxico, onomástica y evolución del alemán de cancillería del siglo XVIII.
- Corrección asistida de transcripciones existentes: usar el modelo como segunda lectura que señale discrepancias frente a transcripciones humanas o de Transkribus, priorizando las líneas con mayor desacuerdo.
- Pipeline de archivística con hardware modesto: al ser un modelo de 334M parámetros y 1,3 GB, puede ejecutarse en estaciones de trabajo sin GPU dedicada o con GPU de consumo, lo que permite digitalizar in situ en archivos pequeños.
- Prototipado de HTR para fondos similares: servir como punto de partida (fine-tune) para otras series documentales en Kurrent del mismo período, dado que el autor documenta hiperparámetros y composición del dataset.
- Docencia y formación en humanidades digitales: ejemplo reproducible de evaluación rigurosa de HTR con volúmenes reservados, muestras ciegas e intervalos de confianza.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index y model card). CER sobre texto normalizado NFC con espacios colapsados, beam 4, sobre las 7.813 líneas de test de `staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii-lines` (volúmenes completos reservados del entrenamiento). La referencia es la transcripción del proyecto (estado GT o FINAL), por lo que las cifras mezclan errores del modelo con errores de las transcripciones.

| Modelo | all | 1500s | 1600s | 1700s | portadas |
|---|---:|---:|---:|---:|---:|
| v5 | **4,74** | **3,21** | **4,33** | **4,97** | **2,26** |
| v2 | 4,80 | 4,07 | 4,34 | 5,01 | 2,57 |
| v3 | 4,87 | 3,83 | 4,50 | 5,07 | 2,52 |
| v4wr | 4,88 | 3,85 | 4,73 | 4,99 | 2,35 |
| e6 | 5,04 | 4,93 | 4,62 | 5,20 | 2,70 |

Mediciones adicionales del siglo XVIII y de los nuevos libros:

| Medición | líneas | v3 | v4wr |
|---|---:|---:|---:|
| Muestra de 2021, 1702-1771, tecleada a ciegas desde la imagen | 111 | 7,4 | **6,6** |
| Voto con e6 y el texto de Transkribus (Transkribus solo: 7,7) | 111 | 6,8 | **6,3** |
| Test split 1600s | | **4,50** | 4,72 |
| Test split 1700s | | 5,07 | **4,99** |
| Líneas reservadas, Weisses Register | 1.726 | 15,4 | **6,6** |
| Líneas reservadas, B VI (1443-1455) | 360 | 19,8 | **10,2** |
| B II 44 (1509, reservado del entrenamiento) | 80 | 10,1 | 9,8 |

En la muestra ciega, v4wr comete 0,8 puntos menos de error que v3 (IC 95 % [−1,6; −0,1], bootstrap sobre líneas), en 5 de 6 volúmenes. El voto queda 1,4 puntos por debajo del texto de Transkribus solo (IC 95 % [−3,1; +0,7]).

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los 334M parámetros ocupan aproximadamente 1,3 GB de pesos; con activaciones y procesador de imagen, un lote pequeño cabe holgadamente en 2-4 GB de VRAM. En fp16/bf16 se reduce a unos 0,7 GB de pesos. No hay cifras oficiales publicadas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entrenó en un Apple M2 Max con MPS, lo que indica que la inferencia es viable en hardware de consumo.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y equivalentes, así como en Apple Silicon.
- Opciones de despliegue: transformers (`TrOCRProcessor` + `VisionEncoderDecoderModel`); no hay pesos GGUF ni soporte documentado para llama.cpp, Ollama, vLLM o TGI. La integración natural es un script de Python que recorte líneas y llame al modelo.
- Latencia y throughput: no disponibles. La decodificación con beam 4 y `max_new_tokens=64` implica varias pasadas del decoder por línea; el procesamiento es secuencial por línea.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | CER (test Ratsmanuale) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| trocr-zh-ratsmanuale-v4wr | 334M | línea de imagen | 4,88 % (1700s: 4,99 %) | MIT | Hugging Face |
| trocr-zh-ratsmanuale-v5 | 334M | línea de imagen | 4,74 % (mejor modelo único) | MIT | Hugging Face |
| trocr-zh-ratsmanuale-v3 | 334M | línea de imagen | 4,87 % (1600s: 4,50 %) | MIT | Hugging Face |
| trocr-zh-ratsmanuale-e6 | 334M | línea de imagen | 5,04 % | MIT | Hugging Face |

Los cuatro modelos pertenecen a la misma familia y comparten arquitectura y licencia; la elección depende del período documental y de si se usa como modelo único o como voz de un voto. No se dispone de comparación con modelos HTR de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: solo reconoce escritura Kurrent alemana de cancillería; no es un OCR general ni un modelo multilingüe.
- Rendimiento dependiente del período: para el siglo XVII rinde peor que v3 (4,73 frente a 4,50 en el test split de 1600s); el autor recomienda usarlo para 1700-1798.
- Dependencia del recorte: el modelo espera el recorte de línea con la banda alrededor de la línea base descrita en la model card; otros recortes pueden degradar el CER.
- Las cifras de CER mezclan errores del modelo con errores de las transcripciones de referencia (estado GT o FINAL), por lo que no son una medida pura del error del modelo.
- Riesgo de alucinación: como todo decoder autorregresivo, puede generar caracteres o palabras plausibles no presentes en la imagen, especialmente en líneas dañadas o con abreviaturas ambiguas.
- Sesgos: no documentados por el autor; el corpus es un fondo administrativo de Zúrich, lo que puede infrarepresentar variedades gráficas de otras cancillerías.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones de los datasets de origen (`staatsarchiv-zh/...` y `dh-unibe/...`) si se redistribuyen datos.
- En producción se recomienda el voto ROVER con e6 y Transkribus para 1700-1798, no el modelo en solitario.
- No hay pesos cuantizados publicados ni soporte documentado para servidores de inferencia de alto throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruedtim/trocr-zh-ratsmanuale-v4wr
- Dataset de evaluación y entrenamiento: https://huggingface.co/datasets/staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii-lines
- Dataset de los Rats- und Richtebücher: https://huggingface.co/datasets/dh-unibe/image-text_rats-und-richtebuecher_xv-xvi
- Documentación sobre los estados GT y FINAL: https://huggingface.co/datasets/staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii#what-gt-and-final-mean
- Modelo base del fine-tune: https://huggingface.co/dh-unibe/trocr-kurrent-XVI-XVII
- Modelo predecesor: https://huggingface.co/ruedtim/trocr-zh-ratsmanuale-v3
