# vikasghodke/bg-remover-512

## Resumen

bg-remover-512 es una exportación ONNX del modelo BiRefNet-Lite de ZhengPeng7, reempaquetada por vikasghodke para su uso directo en navegador mediante Transformers.js. El modelo original es una red de referencia bilateral (BiRefNet) con backbone Swin-Tiny, especializada en segmentación dicotómica de imágenes y matting de objeto saliente, es decir, separar el sujeto del fondo generando una máscara alfa de alta precisión.

La aportación de este repositorio no es arquitectónica sino de despliegue: fija la resolución de entrada a 512×512 para evitar los límites de almacenamiento de shaders de WebGPU y los fallos por falta de memoria en dispositivos móviles, y ofrece dos variantes cuantizadas (INT8 de ~50-55 MB y FP16 de ~95 MB) con `config.json` y `preprocessor_config.json` ya configurados para `@huggingface/transformers`.

Es relevante ahora porque permite eliminar fondos de imágenes de forma totalmente local y privada en el navegador (sin subir la imagen a ningún servidor), con soporte para WebGPU y fallback a WebAssembly. La licencia MIT facilita su integración tanto en proyectos personales como comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-Lite (Bilateral Reference Network) con backbone Swin-Tiny (swin_v1_t) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 512×512) |
| Tipos de cuantizacion | INT8 dinámica (QUInt8) y FP16 (con E/S FP32) |
| Idiomas soportados | no aplica (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17); variantes `model_quantized.onnx` y `model_fp16.onnx` |

## Arquitectura y entrenamiento

El modelo subyacente es BiRefNet-Lite, una red de segmentación que emplea referencias bilaterales para refinar los bordes del objeto segmentado, construida sobre un backbone Swin-Tiny. La tarea es segmentación dicotómica de imágenes (DIS) y matting de objeto saliente: recibe una imagen RGB y devuelve un mapa de logits de un solo canal que, tras aplicar sigmoide, representa la probabilidad alfa de primer plano.

La exportación fija la entrada a `float32[1, 3, 512, 512]` con normalización ImageNet (media `[0.485, 0.456, 0.406]`, desviación `[0.229, 0.224, 0.225]`) y produce una salida `float32[1, 1, 512, 512]` de logits sin normalizar. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens o imágenes procesadas, ni sobre si se aplicaron técnicas de RLHF o ajuste fino adicional en esta exportación. La innovación de este repositorio es puramente de despliegue: resolución fija para compatibilidad WebGPU y doble precisión cuantizada.

## Capacidades

- Eliminación de fondo de imágenes con generación de máscara alfa de alta precisión en bordes.
- Segmentación dicotómica de imágenes (DIS) y matting de objeto saliente.
- Detección de objeto saliente sobre fondos complejos, incluidos entornos urbanos o exteriores con ruido visual.
- Inferencia local en navegador mediante WebGPU o WebAssembly, sin subir datos a servidores.
- Ejecución en Python mediante `onnxruntime` con CPUExecutionProvider.
- Integración directa con `@huggingface/transformers` (Transformers.js) mediante `AutoModel` y `AutoProcessor`.
- Soporte de dos precisiones intercambiables (`q8` y `fp16`) según el equilibrio deseado entre tamaño de descarga y fidelidad de bordes.

## Casos de uso

- Eliminación de fondo en herramientas web de edición de imagen: el modelo se carga una vez en el navegador y procesa la imagen localmente, generando un PNG transparente sin enviar datos al servidor, lo que preserva la privacidad del usuario.
- Aplicaciones móviles o PWA con recursos limitados: la variante INT8 de ~50 MB y la resolución fija de 512×512 evitan fallos por memoria en dispositivos de gama media y reducen el tiempo de descarga inicial.
- Generación de recortes de producto para e-commerce: funciona bien en objetos de primer plano claros (productos, vehículos, animales) incluso con fondos de calle o exteriores desordenados.
- Procesamiento por lotes en Python para pipelines de prepublicación: mediante `onnxruntime` se puede aplicar la máscara alfa a lotes de imágenes antes de subirlas a un CMS o catálogo.
- Edición de retratos y fotografía de personas: el modelo está optimizado para retratos y sujetos bien definidos, generando máscaras suaves en el contorno.
- Composición en canvas HTML5: el ejemplo de la model card muestra cómo aplicar la máscara como canal alfa sobre un `<canvas>` y exportar el resultado como PNG transparente, integrándose en editores gráficos web.
- Preprocesado para modelos de visión posteriores: la máscara de primer plano puede usarse para aislar el sujeto antes de pasarlo a un clasificador o detector.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante INT8 ronda los 50-55 MB de pesos; la FP16 unos 95 MB. El consumo real de memoria en WebGPU depende del navegador y del dispositivo, pero al fijarse la entrada a 512×512 se evitan los fallos por OOM en móviles y equipos de gama media.
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador (desktop y móviles recientes); en Python, CPU es suficiente para inferencia puntual.
- Cabe en GPU consumer: sí, con margen amplio, dado el reducido tamaño del modelo.
- Opciones de despliegue: Transformers.js en navegador (WebGPU o WASM), `onnxruntime` en Python, y cualquier runtime compatible con ONNX opset 17.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Resolución de entrada | Tamaño de pesos | Licencia | Despliegue en navegador |
|---|---|---|---|---|---|
| bg-remover-512 (este) | BiRefNet-Lite + Swin-Tiny | 512×512 fija | ~50-55 MB (INT8) / ~95 MB (FP16) | MIT | Sí (WebGPU/WASM) |
| ZhengPeng7/BiRefNet_lite | BiRefNet-Lite + Swin-Tiny | flexible | no disponible | MIT | No (formato original) |
| ZhengPeng7/BiRefNet | BiRefNet completo | flexible | no disponible | MIT | No (formato original) |

La comparativa se limita al modelo base y su variante completa, ya que no se dispone de datos de benchmarks ni de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Compromiso de resolución: al inferir a 512×512 y reescalar la máscara a las dimensiones originales, los agujeros interiores pequeños (tejidos de punto finos, pelos sueltos muy finos en fotos 4K) pueden fusionarse en una silueta sólida y limpia.
- Objetos difíciles: el vidrio transparente, el humo y los reflejos de agua semitranslúcidos siguen siendo problemáticos.
- Claridad del sujeto: rinde mejor con retratos, productos, animales, vehículos y objetos de primer plano bien definidos; en escenas ambiguas la máscara puede ser imprecisa.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la máscara puede incluir o excluir regiones incorrectamente en imágenes complejas.
- Licencia: MIT, permite uso comercial sin restricciones documentadas, pero conviene verificar la licencia del modelo base original.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de validación externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vikasghodke/bg-remover-512
- Modelo base: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- Demo del autor (QuietChip Background Remover): https://quietchip.com/background-remover/
- Perfil del autor en X: https://x.com/vikasfrontend
