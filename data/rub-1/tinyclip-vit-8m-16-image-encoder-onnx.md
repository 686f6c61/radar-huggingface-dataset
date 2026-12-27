# rub-1/TinyCLIP-ViT-8M-16-image-encoder-ONNX

## Resumen

TinyCLIP-ViT-8M-16-image-encoder-ONNX es un recorte del codificador de imagen del modelo TinyCLIP ViT-8M/16 Text-3M YFCC-15M, desarrollado originalmente por investigadores de Microsoft (Wu, Peng, Zhou y colaboradores) y publicado en el paper "TinyCLIP: CLIP Distillation via Affinity Mimicking and Weight Inheritance" (ICCV 2023). El recorte lo mantiene el usuario rub-1 y contiene únicamente la mitad visual del modelo, exportada a ONNX con cuantización de 8 bits, en un fichero de 9,0 MB frente a los 24,3 MB del export completo con ambos codificadores.

El modelo convierte una imagen en un vector de 512 dimensiones equivalente al que produce el modelo completo, lo que permite clasificación zero-shot y extracción de características de imagen cuando los textos candidatos ya se conocen de antemano. Su interés práctico radica en que puede ejecutarse íntegramente en el navegador con Transformers.js sobre WASM, sin servidor ni GPU, y en que el autor lo emplea en una herramienta pública de generación de guías de marca que evalúa cuatro ejes estilísticos (calma-energía, clásico-moderno, estructurado-libre, orgánico-geométrico) comparando el vector de la imagen con vectores de pares de frases opuestas precalculados.

Es, por tanto, un modelo de nicho orientado a despliegues web de bajo coste con vocabulario cerrado, no un modelo multimodal de propósito general: carece de codificador de texto y solo incluye pesos de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) con proyección a espacio CLIP; recorte del codificador de imagen de TinyCLIP ViT-8M/16 |
| Parametros totales | Aproximadamente 8M en el codificador de imagen (el nombre ViT-8M/16 indica ~8M de parámetros); no se detalla el desglose exacto en la información disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); los parches son de 16x16 píxeles, dimensión de entrada no disponible en detalle |
| Tipos de cuantizacion | Solo 8 bits (INT8) en formato ONNX cuantizado; no se publican otras precisiones |
| Idiomas soportados | No disponibles (el codificador de imagen no procesa texto; los idiomas dependen de las frases precalculadas con el modelo completo) |
| Licencia | MIT (copyright Microsoft Corporation) |
| Formato de pesos | ONNX cuantizado a 8 bits (`onnx/model_quantized.onnx` recortado), 9,0 MB |

## Arquitectura y entrenamiento

El componente incluido es el codificador de imagen de un Vision Transformer TinyCLIP ViT-8M con tamaño de parche 16. El modelo TinyCLIP original se entrenó mediante destilación de CLIP usando las técnicas de affinity mimicking (imitación de afinidades entre imagen y texto) y weight inheritance (herencia de pesos desde un modelo profesor más grande), lo que permite reducir drásticamente el número de parámetros manteniendo el comportamiento del espacio de embeddings de CLIP. El checkpoint base es `wkcn/TinyCLIP-ViT-8M-16-Text-3M-YFCC15M`, con codificador de texto de 3M de parámetros entrenado sobre datos de tipo YFCC-15M.

El fichero publicado por rub-1 no modifica pesos: extrae mediante `onnx.utils.extract_model` el subgrafo que va de la entrada `pixel_values` a la salida `image_embeds` del ONNX cuantizado de `onnx-community/TinyCLIP-ViT-8M-16-Text-3M-YFCC15M-ONNX` (revisión `9463a9c508a344c837ffefe9d724f3827bf2dc79`). Los ficheros `config.json` y `preprocessor_config.json` se copian de esa misma revisión. Un segundo script de verificación comprueba que el recorte produce exactamente los mismos vectores que el fichero completo sobre las imágenes de referencia de la herramienta del autor.

## Capacidades

- Extracción de características de imagen: produce un embedding de 512 dimensiones por imagen (`image_embeds` con forma `[1, 512]`).
- Clasificación zero-shot de imágenes frente a frases fijas, calculando el coseno entre el embedding de la imagen y los `text_embeds` precalculados con el modelo completo (el fichero no incluye codificador de texto).
- Conversión imagen-vector equivalente al modelo CLIP completo de referencia, verificada por el autor sobre su conjunto de imágenes de prueba.
- Ejecución en navegador mediante Transformers.js sobre WASM, sin backend ni GPU.
- Compatibilidad con la API `CLIPVisionModelWithProjection` de `@huggingface/transformers` con `dtype: 'q8'`.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: no hay decodificador ni codificador de texto en el paquete.

## Casos de uso

- Clasificación de imágenes en el cliente con vocabulario cerrado: precalcular los vectores de las categorías con el modelo completo y enviar al navegador solo este recorte de 9 MB para etiquetar imágenes del usuario sin tráfico de datos a servidor.
- Filtrado y moderación previa en formularios web: evaluar si una imagen subida se parece a un conjunto fijo de categorías (documento, paisaje, producto, captura) antes de decidir si se envía a un servicio de visión más costoso.
- Generación de guías de marca en navegador (caso real del autor): lectura de cuatro ejes estilísticos comparando el embedding con vectores de pares de conceptos opuestos.
- Búsqueda visual sobre catálogos pequeños: indexar los embeddings de un catálogo de producto con el modelo completo offline y ejecutar la consulta por similitud en el navegador del usuario.
- Enrutado de consultas en aplicaciones de baja latencia: decidir en unos 30 ms por imagen (medido en Chrome sobre WASM en un Mac) qué pipeline posterior procesará la imagen.
- Prototipado educativo y demos de IA en el navegador: incrustar extracción de embeddings CLIP en una página estática sin infraestructura de inferencia.
- Reducción de ancho de banda en dispositivos: evitar cargar el export completo de 24,3 MB cuando el texto ya está fijado en la aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una medición puntual de latencia: aproximadamente 30 ms por imagen en Chrome sobre WASM en un Mac, ofrecida como orden de magnitud.

## Requisitos de hardware

- VRAM estimada: no aplica en despliegue WASM/CPU; el fichero ocupa 9,0 MB en disco y un margen adicional pequeño en memoria para el grafo ONNX y la imagen preprocesada.
- GPU recomendadas: no son necesarias; el caso de uso principal es CPU/WASM en navegador. En servidor puede ejecutarse en cualquier GPU por CPU fallback de ONNX Runtime, sin datos publicados de rendimiento acelerado.
- Cabe en cualquier equipo de consumo, incluidos móviles y navegadores sin WebGPU, al ejecutarse sobre WASM.
- Opciones de despliegue: Transformers.js 4.3.2 (verificado en Node 22 y en Chrome), ONNX Runtime Web y ONNX Runtime en servidor. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput estimados: ~30 ms por imagen en WASM (Chrome, un Mac); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Precisiones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rub-1/TinyCLIP-ViT-8M-16-image-encoder-ONNX | ~8M (solo codificador de imagen) | Imagen, parche 16x16 | Solo 8 bits ONNX | MIT | Hugging Face, Transformers.js |
| wkcn/TinyCLIP-ViT-8M-16-Text-3M-YFCC15M | ~8M imagen + ~3M texto | Imagen y texto | Pesos originales (PyTorch) | MIT (según el recorte) | Hugging Face, GitHub |
| onnx-community/TinyCLIP-ViT-8M-16-Text-3M-YFCC15M-ONNX | ~11M totales | Imagen y texto | Varias, incluida 8 bits (24,3 MB) | MIT (según el recorte) | Hugging Face |
| CLIP ViT-B/32 original (OpenAI) | ~151M totales | Imagen y texto | FP16/FP32 | MIT (según disponibilidad pública) | Hugging Face, fuerte ecosistema |

No hay datos de benchmarks publicados para establecer comparaciones de precisión entre estas alternativas a partir de la información disponible.

## Limitaciones y advertencias

- Solo contiene pesos de 8 bits; no se ofrece versión FP16 o FP32 que evite la pérdida de precisión de la cuantización.
- No incluye codificador de texto: por sí solo no puede leer frases; cualquier clasificación zero-shot requiere vectores de texto precalculados con el modelo completo en la misma revisión.
- Riesgo de alucinación conceptual: la comparación por coseno con frases predefinidas puede asignar puntuaciones altas a categorías no presentes en la imagen cuando el vocabulario está mal elegido o es demasiado genérico.
- Sesgos heredados del entrenamiento CLIP sobre datos de tipo YFCC-15M y del proceso de destilación; no se documentan análisis de sesgo en la información proporcionada.
- El recorte es específico de una revisión concreta del export ONNX (`9463a9c...`); mezclar embeddings de texto de otras revisiones o del modelo completo puede invalidar las comparaciones por coseno.
- El repo aparece con 0 descargas y 1 like; es un artefacto recién creado (27 de diciembre de 2026) y no cuenta con validación de terceros fuera del script de verificación del propio autor.
- Licencia MIT atribuida a Microsoft Corporation según la model card; conviene conservar el fichero `LICENSE` del repositorio al redistribuir.
- La latencia de ~30 ms es una medición única y no debe extrapolarse a otros navegadores, dispositivos o tamaños de imagen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rub-1/TinyCLIP-ViT-8M-16-image-encoder-ONNX
- Modelo base: https://huggingface.co/wkcn/TinyCLIP-ViT-8M-16-Text-3M-YFCC15M
- Export ONNX de origen: https://huggingface.co/onnx-community/TinyCLIP-ViT-8M-16-Text-3M-YFCC15M-ONNX
- Código y pesos originales: https://github.com/wkcn/TinyCLIP
- Paper TinyCLIP (ICCV 2023): https://arxiv.org/abs/2305.05539 (referencia de la publicación; no enlazado explícitamente en la model card)
- Herramienta de guía de marca en navegador: https://arbona.app/en/tools/brand-guide/
- Artículo sobre la integración: https://arbona.app/en/tools/brand-guide/should-you-integrate-an-llm/
- Script de recorte: https://github.com/arbona-robin/charte-graphique/blob/main/scripts/model/cut-image-encoder.py
- Script de verificación: https://github.com/arbona-robin/charte-graphique/blob/main/scripts/model/verify-image-encoder.mjs
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
