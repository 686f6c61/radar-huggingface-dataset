# PaddlePaddle/PP-DocLayoutV4

## Resumen

PP-DocLayoutV4 es un modelo de deteccion de objetos especializado en el analisis de maquetacion (layout analysis) de documentos, desarrollado por PaddlePaddle como modulo integrante del sistema PaddleOCR-VL-1.8. Su funcion es identificar y clasificar los distintos elementos estructurales de una pagina (bloques de texto, tablas, figuras, titulos, formulas, etc.) y determinar el orden de lectura correcto, lo que constituye el primer paso imprescindible en cualquier pipeline de OCR estructurado o de conversion de documentos a formatos como Markdown.

El modelo se distribuye bajo licencia Apache 2.0 a traves de Hugging Face con el pipeline `object-detection` y la libreria PaddleOCR. El repositorio ocupa aproximadamente 0,7 GB. Declara soporte para ingles, chino y un ambito multilingue, lo que lo hace adecuado para documentos tecnicos y cientificos en entornos de produccion con requisitos de estructura fina.

Su relevancia actual radica en que el analisis de maquetacion es el cuello de botella de los sistemas de extraccion de documentos: sin una deteccion fiable de regiones y un orden de lectura correcto, los modelos de lenguaje que consumen el contenido extraido reciben texto desordenado. PP-DocLayoutV4 aborda especificamente ese problema y viene acompanado de una referencia a un paper (arXiv:2612.04209) que documenta su enfoque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos para layout de documentos (familia PP-DocLayout de PaddleOCR); arquitectura de red concreta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision/deteccion, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de PaddlePaddle / PaddleOCR (formato nativo de la libreria); no se confirma safetensors ni GGUF |

## Arquitectura y entrenamiento

PP-DocLayoutV4 es un modelo de deteccion de objetos orientado a la segmentacion y clasificacion de regiones en imagenes de documentos. A diferencia de los modelos generativos, no procesa secuencias de texto con una ventana de contexto, sino que opera sobre la imagen de la pagina completa para producir cajas delimitadoras etiquetadas por tipo de elemento y una prediccion del orden de lectura. La model card no detalla la arquitectura concreta de la red troncal ni el numero de parametros.

Respecto al entrenamiento, la informacion disponible no especifica el volumen de datos, la composicion del dataset ni si se emplearon tecnicas de ajuste fino supervisado o preferencias. La model card unicamente referencia el paper arXiv:2612.04209 como documentacion tecnica del modelo. No se han publicado en la informacion disponible detalles sobre innovaciones como atencion lineal o decodificacion especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Deteccion de regiones de layout en imagenes de documentos: bloques de texto, titulos, tablas, figuras, formulas y otros elementos estructurales.
- Clasificacion de cada region detectada por categoria semantica.
- Prediccion del orden de lectura de los elementos de la pagina.
- Procesamiento de documentos en ingles, chino y otros idiomas dentro del ambito multilingue declarado.
- Integracion como modulo de layout dentro del ecosistema PaddleOCR y del sistema PaddleOCR-VL-1.8.
- Salida compatible con el pipeline `object-detection` de Hugging Face.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Digitalizacion de archivos administrativos: el modelo segmenta cada pagina escaneada en bloques y asigna el orden de lectura, permitiendo que un OCR posterior reconstruya el texto en la secuencia correcta antes de indexarlo en un buscador documental.
- Conversion de PDF cientificos a Markdown: al identificar tablas, formulas y figuras por separado, permite que un conversor trate cada tipo de elemento con el pipeline adecuado (OCR de texto, reconocimiento de tablas, LaTeX para formulas) en lugar de aplanar todo el contenido.
- Extraccion de datos de facturas y formularios: la deteccion de regiones etiquetadas facilita localizar campos clave (cabecera, lineas de detalle, totales) y alimentar un sistema de extraccion estructurada sin depender de coordenadas fijas.
- Preprocesado para modelos de vision-lenguaje: el layout sirve como etapa previa que ordena y recorta las regiones relevantes antes de enviarlas a un VLM, reduciendo ruido y coste de tokens de imagen.
- Analisis de prensa y boletines historicos: la deteccion de columnas, titulares y pies de foto permite reconstruir el flujo de lectura de maquetaciones complejas en diarios escaneados.
- Construccion de corpus de investigacion: la clasificacion de regiones permite filtrar solo el cuerpo de texto o solo las tablas de un conjunto de documentos, generando datasets limpios para entrenamiento o analisis.
- Automatizacion de procesos de back-office: integrado en un pipeline PaddleOCR, el modelo permite procesar lotes de documentos heterogeneos y enrutar cada region al modulo de extraccion correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,7 GB, por lo que el modelo es ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; tarjetas como RTX 3060, RTX 4090, A10, A100 o H100 son mas que suficientes.
- Cabe en GPU de consumo: si, previsiblemente en practicamente cualquier GPU moderna de consumo; tambien es viable en CPU para lotes pequenos.
- Opciones de despliegue: PaddleOCR y PaddlePaddle como via nativa; integracion en pipelines de Hugging Face; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Idiomas | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| PP-DocLayoutV4 | Detector de layout | Apache 2.0 | en, zh, multilingue | Layout + orden de lectura en ecosistema PaddleOCR | Hugging Face, ModelScope |
| PP-DocLayout (versiones previas) | Detector de layout | Apache 2.0 | en, zh | Versiones anteriores de la misma familia | Hugging Face |
| LayoutLMv3 | Modelo multimodal de documento | MIT | en, zh | Clasificacion y QA sobre documentos | Hugging Face |
| Detectron2 (baselines de layout) | Framework de deteccion | Apache 2.0 | no aplica | Deteccion generica adaptable a documentos | GitHub |

La comparacion cuantitativa de rendimiento con estas alternativas no esta disponible en la informacion proporcionada. La ventaja principal de PP-DocLayoutV4 frente a frameworks genericos es su integracion directa con PaddleOCR y su salida especifica de orden de lectura.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni responde a instrucciones; cualquier tarea de extraccion de contenido requiere un OCR o un modelo complementario.
- La model card no documenta sesgos conocidos; al entrenarse previsiblemente con documentos en ingles y chino, el rendimiento puede degradarse en maquetaciones de otros sistemas de escritura.
- Riesgo de error en documentos con maquetaciones atipicas (multiples columnas irregulares, tablas anidadas, formularios manuscritos) que pueden producir ordenes de lectura incorrectos.
- No se han publicado metricas de benchmarks en la informacion disponible, por lo que la evaluacion de calidad debe hacerse de forma empirica sobre el dominio objetivo.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las dependencias de PaddleOCR y PaddlePaddle que el modelo requiere.
- El formato de pesos no esta confirmado como safetensors ni GGUF, lo que puede limitar la portabilidad fuera del ecosistema Paddle.
- El numero de descargas registrado es muy bajo (1), lo que sugiere una adopcion todavia limitada y escasa validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PaddlePaddle/PP-DocLayoutV4
- Modelo en ModelScope: https://modelscope.cn/models/PaddlePaddle/PP-DocLayoutV4
- Repositorio PaddleOCR en GitHub: https://github.com/PaddlePaddle/PaddleOCR
- Paper de referencia: arXiv:2612.04209 (https://arxiv.org/abs/2612.04209)
- Demo en Hugging Face: enlazada desde la model card del autor
