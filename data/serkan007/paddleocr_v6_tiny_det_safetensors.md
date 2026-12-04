# Serkan007/PaddleOCR_v6_tiny_det_safetensors

## Resumen

PaddleOCR v6 tiny det es un modelo de deteccion de lineas de texto (text-line detection) perteneciente a la familia PP-OCRv6 de PaddlePaddle, publicado en Hugging Face por el usuario Serkan007 como reempaquetado en formato safetensors. Su funcion no es la transcripcion de texto sino la localizacion de regiones de texto dentro de una imagen, es decir, la primera etapa de un pipeline OCR clasico que despues alimenta a un modelo de reconocimiento. Con 437.517 parametros, es un modelo extremadamente ligero pensado para ejecutarse en CPU o en GPUs de gama muy baja.

La relevancia de esta publicacion radica en el contexto del paper asociado (arXiv:2606.13108), que presenta PP-OCRv6 como una familia que va de 1,5M a 34,5M de parametros y que, segun sus autores, supera a modelos vision-lenguaje de escala billonaria en tareas de OCR. Este checkpoint concreto corresponde a la variante "tiny" del detector, la mas pequena de la familia, orientada a entornos con recursos muy limitados.

El modelo esta liberado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y declara soporte para ingles y chino. Su formato safetensors facilita la integracion en stacks modernos de Python, aunque la libreria de referencia sigue siendo PaddleOCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para deteccion de lineas de texto (familia PP-OCRv6, variante tiny det); arquitectura interna no detallada en la model card |
| Parametros totales | 437.517 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del checkpoint. Por la nomenclatura (`pp_ocrv6_small_det` en los tags, `tiny_det` en el identificador) y por la tradicion de la familia PP-OCR, se trata de un detector de texto basado en redes convolucionales que produce mapas de probabilidad de regiones de texto, sobre los que se aplica una etapa de post-procesado (tipicamente DB, differentiable binarization) para obtener los poligonos o cajas de cada linea. El numero de parametros (437.517) confirma que es un modelo minúsculo, coherente con la variante "tiny".

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo tecnicas de alineacion como RLHF o DPO (poco habituales en modelos de deteccion). El paper asociado (arXiv:2606.13108) es la referencia para conocer los detalles de entrenamiento de la familia PP-OCRv6, pero su contenido no se ha proporcionado.

## Capacidades

- Deteccion de lineas de texto en imagenes: localiza regiones de texto y devuelve sus coordenadas (cajas o poligonos).
- Integracion en pipelines OCR de dos etapas: detector + reconocedor (por ejemplo, un modelo de la misma familia PP-OCRv6).
- Procesamiento de documentos escaneados, capturas de pantalla y fotografias con texto.
- Soporte declarado para texto en ingles y chino.
- Ejecucion en entornos de bajos recursos por su reducido tamano (menos de medio millon de parametros).
- No realiza reconocimiento de caracteres por si mismo; es exclusivamente un detector.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente.
- No soporta vision general (descripcion de imagenes), audio ni modo thinking.

## Casos de uso

- Digitalizacion de documentos en produccion: el detector localiza las lineas de texto de un escaneo y las pasa a un reconocedor; su tamano minimo permite procesar lotes grandes en CPU sin coste de GPU.
- Preprocesado en pipelines de OCR para facturas y formularios: identificar donde hay texto antes de aplicar extraccion de campos reduce el area a procesar y acelera el reconocimiento.
- OCR en dispositivos edge o moviles: con 437.517 parametros, el modelo cabe holgadamente en memoria de un telefono o un Raspberry Pi, permitiendo deteccion local sin conexion.
- Indexacion de archivos escaneados: deteccion de regiones de texto para recortar y alimentar un motor de busqueda documental.
- Moderacion y analisis de capturas de pantalla: localizar texto superpuesto en imagenes de aplicaciones o redes sociales antes de aplicar reconocimiento.
- Servicio de OCR por lotes de bajo coste: desplegar el detector junto a un reconocedor en un contenedor ligero y escalar horizontalmente sin GPUs dedicadas.
- Investigacion en OCR: usar la variante tiny como baseline o componente de un pipeline experimental para comparar con detectores de mayor tamano de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 437.517 parametros, por lo que los pesos ocupan del orden de 1,7 MB en fp32.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; tambien funciona en CPU.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090, etc.) y en hardware integrado.
- Opciones de despliegue: PaddleOCR (libreria de referencia), Paddle Inference; el formato safetensors permite cargarlo con bibliotecas de Python, aunque la model card no documenta un pipeline de inferencia alternativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera una latencia muy baja en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-OCRv6 tiny det (este) | 437.517 | Deteccion de lineas de texto | en, zh | Apache 2.0 | Hugging Face |
| PP-OCRv6 small det | no disponible | Deteccion de lineas de texto | en, zh | Apache 2.0 | Hugging Face (PaddlePaddle) |
| PP-OCRv6 (familia completa) | 1,5M a 34,5M | OCR (deteccion y reconocimiento) | en, zh | Apache 2.0 | Hugging Face / GitHub |
| Modelos VLM de escala billonaria | >1.000M | OCR y vision-lenguaje general | multiples | variable | variable |

La comparativa con modelos de la misma categoria se limita a otras variantes de la familia PP-OCRv6, ya que no se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo detecta regiones de texto; no transcribe su contenido. Necesita un reconocedor para un pipeline OCR completo.
- Los idiomas declarados son ingles y chino; el rendimiento en otros idiomas (por ejemplo, castellano) no esta documentado y puede degradarse.
- No hay datos publicados de benchmarks, por lo que no se puede verificar la calidad de deteccion frente a alternativas.
- Riesgo de falsos positivos en imagenes con texturas que imitan texto (rejillas, patrones, ruido) y de falsos negativos en texto muy pequeno o con bajo contraste.
- La licencia Apache 2.0 permite uso comercial, pero el autor del reempaquetado (Serkan007) no es el desarrollador original; conviene verificar la procedencia de los pesos frente al repositorio oficial de PaddlePaddle.
- El repositorio tiene muy pocas descargas y likes, y fue creado y actualizado el mismo dia; no hay evidencia de validacion por la comunidad.
- La model card no documenta el proceso de conversion a safetensors ni garantiza la equivalencia numerica con los pesos originales de Paddle.

## Enlaces

- Hugging Face: https://huggingface.co/Serkan007/PaddleOCR_v6_tiny_det_safetensors
- Repositorio oficial de PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Modelo oficial PP-OCRv6 tiny det: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_det
- Modelo oficial PP-OCRv6 tiny det en safetensors: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_det_safetensors
- Paper asociado: https://arxiv.org/abs/2606.13108
- Perfil de X de PaddlePaddle: https://x.com/PaddlePaddle
