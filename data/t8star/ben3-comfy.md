# t8star/BEN3-Comfy

## Resumen

BEN3-Comfy es una conversión sin pérdida a `safetensors` del generador de máscaras de primer plano BEN3, publicado originalmente por PramaLLC. El modelo realiza segmentación de imágenes orientada a la eliminación de fondos (background removal): a partir de una imagen de entrada produce una máscara de primer plano que puede usarse para recortar el sujeto y preservar transparencia. El repositorio lo distribuye t8star como empaquetado específico para ComfyUI, con nodos propios para imagen y vídeo.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto de integración: los 371 tensores del checkpoint original se han verificado y convertido conservando `dtype` y valores, con un SHA-256 público para trazabilidad. Esto facilita su uso en flujos de trabajo de ComfyUI sin depender del formato `.pth` original, y permite procesar tanto imágenes fijas como vídeo con salida transparente.

El modelo base es BEN3 de PramaLLC, con licencia MIT, pipeline `image-segmentation` y un tamaño de repositorio de 0,5 GB. No se dispone de información pública sobre arquitectura interna, número de parámetros ni datos de entrenamiento en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de segmentación de imágenes; arquitectura interna no documentada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; el repositorio distribuye pesos en `safetensors` con los `dtype` originales preservados |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (conversión sin pérdida del checkpoint original `ben3.pth`) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna de BEN3 en la documentación disponible. Se trata de un modelo de segmentación de imágenes cuyo pipeline en Hugging Face es `image-segmentation` y cuya función declarada es la generación de máscaras de primer plano para eliminación de fondos. El repositorio de t8star no modifica el modelo: es una conversión de formato que preserva los 371 tensores del checkpoint original con sus `dtype` y valores, verificados contra el fichero `ben3.pth` de PramaLLC.

No hay datos disponibles sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de ajuste como RLHF o DPO (poco habituales en modelos de segmentación). Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. El valor técnico del artefacto está en la integración con ComfyUI mediante los nodos `Load BEN3 Model (T8)`, `Remove Background` y `Remove Video Background (BEN3 T8)`.

## Capacidades

- Segmentación de imágenes para generación de máscaras de primer plano (foreground mask).
- Eliminación de fondos en imágenes fijas mediante el nodo `Remove Background` de ComfyUI.
- Eliminación de fondos en vídeo mediante el nodo `Remove Video Background (BEN3 T8)`, con salida `VIDEO` conectable al nodo `Save Video` integrado.
- Exportación de vídeo con transparencia y audio original usando formato `webm` y códec `auto`.
- Integración nativa con ComfyUI a través del paquete `ben3-t8` (versión 2.0.0 o superior) disponible en ComfyUI Manager y en Comfy Registry.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Eliminación de fondos en catálogo de producto: procesar lotes de imágenes de e-commerce para obtener recortes con transparencia listos para fichas de producto, usando el nodo `Remove Background` dentro de un flujo de ComfyUI.
- Postproducción de vídeo con transparencia: aplicar `Remove Video Background (BEN3 T8)` sobre clips y exportar en `webm` con códec `auto` para conservar transparencia y audio, útil en overlays y composiciones.
- Creación de material para redes sociales: generar recortes de sujetos para stickers, miniaturas o composiciones sobre fondos personalizados en un pipeline de ComfyUI.
- Automatización de flujos de diseño gráfico: integrar la máscara de primer plano como paso previo a la composición con otros nodos de ComfyUI (por ejemplo, generación o edición de fondos).
- Preprocesado para modelos generativos: obtener máscaras de sujeto que alimenten pipelines de inpainting o composición, aprovechando la salida de segmentación como entrada de otros nodos.
- Procesado por lotes en local: al distribuirse como `safetensors` de 0,5 GB, puede cargarse en instalaciones locales de ComfyUI sin depender de servicios externos, facilitando el tratamiento de volúmenes moderados de imágenes o clips.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. El tamaño del repositorio es de 0,5 GB, lo que sugiere un modelo relativamente ligero, pero no se confirma el pico de VRAM en ejecución.
- GPU recomendadas: no disponible. Al tratarse de un modelo de segmentación de 0,5 GB, es plausible que funcione en GPU de consumo, pero no hay datos oficiales que lo confirmen.
- Cabe en GPU de consumo: no confirmado; no se especifican modelos concretos (RTX 4090, RTX 3060, etc.).
- Opciones de despliegue: ComfyUI (versión 0.46.0 o superior) con el paquete `ben3-t8` 2.0.0 o superior, instalable desde ComfyUI Manager o Comfy Registry. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa rigurosa con alternativas de segmentación o eliminación de fondos (parámetros, contexto, rendimiento, licencia y disponibilidad de los modelos comparables). Se indica, por tanto, "no disponible".

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo; al ser un modelo de visión, los sesgos potenciales dependerían del dataset de entrenamiento de BEN3, no detallado en la información disponible.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí puede haber errores de segmentación (máscaras incompletas o inclusiones de fondo) en escenas complejas; no hay métricas publicadas que cuantifiquen esta tasa de error.
- No hay información sobre límites de resolución de entrada, número de frames por clip de vídeo ni restricciones de contexto visual.
- La licencia del artefacto es MIT, pero el autor remite a los términos de terceros aplicables en la model card upstream de PramaLLC/BEN3; conviene revisar esa model card antes de un uso comercial.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica un artefacto reciente y poco validado por la comunidad.
- La conversión es sin pérdida según el autor (371 tensores verificados, SHA-256 publicado), pero no se documenta un proceso de validación funcional independiente más allá de la verificación de tensores.
- Dependencia de ComfyUI 0.46.0 o superior y del paquete `ben3-t8` 2.0.0 o superior; versiones anteriores pueden no ser compatibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/t8star/BEN3-Comfy
- Modelo base BEN3 (PramaLLC): https://huggingface.co/PramaLLC/BEN3
- Checkpoint original `ben3.pth`: https://huggingface.co/PramaLLC/BEN3/blob/7b3e49e2b12e5ea3fc18ca52a410dc9fe3e9f538/ben3.pth
- Comfy Registry (nodo `ben3-t8`): https://registry.comfy.org/publishers/t8star/nodes/ben3-t8
- GitHub y workflows: https://github.com/T8mars/Comfyui-BEN3-T8
- Bilibili del autor: https://space.bilibili.com/385085361
- YouTube del autor: https://www.youtube.com/@T8star-Aix/
- Civitai del autor: https://civitai.com/user/T8star
