# pshetye/onnx-community-depth-anything-v2-small

## Resumen

Depth Anything V2 Small es un modelo de estimación de profundidad monocular (MDE, *monocular depth estimation*) que predice un mapa de profundidad denso a partir de una única imagen RGB. La versión aquí descrita es una conversión a ONNX cuantizada del modelo original `onnx-community/depth-anything-v2-small`, publicada por el usuario `pshetye` como espejo para la herramienta TinyBench.Tools. El modelo original pertenece a la familia Depth Anything V2, desarrollada por el equipo de investigación de TikTok (ByteDance) y presentada en el artículo *Depth Anything V2* (2024).

El repositorio es una copia byte a byte de los ficheros originales en la revisión `4472b7362082ad9968fee890ca0f1e5aca36b93d`, verificado con SHA-256. El único artefacto incluido es `onnx/model_quantized.onnx`, de 27,26 MB, lo que corresponde a una variante cuantizada del modelo Small (aproximadamente 24,8 M de parámetros en su versión original). La licencia es Apache-2.0, heredada del modelo original.

Su relevancia radica en que ofrece un modelo de profundidad ligero, ejecutable en CPU o GPU de gama baja mediante ONNX Runtime, apto para pipelines de visión por computador en producción donde el coste computacional y el tamaño del binario son críticos. No es un modelo de lenguaje: no genera texto ni soporta tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con encoder DINOv2 y decoder de profundidad (Depth Anything V2) |
| Parametros totales | ~24,8 M (variante Small; dato del modelo original, no confirmado en el repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen, típicamente 518x518 píxeles) |
| Tipos de cuantizacion | ONNX quantized (INT8 dinámico, presumiblemente; no se detalla en la model card) |
| Idiomas soportados | no aplica (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 27.258.801 bytes) |

## Arquitectura y entrenamiento

Depth Anything V2 sigue una arquitectura de dos componentes: un encoder basado en DINOv2 (ViT) que extrae características visuales densas y un decoder ligero que regresa el mapa de profundidad por píxel. La variante Small emplea un ViT-S (ViT-Small) como backbone, lo que explica su reducido número de parámetros (~24,8 M). El modelo original se entrenó con una combinación de datos reales etiquetados y datos sintéticos generados por un modelo profesor de alta calidad, junto con pseudo-etiquetado sobre imágenes no anotadas, una estrategia heredada de Depth Anything V1 y refinada en V2 para mejorar la robustez y el detalle en bordes.

La conversión a ONNX cuantizada reduce el tamaño y acelera la inferencia en CPU, a costa de una pequeña pérdida de precisión en el mapa de profundidad. No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF/DPO (no aplicable en un modelo de visión). Tampoco se documenta en el repo qué esquema de cuantización exacto se usó (INT8 dinámico, estático o QAT).

## Capacidades

- Estimación de profundidad monocular densa a partir de una imagen RGB.
- Generación de mapas de profundidad relativos (no métricos absolutos en la variante estándar).
- Funciona con imágenes de escenas diversas (interiores, exteriores, objetos, personas) gracias al entrenamiento con datos sintéticos y reales.
- Ejecutable en ONNX Runtime (CPU y GPU) sin dependencias de PyTorch en inferencia.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-step.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión multimodal ni audio; es exclusivamente un modelo de visión de una sola tarea.

## Casos de uso

- **Reconstrucción 3D y fotogrametría ligera**: el modelo genera mapas de profundidad por imagen que, combinados con la intrinsics de la cámara, permiten obtener nubes de puntos densas para reconstrucción de escenas en móvil o edge.
- **Realidad aumentada en dispositivos móviles**: al ser un ONNX de 27 MB, puede ejecutarse en el propio dispositivo para ocluir objetos virtuales con la geometría de la escena en tiempo real, sin enviar imágenes a la nube.
- **Segmentación y matting asistidos por profundidad**: el mapa de profundidad sirve como señal auxiliar para separar primer plano y fondo en herramientas de edición de vídeo o imagen, mejorando el recorte en bordes.
- **Navegación de robots y drones de bajo coste**: integrado en un pipeline de percepción embarcado, proporciona una estimación de distancia relativa por píxel útil para evitación de obstáculos en plataformas con CPU o GPU integrada.
- **Generación de datos sintéticos y aumentación**: los mapas de profundidad se usan como condición en modelos de difusión (ControlNet de profundidad) para generar imágenes condicionadas geométricamente, o para aumentar datasets de entrenamiento.
- **Preprocesado en pipelines de visión en producción**: al ser un artefacto ONNX verificado por SHA-256 y de tamaño reducido, encaja en contenedores ligeros o funciones serverless donde no se quiere arrastrar PyTorch ni CUDA.
- **Análisis de escenas en videovigilancia**: estimación de profundidad por fotograma para distinguir personas u objetos en primer plano y priorizar alertas, con coste computacional bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo no incluye métricas (AbsRel, δ1, RMSE) ni comparaciones con otros modelos; solo lista el fichero ONNX y su hash. Para métricas del modelo original, consúltese el artículo *Depth Anything V2* y la model card de `onnx-community/depth-anything-v2-small`.

## Requisitos de hardware

- **VRAM estimada**: el fichero ONNX cuantizado ocupa 27,26 MB; la inferencia cabe holgadamente en menos de 1 GB de VRAM o RAM, dependiendo de la resolución de entrada y del tamaño de los buffers intermedios.
- **GPU recomendadas**: cualquier GPU con soporte ONNX Runtime (CUDA o DirectML), incluidas GTX 1650, RTX 3050, RTX 4090, A100 o H100. No requiere GPU de gama alta.
- **Consumer GPU**: sí, cabe en cualquier GPU de consumo e incluso en CPU moderna; es apto para dispositivos edge y móviles.
- **Opciones de despliegue**: ONNX Runtime (CPU, CUDA, DirectML, TensorRT), OpenVINO, Windows ML, o conversión adicional a Core ML / TFLite. No aplica vLLM, llama.cpp, Ollama ni TGI (son para modelos de lenguaje).
- **Latencia y throughput**: no disponible en la información proporcionada; dependerá de la resolución de entrada, el backend y el hardware. Para una entrada de 518x518 en CPU moderna se espera un orden de decenas de milisegundos, pero no se confirma con datos del repo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depth Anything V2 Small (este repo, ONNX cuantizado) | ~24,8 M | Imagen 518x518 (típico) | Profundidad monocular | Apache-2.0 | Hugging Face (ONNX) |
| Depth Anything V2 Base | ~97 M | Imagen 518x518 (típico) | Profundidad monocular | Apache-2.0 | Hugging Face |
| Depth Anything V2 Large | ~335 M | Imagen 518x518 (típico) | Profundidad monocular | Apache-2.0 | Hugging Face |
| MiDaS Small (Intel) | ~6,9 M | Imagen variable | Profundidad monocular | MIT | Hugging Face / PyTorch Hub |

La comparativa se basa en datos públicos de las familias Depth Anything V2 y MiDaS; los parámetros de las variantes Base y Large no se detallan en la información proporcionada y se indican como referencia aproximada de la familia. No se dispone de métricas comparativas en este repo.

## Limitaciones y advertencias

- **Profundidad relativa, no métrica**: la variante estándar de Depth Anything V2 produce profundidad relativa (ordenada pero sin escala absoluta en metros); para uso métrico se requiere calibración o una variante específica.
- **Pérdida de precisión por cuantización**: la conversión INT8 puede degradar la calidad del mapa de profundidad en bordes finos y regiones de bajo contraste respecto al modelo en FP32.
- **Sesgos del dataset de entrenamiento**: al entrenarse con datos sintéticos y reales mayoritariamente de escenas comunes, puede fallar en dominios muy específicos (microscopía, imágenes médicas, escenas nocturnas extremas).
- **Riesgo de alucinación geométrica**: en superficies reflectantes, transparentes o con texturas repetitivas puede generar profundidades inconsistentes.
- **Sin capacidades de lenguaje**: no debe emplearse para tareas de texto, tool calling ni agentes; no es un modelo conversacional.
- **Licencia Apache-2.0**: permite uso comercial, pero se recomienda conservar el aviso de licencia y el README original incluidos en la carpeta `original/`.
- **Repo espejo no oficial**: la autoría real corresponde a `onnx-community` y a los autores de Depth Anything V2; este repositorio solo replica los ficheros para TinyBench.Tools, por lo que no debe citarse como fuente primaria.
- **Sin garantía de mantenimiento**: el repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de soporte activo.

## Enlaces

- Repositorio espejo: https://huggingface.co/pshetye/onnx-community-depth-anything-v2-small
- Modelo original (ONNX Community): https://huggingface.co/onnx-community/depth-anything-v2-small
- Revisión original concreta: https://huggingface.co/onnx-community/depth-anything-v2-small/tree/4472b7362082ad9968fee890ca0f1e5aca36b93d
- TinyBench.Tools: https://tinybench.tools
- Artículo Depth Anything V2 (referencia de la familia): https://arxiv.org/abs/2406.09414
- Repositorio oficial Depth Anything V2: https://github.com/DepthAnything/Depth-Anything-V2
