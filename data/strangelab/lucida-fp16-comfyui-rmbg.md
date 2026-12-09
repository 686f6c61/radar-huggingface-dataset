# strangelab/Lucida-FP16-ComfyUI-RMBG

## Resumen

Lucida-FP16-ComfyUI-RMBG es un paquete de pesos cuantizados a FP16 del modelo de segmentación Lucida (egeorcun/lucida), publicado por el usuario strangelab con el objetivo específico de integrarse en el nodo BiRefNet (RMBG) de la extensión ComfyUI-RMBG. No se trata de un modelo entrenado desde cero, sino de una redistribución optimizada en tamaño del checkpoint original, orientada a la eliminación de fondos y la generación de máscaras alfa en flujos de trabajo de ComfyUI.

El paquete reduce el peso del archivo de 884,9 MB a 444,5 MB (un 49,8% menos) almacenando los pesos en coma flotante a precisión FP16 y preservando los buffers enteros. Según la model card, reproduce cada píxel RGBA del Lucida original en las 18 imágenes de prueba, incluyendo objetos transparentes y controles opacos. Está pensado para ejecutarse en el nodo BiRefNet de ComfyUI-RMBG, que ya opera Lucida en FP16 internamente.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue para una arquitectura BiRefNet concreta, con licencia MIT y un pipeline de segmentación de imágenes. No aporta capacidades nuevas respecto al modelo base, sino una distribución más ligera y verificada para un caso de uso muy específico dentro del ecosistema ComfyUI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BiRefNet (modelo base: egeorcun/lucida) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión/segmentación) |
| Tipos de cuantización | FP16 (pesos en coma flotante a media precisión; buffers enteros preservados) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (Lucida.safetensors) + config.json |
| Tamaño del repositorio | 0,4 GB (archivo de pesos: 444,5 MB) |
| Pipeline | image-segmentation |
| Librería | birefnet |
| Modelo base | egeorcun/lucida (relación: quantized) |

## Arquitectura y entrenamiento

El modelo subyacente es Lucida, un modelo de segmentación de imágenes basado en la arquitectura BiRefNet, especializado en eliminación de fondos y matting alfa (generación de máscaras con transparencia). BiRefNet es una arquitectura de segmentación de alta resolución diseñada para producir máscaras de alta calidad en bordes finos y objetos con transparencia, como pelo, cristal o tejidos.

Este repositorio concreto no entrena ni ajusta el modelo: es una conversión de precisión. El autor indica que el nodo ComfyUI-RMBG ya ejecuta Lucida en FP16, por lo que este paquete simplemente almacena los pesos a esa precisión para reducir el tamaño de descarga, manteniendo los buffers enteros intactos. No se proporcionan datos sobre el número de tokens, composición del dataset, ni procesos de RLHF/DPO del modelo base en la información disponible. La model card menciona un benchmark de paridad de píxeles realizado en Apple silicon (Metal) comparando la salida RGBA con el Lucida original en 18 imágenes.

## Capacidades

- Eliminación de fondos de imágenes con generación de máscara alfa.
- Matting alfa de alta calidad, incluyendo objetos transparentes (cristal, etc.).
- Producción de salida RGBA con canal alfa para composición.
- Segmentación de imágenes de alta resolución (arquitectura BiRefNet).
- Integración directa en el nodo BiRefNet (RMBG) de ComfyUI-RMBG.
- Ejecución en FP16 con paridad de píxeles verificada frente al modelo original.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión, no de lenguaje).
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la segmentación.

## Casos de uso

- Eliminación de fondos en lote dentro de ComfyUI: el paquete se instala en el nodo BiRefNet (RMBG) y permite procesar imágenes con ajustes de máscara por defecto y fondo alfa, reduciendo el peso de descarga a la mitad.
- Preparación de assets para diseño gráfico: generar máscaras alfa de productos, retratos o recortes para composición posterior en herramientas de diseño, aprovechando la salida RGBA.
- Extracción de objetos transparentes: el modelo reproduce la salida del Lucida original en objetos con transparencia, útil para cristal, botellas o materiales translúcidos en catálogos de producto.
- Pipelines de e-commerce: automatizar el recorte de fondos de imágenes de producto antes de publicarlas, con un modelo MIT y un tamaño de archivo que facilita su distribución en entornos de producción.
- Integración en flujos de trabajo de generación de imágenes: usar la máscara alfa como entrada para composición o inpainting en ComfyUI, encadenando el nodo RMBG con otros nodos del grafo.
- Despliegue en equipos con almacenamiento limitado: al ocupar 444,5 MB frente a 884,9 MB, es adecuado para entornos con restricciones de disco o para distribuir el modelo junto con una extensión de ComfyUI.
- Pruebas de paridad y validación: útil como referencia para verificar que una conversión FP16 reproduce la salida del modelo original en un conjunto de imágenes de control.

## Benchmarks y rendimiento

La model card reporta un benchmark de paridad de píxeles, no de métricas de segmentación estándar (IoU, F1, etc.). Los datos disponibles son:

| Prueba | Resultado |
|---|---|
| Imágenes de prueba | 18 (incluye objetos transparentes y controles opacos) |
| Paridad RGBA con Lucida original | Reproducción de todos los píxeles RGBA en las 18 imágenes |
| Tamaño del archivo | 444,5 MB frente a 884,9 MB (49,8% menor) |
| Entorno de prueba | Apple silicon (Metal) |

No se han publicado resultados de benchmarks de segmentación (mIoU, S-measure, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño de pesos (444,5 MB en FP16) sugiere un consumo moderado, apto para GPUs de consumo, aunque no se confirma en la model card.
- GPU recomendadas: no disponible. La única prueba documentada se realizó en Apple silicon con Metal.
- Compatibilidad con GPU de consumo: probable dado el tamaño del checkpoint, pero no confirmado en la información disponible.
- Opciones de despliegue: nodo BiRefNet (RMBG) de ComfyUI-RMBG; el autor indica que para flujos nativos de RemoveBackground o Transformers deben usarse los pesos separados documentados por el autor del modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Lucida-FP16-ComfyUI-RMBG | no disponible | no aplica | MIT | Hugging Face (33 descargas) | Conversión FP16 para ComfyUI-RMBG |
| egeorcun/lucida (original) | no disponible | no aplica | no disponible en la información | Hugging Face | Modelo base sin cuantizar; archivo de 884,9 MB |
| BiRefNet_HR (ZhengPeng7) | no disponible | no aplica | no disponible en la información | Hugging Face | Arquitectura BiRefNet de referencia citada por el autor |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de despliegue, no un modelo nuevo: sus capacidades son las del Lucida original, sin mejoras funcionales.
- Dirigido exclusivamente al nodo BiRefNet (RMBG) de ComfyUI-RMBG; no está pensado para flujos nativos de RemoveBackground o Transformers, que requieren los pesos separados del autor.
- La paridad de píxeles se verificó en 18 imágenes y en Apple silicon (Metal); no hay garantía documentada de comportamiento idéntico en otras plataformas o GPUs.
- No se han publicado métricas de calidad de segmentación (IoU, S-measure) en la información disponible, solo paridad frente al original.
- Riesgo de sesgos y alucinaciones: no documentado en la información disponible; al ser un modelo de segmentación, el riesgo se traduce en máscaras incorrectas en casos límite (bordes finos, transparencias complejas).
- Restricciones de licencia: MIT, lo que permite uso comercial, pero conviene verificar la licencia del modelo base egeorcun/lucida, no confirmada en la información disponible.
- El repositorio tiene un número muy bajo de descargas (33) y cero likes, lo que limita la validación comunitaria.
- Para producción, se recomienda validar la salida en el hardware objetivo antes de sustituir el archivo original.

## Enlaces

- [Hugging Face: strangelab/Lucida-FP16-ComfyUI-RMBG](https://huggingface.co/strangelab/Lucida-FP16-ComfyUI-RMBG)
- [Modelo base: egeorcun/lucida](https://huggingface.co/egeorcun/lucida)
- [Arquitectura BiRefNet: ZhengPeng7/BiRefNet_HR](https://huggingface.co/ZhengPeng7/BiRefNet_HR)
- [Nodo ComfyUI-RMBG (1038lab)](https://github.com/1038lab/ComfyUI-RMBG)
- [Sección Lucida del nodo ComfyUI-RMBG](https://github.com/1038lab/ComfyUI-RMBG#lucida)
- [Benchmark de paridad (benchmark.json)](https://huggingface.co/strangelab/Lucida-FP16-ComfyUI-RMBG/blob/main/benchmark.json)
