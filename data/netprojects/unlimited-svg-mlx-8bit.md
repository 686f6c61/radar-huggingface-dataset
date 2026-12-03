# netprojects/Unlimited-SVG-MLX-8bit

## Resumen

Unlimited-SVG-MLX-8bit es una conversión cuantizada a 8 bits para Apple Silicon (MLX) del modelo baidu/Unlimited-SVG, un modelo multimodal de imagen a SVG desarrollado originalmente por Baidu. El modelo recibe una imagen de entrada y genera código SVG vectorial como salida, resolviendo el problema de la vectorización automática de gráficos, diagramas y logotipos con calidad de producción. La conversión la mantiene el usuario netprojects y está pensada para ejecutarse localmente en equipos con chips Apple M-series.

Con 3.336.106.240 parámetros (aproximadamente 3,3 mil millones) y un repositorio de 3,9 GB, el modelo solo cuantiza el componente de lenguaje; los módulos de visión se mantienen en precisión completa. Se distribuye bajo licencia MIT y formato safetensors, con la librería MLX como dependencia de ejecución. La model card indica que la validación se realizó con mlx-vlm 0.7.11, mlx 0.32.4 y transformers 5.20.0 sobre Python 3.12.

La relevancia de esta ficha radica en que ofrece una vía práctica para generar SVG a partir de imágenes en hardware de consumo Apple, sin necesidad de GPUs dedicadas ni de servicios en la nube, con un runner específico que incluye preprocesado a 2048 píxeles y atención de imagen con memoria acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text (componente de visión + modelo de lenguaje), conversión MLX; arquitectura interna del modelo base no detallada en la información disponible |
| Parametros totales | 3.336.106.240 (~3,3 mil millones) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (solo el modelo de lenguaje; los componentes de visión no están cuantizados). Existen variantes LayerFit 5-bit y LayerFit 4-bit del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 3,9 GB (3,92 GB de pesos safetensors) |
| Pipeline | image-text-to-text |
| Libreria | mlx |
| Modelo base | baidu/Unlimited-SVG |

## Arquitectura y entrenamiento

El modelo es una conversión del modelo multimodal baidu/Unlimited-SVG, que combina un codificador de visión con un modelo de lenguaje para la tarea image-to-SVG. La conversión a MLX cuantiza únicamente el modelo de lenguaje a 8 bits, manteniendo los componentes de visión en precisión completa, lo que explica el tamaño de 3,92 GB de pesos. El runner incluido implementa un preprocesado de imagen a 2048 píxeles y una atención de imagen con memoria acotada, diseñada para evitar picos de memoria en equipos Apple Silicon.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. La model card del autor de la conversión no documenta el proceso de entrenamiento original de Baidu, solo la validación de la cuantización. La validación realizada compara la salida del modelo cuantizado con un render BF16 en MLX, con una diferencia absoluta media de píxel del 0,15% del rango de canal sobre miniaturas Quick Look de 512 píxeles, lo que mide la fidelidad respecto a BF16, no la precisión frente a las imágenes de origen.

## Capacidades

- Generación de SVG vectorial a partir de imágenes de entrada (image-to-SVG).
- Reproducción de formas simples, diagramas de texto, logotipos, insignias con transparencia, gráficos de barras y diagramas de flujo, según los seis fixtures de validación.
- Generación de código estructurado en un perfil vectorial restringido.
- Rechazo de SVG malformados o incompletos y de contenido fuera del perfil permitido (scripts, manejadores de eventos y referencias externas) mediante una comprobación previa conservadora.
- Ejecución local en Apple Silicon mediante MLX, sin necesidad de trust_remote_code.
- Capacidades conversacionales limitadas: la model card indica que los comandos de chat genéricos no son la ruta probada.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Vectorización de logotipos para manuales de marca: el modelo convierte un logotipo rasterizado en SVG editable, lo que permite a los equipos de diseño reutilizar activos en distintos tamaños sin pérdida de calidad.
- Conversión de diagramas de flujo a SVG: a partir de una captura de un diagrama, el modelo genera el código vectorial correspondiente, útil para documentación técnica y wikis internas.
- Generación de gráficos de barras vectoriales: se puede alimentar una imagen de un gráfico y obtener un SVG escalable para informes y presentaciones, aprovechando la validación sobre gráficos de barras incluida en los fixtures.
- Reconstrucción de insignias con transparencia: el modelo maneja insignias con canal alfa, adecuado para assets de interfaz de usuario que requieren fondos transparentes.
- Digitalización de diagramas de texto: permite convertir capturas de esquemas con texto en SVG con texto vectorial, facilitando la edición posterior y la accesibilidad.
- Preprocesado en pipelines de diseño automatizado: integrado en un flujo local en Apple Silicon, el modelo puede generar borradores SVG que luego se revisan manualmente antes de su publicación, dado que la model card recomienda inspeccionar los archivos generados antes de incrustarlos en páginas web.
- Prototipado rápido en equipos de desarrollo con Mac: al ejecutarse con MLX y sin GPUs dedicadas, permite iterar sobre conversiones de imagen a SVG en estaciones de trabajo Apple sin costes de nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica reportada es la validación de la cuantización: 6/6 fixtures superaron la comprobación de SVG restringido, con una diferencia absoluta media de píxel del 0,15% del rango de canal frente a un render BF16 en MLX, medida sobre miniaturas Quick Look de 512 píxeles. Esta métrica mide la concordancia con BF16, no la calidad frente a las imágenes de origen, y el conjunto de fixtures es pequeño.

## Requisitos de hardware

- VRAM/unified memory estimada: al tratarse de MLX sobre Apple Silicon, la memoria unificada necesaria ronda los 4-5 GB para los pesos en 8 bits más el overhead del runner y el preprocesado a 2048 píxeles; la cifra exacta no está disponible en la información proporcionada.
- GPU recomendadas: chips Apple M-series con memoria unificada suficiente (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No se documentan requisitos para GPUs NVIDIA o AMD, ya que la conversión es específica de MLX.
- Cabe en hardware de consumo Apple: sí, siempre que el equipo disponga de memoria unificada suficiente para los pesos y el procesado de imagen.
- Opciones de despliegue: MLX con mlx-vlm 0.7.11 y mlx 0.32.4; el repositorio incluye un runner específico (unlimited_svg_mlx.py). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG-MLX-8bit | ~3,3 mil millones | No disponible | MIT | safetensors (MLX) | Hugging Face, ejecución local Apple Silicon |
| Unlimited-SVG-LayerFit-MLX-5bit | No disponible | No disponible | MIT | safetensors (MLX) | Hugging Face; opción por defecto según el autor |
| Unlimited-SVG-LayerFit-MLX-4bit | No disponible | No disponible | MIT | safetensors (MLX) | Hugging Face; opción compacta según el autor |
| baidu/Unlimited-SVG (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

Las tres variantes MLX comparten el mismo modelo base y licencia MIT; la diferencia principal es el nivel de cuantización y el equilibrio entre precisión y tamaño. No se dispone de datos de rendimiento comparativo entre ellas más allá de la validación del 8-bit frente a BF16.

## Limitaciones y advertencias

- La validación se realizó sobre solo seis fixtures, por lo que no constituye una garantía general de calidad ni de seguridad.
- La comprobación de SVG restringido es una preflight conservadora, no un saneador de SVG de propósito general ni una garantía de seguridad; se deben inspeccionar los archivos generados antes de incrustarlos en páginas web.
- Los comandos de chat genéricos no son la ruta probada; el uso previsto es el runner específico incluido en el repositorio.
- Solo el modelo de lenguaje está cuantizado; los componentes de visión permanecen en precisión completa, lo que limita la reducción de tamaño respecto a otras variantes.
- No se documentan sesgos conocidos, riesgo de alucinación específico ni limitaciones de idioma en la información disponible.
- La licencia MIT permite uso comercial, pero se debe revisar el archivo LICENSE y NOTICE del repositorio para la atribución correspondiente.
- El modelo está diseñado para Apple Silicon y MLX; no es portable directamente a otros backends sin conversión adicional.
- La fecha de creación del repositorio indicada en Hugging Face es 2026-12-02, un dato que conviene verificar dado que es posterior a la fecha habitual de consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Unlimited-SVG-MLX-8bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG/tree/b639846504cd82058351bd2db65da17c4a848b6c
- Variante LayerFit 5-bit: https://huggingface.co/netprojects/Unlimited-SVG-LayerFit-MLX-5bit
- Variante LayerFit 4-bit: https://huggingface.co/netprojects/Unlimited-SVG-LayerFit-MLX-4bit
