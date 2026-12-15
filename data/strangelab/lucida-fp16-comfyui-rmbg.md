# strangelab/Lucida-FP16-ComfyUI-RMBG

## Resumen

Lucida-FP16-ComfyUI-RMBG es un empaquetado de los pesos del modelo de segmentación de imagen Lucida (desarrollado por egeorcun) en precisión FP16, preparado por el usuario strangelab para su uso directo en el nodo BiRefNet de la extensión ComfyUI-RMBG. El modelo resuelve la tarea de eliminación de fondo y generación de máscaras alfa (alpha matting), produciendo imágenes RGBA con canal de transparencia.

La relevancia de este paquete es puramente práctica: reduce el tamaño de descarga de los pesos de 884,9 MB a 444,5 MB (un 49,8 % menos) manteniendo una paridad de píxel exacta con el modelo original en las 18 imágenes de prueba realizadas sobre Apple silicon con Metal. No se trata de un modelo nuevo, sino de una cuantización a FP16 de los pesos en coma flotante del modelo base, conservando los buffers enteros intactos.

El modelo se distribuye como safetensors con código personalizado y licencia MIT, y está pensado exclusivamente para el flujo de trabajo de ComfyUI-RMBG; para otros entornos (RemoveBackground nativo o Transformers) el autor recomienda usar los pesos originales de Lucida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet (segmentación de imagen de alta resolución) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | FP16 (pesos en coma flotante a 16 bits; buffers enteros preservados) |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors (config.json + Lucida.safetensors) |

Datos adicionales del repositorio: tamaño del repo 0,4 GB, pipeline `image-segmentation`, librería `birefnet`, modelo base `egeorcun/lucida` (relación: quantized), 77 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo subyacente es Lucida, una variante de la arquitectura BiRefNet orientada a segmentación de imagen de alta resolución y matting alfa. BiRefNet emplea un diseño de codificador-decodificador bilateral con módulos de fusión de características de alta y baja resolución, pensado para preservar detalles finos en los bordes de la máscara. Este paquete concreto no aporta cambios arquitectónicos: es una conversión de los pesos de Lucida a FP16 para reducir el peso en disco y en memoria, manteniendo los buffers enteros sin cambios.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF o DPO (no aplica en un modelo de segmentación). Tampoco se detalla la innovación técnica específica de Lucida más allá de lo que aporta BiRefNet. El único dato de entrenamiento/validación proporcionado por el autor es el conjunto de prueba propio "Strange Lab test — ComfyUI-RMBG BiRefNet on Apple silicon Metal", compuesto por 18 imágenes que incluyen objetos transparentes y controles opacos.

## Capacidades

- Eliminación de fondo de imágenes con salida RGBA (canal alfa de transparencia).
- Generación de máscaras alfa (alpha matting) con preservación de detalles en bordes.
- Segmentación de imagen de alta resolución mediante la arquitectura BiRefNet.
- Manejo de objetos transparentes (incluidos en el conjunto de prueba del autor).
- Integración directa con el nodo BiRefNet (RMBG) de ComfyUI-RMBG, seleccionando "Lucida" como modelo.
- No dispone de capacidades de texto, código, razonamiento, tool calling, agentes ni multilingüismo: es un modelo exclusivamente de visión.
- No se documentan modos especiales como thinking, visión multimodal, audio ni video.

## Casos de uso

- Eliminación de fondo en flujos de ComfyUI: el modelo se carga en el nodo BiRefNet (RMBG) con la configuración de máscara por defecto y fondo Alpha, generando imágenes RGBA listas para composición posterior. Es adecuado porque el paquete está optimizado precisamente para ese nodo y reduce el peso de descarga casi a la mitad.
- Generación de máscaras alfa para composición de producto: en pipelines de fotografía de producto o e-commerce, se usa para separar el objeto del fondo y obtener una máscara de transparencia con bordes finos gracias al diseño bilateral de BiRefNet.
- Procesado por lotes en equipos con Apple silicon: el autor validó la paridad de píxel en Metal, por lo que es una opción fiable para flujos locales en Mac con memoria limitada, donde ahorrar 440 MB de pesos es relevante.
- Segmentación de objetos transparentes: el conjunto de prueba incluye objetos transparentes, lo que lo hace útil en escenarios donde otros modelos de recorte fallan (cristal, líquidos, plásticos transparentes).
- Integración en pipelines de edición de imagen dentro de ComfyUI: al ser un nodo nativo de la extensión, se puede encadenar con nodos de composición, inpainting o upscaling sin conversiones intermedias.
- Prototipado rápido de matting alfa: para desarrolladores que necesitan evaluar la calidad de Lucida sin descargar los pesos completos de 884,9 MB, este paquete ofrece la misma salida con menor huella de disco.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`) sobre el conjunto "Strange Lab test — ComfyUI-RMBG BiRefNet on Apple silicon Metal":

| Metrica | Valor |
|---|---|
| Descarga de pesos (MB) | 444,5 |
| Descarga de pesos de referencia (MB) | 884,9 |
| Reduccion de descarga | 49,8 % |
| Imagenes con salida RGBA identica al stock en todos los pixeles | 18 / 18 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de segmentación de imagen y no de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el peso del fichero safetensors es de 444,5 MB en FP16, por lo que la huella en memoria del modelo es del orden de medio gigabyte, a lo que hay que sumar la memoria de activaciones durante la inferencia (no cuantificada en la información proporcionada).
- GPU recomendadas: no se especifican. El autor validó el funcionamiento en Apple silicon con Metal; no hay datos de rendimiento en GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: el tamaño de pesos (444,5 MB) sugiere que cabe en cualquier GPU de consumo moderna, aunque no se aportan mediciones que lo confirmen.
- Opciones de despliegue: ComfyUI con la extensión 1038lab/ComfyUI-RMBG (nodo BiRefNet). Para otros entornos (RemoveBackground nativo o Transformers) el autor indica que se usen los pesos originales de Lucida, no este paquete.
- Latencia y throughput: no disponibles.

Instalación documentada por el autor (desde el directorio de ComfyUI, con la CLI de Hugging Face):

```sh
hf download 1038lab/BiRefNet birefnet.py BiRefNet_config.py --revision 4d000788a9698c7f8d67c8c6ce2b40c768f5b909 --local-dir models/RMBG/BiRefNet
hf download strangelab/Lucida-FP16-ComfyUI-RMBG config.json Lucida.safetensors --local-dir models/RMBG/BiRefNet
```

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lucida-FP16-ComfyUI-RMBG | no disponible (peso 444,5 MB) | no aplica (visión) | 18/18 RGBA idéntico al stock en prueba del autor | MIT | Hugging Face, 77 descargas |
| Lucida (egeorcun/lucida, stock) | no disponible (peso 884,9 MB) | no aplica (visión) | referencia del test anterior | no disponible en la información | Hugging Face |
| BiRefNet_HR (ZhengPeng7) | no disponible | no aplica (visión) | no disponible | no disponible en la información | Hugging Face |

La única comparación cuantitativa disponible es frente al Lucida stock: este paquete reduce el peso un 49,8 % con paridad de píxel total en las 18 imágenes probadas. No hay datos de comparación con otros modelos de segmentación (por ejemplo, RMBG, SAM u otros) en la información proporcionada.

## Limitaciones y advertencias

- El paquete está diseñado exclusivamente para el nodo BiRefNet de ComfyUI-RMBG; para RemoveBackground nativo o Transformers el autor recomienda usar los pesos originales de Lucida.
- La prueba de paridad (18/18 imágenes) es un conjunto propio del autor, no verificado (`verified: false`) y de tamaño reducido; no constituye una validación exhaustiva.
- No hay mediciones de latencia, throughput ni consumo de memoria en GPU NVIDIA o AMD; solo se validó en Apple silicon con Metal.
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento en dominios fuera de las imágenes de prueba.
- Riesgo de alucinación: no aplica en el sentido de texto, pero no se documenta la tasa de errores de segmentación en imágenes fuera de distribución.
- Restricciones de licencia: MIT, permite uso comercial y modificación, pero conviene revisar la licencia del modelo base egeorcun/lucida (no disponible en la información) por si impone condiciones adicionales.
- El repositorio tiene muy poca tracción (77 descargas, 0 likes) y fue creado/actualizado en diciembre de 2026; la comunidad de validación es mínima.
- Requiere instalar previamente la extensión 1038lab/ComfyUI-RMBG y sus ficheros Python de soporte (birefnet.py, BiRefNet_config.py) desde el repositorio del nodo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/Lucida-FP16-ComfyUI-RMBG
- Modelo base Lucida: https://huggingface.co/egeorcun/lucida
- Arquitectura BiRefNet: https://huggingface.co/ZhengPeng7/BiRefNet_HR
- Extensión ComfyUI-RMBG: https://github.com/1038lab/ComfyUI-RMBG
- Nodo ComfyUI-RMBG (sección Lucida): https://github.com/1038lab/ComfyUI-RMBG#lucida
- Benchmark y limitaciones del autor: https://huggingface.co/strangelab/Lucida-FP16-ComfyUI-RMBG/blob/8bdd4c2166f9ef2a01d9a7da8c14a77fdf2df00c/README.md
