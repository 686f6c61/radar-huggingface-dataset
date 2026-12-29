# PanchesStudio/roblox-skin-editor

## Resumen

Palette v1 es un clasificador binario de color desarrollado por PanchesStudio que actúa como motor de selección para Panches Avatar Editor, una aplicación de escritorio para Windows destinada a recolorear diseños de ropa clásica de Roblox. El modelo recibe un color de referencia y evalúa, para cada color visible en la imagen, si pertenece a la misma familia de tonos; la salida se usa como máscara de selección para aplicar un nuevo color de forma coherente en torso, mangas y espalda. Se distribuye a través de un repositorio de Hugging Face con pipeline `image-segmentation`, aunque el componente de segmentación es en realidad un clasificador por color con solo 181 parámetros aprendidos.

Su relevancia es acotada pero concreta: resuelve el problema de recolorear prendas de Roblox sin afectar detalles como números, estrellas, ribetes o el canal alfa, y funciona localmente sin subir las imágenes a ningún servicio. La arquitectura es una red feed-forward de tres capas (12 y 6 unidades ReLU, salida sigmoide) que opera sobre siete características derivadas de HSV. El alcance es estrictamente limitado a edición de color sobre texturas PNG de ropa clásica; no es un modelo generativo ni un segmentador semántico general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feed-forward (MLP): 7 características HSV de entrada, capas ocultas de 12 y 6 unidades ReLU, salida sigmoide |
| Parametros totales | 181 parámetros aprendidos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesamiento por color, sin contexto secuencial) |
| Tipos de cuantizacion | No disponible (pesos embebidos en `model.json` e inferencia en JavaScript) |
| Idiomas soportados | No disponibles (interfaz en inglés según la model card) |
| Licencia | No disponible |
| Formato de pesos | JSON (`model/model.json`) con inferencia en JavaScript (`model/inference.js`) y código de entrenamiento en Python (`model/train.py`) |

## Arquitectura y entrenamiento

Palette v1 es un clasificador binario que estima, para cada color, si pertenece a la misma familia de tonos que el color seleccionado. Utiliza siete características derivadas de hue, saturation y value, dos capas ocultas con 12 y 6 unidades ReLU y una salida sigmoide. La inferencia se ejecuta en el editor mediante JavaScript incluido en el propio paquete; el recoloreado posterior es una fórmula fija que mapea los colores seleccionados al nuevo tono y ajusta brillo y saturación en función de la muestra original, con un control de «Strength». Los píxeles totalmente transparentes se omiten.

El entrenamiento se hizo desde cero sobre 48.000 pares de colores sintéticos, generados con un generador propio: los pares positivos comparten un tono base con variación en saturación y brillo, y los pares negativos incluyen tonos cercanos. No se usaron cuentas de Roblox, imágenes de usuarios ni activos del marketplace. El conjunto de evaluación de 12.000 pares se generó con una semilla distinta. No se menciona el uso de RLHF ni DPO en el material proporcionado.

## Capacidades

- Clasificación binaria de pertenencia a una familia de tonos a partir de un color de referencia.
- Generación de una máscara de selección sobre texturas PNG de ropa clásica de Roblox (torso, mangas, espalda) que se usa para recolorear de forma coherente.
- Recoloreado por fórmula fija con control de rango de tonos («Shade range»), intensidad («Strength») y modo de color exacto.
- Exportación del resultado como PNG, preservando detalles de alto contraste (números, estrellas, ribetes) y el canal alfa.
- Soporte de tres tipos de diseño: Classic Shirt (585 × 559 PNG), Classic Pants (585 × 559 PNG) y Classic T-Shirt (PNG cuadrado hasta 1024 × 1024).
- Carga de archivos mediante «Open PNG» o arrastrar y soltar, con límite de 16 MiB, más vista previa sobre un maniquí orientable y conmutador de comparación con el original.
- No dispone de generación de texto, visión general, *tool calling*, capacidades de agente ni multilingüismo; el clasificador no es un modelo de lenguaje.

## Casos de uso

- Recoloreado de equipaciones deportivas en Roblox: el usuario selecciona el azul de una camiseta y el modelo identifica todos los tonos relacionados en torso, mangas y espalda para cambiarlos por naranja sin tocar números o estrellas. Ejemplo documentado: en la camiseta Circuit 07 se modificarían 65.274 píxeles manteniendo intactos números crema, estrellas lima, ribetes oscuros y alfa.
- Edición local de camisas clásicas (585 × 559): flujo completo desde la carga del PNG hasta la exportación, sin subir el activo a un servidor, adecuado para creadores que quieren variantes de color rápidas antes de subir a Roblox.
- Edición de pantalones clásicos: el motor clasifica los tonos de la textura de pantalón y recolorea la superficie del torso y las piernas tras seleccionar el modo «Classic Pants».
- Variantes de camisetas clásicas con gráfico frontal (PNG cuadrado hasta 1024 × 1024): recolorear la prenda base manteniendo separado el gráfico frontal cuando este cae fuera de la familia de tonos seleccionada.
- Control de calidad de diseños: usar el modo de color exacto y el rango de tonos reducido para reemplazos puntuales y comparar contra la versión original con el botón de comparación.
- Pruebas en Roblox Studio: exportar variantes y validar la prenda sobre un rig de Block Avatar con el objeto de ropa correspondiente, antes de publicar.
- Integración de escritorio para creadores independientes: ejecución sobre Windows con instalador `.exe` (versión 00.1) y sin dependencia de servicios en línea.

## Benchmarks y rendimiento

Los únicos datos cuantitativos publicados corresponden a la evaluación sobre pares sintéticos de colores.

| Metrica | Resultado en test (12.000 pares) |
|---|---:|
| Precisión | 97,64 % |
| Recall | 98,50 % |
| F1 | 98,07 % |

Estos resultados usan el modelo bruto con un umbral de 0,5 y miden la coincidencia con etiquetas sintéticas del mismo generador; no evalúan el rendimiento sobre prendas reales, la compatibilidad con Roblox Studio ni la aprobación en el marketplace. No se publican benchmarks de segmentación de imágenes (mIoU, Dice) ni comparativas con otros modelos.

## Requisitos de hardware

- El clasificador tiene 181 parámetros y se ejecuta en JavaScript; la inferencia es despreciable en cualquier CPU de escritorio.
- No requiere GPU: la limitación real es el tiempo de procesamiento de píxeles de la imagen, no el modelo.
- Plataforma soportada: Windows, mediante instalador `.exe` (versión 00.1, tamaño indicado 200 en la model card).
- Límite de entrada: 16 MiB por archivo PNG; tamaños recomendados 585 × 559 (camisa y pantalón) y hasta 1024 × 1024 (camiseta cuadrada).
- No se documentan alternativas de despliegue como vLLM, llama.cpp, Ollama o TGI, ni métricas de latencia o throughput.
- La verificación de la inferencia se realiza con `node model/test.cjs` desde la raíz del repositorio.

## Comparativa con modelos similares

No disponible. El material proporcionado no incluye comparación con otros modelos ni referencias a alternativas del mismo tipo. Las herramientas de referencia citadas son la guía oficial de ropa clásica de Roblox, que no es un modelo comparable.

## Limitaciones y advertencias

- La selección depende únicamente del color: dos objetos no relacionados con tonos similares se modifican a la vez.
- Diseños muy oscuros, grises o con compresión fuerte pueden generar selecciones demasiado amplias; la model card recomienda el modo de color exacto para reemplazos precisos.
- El maniquí aproxima un clásico rig de bloques; el ajuste varía según el avatar y la ropa 3D por capas y los accesorios quedan fuera del alcance del editor.
- Los archivos de ejemplo se han comprobado localmente, pero no se han probado dentro de Roblox Studio.
- Licencia no disponible en el repositorio: no se puede confirmar el uso comercial de los pesos ni del editor.
- Las métricas publicadas provienen de datos sintéticos del mismo generador y no garantizan el rendimiento sobre prendas reales ni la aprobación en el marketplace.
- El editor guarda el PNG localmente; no modifica el cliente de Roblox, no publica ropa ni cambia la cuenta del usuario.
- PanchesStudio es un proyecto independiente y Roblox no lo patrocina ni lo respalda; solo debe usarse arte propio o con permiso de edición.
- El repositorio registra 0 descargas en el momento de la consulta: no hay evidencia de adopción ni de pruebas en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PanchesStudio/roblox-skin-editor
- Enlace de descarga del instalador `.exe` para Windows (indicado en la model card): https://share.google/4JL2OQ8jJ1Xxcfkvz
- Pesos numéricos: `./model/model.json`
- Inferencia en JavaScript: `./model/inference.js`
- Métricas de evaluación: `./model/metrics.json`
- Código de entrenamiento: `./model/train.py`
- Dependencias de Python: `./model/requirements.txt`
- Tests de referencia: `./model/test.cjs`
- Guía oficial de ropa clásica de Roblox: https://create.roblox.com/docs/avatar/classic-clothing
- Ejemplos en la model card: `./examples/circuit-blue.png` y `./examples/circuit-flame.png`
