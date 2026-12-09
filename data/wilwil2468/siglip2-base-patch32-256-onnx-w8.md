# wilwil2468/siglip2-base-patch32-256-ONNX-w8

## Resumen

SigLIP 2 Base/32 (256 px) ONNX w8 es una cuantización de solo pesos a 8 bits del export ONNX del modelo de visión-lenguaje SigLIP 2 de Google, en su variante base con parches de 32x32 y resolución de entrada de 256 píxeles. Lo publica el usuario wilwil2468 y está pensado para clasificación de imágenes zero-shot en dispositivos móviles y CPUs sin aceleración int8. El modelo base, google/siglip2-base-patch32-256, es un encoder dual imagen-texto de la familia SigLIP 2, sucesora de SigLIP, que empareja un vision transformer con un encoder de texto para calcular similitudes imagen-texto.

La contribución concreta de esta ficha no es arquitectónica sino de despliegue: los pesos de las operaciones MatMul se cuantizan simétricamente a 8 bits en bloques de 32, mientras que las activaciones se cuantizan por bloque en tiempo de ejecución mediante el operador MatMulNBits de ONNX Runtime. Según el autor, esto corrige la deriva de precisión del export int8 estándar en CPUs sin extensión i8mm, manteniendo una velocidad prácticamente idéntica.

Es relevante para quien necesite ejecutar clasificación de imágenes zero-shot en hardware modesto (por ejemplo, un Snapdragon 695) con una fidelidad de embeddings cercana al modelo fp32, sin depender de GPUs ni de frameworks de inferencia pesados. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer dual imagen-texto (vision transformer + encoder de texto), familia SigLIP 2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; el texto se procesa como etiquetas cortas) |
| Tipos de cuantizacion | Solo pesos int8 en bloques de 32 (simétrica) con activaciones int8 por bloque en runtime (MatMulNBits, accuracy_level 4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (export cuantizado w8) |

## Arquitectura y entrenamiento

El modelo base es SigLIP 2 en configuración base con parches de 32 y entrada de 256x256 píxeles. SigLIP 2 es una familia de modelos de alineación imagen-texto que sustituye la pérdida contrastiva con softmax por una pérdida sigmoide por pares, lo que permite entrenar con batches más grandes y mejora la calidad de los embeddings. La arquitectura es un encoder dual: un vision transformer que produce embeddings de imagen y un encoder de texto que produce embeddings de la consulta o etiquetas, comparados mediante similitud coseno para clasificación zero-shot.

Sobre el entrenamiento del modelo base no se aporta información en la documentación disponible (número de tokens, composición del dataset, uso de RLHF o DPO). La intervención de esta ficha es exclusivamente de cuantización: se parte de los ficheros fp32 de onnx-community/siglip2-base-patch32-256-ONNX y se aplica cuantización weight-only de 8 bits en bloques de 32 sobre las MatMul, con activaciones cuantizadas por bloque en tiempo de ejecución. No hay cambios en la arquitectura ni en los datos de entrenamiento.

## Capacidades

- Clasificación de imágenes zero-shot: asigna etiquetas de texto libre a una imagen sin entrenamiento específico, calculando similitud entre el embedding visual y los embeddings de las etiquetas.
- Búsqueda y recuperación imagen-texto: genera embeddings comparables para imágenes y descripciones textuales.
- Verificación imagen-texto: puntuación de compatibilidad entre una imagen y una frase.
- Inferencia en CPU y dispositivos móviles: el export ONNX con MatMulNBits está orientado a entornos sin GPU y sin instrucciones i8mm.
- No soporta tool calling ni function calling: es un modelo de embeddings, no un modelo generativo de instrucciones.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible; el encoder de texto del modelo base está entrenado principalmente en inglés, pero no se documenta en esta ficha.
- No dispone de modo thinking, visión generativa, audio ni generación de texto libre.

## Casos de uso

- Clasificación de fotos en aplicaciones móviles: el modelo puede etiquetar imágenes con categorías definidas en tiempo de ejecución (por ejemplo, "perro", "paisaje", "documento") sin reentrenamiento, y su tamaño y cuantización permiten ejecutarlo en un teléfono de gama media.
- Moderación de contenido visual en el dispositivo: comparar imágenes contra un conjunto de descripciones de contenido no permitido y filtrar localmente antes de subir a servidores, reduciendo latencia y coste de ancho de banda.
- Organización automática de galerías fotográficas: generar embeddings de imagen y agrupar o buscar por descripciones textuales ("playa al atardecer", "recibo") en aplicaciones de gestión de fotos.
- Búsqueda visual en catálogos de producto: indexar imágenes de un catálogo y permitir consultas en lenguaje natural, usando los embeddings normalizados del encoder de imagen y de texto.
- Etiquetado de datasets de visión: preetiquetar grandes colecciones de imágenes con categorías zero-shot para acelerar la anotación humana, aprovechando la fidelidad de embeddings reportada (coseno medio 0.999 frente a fp32).
- Control de calidad en líneas de producción: clasificar imágenes de cámara contra descripciones de defectos o estados, ejecutando el modelo en CPU industrial sin GPU dedicada.
- Filtrado previo en pipelines de visión: descartar imágenes irrelevantes antes de pasarlas a modelos más grandes, reduciendo el coste computacional global.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de fidelidad y latencia de la cuantización:

| Metrica | Valor reportado por el autor |
|---|---|
| Similitud coseno media de vectores visuales frente a fp32 (Snapdragon 695) | 0.999 (esta versión) frente a 0.75 (export int8 estándar) |
| Latencia por foto (Snapdragon 695) | 114 ms (esta versión) frente a 117 ms (export int8 estándar) |

No se aportan resultados de MMLU, HumanEval, GSM8K ni de benchmarks de clasificación de imágenes como ImageNet zero-shot.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; al ser un modelo base con cuantización int8 de solo pesos, la huella de memoria es sustancialmente menor que la del fp32, pero no se publica el tamaño exacto de los ficheros.
- GPU recomendadas: no requiere GPU; está diseñado para CPU y móvil. En GPU podría ejecutarse vía ONNX Runtime con proveedor CUDA, pero no es el objetivo del export.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con unos pocos GB de memoria, aunque el caso de uso declarado es CPU.
- Opciones de despliegue: ONNX Runtime (versión 1.32 citada por el autor), con el operador MatMulNBits; también puede cargarse desde bibliotecas que consuman ONNX, como Transformers.js u Optimum, aunque no se documenta explícitamente.
- Latencia y throughput estimados: 114 ms por foto en Snapdragon 695 según el autor; no se reportan cifras para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| wilwil2468/siglip2-base-patch32-256-ONNX-w8 | no disponible | 256x256 px | ONNX int8 weight-only | Apache 2.0 | Esta ficha; fidelidad 0.999 frente a fp32 en Snapdragon 695 |
| onnx-community/siglip2-base-patch32-256-ONNX | no disponible | 256x256 px | ONNX fp32 e int8 | Apache 2.0 | Export de referencia; su variante int8 deriva a 0.75 de coseno en CPU sin i8mm |
| google/siglip2-base-patch32-256 | no disponible | 256x256 px | safetensors (PyTorch) | Apache 2.0 | Modelo original de Google; requiere framework de deep learning |
| SigLIP (primera generación) | no disponible | variable | varios | Apache 2.0 | Familia anterior; SigLIP 2 mejora la alineación imagen-texto según Google |

## Limitaciones y advertencias

- Es un modelo de embeddings y clasificación, no un modelo generativo: no produce texto libre ni responde a instrucciones.
- La cuantización introduce una pérdida de precisión pequeña pero no nula (coseno medio 0.999 frente a fp32 en el hardware probado); en otras CPUs el comportamiento puede variar y no se documenta.
- El rendimiento reportado se limita a un único dispositivo (Snapdragon 695); no hay datos para otras plataformas.
- No se documentan sesgos del modelo base ni del proceso de cuantización; el modelo base puede heredar sesgos de sus datos de entrenamiento, no disponibles en esta ficha.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la clasificación zero-shot puede asignar etiquetas incorrectas con alta confianza si las descripciones son ambiguas.
- Limitaciones de idioma: no se documenta qué idiomas soporta el encoder de texto; el modelo base está orientado principalmente al inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del export ONNX de origen.
- Para producción: fijar la versión de ONNX Runtime (el autor cita 1.32) y validar la fidelidad de embeddings en el hardware objetivo antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wilwil2468/siglip2-base-patch32-256-ONNX-w8
- Modelo base: https://huggingface.co/google/siglip2-base-patch32-256
- Export ONNX de referencia: https://huggingface.co/onnx-community/siglip2-base-patch32-256-ONNX
