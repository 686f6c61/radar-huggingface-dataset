# ZeDakk23519/mangatone

## Resumen

MangaTone es un modelo de inpainting de screentones de manga desarrollado por el usuario ZeDakk23519 y publicado en Hugging Face bajo el identificador `ZeDakk23519/mangatone`. Se trata de una red ligera de 1,94 millones de parámetros (7,4 MB en formato `safetensors`) que, en una sola pasada, rellena regiones enmascaradas con tramas periódicas de semitonos (screentones) cuyo fase y densidad coinciden con los tonos que rodean la zona enmascarada.

El problema que resuelve es muy concreto dentro del flujo de edición de manga digital: los huecos de bocadillos de diálogo o las zonas con trazos de tinta sin terminar deben rellenarse con la trama correcta sin romper la continuidad visual de la página. MangaTone admite dos modos: un modo de una máscara (`mask_neg`) en el que infiere automáticamente el tono circundante, y un modo de dos máscaras (`mask_neg` y `mask_pos`) en el que se indica explícitamente una región donante cuyo tono se replica.

El modelo se publica como pipeline `image-to-image` con soporte para Python y CLI, utiliza PyTorch y pesos en `safetensors`, y está orientado a imágenes de entre 512×512 y 768×448 píxeles. No se ha publicado información sobre licencia, idiomas ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de inpainting de una sola pasada (tipo no especificado) |
| Parametros totales | 1.936.938 (aproximadamente 1,94 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de imagen) |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (74 MB según la model card; el Hub indica 0.0 GB en tamaño de repo, probablemente redondeo) |

## Arquitectura y entrenamiento

La model card describe MangaTone como un modelo de inpainting de una sola pasada con 1,94 millones de parámetros y pesos de 7,4 MB en `safetensors`. No se detalla la arquitectura interna ni el tipo de bloque (convolutional, UNet, transformer o híbrido), por lo que este dato no está disponible en la información proporcionada.

Tampoco se ha publicado información sobre los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). La model card menciona que los ejemplos incluidos son «100 % synthetic manga-style test scenes», lo que sugiere que el desarrollo se ha validado sobre escenas sintéticas, pero no se indica si el entrenamiento se realizó también sobre datos sintéticos. Como funcionalidad destacada, el modelo soporta Test-Time Augmentation (`tta=4`) durante la inferencia, y ofrece dos modos de operación: uno con máscara negativa (inferencia automática del tono circundante) y otro con máscara negativa más máscara positiva donante (replicación explícita de un tono).

## Capacidades

- Inpainting de screentones periódicos (semitonos / halftone) en regiones enmascaradas de imágenes de manga.
- Relleno de huecos de bocadillos de diálogo y de zonas con trazos de tinta sin terminar.
- Modo de una máscara: infiere automáticamente el tono circundante a la región enmascarada.
- Modo de dos máscaras: replica el tono de una región donante indicada mediante `mask_pos`.
- Generación de tramas con fase bloqueada (phase-locked) que coinciden con los tonos de alrededor.
- Soporte de Test-Time Augmentation (`tta=4`) para mejorar la coherencia de la salida.
- Inferencia en una sola pasada, con API Python (`MangaToneNet.from_pretrained`, `inpaint_screentone`) y CLI (`python -m mangatone.infer`).
- No se ha informado de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, visión general ni audio.
- No se ha informado de capacidades multilingües ni de modo de razonamiento extendido.

## Casos de uso

- **Relleno automático de bocadillos en páginas de manga**: se proporciona la imagen de la página y una máscara `mask_neg` sobre el hueco del bocadillo; el modelo rellena la región con la trama circundante, lo que acelera el flujo de trabajo de editores y dibujantes que deben limpiar o rehacer bocadillos.
- **Restauración de zonas con tinta sin terminar**: cuando una región contiene trazos de boceto en lugar de trama final, el inpainting con `mask_neg` sustituye esos trazos por el screentone correspondiente al tono de alrededor.
- **Edición con tono donante explícito**: si la página tiene dos tonos distintos y se quiere forzar el de una zona concreta, se indica esa región como `mask_pos` y el modelo replica su trama en la zona enmascarada (`mask_neg`).
- **Integración en pipelines de edición por lotes**: al ser un modelo de 1,94 M de parámetros y admitir inferencia por CLI, puede ejecutarse de forma automática sobre carpetas de páginas para procesar muchas imágenes con una GPU modesta.
- **Investigación en inpainting de texturas periódicas**: el modelo sirve como caso de estudio de generación de patrones periódicos con fase bloqueada frente a inpainting genérico, útil para experimentos comparativos.
- **Prototipado rápido de herramientas de edición de cómic**: la API Python (`MangaToneNet.from_pretrained` e `inpaint_screentone`) facilita integrar el modelo en un editor o plugin que permita al usuario dibujar la máscara y obtener el resultado al instante.
- **Generación de pares máscara-resultado para validación**: con scenes sintéticas de entre 512×512 y 768×448, se pueden producir pares de entrenamiento o evaluación para otros modelos de la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no se ha publicado una cifra concreta; con 1,94 M de parámetros y pesos de 7,4 MB en `safetensors`, el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer. La memoria real vendrá dominada por las imágenes de entrada (512×512 a 768×448) y el `tta=4`, no por los pesos.
- **GPU recomendadas**: no se han publicado recomendaciones; por tamaño, cualquier GPU con CUDA es suficiente, incluidas GPUs de gama de entrada. La model card usa `device="cuda"` en el ejemplo.
- **Compatibilidad con GPU consumer**: sí, cabe en cualquier GPU consumer moderna (RTX 40xx, RTX 30xx, incluso gamas inferiores) por el reducido tamaño de los pesos.
- **Opciones de despliegue**: el repositorio incluye inferencia directa con PyTorch (`MangaToneNet.from_pretrained`), una función `inpaint_screentone` y una interfaz de línea de comandos (`python -m mangatone.infer`). No se ha informado de soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje, no aplicables).
- **Latencia y throughput**: no se han publicado cifras. El modo `tta=4` multiplica por cuatro las pasadas de inferencia, por lo que la latencia será mayor que en modo `tta=1`.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. MangaTone es un modelo muy específico (inpainting de screentones de manga con 1,94 M de parámetros) y no se han identificado alternativas de la misma categoría en el material disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MangaTone (ZeDakk23519/mangatone) | 1,94 M | No aplica | Sin benchmarks publicados | No disponible | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Sesgos**: no se ha informado de sesgos conocidos; al tratarse de un modelo de inpainting de tramas, el riesgo principal sería la dependencia del estilo de trama presente en los datos de entrenamiento, no documentado.
- **Riesgo de alucinación**: el modelo genera patrones periódicos; puede producir tramas que no encajen exactamente con el estilo de la página si el tono circundante es ambiguo o si la región enmascarada es grande.
- **Limitaciones de resolución**: los ejemplos publicados trabajan entre 512×512 y 768×448; no se indica comportamiento fuera de ese rango.
- **Idioma**: no aplica (modelo de imagen); no se ha informado de soporte para texto o caracteres dentro de la imagen.
- **Restricciones de licencia**: la licencia no está disponible en el Hub ni en la model card, por lo que no se puede confirmar el uso comercial. Conviene contactar con el autor antes de integrarlo en producción.
- **Estado del repositorio**: el modelo se creó y actualizó el 2026-12-31, tiene 0 descargas y 0 likes; es un modelo muy reciente y sin validación comunitaria.
- **Tamaño del repo reportado**: el Hub indica 0.0 GB en el tamaño del repositorio, mientras que la model card declara 7,4 MB de `safetensors`; conviene verificar el peso real descargado.
- **Dependencias**: la inferencia requiere instalar `requirements.txt` del repositorio; no se detallan las versiones de PyTorch ni de otras librerías.
- **Producción**: al no haber benchmarks ni licencia, no se recomienda su uso en producción sin una evaluación propia sobre el estilo concreto de manga a procesar.

## Enlaces

- Hugging Face: https://huggingface.co/ZeDakk23519/mangatone
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
