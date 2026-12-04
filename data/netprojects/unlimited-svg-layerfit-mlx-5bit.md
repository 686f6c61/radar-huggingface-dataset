# netprojects/Unlimited-SVG-LayerFit-MLX-5bit

## Resumen

Unlimited-SVG-LayerFit-MLX-5bit es una conversión cuantizada a 5 bits del modelo baidu/Unlimited-SVG, realizada por netprojects para su ejecución en Apple Silicon mediante la librería MLX. El modelo original de Baidu resuelve la tarea de conversión de imágenes a SVG (image-to-SVG), generando gráficos vectoriales editables a partir de una imagen de entrada, una tarea especialmente útil para ingeniería inversa de diagramas, logotipos y gráficos. Esta versión concreta empaqueta 2,82 GB de pesos en safetensors y cuantiza únicamente el modelo de lenguaje, dejando los componentes de visión sin cuantizar.

La relevancia de esta ficha radica en que es la opción recomendada por el autor frente a sus variantes LayerFit 4-bit (más compacta) y 8-bit uniforme (mayor precisión). Está pensada para desarrolladores que trabajan en Mac con chip Apple Silicon y quieren ejecutar localmente un pipeline de imagen a SVG sin depender de servicios en la nube. El modelo cuenta con 3.336.106.240 parámetros totales y se distribuye bajo licencia MIT.

La arquitectura subyacente combina componentes de visión y de lenguaje (pipeline image-text-to-text), con un runner específico que implementa preprocesado a 2048 píxeles y atención de imagen con memoria acotada. No se dispone de información pública sobre la longitud de contexto, los idiomas soportados ni los detalles de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language (pipeline image-text-to-text); componentes de visión y de lenguaje, con solo el LLM cuantizado |
| Parametros totales | 3.336.106.240 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits (LayerFit); existen variantes 4-bit y 8-bit uniforme del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX); 2,82 GB de pesos en un repo de 2,8 GB |

## Arquitectura y entrenamiento

El modelo es una conversión del base baidu/Unlimited-SVG, un modelo multimodal de tipo image-text-to-text orientado a la generación de SVG a partir de imágenes. La conversión de netprojects mantiene los componentes de visión en precisión completa (sin cuantizar) y aplica cuantización LayerFit de 5 bits únicamente al modelo de lenguaje, lo que reduce el peso manteniendo la fidelidad en la parte visual. El runner incluido implementa un preprocesado de imágenes a 2048 píxeles y una atención de imagen con memoria acotada, lo que permite procesar imágenes de alta resolución en hardware Apple Silicon.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original empleó RLHF o DPO. El autor de la conversión reporta una validación sobre 6 fixtures (formas simples, diagrama de texto, logo de Baidu, insignia transparente, gráfico de barras y diagrama de flujo), con una diferencia absoluta media de píxel del 0,17% del rango de canal respecto a una renderización BF16 en MLX, medida con miniaturas Quick Look de 512 píxeles. Esta métrica mide la concordancia con BF16, no la precisión frente a las imágenes de origen.

## Capacidades

- Conversión de imagen a SVG: genera gráficos vectoriales editables a partir de una imagen de entrada.
- Generación de SVG para formas simples, diagramas de texto, logotipos, insignias transparentes, gráficos de barras y diagramas de flujo (según los fixtures validados).
- Salida restringida a un perfil vectorial limitado: el runner rechaza SVG malformados o incompletos, así como contenido fuera de ese perfil (scripts, manejadores de eventos y referencias externas).
- Procesamiento de imágenes de alta resolución mediante preprocesado a 2048 píxeles y atención de imagen con memoria acotada.
- Ejecución local en Apple Silicon mediante MLX, sin necesidad de `trust_remote_code=True`.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos especiales (thinking, audio, etc.).

## Casos de uso

- Vectorización de logotipos y marcas: a partir de una imagen raster de un logotipo, el modelo genera un SVG editable que puede ajustarse en herramientas de diseño vectorial; es adecuado porque el pipeline está entrenado específicamente para image-to-SVG y valida el resultado contra un perfil vectorial restringido.
- Reconstrucción de diagramas de flujo y organigramas: útil para convertir capturas de diagramas en SVG editables que luego se integran en documentación técnica o wikis, aprovechando el preprocesado a 2048 píxeles para preservar detalles de texto y conectores.
- Extracción de gráficos de barras y visualizaciones de datos: permite transformar una imagen de un gráfico en un SVG vectorial que puede reestilizarse o incrustarse en informes, gracias a la validación sobre fixtures de gráficos de barras.
- Digitalización de diagramas de texto: conversión de esquemas con texto en SVG con texto seleccionable, útil para accesibilidad y para reutilizar contenido en presentaciones.
- Generación de insignias y elementos gráficos transparentes: el modelo maneja insignias con transparencia, lo que facilita su uso en interfaces web y materiales promocionales.
- Prototipado local en Mac para equipos de diseño: al ejecutarse en Apple Silicon con MLX, permite iterar sobre conversiones de imagen a SVG sin enviar material a servicios externos, lo que resulta relevante para contenido sensible o propietario.
- Preflight de seguridad en pipelines de contenido web: el runner rechaza scripts, manejadores de eventos y referencias externas antes de publicar un SVG, lo que sirve como primera barrera (no como garantía de seguridad) en flujos de publicación automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta únicamente una validación interna:

| Metrica | Resultado |
|---|---|
| Fixtures que pasan la comprobacion SVG restringida | 6/6 (formas simples, diagrama de texto, logo de Baidu, insignia transparente, grafico de barras, diagrama de flujo) |
| Diferencia absoluta media de pixel vs. render BF16 MLX | 0,17% del rango de canal (miniaturas Quick Look de 512 px) |
| Alcance de la metrica | Concordancia con BF16, no precision frente a las imagenes de origen |

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el repo ocupa 2,8 GB y los pesos safetensors 2,82 GB; en Apple Silicon se necesita memoria unificada suficiente para cargar los pesos más el overhead del runner (preprocesado a 2048 px y atención de imagen con memoria acotada). No se dispone de una cifra oficial de memoria mínima.
- GPU recomendadas: hardware Apple Silicon (la librería es MLX); no se indica compatibilidad con GPU NVIDIA o AMD.
- ¿Cabe en GPU de consumo? El formato MLX está orientado a Apple Silicon; no se dispone de información sobre su uso en GPU de consumo NVIDIA.
- Opciones de despliegue: MLX con `mlx-vlm==0.7.11`, `mlx==0.32.4` y `transformers==5.20.0` (Python 3.12), probado por el autor. El comando de chat genérico no es la ruta validada; se debe usar el runner incluido (`unlimited_svg_mlx.py`). No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG-LayerFit-MLX-5bit (este) | 3.336.106.240 | no disponible | 5 bits (LayerFit) | MIT | Hugging Face, MLX |
| netprojects/Unlimited-SVG-LayerFit-MLX-4bit | no disponible | no disponible | 4 bits (LayerFit) | MIT | Hugging Face, MLX |
| netprojects/Unlimited-SVG-MLX-8bit | no disponible | no disponible | 8 bits uniforme | MIT | Hugging Face, MLX |
| baidu/Unlimited-SVG (base) | no disponible | no disponible | sin cuantizar | no disponible en la informacion | Hugging Face |

Las tres variantes de netprojects derivan del mismo modelo base y se diferencian en el esquema de cuantización: 5 bits como opción recomendada, 4 bits como opción compacta y 8 bits uniforme como opción de mayor precisión.

## Limitaciones y advertencias

- La validación se realizó sobre solo 6 fixtures, un conjunto pequeño que no constituye una garantía general de calidad ni de seguridad.
- La métrica de 0,17% mide concordancia con una renderización BF16, no precisión frente a las imágenes de origen; no debe interpretarse como exactitud de la vectorización.
- El runner realiza un preflight conservador, no un saneador SVG general ni una garantía de seguridad; se deben inspeccionar los archivos generados antes de incrustarlos en páginas web.
- El perfil vectorial está restringido: se rechazan scripts, manejadores de eventos y referencias externas, lo que puede limitar SVG que requieran esas características.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- El despliegue validado es específico de Apple Silicon con MLX y versiones concretas de dependencias; el comando de chat genérico no es la ruta probada.
- Aunque la licencia es MIT, se debe revisar `LICENSE` y `NOTICE` para la atribución correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Unlimited-SVG-LayerFit-MLX-5bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG/tree/b639846504cd82058351bd2db65da17c4a848b6c
- Variante LayerFit 4-bit: https://huggingface.co/netprojects/Unlimited-SVG-LayerFit-MLX-4bit
- Variante 8-bit uniforme: https://huggingface.co/netprojects/Unlimited-SVG-MLX-8bit
