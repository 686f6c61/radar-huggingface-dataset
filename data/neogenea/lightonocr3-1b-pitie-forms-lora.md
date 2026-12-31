# Neogenea/lightonocr3-1b-pitie-forms-lora

## Resumen

Neogenea/lightonocr3-1b-pitie-forms-lora es un adaptador LoRA (PEFT) desarrollado por Neogenea que se aplica sobre el modelo base lightonai/LightOnOCR-3-1B para leer formularios impresos de defunción del hospital de la Pitié (París) correspondientes a los años 1848 y posteriores. El adaptador toma una imagen de un formulario cumplimentado a mano y devuelve sus 16 campos en francés con formato etiqueta y valor por línea. Es un modelo especializado de image-text-to-text orientado a la transcripción manuscrita (HTR) y al reconocimiento óptico de caracteres (OCR) en documentos de archivo genealógico.

El modelo continúa el trabajo del adaptador anterior Neogenea/lightonocr3-1b-pitie-lora, que se ocupaba de los registros tabulares (1809-1847). Esta nueva versión se centra en los formularios en lugar de las tablas, y en pruebas sobre páginas no vistas durante el entrenamiento consigue un 86 % de campos exactos en formularios de 1865 y un 92 % en un formulario de 1854, frente al 44 % y 57 % del adaptador anterior. Su relevancia radica en que automatiza la extracción estructurada de datos demográficos históricos manuscritos, una tarea de alto coste manual para genealogistas y archiveros.

El repositorio ocupa aproximadamente 0,2 GB y se distribuye bajo licencia MIT en lo relativo al adaptador y al código. El modelo base, de 1.000 millones de parámetros, no se incluye en el repositorio y se distribuye bajo Apache 2.0 por LightOn. El único idioma declarado es el francés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base multimodal de tipo vision-language (LightOnOCR-3-1B) |
| Parametros totales | No disponible para el adaptador; el modelo base es de 1B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se distribuyen en safetensors; el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | Frances (fr) |
| Licencia | MIT (adaptador y codigo); Apache 2.0 (modelo base) |
| Formato de pesos | safetensors (libreria peft) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 (alpha 64) montado sobre lightonai/LightOnOCR-3-1B en la revision 23d544085c886bbdace647bcfab91203299417e2. El modelo base es un modelo de generacion de imagen y texto a texto de 1.000 millones de parametros que recibe una imagen y un prompt de chat y produce texto. El adaptador se integra con la clase LightOnOcrForConditionalGeneration y el procesador LightOnOcrProcessor, y puede fusionarse con el modelo base mediante merge_and_unload para simplificar la inferencia.

El entrenamiento utilizo 280 formularios procedentes de 28 paginas de los registros PIT/3/Q/2/43 (1855-1857) y PIT/3/Q/2/54 (1865-1866), junto con 112 filas tabulares por epoca para no degradar el rendimiento sobre las manos mas antiguas. Se aplicaron 5 epocas, 490 lotes de tamano 4, optimizador AdamW y tasa de aprendizaje 0,0001, en una unica GPU de 12 GB durante 32 minutos. Un punto critico declarado por el autor es que las etiquetas de entrenamiento fueron generadas leyendo los escaneos con un asistente de IA (Claude), no por un paleografo; en cinco paginas adicionales leidas de la misma forma y sin ver el indice, el 98 % de los campos coincidio con los voluntarios (96 % contando los dejados como ilegibles).

## Capacidades

- Reconocimiento de escritura manuscrita (HTR) y OCR sobre formularios impresos de defuncion rellenados a mano.
- Extraccion estructurada de 16 campos por formulario, con salida en formato "Etiqueta : valor" una por linea en frances.
- Procesamiento de imagen y texto a texto (pipeline image-text-to-text) con prompt de chat.
- Localizacion y lectura de formularios individuales recortados (unos 1500 px de ancho) o de aperturas completas de diez formularios mediante el script incluido.
- Capacidad de generar valores plausibles cuando el formulario carece de ellos (declarado como limitacion del modelo).
- No se han documentado capacidades de tool calling, funcion calling, uso de agentes, razonamiento multi-paso, vision general, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Digitalizacion de registros hospitalarios historicos: el modelo lee cada formulario de defuncion y extrae los 16 campos en minutos, lo que permite construir indices consultables de los archivos de la Assistance publique - Hopitaux de Paris sin transcripcion manual.
- Investigacion genealogica: un genealogista puede buscar un antepasado por nombre, fecha o lugar de nacimiento a partir de millones de formularios una vez extraidos los campos estructurados, reduciendo el trabajo que Neogenea ya realiza con fichas matricules militares.
- Historia demografica y estadistica sanitaria del siglo XIX: los campos de causa de defuncion, edad, oficio y lugar de nacimiento permiten reconstruir series historicas de mortalidad, con un 90 % de acierto en la causa de fallecimiento en las pruebas de 1865.
- Archivos y bibliotecas: el personal puede priorizar la revision humana en los campos menos fiables (direccion 59 %, lugar de nacimiento 65 %, estado civil 76 %) mientras automatiza los mas robustos (sala 98 %, fecha de defuncion 95 %, numero de hospital 95 %).
- Pipelines de control de calidad documental: integrar el adaptador con el script code/read_form.py para segmentar aperturas de diez formularios y generar transcripciones que luego se contrastan con indices existentes.
- Extraccion de datos para bases de conocimiento o grafos genealogicos: la salida etiqueta-valor por linea es facil de parsear a JSON y de cargar en bases relacionales o de grafos.
- Revision assisted de indices de voluntarios: al comparar la salida del modelo con el indice de voluntarios se detectan discrepancias que dirigen la revision manual de paginas concretas.

## Benchmarks y rendimiento

Campos exactos sobre paginas no vistas durante el entrenamiento, frente al indice de los voluntarios:

| Modelo | Formularios de 1865 (110 fallecimientos) | Formularios de 1854 (10 fallecimientos) | Filas tabulares (120) |
|---|---|---|---|
| lightonocr3-1b-pitie-lora | 44 % | 57 % | 87 % |
| lightonocr3-1b-pitie-forms-lora (este modelo) | 86 % | 92 % | 85 % |

Precision por campo en los formularios de 1865:

| Campo | Acierto |
|---|---|
| Sala | 98 % |
| Fecha de defuncion | 95 % |
| Numero de hospital | 95 % |
| Cama | 95 % |
| Numero de registro | 94 % |
| Fecha de ingreso | 92 % |
| Edad | 91 % |
| Hora | 91 % |
| Causa de defuncion | 90 % |
| Nombre | 86 % |
| Profesion | 84 % |
| Apellido | 83 % |
| Estado civil y conyuge | 76 % |
| Lugar de nacimiento | 65 % |
| Direccion | 59 % |

El criterio de "exacto" ignora acentos, mayusculas y puntuacion; en los formularios tambien ignora variantes ortograficas (Phthisie/Phtisie, Garcon/Celibataire) y, en las direcciones, el distrito que anaden los voluntarios. Las paginas de prueba de 1865 provienen de un registro del que tambien salieron 12 de las 28 paginas de entrenamiento; la pagina de 1854 proviene de un registro no usado en entrenamiento, pero es una sola pagina. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- El adaptador es ligero (0,2 GB) pero requiere cargar el modelo base de 1B en precision bfloat16 para inferencia.
- El ejemplo oficial usa device_map="cuda" y bfloat16; el entrenamiento se realizo en una unica GPU de 12 GB, lo que sugiere que la inferencia con el adaptador fusionado cabe en GPUs de 12 GB o algo menos.
- No se especifican VRAM exacta ni GPU recomendadas; por el tamano del modelo base, una RTX 3060 de 12 GB o superiores (RTX 4070, 4080, 4090) son suficientes para inferencia, y A100/H100 no son necesarias.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el ejemplo oficial usa transformers junto con peft (PeftModel y merge_and_unload) y procesa imagenes con LightOnOcrProcessor.
- Latencia y throughput: no disponibles. El entrenamiento de 490 lotes de 4 en una GPU de 12 GB duro 32 minutos, lo que orienta sobre el coste de calculo, pero no se ha publicado latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formularios 1865 | Formularios 1854 | Filas tabulares | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| lightonocr3-1b-pitie-forms-lora | 1B (base) + LoRA | No disponible | 86 % | 92 % | 85 % | MIT (adaptador) / Apache 2.0 (base) | Hugging Face |
| lightonocr3-1b-pitie-lora | 1B (base) + LoRA | No disponible | 44 % | 57 % | 87 % | MIT (adaptador) / Apache 2.0 (base) | Hugging Face |
| LightOnOCR-3-1B (base, sin adaptador) | 1B | No disponible | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |

El adaptador anterior es complementario, no alternativo: esta especializado en los registros tabulares antiguos (1809-1847) y rinde mejor en filas tabulares (87 % frente a 85 %), mientras que el nuevo domina en formularios. El modelo base, sin adaptar, no dispone de resultados publicados en esta informacion para esta tarea concreta. No se han identificado en la informacion disponible otros modelos comparables especializados en formularios de la Pitie.

## Limitaciones y advertencias

- Direcciones (59 %), lugares de nacimiento (65 %) y nombres de conyuges (76 %) son los campos mas propensos a error; deben verificarse sobre el escaneo antes de confiar en ellos.
- El modelo puede escribir un valor plausible cuando el formulario no tiene ninguno, lo que introduce falsos positivos no detectables directamente.
- Solo se usaron dos registros en el entrenamiento; formularios de otros anos, con otro formato de impresion o relleno, no estan probados mas alla de la unica pagina de 1854.
- Los dominios territoriales (distritos) no figuran en los formularios y no se ensenan al modelo.
- Las etiquetas de entrenamiento fueron producidas por un asistente de IA (Claude), no por paleografos, con un 98 % de acuerdo con los voluntarios en una muestra; existe riesgo de error sistematico en los campos que el asistente interpreto mal.
- Las paginas de 1865 provienen parcialmente de un registro usado en entrenamiento, por lo que la cifra de 86 % puede ser optimista; la de 1854 se basa en una sola pagina y debe interpretarse con cautela.
- El modelo base es de 1B y su capacitad de generalizacion fuera del frances y de este tipo de documento no esta documentada.
- La licencia MIT cubre el adaptador y el codigo, pero no los escaneos: los Archives de l'AP-HP solo permiten reutilizar imagenes con fines personales y no comerciales, citando fuente y signatura, por lo que el uso comercial de los datos escaneados debe revisarse.
- El indice de voluntarios del Centre de Genealogie (github.com/sidam31/ICA-APHP) se publica bajo GPL-3.0; las etiquetas de prueba provienen en su mayoria de ese indice.
- Los escaneos, los datos de entrenamiento y las lecturas fila a fila no estan publicados en el repositorio.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso; el pipeline es de extraccion directa imagen-texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neogenea/lightonocr3-1b-pitie-forms-lora
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-1B (revision 23d544085c886bbdace647bcfab91203299417e2)
- Adaptador anterior para registros tabulares: https://huggingface.co/Neogenea/lightonocr3-1b-pitie-lora
- Indice de voluntarios del Centre de Genealogie (ICA-APHP): https://github.com/sidam31/ICA-APHP
- Sitio de Neogenea: https://neogenea.fr/
- Busqueda de Neogenea: https://neogenea.fr/search.html
- Articulo de RF Genealogie sobre Neogenea: https://www.rfgenealogie.com/infos/neogenea-une-indexation-innovante-des-fiches-matricules-militaires
