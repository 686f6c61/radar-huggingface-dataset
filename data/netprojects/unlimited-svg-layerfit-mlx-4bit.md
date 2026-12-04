# netprojects/Unlimited-SVG-LayerFit-MLX-4bit

## Resumen

Unlimited-SVG-LayerFit-MLX-4bit es una conversión cuantizada a 4 bits del modelo Baidu Unlimited-SVG, realizada por el usuario netprojects para su ejecución en Apple Silicon mediante la librería MLX. El modelo original es un sistema image-to-SVG (image-text-to-text) que transforma imágenes en gráficos vectoriales SVG, y esta versión empaqueta los pesos en formato safetensors con un tamaño de repositorio de 2,45 GB. Se trata de la opción "compacta" de la familia LayerFit, frente a la variante de 5 bits (por defecto) y a la cuantización uniforme de 8 bits.

La relevancia de esta ficha radica en que permite ejecutar un modelo de conversión imagen-a-SVG en hardware de consumo de Apple, algo poco habitual en esta categoría. La cuantización se aplica únicamente al modelo de lenguaje; los componentes de visión permanecen sin cuantizar, lo que busca preservar la calidad de la extracción visual a costa de un mayor uso de memoria. El modelo cuenta con 3.336.106.240 parámetros totales y se distribuye bajo licencia MIT.

Es importante señalar que se trata de una conversión comunitaria, no de un modelo oficial de Baidu, y que su validación se limita a 6 fixtures con una diferencia de píxel media del 0,39 % respecto a una renderización BF16. El autor advierte explícitamente de que esto mide la concordancia con BF16, no la precisión frente a las imágenes de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Baidu Unlimited-SVG, pipeline image-text-to-text) |
| Parametros totales | 3.336.106.240 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (LayerFit, solo el modelo de lenguaje; visión sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Baidu Unlimited-SVG en la documentación proporcionada. El pipeline declarado es image-text-to-text, con etiquetas que lo identifican como deepseekocr, svg e image-to-svg, lo que sugiere un componente de visión acoplado a un modelo de lenguaje para la generación de código vectorial. Esta conversión concreta mantiene el modelo de lenguaje cuantizado a 4 bits y deja los módulos de visión en precisión original.

El runner incluido implementa un preprocesamiento de imágenes a 2048 píxeles y una atención de imagen con memoria acotada, lo que indica que el modelo maneja imágenes de alta resolución. No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco hay constancia de innovaciones de decodificación especulativa u otras optimizaciones más allá de la propia cuantización LayerFit.

## Capacidades

- Generación de SVG a partir de imágenes (image-to-SVG): convierte imágenes de entrada en gráficos vectoriales.
- Procesamiento de imágenes de alta resolución mediante preprocesamiento a 2048 píxeles.
- Generación de diagramas y formas vectoriales: validado en fixtures de formas simples, diagramas de texto, logotipos, insignias transparentes, gráficos de barras y diagramas de flujo.
- Filtrado de SVG restringido: el runner rechaza SVG mal formados o incompletos, así como scripts, manejadores de eventos y referencias externas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio adicional: no disponible más allá de la entrada de imagen.

## Casos de uso

- Vectorización de logotipos: el modelo convierte un logotipo rasterizado en SVG editable, adecuado para manuales de marca y materiales de impresión, gracias a su capacidad image-to-SVG validada con el logotipo de Baidu.
- Generación de diagramas de flujo: a partir de una captura o boceto de un diagrama de flujo, el modelo produce un SVG con formas y conectores, útil para documentación técnica y wikis.
- Creación de gráficos de barras vectoriales: permite transformar una imagen de gráfico en SVG escalable para informes y presentaciones, manteniendo la fidelidad de las formas.
- Conversión de diagramas de texto: ideal para pasar esquemas con texto a formato vectorial editable en herramientas de diseño.
- Generación de insignias y elementos gráficos con transparencia: útil para interfaces web y recursos de marketing que requieren fondos transparentes.
- Automatización local en Mac: al ejecutarse con MLX en Apple Silicon, permite integrar la vectorización en flujos de trabajo locales sin depender de servicios en la nube, con el runner proporcionado como punto de partida.
- Preprocesamiento de assets web: convertir imágenes a SVG para reducir peso y permitir escalado en páginas web, inspeccionando previamente la salida por seguridad.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Fixtures superados en la comprobación SVG restringida | 6/6 |
| Diferencia de píxel media absoluta frente a render BF16 | 0,39 % del rango de canal |
| Metodo de medición | Miniaturas Quick Look de 512 píxeles |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos anteriores miden la concordancia con la versión BF16, no la precisión frente a las imágenes de origen.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 2,45 GB de pesos safetensors, por lo que se requiere al menos esa cantidad de memoria unificada más el espacio de trabajo del runner.
- GPU recomendadas: hardware Apple Silicon (la librería MLX está diseñada para chips M1/M2/M3/M4 y posteriores).
- ¿Cabe en GPU de consumo? Sí, en equipos Apple Silicon con memoria unificada suficiente; no se especifica compatibilidad con GPU NVIDIA.
- Opciones de despliegue: MLX (mlx-vlm 0.7.11, mlx 0.32.4, transformers 5.20.0, Python 3.12); el autor indica que los comandos de chat genéricos no son la ruta probada y recomienda usar el runner incluido `unlimited_svg_mlx.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG-LayerFit-MLX-4bit | 3.336.106.240 | 4 bits (LM) | no disponible | MIT | Hugging Face (MLX) |
| Unlimited-SVG-LayerFit-MLX-5bit | no disponible | 5 bits (LM) | no disponible | MIT | Hugging Face (MLX), opción por defecto |
| Unlimited-SVG-MLX-8bit | no disponible | 8 bits uniforme | no disponible | MIT | Hugging Face (MLX), mayor precisión |

Las tres variantes son conversiones del mismo modelo base Baidu Unlimited-SVG, por lo que comparten arquitectura y licencia; difieren en el esquema de cuantización y en el equilibrio entre tamaño y fidelidad. No se dispone de datos de rendimiento comparativo entre ellas más allá de la diferencia de píxel frente a BF16 reportada para la variante de 4 bits.

## Limitaciones y advertencias

- Modelo comunitario: es una conversión no oficial de Baidu Unlimited-SVG; el autor no garantiza calidad ni seguridad general.
- Validación limitada: solo 6 fixtures y una comparación contra BF16, no contra las imágenes de origen; el conjunto es pequeño y no constituye una garantía de calidad.
- Seguridad del SVG: el filtro del runner es una comprobación conservadora, no un saneador general ni una garantía de seguridad; deben inspeccionarse los archivos generados antes de incrustarlos en páginas web.
- Cuantización parcial: solo el modelo de lenguaje está cuantizado a 4 bits, mientras que la visión permanece sin cuantizar, lo que puede afectar al equilibrio memoria/calidad.
- Idiomas: no se especifican los idiomas soportados.
- Contexto: no se documenta la longitud de contexto.
- Alucinación y sesgos: no hay información publicada sobre sesgos conocidos ni tasas de alucinación.
- Licencia MIT: permite uso comercial, pero deben revisarse los archivos LICENSE y NOTICE para la atribución correspondiente.
- Ruta de ejecución: los comandos de chat genéricos no están probados; debe usarse el runner incluido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Unlimited-SVG-LayerFit-MLX-4bit
- Modelo base Baidu Unlimited-SVG: https://huggingface.co/baidu/Unlimited-SVG/tree/b639846504cd82058351bd2db65da17c4a848b6c
- Variante LayerFit 5-bit: https://huggingface.co/netprojects/Unlimited-SVG-LayerFit-MLX-5bit
- Variante uniforme 8-bit: https://huggingface.co/netprojects/Unlimited-SVG-MLX-8bit
