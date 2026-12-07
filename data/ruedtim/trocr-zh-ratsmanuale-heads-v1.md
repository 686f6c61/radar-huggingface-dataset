# ruedtim/trocr-zh-ratsmanuale-heads-v1

## Resumen

trocr-zh-ratsmanuale-heads-v1 es un modelo de reconocimiento de texto manuscrito (HTR) especializado en las cabeceras de sesión de los Ratsmanuale del Archivo Estatal del Cantón de Zúrich (Staatsarchiv des Kantons Zürich), correspondientes a los volúmenes B II, 1484–1798. El modelo lee líneas como «Montags den 3.ten Junii Prntbs. Herr Burgermeister Escher und Beid Räth.», extrayendo la información de día de la semana, fecha, presidente del consejo y composición del mismo. Es un fine-tune de TrOCR base (334M parámetros) sobre el modelo `dh-unibe/trocr-kurrent-XVI-XVII` del Digital Humanities Center de la Universidad de Berna.

El modelo resuelve un problema muy concreto de la digitalización archivística: la generación automática de metadatos de sesión (fecha, presidencia, consejo) para los volúmenes digitalizados del fondo, sustituyendo la lectura manual de las cabeceras. Ha sido entrenado por el propio archivo y se distribuye con licencia MIT, lo que facilita su reutilización por parte de otros proyectos de humanidades digitales con corpus similares de escritura kurrent alemana.

La relevancia actual radica en su carácter de componente especializado dentro de una familia de modelos HTR del mismo archivo, con una tasa de error de caracteres (CER) del 1,89 % en volúmenes de validación revisados por el equipo, y una precisión superior al 98 % en la lectura del día de la semana, el día del mes y el nombre del presidente. Está diseñado para integrarse en pipelines de procesamiento de documentos históricos, no como un OCR de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VisionEncoderDecoderModel (TrOCR base): encoder ViT + decoder transformer |
| Parametros totales | 333.921.792 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de línea, `max_new_tokens=48` en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors fp32) |
| Idiomas soportados | alemán (de), escritura kurrent histórica |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repo | 1,3 GB |
| Modelo base | ruedtim/trocr-zh-ratsmanuale-v2 (a su vez fine-tune de dh-unibe/trocr-kurrent-XVI-XVII) |
| Dataset de entrenamiento | staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii-lines |
| Metrica declarada | CER |

## Arquitectura y entrenamiento

Se trata de un `VisionEncoderDecoderModel` de la familia TrOCR en su variante base, con 334M parámetros. El encoder procesa la imagen de la línea de texto y el decoder genera la secuencia de caracteres correspondiente. El modelo parte de `trocr-zh-ratsmanuale-v2`, que a su vez desciende de `dh-unibe/trocr-kurrent-XVI-XVII`, un TrOCR base entrenado por el Digital Humanities Center de la Universidad de Berna sobre escritura kurrent de los siglos XVI y XVII.

El entrenamiento se realizó sobre 45.111 líneas de cabecera: las líneas de cabecera de los volúmenes revisados por el equipo (excluyendo los de validación y test), más las líneas de cabecera y del siglo XVI del ground truth y 10.000 líneas adicionales de ground truth para preservar el comportamiento de v2 en otras regiones. Se entrenaron 3 épocas con learning rate 1e-5, batch 16×2, precisión fp32, aumento de datos activado y semilla 42, sobre una Apple M2 Max (MPS) en 3,7 horas. La validación por época sobre 2.000 cabeceras revisadas dio CER de 1,87 / 1,79 / 1,76 % en decodificación greedy. El autor documenta un detalle técnico relevante: la pérdida de entropía cruzada propia se implementó porque `transformers` 4.57 desplaza las etiquetas de `VisionEncoderDecoderModel` una segunda vez por defecto. El registro completo está en `metadata.json`.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre líneas de cabecera de sesión de los Ratsmanuale de Zúrich.
- Extracción implícita de metadatos de sesión: día de la semana, fecha, presidente del consejo (chair) y composición del consejo.
- Lectura de la convención diplomática del proyecto: ortografía y mayúsculas originales, `uͦ`, `¬` al final de línea con guion, abreviaturas tal como aparecen escritas.
- Procesamiento de imágenes de línea recortadas a partir de la imagen a resolución completa, con polígono unido a una banda alrededor de la línea base.
- Generación con búsqueda por haz (`num_beams=4`) y `max_new_tokens=48` en el ejemplo de uso.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de imagen-a-texto.
- Capacidad multilingüe limitada al alemán histórico (kurrent); no se declaran otros idiomas.

## Casos de uso

- Generación automática de metadatos de sesión en archivos históricos: el modelo lee las cabeceras de cada sesión del Ratsmanuale y permite poblar automáticamente los campos de fecha, presidente y consejo en el catálogo del archivo, reduciendo la revisión manual a los casos dudosos.
- Indexación y búsqueda de actas municipales: al convertir las cabeceras en texto estructurado, se pueden construir índices cronológicos y por presidente que permitan búsquedas sobre los volúmenes digitalizados B II 78 en adelante.
- Control de calidad de transcripciones existentes: el modelo sirve como segunda voz para comparar con las lecturas humanas o con las salidas de Transkribus, señalando discrepancias que requieran revisión.
- Enriquecimiento de corpus para investigación histórica: los metadatos de sesión extraídos permiten estudios cuantitativos sobre frecuencia de reuniones, rotación de presidencias y composición del consejo a lo largo de 1484–1798.
- Integración en pipelines de digitalización masiva: al ser un modelo pequeño (334M, 1,3 GB) y con licencia MIT, puede desplegarse en infraestructura modesta junto al resto de la familia de modelos del archivo para procesar lotes de imágenes de línea.
- Reutilización por otros proyectos de humanidades digitales: el modelo y su linaje (MIT, Universidad de Berna) permiten adaptarlo mediante fine-tune a otros corpus de escritura kurrent alemana con cabeceras similares.
- Extracción de metadatos para portales de archivo: la salida puede mapearse a esquemas de descripción archivística (por ejemplo, ISAD(G)) para publicar fichas de sesión en portales en línea.

## Benchmarks y rendimiento

Evaluación sobre nueve volúmenes revisados por el equipo y excluidos del entrenamiento y de la selección de modelo (B II 354–357, 400, 430, 960, 1000, 1040; 1.563 líneas de cabecera). Referencia: la lectura del equipo.

| Sistema | CER | Día de la semana leído | Día leído | Nombre del presidente leído |
|---|---:|---:|---:|---:|
| heads-v1 | 1,89 % | 99,3 % | 98,8 % | 99,4 % |
| v2 | 2,94 % | no disponible | no disponible | no disponible |
| Transkribus (texto antes de la revisión) | 2,57 % | 97,0 % | 90,2 % | 98,5 % |

En las líneas de cabecera de las páginas de test del ground truth (200 líneas, excluidas del entrenamiento, con otras convenciones de transcripción): heads-v1 3,87 %, v2 4,08 %, e6 3,77 %. La mayoría de los «errores» restantes son variantes ortográficas (Holzhalb/Holtzhalb, «20.» / «20.ten»).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 334M parámetros en fp32 los pesos ocupan aproximadamente 1,3 GB, por lo que la inferencia en fp16 requeriría del orden de 1 GB o menos de memoria, aunque el dato no está confirmado por el autor.
- GPU recomendadas: no disponible; el modelo fue entrenado en una Apple M2 Max (MPS), lo que sugiere que la inferencia es viable en hardware de consumo.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo, aunque no se documenta una lista concreta de GPUs compatibles.
- Opciones de despliegue: `transformers` con `TrOCRProcessor` y `VisionEncoderDecoderModel` (ejemplo oficial en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trocr-zh-ratsmanuale-heads-v1 | 334M | no disponible | 1,89 % (cabeceras revisadas) | MIT | Hugging Face |
| trocr-zh-ratsmanuale-v5 | 334M (TrOCR base) | no disponible | 4,74 % (todos los periodos) | MIT (según familia) | Hugging Face |
| trocr-zh-ratsmanuale-v2 | 334M (TrOCR base) | no disponible | 4,80 % | MIT (según familia) | Hugging Face |
| dh-unibe/trocr-kurrent-XVI-XVII | TrOCR base | no disponible | no disponible | MIT | Hugging Face |

La comparación directa con Transkribus en la tabla de evaluación (CER 2,57 % en cabeceras revisadas, frente a 1,89 % de heads-v1) es el principal punto de referencia externo documentado. No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo es un HTR especializado y no un modelo de lenguaje general.

## Limitaciones y advertencias

- Modelo altamente especializado: solo está entrenado para líneas de cabecera de los Ratsmanuale de Zúrich; su uso fuera de ese dominio (otros fondos, otras manos, otras convenciones) no está validado.
- Sesgos de dominio: el rendimiento depende de la convención diplomática del proyecto (ortografía original, `uͦ`, `¬`, abreviaturas); transcripciones normalizadas pueden producir discrepancias sistemáticas.
- Riesgo de alucinación: como todo modelo generativo de secuencias, puede producir lecturas plausibles pero incorrectas en líneas dañadas o de baja calidad; el autor señala que la mayoría de errores restantes son variantes ortográficas, pero no cuantifica el riesgo en líneas degradadas.
- Limitaciones de idioma: solo alemán histórico (kurrent); no soporta otros idiomas ni escritura moderna.
- Restricciones de licencia: MIT permite uso comercial, pero los pesos descienden de `dh-unibe/trocr-kurrent-XVI-XVII` (MIT, Copyright 2023 Digital Humanities Center, University of Bern), cuyo aviso debe conservarse según el fichero `NOTICE`.
- Caveat de producción: el modelo se entrenó en una Apple M2 Max con MPS y fp32; no se documentan pruebas en otras plataformas ni cuantizaciones, por lo que el comportamiento en despliegues con cuantización o en GPU no está verificado.
- Dependencia de la segmentación de líneas: la calidad de la entrada (recorte de la región de cabecera y de la línea) condiciona directamente la salida; el modelo no realiza detección de líneas por sí mismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruedtim/trocr-zh-ratsmanuale-heads-v1
- Modelo base: https://huggingface.co/ruedtim/trocr-zh-ratsmanuale-v2
- Modelo original del linaje: https://huggingface.co/dh-unibe/trocr-kurrent-XVI-XVII
- Dataset de entrenamiento: https://huggingface.co/datasets/staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii-lines
- Repositorio de la familia de modelos (referenciado en la model card): `trocr-zh-ratsmanuale-v5`, `trocr-zh-ratsmanuale-v4wr`, `trocr-zh-ratsmanuale-v3`, `trocr-zh-ratsmanuale-e6`, `trocr-zh-ratsmanuale-pagenumbers-v1` (todos bajo el autor `ruedtim` en Hugging Face)
- Contacto: Tim Rüdiger, Staatsarchiv des Kantons Zürich, tim.ruediger@zh.ch
