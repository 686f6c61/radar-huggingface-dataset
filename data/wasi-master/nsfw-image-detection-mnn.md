# wasi-master/nsfw-image-detection-mnn

## Resumen

`wasi-master/nsfw-image-detection-mnn` es una conversión al formato MNN del clasificador de imágenes NSFW desarrollado originalmente por Falconsai (`Falconsai/nsfw_image_detection`). El modelo resultante es un clasificador binario de imágenes en dos clases (`normal` y `nsfw`) pensado para ejecutarse en entornos de inferencia ligeros, como aplicaciones móviles o de escritorio. Lo publica wasi-master, autor de la aplicación WM Keyboard, que lo utiliza para filtrar stickers generados por el usuario antes de mostrarlos.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de un avance técnico, sino de una reempaquetado con cuantización INT8 de un detector ya existente. Su interés práctico está en el tamaño reducido (un único archivo MNN de unos 87 MB), la licencia Apache-2.0 y la compatibilidad con el runtime MNN, lo que facilita el despliegue en dispositivos con recursos limitados sin depender de PyTorch.

La información disponible es escasa: el repositorio tiene 0 descargas y 0 likes, no se publican benchmarks propios y la model card se limita a describir el proceso de conversión y el contrato de entrada/salida. Todo lo relativo a arquitectura original, datos de entrenamiento y rendimiento debe atribuirse al modelo base de Falconsai, no a esta conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (heredada del modelo base Falconsai; detalles no disponibles en esta ficha) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes, entrada fija 224x224) |
| Tipos de cuantización | INT8 (pesos de 8 bits), formato MNN |
| Idiomas soportados | no disponible (modelo de visión, sin componente textual) |
| Licencia | Apache-2.0 (copyright Falconsai) |
| Formato de pesos | MNN (`nsfw-vit-falconsai.mnn`, 87.454.824 bytes) |

Detalles adicionales del contrato de inferencia:

| Elemento | Valor |
|---|---|
| Entrada | `image`, tensor RGB `[1, 3, 224, 224]` |
| Normalización | `(v / 255 - 0.5) / 0.5` |
| Salida | `probs`, tensor `[normal, nsfw]` con softmax aplicado |
| Revisión del modelo base | `96cb0d0342c7afb80cab76ecc58b265fa44da256` |
| Tamaño del repositorio | 0,1 GB |
| SHA-256 del archivo | `be15cad824b0161ee2f91074a4cabfaea42e034ba761b0ee50b093736e721a70` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `Falconsai/nsfw_image_detection`, un Vision Transformer (el nombre del archivo, `nsfw-vit-falconsai.mnn`, sugiere ViT) entrenado por Falconsai para clasificación binaria de imágenes. Esta conversión no reentrena ni modifica los pesos más allá de la cuantización: el autor indica que añadió una capa softmax, exportó el modelo a ONNX y lo convirtió a MNN con pesos de 8 bits. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste fino con RLHF o DPO, ya que la model card de esta conversión no lo detalla.

La innovación técnica aquí es puramente de despliegue: la cuantización INT8 reduce el peso del modelo a unos 87 MB y permite ejecutarlo con el runtime MNN, orientado a inferencia en CPU y dispositivos móviles. El autor afirma que, sobre las imágenes de prueba, las probabilidades coinciden con el original hasta cuatro decimales, lo que sugiere que la pérdida de precisión por cuantización es baja en ese conjunto, aunque no se aporta la metodología ni el tamaño de dicha prueba.

## Capacidades

- Clasificación binaria de imágenes en dos clases: `normal` y `nsfw`.
- Detección de contenido para adultos o no apto para todos los públicos en imágenes.
- Entrada de imagen RGB de tamaño fijo 224x224 con normalización estándar.
- Salida de probabilidades calibradas mediante softmax.
- Inferencia ligera mediante el runtime MNN, apta para CPU y dispositivos móviles.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades.

## Casos de uso

- Filtrado de stickers en aplicaciones de teclado: WM Keyboard lo usa para comprobar stickers generados por el usuario antes de mostrarlos, aprovechando el tamaño reducido del modelo y su ejecución local con MNN.
- Moderación en aplicaciones móviles: integrado en apps Android o iOS mediante el runtime MNN para bloquear imágenes subidas por el usuario sin enviar datos a un servidor, lo que reduce latencia y coste de infraestructura.
- Prefiltro en pipelines de moderación: como primera etapa barata que descarta imágenes claramente NSFW antes de pasar el resto a un clasificador más costoso o a revisión humana.
- Protección de menores en plataformas comunitarias: comprobación automática de avatares e imágenes de perfil en foros o apps de mensajería con recursos limitados.
- Moderación en dispositivos de borde: despliegue en Raspberry Pi, routers o cámaras IP con CPU modesta gracias a la cuantización INT8 y al bajo peso del archivo.
- Validación de contenido generado por IA: verificación de salidas de modelos de generación de imágenes antes de publicarlas, como hace WM Keyboard con sus stickers.
- Filtrado en herramientas de escritorio: integración en clientes de chat o gestores de imágenes que necesiten una comprobación rápida sin dependencias de PyTorch ni GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona que, sobre las imágenes de prueba del autor, las probabilidades coinciden con el modelo original hasta cuatro decimales, sin especificar el conjunto, el tamaño de la muestra ni las métricas empleadas.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo está pensado para ejecución en CPU mediante MNN. El archivo pesa unos 87 MB en INT8, por lo que la memoria RAM necesaria para cargarlo es del orden de 100-200 MB, dependiendo del runtime.
- GPU recomendadas: no se especifican; el modelo puede ejecutarse en CPU. En GPU, MNN soporta aceleración por OpenCL, Vulkan y Metal, pero no se documentan requisitos concretos.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada, dado su tamaño reducido.
- Opciones de despliegue: runtime MNN (biblioteca `mnn`), con posibles exportaciones a ONNX a partir del modelo base. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un clasificador de imágenes de este tipo.
- Latencia y throughput: no disponibles. Para un ViT de 224x224 cuantizado a INT8 en CPU, se espera una latencia del orden de decenas de milisegundos por imagen en hardware moderno, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| wasi-master/nsfw-image-detection-mnn | Clasificador binario NSFW (ViT, INT8) | no disponible | 224x224 RGB | Apache-2.0 | MNN | Hugging Face (0 descargas) |
| Falconsai/nsfw_image_detection | Clasificador binario NSFW (ViT) | no disponible | 224x224 RGB | Apache-2.0 | safetensors / PyTorch | Hugging Face (modelo base) |
| Clasificadores NSFW alternativos (p. ej. basados en CLIP o ResNet) | Clasificación de contenido | variable | variable | variable | PyTorch, ONNX | Hugging Face, GitHub |

La comparación directa con alternativas queda limitada por la falta de benchmarks publicados. Frente al modelo base de Falconsai, esta conversión ofrece menor tamaño y un runtime más ligero a cambio de una posible pérdida de precisión no cuantificada. No se dispone de datos para comparar con otros detectores NSFW populares.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede cometer errores y no debe usarse como única comprobación de seguridad.
- No se han publicado métricas de precisión, recall ni F1, ni sobre el modelo original ni sobre esta conversión cuantizada.
- La cuantización INT8 puede degradar ligeramente la precisión frente al modelo en punto flotante; el autor solo menciona coincidencia a cuatro decimales en un conjunto de prueba no especificado.
- Sesgos conocidos: no documentados. Al ser un clasificador de contenido, es probable que herede sesgos del dataset de entrenamiento de Falconsai, pero no se aporta información al respecto.
- Riesgo de falsos positivos y falsos negativos en imágenes ambiguas, artísticas o con desnudez parcial.
- Modelo marcado como `not-for-all-anchored` en los tags de Hugging Face, lo que refleja la naturaleza sensible del contenido que clasifica.
- No apto para usos fuera de la clasificación de imágenes: no genera texto, no razona y no soporta agentes.
- Licencia Apache-2.0 permite uso comercial, pero el copyright del modelo original es de Falconsai y conviene conservar la atribución.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de mantenimiento continuado.
- La fecha de creación indicada (2026-11-29) es futura respecto a la redacción habitual de fichas, lo que puede indicar un error de metadatos o una fecha programada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wasi-master/nsfw-image-detection-mnn
- Modelo base: https://huggingface.co/Falconsai/nsfw_image_detection
- Repositorio de WM Keyboard: https://github.com/wasi-master/wmkeyboard
- Runtime MNN: no se proporciona enlace en la información disponible.
