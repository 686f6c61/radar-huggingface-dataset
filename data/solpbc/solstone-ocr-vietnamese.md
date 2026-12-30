# solpbc/solstone-ocr-vietnamese

## Resumen

Solstone OCR vietnamita es un modelo de reconocimiento óptico de caracteres (OCR) especializado en una sola línea de texto impreso en vietnamita, desarrollado por solpbc. Se trata de un ajuste fino del reconocedor tiny de PP-OCRv6 de PaddlePaddle, orientado a leer letras y signos diacríticos (marcas de tono) vietnamitas en pantallas y páginas escaneadas. El modelo se distribuye en formato ONNX y requiere un detector de líneas independiente, ya que su función se limita a la etapa de reconocimiento.

El modelo tiene un tamaño de repositorio de 0,0 GB según los metadatos de Hugging Face, lo que indica que es muy ligero, adecuado para inferencia en CPU o GPU de consumo. Se entrenó exclusivamente con imágenes sintéticas de líneas de texto generadas por el propio autor, lo que garantiza homogeneidad de entrenamiento pero limita la exposición a variabilidad real.

Su relevancia actual radica en que cubre un hueco específico: OCR para vietnamita con signos diacríticos complejos, con licencia Apache 2.0 y pesos exportables a ONNX, lo que facilita su integración en pipelines de digitalización de documentos y aplicaciones de visión por computador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Reconocedor OCR basado en PP-OCRv6 tiny (red neuronal convolucional/secuencial, decoder CTC) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (procesa una línea de texto por inferencia) |
| Tipos de cuantización | No disponible (el formato ONNX puede cuantizarse posteriormente, no se especifica) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`recognizer.onnx`), diccionario en `dict.txt` |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del reconocedor tiny de PP-OCRv6 de PaddlePaddle, una arquitectura orientada a reconocimiento de texto en una sola línea con decodificación CTC greedy. La entrada espera tres canales en orden NCHW, con la imagen redimensionada a 48 píxeles de alto preservando proporciones y píxeles escalados al rango [−1, 1]. La salida se decodifica colapsando repeticiones adyacentes antes de eliminar los tokens en blanco; el índice 0 es blanco, los índices 1 a 282 siguen el fichero `dictionary.txt` y el último índice corresponde a un espacio.

El entrenamiento se realizó exclusivamente con imágenes sintéticas de líneas de texto generadas por el propio autor mediante un generador propio (`generator/render.py`). El generador produjo sílabas y letras latinas del vietnamita y otros idiomas, números, puntuación, cadenas similares a código y URLs, renderizados como imágenes. Las fuentes utilizadas se listan en `generator/sources.json` y se emplearon únicamente para renderizar las imágenes. No se reporta el número de tokens de entrenamiento ni la composición exacta del dataset. El proceso de entrenamiento se describe en tres pases consecutivos con selección del checkpoint con menor error de caracteres en desarrollo, y el código de entrenamiento está bajo licencia AGPL-3.0-only, mientras que los pesos publicados se liberan bajo Apache 2.0.

## Capacidades

- Reconocimiento de una sola línea de texto impreso en vietnamita, incluyendo letras con marcas diacríticas y de tono.
- Detección de caracteres en pantallas y páginas escaneadas (requiere un detector de líneas externo).
- Procesamiento de números, puntuación, cadenas similares a código y URLs presentes en la línea.
- Decodificación CTC greedy integrada en el propio flujo de inferencia ONNX.
- No soporta vision completa, audio, tool calling, agentes ni razonamiento multi-paso; su alcance es exclusivamente el reconocimiento de texto en una línea.
- Soporte multilingüe limitado: los datos de entrenamiento incluyeron sílabas latinas de otros idiomas, pero el modelo está declarado y optimizado para vietnamita.

## Casos de uso

- **Digitalización de documentos escaneados en vietnamita**: el modelo reconoce cada línea de texto tras un detector de líneas, permitiendo extraer el contenido textual de facturas, formularios y documentos administrativos con marcas de tono correctas.
- **Lectura de pantallas en aplicaciones móviles**: al ser un modelo ONNX ligero, puede integrarse en apps de captura de texto para reconocer una línea de texto en pantalla y copiarla al portapapeles.
- **Procesamiento de tickets y recibos**: combinado con un detector de líneas, extrae nombres de productos, importes y códigos en documentos con tipografía variada.
- **Pipeline de OCR en servidores de bajo consumo**: la inferencia ONNX puede ejecutarse en CPU o GPU de consumo, lo que permite desplegar servicios de OCR vietnamita sin infraestructura pesada.
- **Extracción de URLs y cadenas de código en capturas**: el modelo fue entrenado con URLs y cadenas similares a código, útil para digitalizar tarjetas de visita o capturas de pantalla con enlaces.
- **Preprocesado para sistemas de búsqueda documental**: el texto reconocido de cada línea puede indexarse para búsqueda full-text en corpus vietnamitas.
- **Validación de calidad en digitalización masiva**: al ser ligero, se puede usar como primer filtro para detectar líneas con texto legible antes de enviar a etapas más costosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,0 GB) y la arquitectura tiny de PP-OCRv6, la huella es mínima y cabe en CPU.
- GPU recomendadas: no se especifican; al ser un modelo ONNX pequeño, es ejecutable en CPU, GPU de consumo como RTX 4090 o inferiores, y GPUs de servidor como A100 o H100 sin problema.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con soporte ONNX Runtime (incluidas integradas y de gama baja), aunque no se publican cifras de VRAM.
- Opciones de despliegue: ONNX Runtime, con integración en pipelines de Python; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| solstone-ocr-vietnamese | OCR de línea (ONNX) | Vietnamita | Línea de texto, altura 48 px | Apache 2.0 | Hugging Face |
| PP-OCRv6 tiny recognizer (base) | OCR de línea | Multilingüe | Línea de texto | No disponible en la información | Hugging Face |
| Modelos OCR genéricos (p. ej. TrOCR) | OCR de línea | Multilingüe | Línea de texto | No disponible en la información | Hugging Face |

La comparativa se limita al modelo base del que deriva; no se dispone de datos de rendimiento comparado con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con imágenes sintéticas: el rendimiento en documentos reales con ruido, sombras, inclinación o tipografías no vistas puede degradarse.
- El propio autor advierte que el texto pequeño y las líneas inclinadas pueden alterar nombres o números; se recomienda verificar el original antes de confiar en una ortografía o copiar un código.
- Requiere un detector de líneas externo: no realiza detección de texto por sí mismo.
- Alcance restringido a una línea de texto por inferencia; no procesa párrafos ni páginas completas de una vez.
- Idioma declarado únicamente vietnamita; aunque el entrenamiento incluyó sílabas latinas de otros idiomas, no hay garantía de rendimiento fuera del vietnamita.
- Licencia de los pesos: Apache 2.0 (permite uso comercial); el código de entrenamiento y el generador están bajo AGPL-3.0-only, lo que puede afectar a quien reutilice ese código.
- No se publican benchmarks ni métricas de error; la evaluación queda a cargo del usuario.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/solpbc/solstone-ocr-vietnamese
- Modelo base PP-OCRv6 tiny recognizer: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_rec_safetensors/tree/6f2d2d51b4b4226d7a2329a02f416f4994106f3a
- Diccionario de tokens: `dictionary.txt` (en el repositorio)
- Generador de datos sintéticos: `generator/render.py` (en el repositorio)
- Lista de fuentes y ficheros base: `generator/sources.json` (en el repositorio)
- Código de entrenamiento (AGPL-3.0-only): `generator/` (en el repositorio)
