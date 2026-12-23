# progalski/VecShape-ConvRot-INT8

## Resumen

VecShape ConvRot INT8 es una conversión comunitaria de VecShape, un modelo de generación de geometría 3D a partir de una única imagen (pipeline `image-to-3d`). El modelo original lo desarrolla el equipo VecShape (DreamTechAI) y la conversión de pesos la firma el usuario progalski en Hugging Face. El repositorio contiene únicamente pesos y ficheros de configuración: un diffusion transformer (DiT) cuantizado a INT8 con layout ConvRot W8A8 y un decodificador VAE en precisión mixta FP16/FP32.

La relevancia de esta ficha es práctica: reduce el peso del checkpoint original a 4,96 GB en disco (3,77 GB el DiT y 1,19 GB el VAE), lo que facilita su despliegue en GPUs con menos VRAM que el modelo en precisión completa. No obstante, requiere un runtime que soporte el layout de pesos `convrot_w8a8` con group size 256 y sus escalas asociadas; no incluye el pipeline Python original, que debe obtenerse del checkpoint upstream. Para la condicional de imagen se necesita además DINOv2 Large, descargado por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) con decodificador VAE |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a malla 3D, no de texto) |
| Tipos de cuantizacion | INT8 ConvRot W8A8 (group size 256) en el DiT; FP16/FP32 mixto en el VAE |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (DiT: `dit/model.safetensors`; VAE: `vae_decoder/model.safetensors`) |

Otros datos del repositorio: pipeline `image-to-3d`, tamaño total 5,0 GB, creado y actualizado el 23 de diciembre de 2026, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El componente principal es un diffusion transformer (DiT) que genera geometría 3D condicionada por una imagen de entrada. En esta conversión, el DiT se almacena en formato INT8 ConvRot W8A8 con group size 256, mientras que algunos tensores se mantienen en FP16 y FP32. El decodificador VAE, que convierte las representaciones latentes en malla, está en precisión mixta FP16/FP32 (1,19 GB). La configuración incluida especifica 4.096 latentes, 50 pasos de muestreo y una escala de guía (guidance scale) de 5,0.

La condicional de imagen se obtiene con DINOv2 Large, que no está incluido en el repositorio y debe descargarse aparte, siguiendo las instrucciones del runtime para la ruta del encoder y el preprocesado de entrada. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; el modelo no es de lenguaje, por lo que esas técnicas no son directamente aplicables. La innovación técnica destacable de esta ficha es la propia cuantización ConvRot W8A8, que reduce el tamaño del DiT a 3,77 GB, a cambio de exigir un runtime compatible con ese layout de pesos.

## Capacidades

- Generación de geometría 3D (malla) a partir de una sola imagen RGB.
- Inferencia de superficies ocultas no visibles en la imagen de entrada, por lo que conviene revisar la malla resultante desde varios ángulos.
- Funciona mejor con un único objeto de silueta clara.
- Configuración de muestreo fija en la configuración incluida: 4.096 latentes, 50 pasos, guidance scale 5,0.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- Capacidades multilingües: no aplica / no disponible.
- No dispone de modo de razonamiento (etiquetas think), visión general, audio ni otras modalidades distintas de la imagen de entrada.

## Casos de uso

- Digitalización rápida de objetos físicos: fotografiar un objeto con fondo limpio y generar una malla 3D aproximada para prototipado, sustituyendo un escaneo con hardware dedicado cuando no se requiere precisión milimétrica.
- Generación de activos para videojuegos y escenas 3D: producir borradores de props a partir de concept art o fotos de referencia, que luego se retocan en Blender o Maya.
- E-commerce y catálogos: crear vistas 3D de productos a partir de una foto de catálogo para visores interactivos o configuradores web.
- Impresión 3D: obtener una malla inicial de un objeto para imprimir, revisando previamente la geometría inferida en las zonas ocultas.
- Realidad aumentada: generar modelos ligeros para superponer en aplicaciones AR a partir de una imagen de referencia del objeto.
- Prototipado en diseño industrial: convertir bocetos o fotos de maquetas en geometría 3D para iterar sobre la forma antes de pasar a CAD.
- Docencia y divulgación: ilustrar conceptos de modelado 3D y reconstrucción a partir de imagen única en entornos con GPU de gama media, aprovechando la reducción de peso de la versión INT8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; los pesos suman 4,96 GB en disco (3,77 GB DiT + 1,19 GB VAE), a lo que hay que añadir el encoder DINOv2 Large, buffers de trabajo y la resolución de extracción de malla. Como referencia orientativa, se necesitarán varios GB adicionales por encima del tamaño de los pesos.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño de los pesos, cabría esperar funcionamiento en GPUs consumer de gama alta (por ejemplo, RTX 4090 con 24 GB) y en GPUs de datacenter (A100, H100), pero no hay datos confirmados.
- Cabe en GPU consumer: probable en GPUs con 16-24 GB de VRAM, aunque no está confirmado en la documentación.
- Opciones de despliegue: requiere un runtime que soporte el layout `convrot_w8a8` con group size 256 y sus escalas. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de imagen a 3D). Para el pipeline Python original debe usarse el checkpoint upstream `wushuang98/VecShape`.
- Latencia y throughput estimados: no disponible. La configuración fija 50 pasos de muestreo, lo que condiciona el tiempo de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VecShape ConvRot INT8 (esta ficha) | Image-to-3D, DiT cuantizado INT8 | no disponible | no aplica | MIT | Hugging Face, 4,96 GB en disco |
| VecShape (upstream, `wushuang98/VecShape`) | Image-to-3D, DiT en precisión original | no disponible | no aplica | no disponible en esta ficha | Hugging Face, pipeline Python incluido |
| Otras alternativas image-to-3D | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el checkpoint upstream: esta conversión pesa 4,96 GB y no incluye pipeline Python, mientras que el upstream sí lo incluye y no requiere un runtime con soporte ConvRot. No se dispone de datos de rendimiento comparado entre ambos.

## Limitaciones y advertencias

- Compatibilidad de runtime: el DiT usa el layout `convrot_w8a8` con group size 256; sin un runtime que lo soporte, los pesos no son utilizables.
- El repositorio no incluye el pipeline Python de inferencia; hay que usar el checkpoint upstream para el flujo original.
- DINOv2 Large no está incluido y tiene su propia licencia, distinta de la MIT de este repositorio.
- Calidad geométrica: el modelo infiere superficies ocultas en la imagen de entrada, por lo que la malla puede contener geometría inventada; se recomienda revisar desde varios ángulos.
- Funciona mejor con un único objeto de silueta clara; escenas complejas o múltiples objetos pueden degradar el resultado.
- Riesgo de alucinación geométrica en partes no visibles del objeto.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: MIT permite uso comercial, pero deben conservarse los avisos de copyright y permiso al redistribuir, y se pide acreditar al proyecto VecShape original.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 23 de diciembre de 2026; es una conversión comunitaria sin validación externa publicada. Se incluyen hashes SHA-256 para verificar la integridad de los pesos antes de usarlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/progalski/VecShape-ConvRot-INT8
- Modelo base (upstream): https://huggingface.co/wushuang98/VecShape
- Repositorio GitHub del proyecto VecShape: https://github.com/DreamTechAI/VecShape
- Encoder de imagen DINOv2 Large: https://huggingface.co/facebook/dinov2-large
- Perfil del autor de la conversión: https://huggingface.co/progalski
