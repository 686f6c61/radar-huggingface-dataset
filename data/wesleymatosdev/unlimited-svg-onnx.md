# wesleymatosdev/Unlimited-SVG-ONNX

## Resumen

Unlimited-SVG-ONNX es la exportación a formato ONNX de baidu/Unlimited-SVG, un modelo vision-lenguaje especializado en convertir imágenes rasterizadas en gráficos vectoriales SVG. La conversión la firma wesleymatosdev y su objetivo es permitir que el modelo completo se ejecute dentro de una pestaña del navegador mediante ONNX Runtime Web sobre WebGPU, sin subir datos a ningún servidor: el navegador descarga los pesos y hace la inferencia en local.

El paquete se divide en dos grafos: un codificador de visión en fp32 que transforma píxeles de 1024x1024 en embeddings visuales, y un decodificador en fp16 con 12 capas y KV fusionada que genera la secuencia SVG. El repositorio ocupa unos 7,5 GB y los pesos del decodificador se reparten en 144 ficheros externos, lo que condiciona el alojamiento y el primer arranque.

Es relevante ahora porque demuestra una vía práctica para llevar un VLM de vectorización a inferencia 100 % cliente, algo útil para herramientas de diseño que necesitan privacidad de los assets del usuario. No obstante, el requisito de memoria GPU (en torno a 24 GB) limita seriamente el parque de dispositivos compatible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (codificador de visión + decodificador transformer de 12 capas con KV fusionada), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Encoder fp32, decoder fp16 (cast de pesos para WebGPU); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (la tarea es image-to-SVG, dependiente del tokenizador del modelo base) |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder fp32 en un fichero; decoder fp16 en grafo único con 144 ficheros de datos externos) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de baidu/Unlimited-SVG, un modelo vision-lenguaje de imagen a SVG. En esta exportación, el codificador recibe un tensor `pixels[1,3,1024,1024]` y produce `vision_embeds[1,273,1280]` en fp16; el decodificador, de 12 capas y con atención de KV fusionada en un único grafo, genera la secuencia de tokens correspondiente al SVG. El exportador (`scripts/export_encoder.py` y `scripts/export_decoder.py`) aplica una comprobación estricta: cada tensor del grafo ONNX se compara con la referencia en PyTorch antes de escribir el fichero, y los tokens resultantes se validaron contra la referencia.

No hay reentrenamiento ni cambios de arquitectura ni de tokenizador respecto al modelo original; solo se ha realizado la conversión numérica (encoder fp32, decoder fp16). La model card menciona que el código PyTorch original requería un ajuste de una línea para MPS (`masked_scatter_` con máscara broadcast), irrelevante para esta exportación y documentado en el repositorio. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Conversión de imágenes rasterizadas a gráficos vectoriales SVG (image-to-SVG).
- Procesamiento de imágenes de entrada a resolución 1024x1024 mediante el codificador de visión.
- Generación autorregresiva de la secuencia SVG con el decodificador de 12 capas.
- Inferencia completamente local en el navegador con ONNX Runtime Web sobre WebGPU, sin subida de datos.
- Integración con la aplicación web `unlimited-svg-web`, que carga los modelos desde una URL base configurable.
- Soporte de tool calling, agentes, visión general, audio o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Vectorización de logotipos en herramientas de diseño web: el usuario sube un PNG o JPG y el modelo devuelve un SVG editable; al ejecutarse en el navegador, los assets del cliente no salen de su equipo.
- Digitalización de ilustraciones para impresión o corte: conversión de bocetos rasterizados a trazados vectoriales escalables sin depender de un servicio externo.
- Preprocesado de iconografía en pipelines de diseño: generación de SVG a partir de capturas o exports de raster para su posterior limpieza manual en editores vectoriales.
- Aplicaciones de privacidad estricta: estudios jurídicos, sanitarios o de defensa que no pueden enviar imágenes a APIs de terceros encuentran aquí una vía de vectorización local.
- Herramientas educativas de gráficos vectoriales: demostración interactiva de cómo un VLM traduce píxeles a comandos de trazado, ejecutándose en el propio navegador del alumno.
- Prototipado de funciones de vectorización en productos SaaS sin coste de servidor GPU: la inferencia se descarga al cliente, aunque el primer arranque de 7,5 GB es un coste de entrada relevante.
- Automatización de conversión de mapas de bits a SVG en flujos de trabajo de documentación técnica, siempre que el puesto de trabajo disponga de GPU con memoria suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 24 GB de memoria direccionable por GPU; la model card indica explícitamente que los dispositivos de 16 GB quedan fuera.
- GPU recomendadas: GPU discreta con al menos 24 GB de VRAM, o Apple Silicon con memoria unificada de capacidad equivalente.
- Cabe en GPU de consumo: solo en modelos de gama alta con 24 GB o más (por ejemplo, la clase de 24 GB); no cabe en GPUs de 8, 12 o 16 GB.
- Navegador: Chrome o Edge con WebGPU habilitado.
- Despliegue: ONNX Runtime Web sobre WebGPU en el navegador; la aplicación de referencia es `unlimited-svg-web`. No se documentan opciones de servidor como vLLM, llama.cpp, Ollama o TGI para esta exportación.
- Carga inicial: unos 7,5 GB, con un primer arranque de varios minutos; el navegador cachea los ficheros en visitas posteriores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecucion en navegador |
|---|---|---|---|---|---|
| wesleymatosdev/Unlimited-SVG-ONNX | no disponible | no disponible | ONNX (fp32/fp16) | MIT | Si, via WebGPU (~24 GB) |
| baidu/Unlimited-SVG | no disponible | no disponible | PyTorch | MIT | No documentado |
| Alternativas image-to-SVG de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos comparativos de rendimiento frente a otros modelos de vectorización.

## Limitaciones y advertencias

- El requisito de aproximadamente 24 GB de memoria GPU excluye a la mayoría de portátiles y equipos de consumo; los dispositivos de 16 GB no pueden ejecutarlo.
- La carga inicial de 7,5 GB implica varios minutos de espera y un consumo de ancho de banda considerable en el primer uso.
- El decodificador se reparte en 144 ficheros externos con rutas relativas; es imprescindible preservar la estructura de directorios y no se puede alojar en hosts con límite de tamaño por fichero (por ejemplo, 25 MiB en Cloudflare Pages).
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones de idioma para esta tarea de vectorización.
- La licencia es MIT tanto en el modelo base como en esta exportación, por lo que el uso comercial está permitido; conviene conservar los avisos de copyright de Baidu y del autor del export.
- No hay datos de benchmarks ni métricas de calidad de vectorización publicadas en la información disponible, lo que dificulta evaluar la fidelidad del SVG generado frente a alternativas.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe validación comunitaria documentada del funcionamiento en distintos entornos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wesleymatosdev/Unlimited-SVG-ONNX
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio de la aplicación web: https://github.com/wesleymatosdev/unlimited-svg-web
- Demo pública: https://vectorize.wmatos.dev
