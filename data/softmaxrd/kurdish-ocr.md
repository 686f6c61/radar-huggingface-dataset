# SoftMaxRD/Kurdish-OCR

## Resumen

SoftMax Kurdish OCR es un modelo de reconocimiento óptico de caracteres especializado en kurdo sorani (ckb), desarrollado por SoftMaxRD mediante ajuste fino supervisado sobre Surya OCR 2.5 de Datalab. Se trata de un lector de líneas: recibe una imagen recortada de una sola línea de texto y devuelve su transcripción, invocada con el prompt `OCR this block image to HTML.`. El modelo resuelve un problema concreto: la escasez de herramientas OCR de alta precisión para escritura kurda en alfabeto árabe, un idioma con poca representación en los corpus de entrenamiento de los sistemas OCR generalistas.

El modelo cuenta con aproximadamente 689 millones de parámetros en formato safetensors, con un repositorio de 2,8 GB, lo que sugiere pesos en precisión de 16 bits o superior. Hereda la arquitectura multimodal de tipo image-text-to-text del modelo base (etiquetada como qwen3_5 en los metadatos de Hugging Face), orientada a la transcripción de texto a partir de imágenes. Su relevancia actual radica en que ofrece precisiones declaradas de hasta el 99,9 % a nivel de carácter en documentos impresos modernos y del 98,5 % en escaneos antiguos de máquina de escribir, con una media reportada del 99,5 % en caracteres y del 97,3 % en palabras sobre tres imágenes reales de evaluación.

El modelo está pensado para integrarse en pipelines de digitalización de documentos kurdos, combinado con un detector de líneas como el que el propio autor publica (SoftMax Kurdish OCR Tiny). Soporta kurdo sorani, árabe e inglés según sus metadatos de idioma, y se distribuye bajo la licencia Datalab OpenRAIL-M, que impone restricciones de uso basadas en el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia qwen3_5, derivada de Surya OCR 2.5) |
| Parametros totales | 689.356.864 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repositorio en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | ckb (kurdo sorani), ar (arabe), en (ingles) |
| Licencia | Datalab OpenRAIL-M (datalab-openrail-m) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Surya OCR 2.5, un sistema OCR de Datalab construido sobre una arquitectura multimodal de tipo image-text-to-text. La etiqueta qwen3_5 en los metadatos de Hugging Face apunta a una base derivada de la familia Qwen 3.5, adaptada para la lectura de imágenes de líneas de texto y la generación de su transcripción. El modelo opera como lector de líneas individuales: no realiza detección de layout ni segmentación de líneas por sí mismo, sino que espera recibir un recorte de una sola línea y devuelve el texto reconocido.

No se dispone de información detallada sobre el volumen de tokens de entrenamiento, la composición exacta del dataset de ajuste fino ni la existencia de fases de RLHF o DPO. La model card indica únicamente que el ajuste se realizó sobre documentos kurdos reales en tres niveles de calidad (impresión moderna a 300 dpi, escaneo de 1992 estilo máquina de escribir y una imagen pequeña a 90 dpi con compresión JPEG intensa), y que las métricas de evaluación ignoran deliberadamente las diferencias entre ڕ/ر y ڵ/ل porque la impresión antigua no las marca de forma consistente. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento óptico de caracteres sobre imágenes de líneas de texto en kurdo sorani (ckb), con salida en texto plano o HTML según el prompt.
- Transcripción de documentos impresos modernos de alta calidad con precisión reportada del 99,9 % a nivel de carácter.
- Lectura de escaneos antiguos y de baja calidad, incluyendo textos estilo máquina de escribir de 1992, con precisión reportada del 98,5 % en caracteres.
- Procesamiento de imágenes pequeñas y con compresión JPEG agresiva (90 dpi) manteniendo precisión reportada del 100 % en la muestra evaluada.
- Soporte declarado de árabe e inglés además del kurdo sorani, aunque la evaluación publicada se centra en kurdo.
- Funcionamiento como lector de líneas individuales, diseñado para encadenarse tras un detector de líneas externo.
- Interfaz conversacional de tipo image-text-to-text, invocable con un prompt de instrucción fijo.

## Casos de uso

- Digitalización de archivos parlamentarios y actas oficiales kurdas: el modelo puede transcribir líneas de documentos históricos como el escaneo de 1992 incluido en la model card, con una precisión del 93,9 % a nivel de palabra, lo que reduce la revisión manual en archivos legislativos.
- Digitalización de libros de texto escolares: para páginas impresas modernas a 300 dpi, la precisión del 98,0 % en palabras permite generar versiones buscables y accesibles de material educativo kurdo con corrección humana mínima.
- Construcción de corpus lingüísticos para PLN en kurdo: al transcribir grandes volúmenes de documentos impresos, el modelo alimenta datasets de entrenamiento para modelos de lenguaje y traducción automática en sorani, un idioma con recursos escasos.
- Preservación de prensa histórica: periódicos y revistas kurdos escaneados pueden procesarse línea a línea tras un detector de layout, recuperando contenido para hemerotecas digitales con revisión posterior de las diferencias ڕ/ر y ڵ/ل.
- Procesamiento de documentos administrativos y formularios: la lectura de líneas aisladas encaja en pipelines que segmentan formularios y extraen campos de texto para su indexación o validación automatizada.
- Accesibilidad y lectura asistida: integración en aplicaciones que convierten imágenes de texto kurdo en texto digital legible o sintetizable por voz, útil para personas con discapacidad visual que manejan material impreso en sorani.
- Enriquecimiento de bases de datos documentales multilingües: al soportar árabe e inglés además de kurdo, el modelo puede emplearse en repositorios que mezclan líneas en varios idiomas dentro de un mismo fondo documental.

## Benchmarks y rendimiento

Los únicos datos publicados proceden de la model card y corresponden a tres imágenes reales evaluadas por el autor. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, que además no aplican a una tarea OCR.

| Calidad | Imagen | Precision caracteres | Precision palabras |
|---|---|---|---|
| Alta | Pagina impresa moderna, 300 dpi | 99,9 % | 98,0 % |
| Media | Escaneo de 1992 estilo maquina de escribir | 98,5 % | 93,9 % |
| Baja | Imagen pequena a 90 dpi con JPEG intenso | 100,0 % | 100,0 % |
| Media | | 99,5 % | 97,3 % |

Las puntuaciones ignoran las diferencias entre ڕ/ر y ڵ/ل. La muestra de evaluación es de solo tres imágenes, por lo que estas cifras deben interpretarse como indicativas y no como una validación estadística robusta.

## Requisitos de hardware

- VRAM estimada para inferencia: con 689 millones de parámetros, en fp16 los pesos ocupan aproximadamente 1,4 GB; en fp32, unos 2,8 GB. Sumando activaciones y memoria del procesador de imagen, se estima un consumo de 3 a 6 GB de VRAM en fp16, aunque no se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM debería ser suficiente; se sugiere RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues de alto volumen. No hay requisitos oficiales publicados.
- Cabe en GPU de consumo: sí, previsiblemente en modelos como RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4070 o superiores, dado el reducido tamaño del modelo.
- Opciones de despliegue: al distribuirse únicamente en safetensors, el despliegue natural es mediante Transformers, vLLM o TGI si la arquitectura subyacente lo soporta; no se documentan conversiones a GGUF ni integración con llama.cpp u Ollama.
- Latencia y throughput: no disponible. No se publican medidas de velocidad de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas OCR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoftMax Kurdish OCR | 689 M | no disponible | ckb, ar, en | Datalab OpenRAIL-M | Hugging Face |
| Surya OCR 2.5 (modelo base) | no disponible | no disponible | multilingue amplio | Datalab OpenRAIL-M | Hugging Face / GitHub |
| Tesseract OCR | no aplica (motor clasico) | no aplica | mas de 100 idiomas, incluido kurdo | Apache 2.0 | open source |
| Otros OCR especializados en kurdo | no disponible | no disponible | ckb | variable | no disponible |

No se dispone de datos de benchmarks comparativos directos entre estos sistemas en kurdo sorani dentro de la información proporcionada. Frente a Tesseract, el modelo ofrece presumiblemente mayor precisión en escritura árabe kurda, pero carece de la madurez, el soporte de layout y la licencia permisiva del motor clásico. Frente a su modelo base Surya OCR 2.5, la ventaja es la especialización en sorani, a costa de un alcance idiomático más reducido.

## Limitaciones y advertencias

- El modelo es un lector de líneas: requiere un detector de líneas o de layout externo y no procesa páginas completas de forma autónoma.
- La evaluación publicada se basa en solo tres imágenes, por lo que las cifras de precisión (99,5 % de media en caracteres) no constituyen una validación estadísticamente representativa.
- Las métricas ignoran las diferencias entre ڕ/ر y ڵ/ل, lo que implica que el modelo puede confundir estos pares de caracteres en textos donde la distinción sea relevante.
- Riesgo de alucinación inherente a los modelos generativos: en líneas borrosas o dañadas puede producir texto plausible pero incorrecto, por lo que se recomienda revisión humana en flujos críticos.
- El soporte de árabe e inglés está declarado en los metadatos, pero no se aportan muestras ni métricas de evaluación en esos idiomas.
- La licencia Datalab OpenRAIL-M incluye restricciones de uso basadas en el modelo original; es necesario revisar el archivo LICENSE antes de un uso comercial, y el modelo no está avalado por Datalab.
- No se documentan sesgos específicos, aunque al derivar de un modelo entrenado mayoritariamente con datos no kurdos, el ajuste fino sobre un conjunto limitado puede no cubrir toda la variabilidad tipográfica y dialectal del sorani.
- No se publican requisitos de hardware, latencia ni conversiones a formatos de cuantización, lo que dificulta planificar despliegues en producción sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SoftMaxRD/Kurdish-OCR
- Modelo base en Hugging Face: https://huggingface.co/datalab-to/surya-ocr-2.5
- Repositorio de Surya OCR en GitHub: https://github.com/datalab-to/surya
- Licencia Datalab OpenRAIL-M: incluida en el archivo LICENSE del repositorio del modelo
