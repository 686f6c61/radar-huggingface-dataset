# reverie-studio/BiRefNet_HR-matting

## Resumen

BiRefNet_HR-matting es un modelo de segmentación de imagen de alta resolución especializado en matting (extracción de primer plano con canal alfa), desarrollado originalmente por ZhengPeng7. Este repositorio concreto, `reverie-studio/BiRefNet_HR-matting`, es un espejo sin modificaciones del modelo original, mantenido por Reverie para que su servicio Mirage descargue todos los modelos desde un único punto. El contenido es idéntico byte a byte al repositorio original.

BiRefNet (Bilateral Reference Network) es una arquitectura de segmentación de imagen que combina referencias bilaterales para refinar los bordes y la transparencia de la máscara. La variante HR-matting está orientada a la extracción de alta resolución con canal alfa, útil para tareas de recorte fino, composición de imágenes y procesamiento de vídeo. El modelo cuenta con aproximadamente 220,7 millones de parámetros y se distribuye en formato safetensors con código personalizado (`custom_code`).

Es relevante porque ofrece una solución de segmentación de alta calidad bajo licencia MIT, lo que facilita su uso comercial y su integración en pipelines de producción. Al ser un espejo, no aporta mejoras técnicas respecto al original, pero garantiza disponibilidad y trazabilidad mediante checksums SHA256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet (Bilateral Reference Network), con código personalizado (`birefnet.py`) |
| Parametros totales | 220.700.242 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

BiRefNet es una red de segmentación de imagen basada en referencias bilaterales, diseñada para mejorar la precisión en los bordes y en las regiones de transparencia. La variante HR-matting está optimizada para matting de alta resolución, es decir, la generación de máscaras alfa con bordes finos y gradaciones suaves. El repositorio incluye el código de la arquitectura (`birefnet.py`, `BiRefNet_config.py`), un `handler.py` para inferencia y un `config.json` con la configuración del modelo.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Al tratarse de un espejo, el entrenamiento es el del modelo original `ZhengPeng7/BiRefNet_HR-matting`; no se ha realizado ningún ajuste adicional en este repositorio. Tampoco se documentan innovaciones técnicas específicas más allá de la propia arquitectura BiRefNet.

## Capacidades

- Segmentación de imagen de alta resolución con generación de máscara alfa (matting).
- Extracción de primer plano con bordes finos y gradaciones de transparencia.
- Procesamiento de imágenes para composición y recorte.
- Inferencia mediante código personalizado (`custom_code`) incluido en el repositorio.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas ni tool calling, al ser un modelo de visión especializado en segmentación.
- No se documentan capacidades multilingües ni de audio.

## Casos de uso

- Recorte de producto para comercio electrónico: el modelo genera máscaras alfa de alta resolución que permiten eliminar fondos de imágenes de producto con bordes limpios, adecuado para catálogos y fichas de producto.
- Composición de imágenes y diseño gráfico: la salida de matting con canal alfa facilita la superposición de sujetos sobre nuevos fondos en herramientas de diseño y montaje.
- Procesamiento de vídeo y rotoscopia asistida: al producir máscaras finas, puede integrarse en pipelines de extracción de primer plano por fotograma para vídeo.
- Segmentación en aplicaciones de realidad aumentada: la máscara alfa permite separar al usuario o al objeto del fondo en tiempo real o en postprocesado.
- Automatización de flujos de edición fotográfica: integrado en un pipeline que recibe imágenes y devuelve recortes con transparencia, reduciendo el trabajo manual de retoque.
- Investigación en visión por computador: sirve como modelo base para experimentos de segmentación y matting, con licencia MIT que facilita su uso académico y comercial.
- Integración en servicios de inferencia gestionados: al ser compatible con endpoints y estar espejado en un repositorio único, simplifica el despliegue en plataformas que descargan modelos desde un solo origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 220,7 millones de parámetros en precisión completa (fp32) el peso ronda los 0,88 GB, y en fp16 aproximadamente 0,44 GB, a lo que hay que sumar la memoria de activaciones para imágenes de alta resolución.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de parámetros, cabría esperar ejecución en GPU consumer de gama media-alta, pero no se confirma.
- Cabe en GPU consumer: no confirmado en la información disponible.
- Opciones de despliegue: el repositorio incluye `handler.py` y es compatible con endpoints de Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de texto).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos alternativos en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BiRefNet_HR-matting (este espejo) | 220,7 M | no disponible | MIT | Hugging Face (espejo Reverie) |
| ZhengPeng7/BiRefNet_HR-matting (original) | 220,7 M | no disponible | MIT | Hugging Face |
| Alternativas de matting/segmentación | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un espejo sin modificaciones: cualquier limitación del modelo original aplica igualmente aquí; no se han corregido ni documentado sesgos específicos.
- No se documentan sesgos conocidos en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí puede producir máscaras imprecisas en escenarios fuera de su dominio de entrenamiento.
- Limitaciones de contexto o idioma: no aplica (modelo de imagen); no se documentan restricciones de resolución máxima.
- Restricciones de licencia: MIT, permite uso comercial con atribución y conservación del aviso de licencia.
- Caveat para producción: el repositorio depende de `custom_code`; es necesario confiar en el código incluido (`birefnet.py`, `handler.py`) y verificar los checksums `SHA256SUMS` antes de desplegar.
- El repositorio no está afiliado ni respaldado por los autores originales; para soporte y actualizaciones conviene consultar el repositorio original.
- No se garantiza mantenimiento ni actualizaciones del espejo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reverie-studio/BiRefNet_HR-matting
- Modelo original: https://huggingface.co/ZhengPeng7/BiRefNet_HR-matting
- Commit original referenciado: `5d6b6f8adcb5b417c871b1d84ceaae9871355b7f`
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
