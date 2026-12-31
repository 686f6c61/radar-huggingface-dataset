# resoa/garment-landmarks-nano

## Resumen

`resoa/garment-landmarks-nano` es un detector de puntos de referencia (keypoints) de contorno de prendas de ropa, desarrollado por el usuario de Hugging Face `resoa`. Su función es predecir 10 puntos canónicos de silueta CAD (cuello, hombro, pecho, cintura y bajo, en versiones izquierda y derecha) a partir de un recorte de una prenda, para alimentar flujos de conversión de foto a patrón técnico (*tech flat*) y de foto a patrón 3D. No es un modelo de lenguaje: es un modelo de visión de muy pequeña escala, con 178.858 parámetros y un fichero ONNX de 708,3 KB, pensado para inferencia en tiempo real en CPU.

El modelo está entrenado sobre 18.000 polígonos reales del conjunto Fashionpedia y declara una latencia de 0,56 ms por recorte en CPU, con una paridad numérica entre implementaciones de `1.79e-07`. Su relevancia radica en que resuelve una tarea de medición geométrica concreta (proporciones reales medidas sobre la foto) con un coste computacional mínimo, lo que permite integrarlo en pipelines de e-commerce, digitalización de prendas o herramientas de diseño sin GPU.

La ficha se basa únicamente en la información pública disponible en la model card y en los metadatos del repositorio de Hugging Face; el repositorio figura con un tamaño de 0,0 GB y sin descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de deteccion de keypoints (arquitectura exacta no disponible) |
| Parametros totales | 178.858 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada = recorte de imagen de prenda) |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX; cuantizaciones adicionales no documentadas) |
| Idiomas soportados | No disponible (modelo de vision, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (708,3 KB) |

## Arquitectura y entrenamiento

La model card describe el modelo como un detector de puntos de referencia de contorno de prenda en tiempo real, con 178.858 parámetros y un artefacto ONNX de 708,3 KB. No se detalla la topología interna (número de capas, tipo de backbone, mecanismo de regresión de coordenadas) ni si emplea mapas de calor o regresión directa de coordenadas; esa información figura como no disponible.

El entrenamiento se realizó sobre 18.000 polígonos reales de prendas del conjunto Fashionpedia. La evaluación se declara sobre `val2020` de Fashionpedia, restringida a 1.976 recortes de prendas estrictamente no vistas durante el entrenamiento. La model card menciona paridad numérica entre implementaciones de `1.79e-07`, lo que sugiere verificación de consistencia del grafo exportado a ONNX. No se documentan fases de ajuste fino con refuerzo, datos sintéticos ni aumentos de datos.

## Capacidades

- Detección de 10 puntos de referencia canónicos de silueta CAD: `collar`, `shoulder`, `chest`, `waist` y `hem`, cada uno en versión izquierda y derecha.
- Estimación de proporciones reales de la prenda a partir de la geometría predicha, orientada a medición sobre foto.
- Inferencia en tiempo real en CPU: 0,56 ms por recorte según el autor.
- Ejecución mediante ONNX Runtime, con exportación verificada.
- Entrada basada en recortes de prenda (crops), no en imagen completa de escena.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No se documentan capacidades de segmentación, clasificación de categoría de prenda ni estimación de profundidad.

## Casos de uso

- Generación de fichas técnicas (*tech flats*) desde fotos de producto: el modelo predice los puntos de silueta y el sistema aguas abajo deriva un vector CAD con las proporciones medidas, tal y como hace la demo `photo-to-techflat-demo`.
- Reconstrucción de patrones 3D: los 10 keypoints sirven de restricciones geométricas para ajustar una malla paramétrica de prenda en la demo `photo-to-pattern-3d-demo`.
- Catalogación de e-commerce con medidas automáticas: a partir de una foto de producto se obtienen proporciones de pecho, cintura y bajo sin intervención manual, útil para tablas de tallas.
- Digitalización de catálogos heredados: procesamiento por lotes de imágenes de prendas para extraer geometría normalizada antes de introducirlas en un PIM o un sistema de diseño.
- Preprocesado para probadores virtuales: los keypoints de hombro, pecho y cintura son anclas útiles para alinear la prenda con un avatar o un cuerpo estimado.
- Control de calidad en confección: comparación entre la silueta medida en foto y la silueta del patrón de referencia para detectar desviaciones de proporción.
- Herramientas de diseño asistido en el navegador o en el dispositivo: con 708,3 KB y 0,56 ms por recorte en CPU, puede ejecutarse en cliente sin depender de GPU ni de servicios externos.

## Benchmarks y rendimiento

Evaluación declarada por el autor sobre Fashionpedia `val2020`, con 1.976 recortes de prendas estrictamente no vistas:

| Modelo | NME (menor es mejor) | PCK@0.05 | PCK@0.10 |
|---|---:|---:|---:|
| `resoa/garment-landmarks-nano` | 0.0714 (-25,2 % de error) | 54,7 % | 81,6 % |
| Baseline Mean-Template / BBox | 0.0955 | 28,8 % | 68,2 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, frente a detectores de keypoints genéricos como HRNet o ViTPose) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso habitual; el modelo está pensado para CPU y su artefacto ONNX ocupa 708,3 KB.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime es sobradamente suficiente dado el tamaño del modelo.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU (CPU de servidor, portátil, móvil o navegador con ONNX Runtime Web).
- Opciones de despliegue: ONNX Runtime (CPU o GPU), y cualquier runtime compatible con ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,56 ms por recorte en CPU según el autor; el throughput no se publica, pero es proporcional al número de recortes procesados en paralelo.
- Paridad numérica declarada del grafo ONNX: `1.79e-07`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `resoa/garment-landmarks-nano` | 178.858 | Recorte de prenda | NME 0.0714, PCK@0.10 81,6 % en Fashionpedia val2020 | MIT | Hugging Face (ONNX) |
| Baseline Mean-Template / BBox (referencia del autor) | No disponible | Recorte de prenda | NME 0.0955, PCK@0.10 68,2 % | No disponible | Solo como referencia en la model card |
| Detectores de keypoints genéricos (HRNet, ViTPose) | No disponible en esta busqueda | Imagen completa | No disponible | No disponible | No disponible |

No se dispone de comparativas publicadas frente a otros detectores de keypoints de prenda en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con polígonos de Fashionpedia: la generalización a prendas fuera de esa taxonomía (uniformes técnicos, prendas de punto sin costuras visibles, accesorios) no está documentada.
- Los 10 puntos predichos cubren solo cuello, hombro, pecho, cintura y bajo; no hay puntos de manga, puño, escote, bolsillos ni cremalleras, por lo que no sirve para reconstruir patrones completos complejos.
- El modelo trabaja sobre recortes de prenda, no sobre la imagen completa: requiere un paso previo de detección y recorte que no forma parte del modelo.
- Riesgo de alucinación geométrica: en recortes con oclusiones, prendas parciales o fondos con textura similar, los keypoints pueden caer fuera de la silueta real; el PCK@0.05 de 54,7 % indica que casi la mitad de los puntos no alcanza el umbral estricto del 5 % de la diagonal.
- No hay información sobre sesgos por tipo de cuerpo, etnia, género, iluminación o calidad de imagen; el conjunto Fashionpedia puede sobrerrepresentar prendas de moda occidental.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía; no hay cláusulas de uso restringido documentadas.
- El repositorio figura con 0,0 GB de tamaño y sin descargas: conviene verificar la integridad del artefacto ONNX antes de usarlo en producción.
- No se documentan versiones, changelog ni mantenimiento posterior a la fecha de creación (2026-12-31).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/resoa/garment-landmarks-nano
- Demo photo-to-techflat: https://huggingface.co/spaces/resoajoe/photo-to-techflat-demo
- Demo photo-to-pattern-3d: https://huggingface.co/spaces/resoajoe/photo-to-pattern-3d-demo
- Conjunto de datos Fashionpedia (referencia de entrenamiento y evaluación): no disponible como enlace en la información proporcionada
