# radomski-dev/critterboard-northern-hemisphere

## Resumen

Critterboard Northern Hemisphere es un clasificador de imágenes basado en Vision Transformer (ViT-S/16) desarrollado por radomski-dev para la aplicación Critterboard, un juego de colección de insectos de código abierto que funciona sin conexión en dispositivos móviles. El modelo identifica 1.949 especies animales (principalmente insectos, arácnidos, babosas y caracoles) y 14 grupos taxonómicos, todos ellos presentes en Europa y Norteamérica, además de una clase "No animal".

Con 22,4 millones de parámetros y una entrada de 256×256 píxeles, el modelo está diseñado para ejecutarse en el propio dispositivo mediante ExecuTorch con pesos int8 dinámicos (24 MB), lo que permite la clasificación de fauna sin conexión a la red. Se entrenó y evaluó con 487.220 fotografías de iNaturalist, todas ellas con licencias CC0 o CC BY 4.0.

Es relevante porque demuestra un flujo completo de clasificación de biodiversidad en el borde (edge), incluyendo un prior geográfico opcional (Europa frente a Norteamérica) que aporta unos 3 puntos de precisión, y porque publica métricas honestas sobre el rendimiento en fotografías reales de móvil frente a fotografías limpias de iNaturalist.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-S/16), parche de 16×16, entrada 256×256 |
| Parametros totales | 22.444.844 (22,4 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen 256×256) |
| Tipos de cuantizacion | int8 dinámico (exportación ExecuTorch/XNNPACK); pesos completos en safetensors |
| Idiomas soportados | No aplica (clasificación de imágenes; etiquetas en latín) |
| Licencia | Apache 2.0 (con atribución obligatoria según NOTICE y ATTRIBUTION.md) |
| Formato de pesos | safetensors (timm) y .pte (ExecuTorch) |

## Arquitectura y entrenamiento

El modelo parte de `timm/vit_small_patch16_224.augreg_in21k_ft_in1k` (ViT-S/16 de Google con AugReg, preentrenado en ImageNet-21k y ajustado en ImageNet-1k). Sobre esa base se realizó un ajuste fino con 409.967 fotografías de iNaturalist a 256 píxeles durante dos épocas adicionales, partiendo del modelo previo `critterboard-european-insects` (1.004 especies, solo Europa). La mitad de las fotografías se pegaron en tamaño reducido sobre fondos de plantas CC0 y algunas se degradaron con desenfoque, ruido y compresión JPEG para simular condiciones de cámara de móvil.

El conjunto de datos completo comprende 487.220 fotografías de iNaturalist para entrenamiento y pruebas, todas con licencia CC0 o CC BY 4.0. El modelo produce 1.963 salidas en su variante europea empaquetada (1.949 especies + 14 grupos, sin la clase "No animal") y logits en bruto en la variante completa. Incluye archivos auxiliares (`labels.csv`, `species.csv`, `regions.csv`, `eval.json`) que permiten aplicar un prior geográfico por continente y auditar los resultados.

## Capacidades

- Clasificación de imágenes de fauna: identifica 1.949 especies y 14 grupos taxonómicos (pulgones, trips, etc.) con nombres en latín, más la clase "No animal".
- Clasificación en dispositivo: exportación a ExecuTorch con XNNPACK e int8 dinámico (24 MB) para iOS y Android sin conexión.
- Prior geográfico opcional: `regions.csv` permite penalizar clases nunca registradas en Europa o Norteamérica (factor 0,05) y mejora la precisión en unos 3 puntos.
- Salida con probabilidades: logits en bruto o probabilidades tras softmax, con top-k configurable.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No incluye modo de pensamiento ni capacidades de visión general fuera de la clasificación taxonómica entrenada.

## Casos de uso

- Aplicación móvil de identificación de insectos sin conexión: el archivo `.pte` de 24 MB se ejecuta en el dispositivo con ExecuTorch y clasifica una foto recortada del animal en tiempo real, sin enviar imágenes a un servidor.
- Juegos educativos de colección de fauna: Critterboard lo usa para reconocer insectos y asignar especies al inventario del usuario; la clase "No animal" evita falsos positivos en fotos de plantas.
- Ciencia ciudadana y inventarios locales: permite a voluntarios obtener una identificación preliminar de avistamientos en campo antes de validarlos en plataformas como iNaturalist, con la advertencia de revisar identificaciones dudosas.
- Filtrado previo en pipelines de biodiversidad: como clasificador rápido y ligero, puede descartar imágenes sin fauna o preetiquetar grandes lotes de fotos de trampas de cámara antes de un modelo más costoso.
- Educación y divulgación entomológica: aplicación de aula o taller que muestra la especie probable y su grupo taxonómico a partir de una foto tomada por el estudiante.
- Control de plagas doméstico o agrícola a pequeña escala: identificación orientativa de pulgones, trips, avispas o hormigas en cultivos y jardines, siempre como primera aproximación y no para decisiones de seguridad.
- Integración en dispositivos de bajo consumo: modelos de 22 M de parámetros y 24 MB en int8 permiten inferencia en Raspberry Pi o móviles de gama media para monitorización de biodiversidad en campo.

## Benchmarks y rendimiento

Resultados publicados en `eval.json` y en la model card, sobre fotografías limpias de iNaturalist no vistas en entrenamiento:

| Conjunto de prueba | Fotos | Top-1 | Top-3 |
|---|---|---|---|
| Especies de Europa, con localización | 19.410 | 81,2 % | 91,8 % |
| Especies de Norteamérica, con localización | 29.794 | 76,6 % | 89,4 % |
| Todos los animales, sin localización | 43.037 | 75,5 % | 88,6 % |
| Grupos, sin localización | 355 | 56,3 % | 77,2 % |

Resultados en fotografías simuladas de móvil (especies europeas, 300 por caso; fotos de prueba pegadas sobre fondos de plantas):

| Escenario | Top-1 | Top-3 |
|---|---|---|
| Animal grande, recortado alrededor | 82,3 % | 90,0 % |
| Animal grande, posición desconocida | 75,7 % | 88,0 % |
| Animal pequeño, recortado alrededor | 43,0 % | 55,7 % |
| Animal pequeño, posición desconocida | 34,3 % | 45,7 % |

Calibración de la confianza (sin localización): con una puntuación de 70 % o superior, el acierto es del 98,0 %; con 90 % o superior, la tasa de falsos positivos sobre animales de clases no cubiertas baja al 0,7 % y sobre fotos de plantas al 0,3 %.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en pesos completos (22,4 M de parámetros en fp32, unos 90 MB), y alrededor de 30–50 MB en la variante int8 dinámica para ExecuTorch.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, GPU integrada o NPU de móvil. Para lotes grandes en servidor, cualquier GPU consumer (RTX 3060 o superior) es más que suficiente.
- Cabe en cualquier GPU consumer, e incluso en Raspberry Pi o móviles de gama media gracias al formato `.pte` de 24 MB.
- Opciones de despliegue: timm/PyTorch en servidor, ExecuTorch con XNNPACK en iOS y Android; al ser un ViT-S/16 estándar, también es convertible a ONNX o TorchScript para TensorRT, ONNX Runtime, etc.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera inferencia de milisegundos en móviles y decenas de imágenes por segundo en CPU de servidor, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Clases | Licencia | Despliegue en dispositivo |
|---|---|---|---|---|
| Critterboard Northern Hemisphere | 22,4 M (ViT-S/16) | 1.949 especies + 14 grupos | Apache 2.0 | Sí (ExecuTorch int8, 24 MB) |
| critterboard-european-insects | No disponible | 1.004 especies (solo Europa) | Apache 2.0 (según repo) | No disponible |
| ViT-S/16 ImageNet-1k (`augreg_in21k_ft_in1k`) | 22,4 M | 1.000 clases genéricas de ImageNet | Apache 2.0 | Sí (formato estándar timm) |
| BioCLIP / modelos de biodiversidad de imagen | No disponible en la información | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento frente a otros clasificadores específicos de fauna en la información proporcionada.

## Limitaciones y advertencias

- Nombra animales de clases no cubiertas: la clase "No animal" solo cubre fotos sin fauna; una especie fuera de la lista suele recibir el nombre de un pariente cercano. Tratar puntuaciones inferiores al 80 % como "no seguro".
- Confusión entre especies parecidas: pulgones pequeños, caballitos del diablo del género *Ischnura*, abejorros, avispas *Vespula* y hormigas *Lasius*.
- Grupos taxonómicos débiles: el grupo de los pulgones nunca fue la primera opción en 20 fotos de prueba; conviene sumar las clases relacionadas si se necesita el grupo.
- Cobertura geográfica limitada a Europa y Norteamérica; no se esperan respuestas útiles en otras regiones.
- No usar para decisiones de seguridad (peligrosidad de una picadura o necesidad de tratamiento médico).
- Una identificación no es un registro verificado: revisar antes de añadir a bases de datos de biodiversidad.
- El modelo requiere recortar la imagen alrededor del animal; en fotos completas de móvil con insectos pequeños el rendimiento cae al 34–43 % de top-1.
- Las métricas de fotos simuladas proceden del mismo generador usado en entrenamiento, por lo que son optimistas; no hay evaluación con fotos reales de móvil etiquetadas.
- Licencia Apache 2.0 con atribución obligatoria (ver LICENSE, NOTICE y ATTRIBUTION.md); las fotos de iNaturalist son CC0 o CC BY 4.0 y requieren mantener sus créditos.
- No hay información sobre sesgos demográficos o geográficos más allá de los límites de cobertura señalados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/radomski-dev/critterboard-northern-hemisphere
- Modelo base: https://huggingface.co/timm/vit_small_patch16_224.augreg_in21k_ft_in1k
- Modelo relacionado (Europa): https://huggingface.co/radomski-dev/critterboard-european-insects
- Aplicación Critterboard: https://critterboard.app
- iNaturalist (fuente de datos): https://www.inaturalist.org
