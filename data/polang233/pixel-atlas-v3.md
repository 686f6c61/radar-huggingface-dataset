# polang233/pixel-atlas-v3

## Resumen

Pixel Atlas V3 es un codificador de texto bilingüe (inglés y chino simplificado) desarrollado por polang233 que proyecta consultas textuales a vectores unitarios de 256 dimensiones en el espacio de imágenes de TinyCLIP PixelArt. Su propósito es la búsqueda texto-imagen sobre un catálogo de 1.409.404 sprites de pixel art: dada una consulta como "发光的矿石" o "glowing ore", el modelo genera un embedding que se compara por similitud coseno contra los vectores de imagen indexados.

El modelo deriva de IBM Granite Embedding 97M Multilingual R2 (commit `d0638e6`) y se distribuye como exportación ONNX en formato INT8 para ejecución en navegador (124,1 MB repartidos en cinco ficheros). Está pensado como componente opcional de búsqueda en el proyecto Pixel Atlas: el sitio web arranca con búsqueda por vocabulario bilingüe y ofrece V3 bajo demanda.

Su relevancia radica en ser un ejemplo de encoder pequeño y cuantizado que resuelve recuperación multimodal texto-imagen en el cliente, sin necesidad de infraestructura GPU, sobre un corpus de más de 1,4 millones de imágenes. Es un modelo de nicho, con 44 descargas y ninguna interacción en Hugging Face en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder derivado de Granite Embedding 97M Multilingual R2) |
| Parámetros totales | No disponible (el modelo base tiene 97M; no se detalla el recuento exacto de V3) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens (longitud fija usada en la pipeline evaluada; el grafo ONNX declara eje de secuencia dinámico) |
| Tipos de cuantización | INT8 (exportación ONNX `model.int8.onnx`) |
| Idiomas soportados | Inglés y chino simplificado |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.int8.onnx`, `config.json`, `model.json`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

V3 es un encoder de texto basado en ModernBERT que desciende de Granite Embedding 97M Multilingual R2 (commit `d0638e6c9b1f30388df3fd3187951b547c422883`) y de una versión anterior del encoder bilingüe de Pixel Atlas. Produce un vector float32 de norma unitaria con nombre `embedding` y forma `[batch, 256]`. El prefijo de consulta es vacío y la tokenización se trunca y rellena a longitud 64 con `input_ids` y `attention_mask` en `int64`.

El entrenamiento utilizó pares de descripciones en inglés y chino para 729.600 IDs de imagen fuente distintos, incluyendo 631.090 adiciones respecto a la versión previa. Algunos sprites comparten leyenda, quedando 728.733 descripciones inglesas únicas. La mayoría de las traducciones añadidas se compusieron a partir de fragmentos fuente revisados con renderizado chino dependiente del contexto; una revisión manual de 500 pares aleatorios detectó 12 errores claros y 55 problemas menores. Tras un paso de aumento semántico, el modelo se entrenó sobre el pool ampliado de leyendas y recibió después 1.500 actualizaciones de ranking de imágenes. No se documenta uso de RLHF ni DPO.

## Capacidades

- Codificación de consultas textuales en inglés y chino simplificado a vectores de 256 dimensiones en el espacio de TinyCLIP PixelArt.
- Recuperación texto-imagen por similitud coseno sobre un índice de 1.409.404 sprites.
- Ejecución en navegador mediante ONNX Runtime Web con el bundle INT8 de 124,1 MB en cinco ficheros.
- Ejecución en CPU con ONNX Runtime (`CPUExecutionProvider`), sin requerir GPU.
- Integración con scripts de línea de comandos (`infer.py`, `pixel-atlas.mjs`) para codificación y búsqueda sobre índices locales.
- Búsqueda con emparejamiento preciso de vocabulario ("Vocabulary Precise") y modo exploratorio ("Explore") en la pipeline web.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es exclusivamente un encoder de texto para recuperación.

## Casos de uso

- Búsqueda de sprites en un editor de juegos: el desarrollador escribe "dungeon chest" o "地牢宝箱" y el modelo devuelve los sprites más cercanos del catálogo por similitud coseno, integrándose en la interfaz de selección de assets.
- Búsqueda en cliente sin servidor: al ejecutarse como ONNX INT8 en el navegador, permite indexar y consultar catálogos de pixel art en aplicaciones web estáticas sin coste de inferencia en backend.
- Catalogación y etiquetado asistido: dada una consulta temática, el ranking del modelo sirve para agrupar sprites por escena, estilo o categoría en pipelines de curación de datasets.
- Prototipado de motores de búsqueda multimodal: sirve como referencia para evaluar encoders pequeños cuantizados frente a alternativas mayores antes de desplegar un sistema de recuperación texto-imagen.
- Accesibilidad lingüística en herramientas de assets: usuarios que trabajan en chino pueden consultar un catálogo etiquetado originalmente en inglés sin traducir manualmente las descripciones.
- Filtrado previo en pipelines de generación: las consultas del usuario se convierten en embeddings para prefiltrar candidatos de imagen antes de etapas más costosas de reordenación o generación.
- Recomendación de assets relacionados: reutilizando los embeddings del catálogo se pueden calcular vecinos de un sprite dado y sugerir alternativas coherentes en estilo y temática.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación sobre un conjunto congelado de 240 consultas bilingües (120 en inglés y 120 en chino, repartidas en categorías de vocabulario común, paráfrasis, regionalismos, videojuegos, polisemia y estilo/escena) con métrica de precisión en el primer resultado, comparando los modos "Vocabulary Precise", "Pure V3", "Web V3 Precise" y "Web V3 Explore" sobre el total de 1.409.404 sprites, pero los valores numéricos de la tabla no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; el bundle INT8 ocupa 124,1 MB en disco y puede ejecutarse íntegramente en memoria del navegador o en CPU sin acelerador.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente para ONNX Runtime.
- Cabe en cualquier equipo consumer, incluidos portátiles de gama baja y dispositivos móviles, por el tamaño del modelo (base de 97M parámetros en INT8).
- Opciones de despliegue: ONNX Runtime (Web o CPU), scripts `pipeline/training/infer.py` y `cli/pixel-atlas.mjs` del repositorio de código fuente, y carga manual de los cinco ficheros del bundle en la interfaz de exploración local.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dimensión de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pixel Atlas V3 | Base de 97M (no se detalla recuento exacto) | 64 tokens fijos evaluados | 256 | Apache 2.0 | Hugging Face (ONNX) |
| Granite Embedding 97M Multilingual R2 | 97M | No disponible | No disponible | No disponible en la información proporcionada | Hugging Face |
| TinyCLIP-39M-PixelArt | 39M | No disponible | Usado como espacio de imagen en V3; dimensión de texto no disponible | No disponible en la información proporcionada | Hugging Face |

Pixel Atlas V3 se distingue de sus predecesores por estar especializado en búsqueda texto-imagen sobre el catálogo concreto de 1,4 millones de sprites de pixel art y por su exportación INT8 para navegador, en lugar de ser un encoder de texto genérico.

## Limitaciones y advertencias

- Solo admite inglés y chino simplificado; consultas en otros idiomas no están soportadas.
- La ventana efectiva de 64 tokens limita consultas largas a descripciones muy breves; el modelo está diseñado para frases cortas tipo etiqueta o búsqueda.
- Aunque la licencia es Apache 2.0, el modelo depende del espacio de imagen de TinyCLIP PixelArt y de un índice de imágenes cuyo uso debe verificarse por separado bajo la licencia del dataset original (pixel-art-atlas-1.4m).
- Las revisiones de la calidad de las traducciones mostraron 12 errores claros y 55 problemas menores en 500 pares; las leyendas en chino pueden ser inexactas en matices dependientes del contexto.
- Incluso las leyendas originales en inglés pueden discrepar del sprite, según la propia model card; la evaluación depende de etiquetas de sujeto de origen y puede no reflejar color, acción o escenario solicitados.
- La precisión en primer resultado con etiquetas vecinas (subtipos distintos) puede resultar engañosa; se recomienda evaluar con las métricas y exclusiones del informe de la ronda 3.
- El modelo no es un generador ni un LLM conversacional: no produce texto, no razona y no ofrece soporte multimodality más allá del ranking por similitud.
- Reproducir exactamente los pesos requiere los mismos snapshots upstream, shards de traducción, checkpoints previos y conjuntos reservados; para la inferencia con la exportación medida hay que verificar las sumas de comprobación del bundle preparado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/polang233/pixel-atlas-v3
- Colección Pixel Atlas: https://huggingface.co/collections/polang233/pixel-atlas
- Dataset bilingüe: https://huggingface.co/datasets/polang233/pixel-atlas-bilingual
- Space de demostración: https://huggingface.co/spaces/polang233/pixel-atlas-demo
- Dataset de origen (pixel-art-atlas-1.4m): https://huggingface.co/datasets/Angais/pixel-art-atlas-1.4m
- Modelo base Granite Embedding 97M Multilingual R2: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2
- Commit exacto del modelo base: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2/commit/d0638e6c9b1f30388df3fd3187951b547c422883
- Espacio de imagen TinyCLIP PixelArt: https://huggingface.co/tomaarsen/TinyCLIP-39M-PixelArt
- Script de inferencia: https://github.com/polang233/pixel-atlas/blob/main/pipeline/training/infer.py
- Informe de experimentos Ronda 3: https://github.com/polang233/pixel-atlas/blob/main/pipeline/training/ROUND3.md
