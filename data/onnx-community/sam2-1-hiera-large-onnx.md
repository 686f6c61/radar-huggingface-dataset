# onnx-community/sam2.1-hiera-large-ONNX

## Resumen

SAM 2.1 (Segment Anything Model 2.1) es un modelo de segmentación de imágenes y vídeo desarrollado por Meta AI. Esta ficha concreta, `onnx-community/sam2.1-hiera-large-ONNX`, es una conversión a formato ONNX del checkpoint oficial `facebook/sam2.1-hiera-large`, publicada por la comunidad `onnx-community` para facilitar su despliegue en runtimes compatibles con ONNX (ONNX Runtime, Transformers.js, etc.). El modelo base se presentó como una evolución de SAM 2, con mejoras en la precisión de segmentación de objetos pequeños y en el seguimiento en vídeo.

El modelo resuelve tareas de segmentación promptable: dado un prompt (punto, caja, máscara o combinación), devuelve máscaras de alta calidad para el objeto indicado, tanto en imágenes estáticas como en secuencias de vídeo con propagación temporal de máscaras. La arquitectura combina un codificador de imagen de tipo Hiera (jerárquico y eficiente) con un decodificador de máscaras ligero y un módulo de memoria para vídeo.

Esta conversión ONNX resulta relevante para desarrolladores que necesitan ejecutar SAM 2.1 en entornos sin PyTorch, en el navegador o en pipelines de inferencia ligeros. El repositorio ocupa 2,4 GB y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiera (codificador jerárquico visual) + decodificador de máscaras + memoria temporal para vídeo |
| Parametros totales | no disponible (variante "large" del modelo base; cifra exacta no publicada en la información disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; no procesa texto) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos ONNX; variantes cuantizadas no especificadas) |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo base SAM 2.1 emplea un codificador de imagen Hiera, una arquitectura de transformer jerárquico diseñada para reducir cómputo frente a ViT estándar manteniendo calidad de representación. Sobre las características extraídas, un decodificador ligero de máscaras combina la información visual con el prompt del usuario (puntos, cajas o máscaras) para producir máscaras segmentadas. Para vídeo, se añade un módulo de memoria que almacena representaciones de frames anteriores y permite propagar la segmentación a lo largo del tiempo con corrección de errores.

SAM 2.1 se entrenó con un dataset a gran escala de imágenes y vídeos anotados (SA-V y datos adicionales), con un pipeline de "data engine" que combina anotación humana e iterativa con el propio modelo. Las mejoras de la versión 2.1 frente a 2.0 se centran en objetos pequeños y en la estabilidad del seguimiento. Los detalles precisos de número de tokens, composición exacta del dataset y uso de RLHF/DPO no están disponibles en la información proporcionada.

Esta conversión ONNX no modifica la arquitectura: exporta los mismos componentes (encoder, decoder y memoria) a grafos ONNX para su ejecución con ONNX Runtime.

## Capacidades

- Segmentación promptable de imágenes: puntos, cajas, máscaras o combinaciones como prompt.
- Segmentación de vídeo con propagación temporal de máscaras y memoria entre frames.
- Segmentación automática de múltiples objetos (modo "everything").
- Refinamiento iterativo de máscaras mediante prompts sucesivos.
- Manejo de oclusiones y objetos que desaparecen y reaparecen en vídeo (gracias al módulo de memoria).
- Ejecución multiplataforma vía ONNX Runtime (CPU, GPU, WebGPU en navegador).
- No soporta tool calling, generación de texto ni razonamiento lingüístico: es un modelo puramente visual.

## Casos de uso

- Edición de imagen asistida: el usuario hace clic sobre un objeto y el modelo devuelve una máscara precisa para recortarlo o sustituir el fondo, aprovechando la inferencia ONNX en aplicaciones de escritorio o web.
- Rotoscopia y postproducción de vídeo: propagación de máscaras frame a frame para aislar personajes u objetos, reduciendo el trabajo manual en herramientas de edición.
- Análisis médico o científico de imágenes: segmentación de regiones de interés en imágenes microscópicas o radiográficas, con la ventaja de ejecución local sin depender de servicios en la nube.
- Automatización de anotación de datasets: generación de máscaras iniciales que revisores humanos corrigen, acelerando la creación de datos de entrenamiento para otros modelos de visión.
- Visión por computador en el navegador: integración con Transformers.js y WebGPU para segmentación interactiva en aplicaciones web sin backend.
- Robótica y conducción asistida (prototipado): seguimiento de objetos en secuencias de vídeo para tareas de percepción en tiempo real en entornos con recursos limitados.
- Herramientas de accesibilidad: selección de objetos por parte de usuarios con movilidad reducida mediante prompts simples (un clic) en lugar de delineado manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 2,4 GB en ONNX; en FP32 se requiere aproximadamente esa cantidad de memoria más overhead del runtime, por lo que se estima un mínimo de 3-4 GB de VRAM/RAM para el encoder.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP32; A100, H100 o RTX 4090 para máximo throughput en procesamiento por lotes.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060, RTX 4070 y superiores; también en GPUs integradas vía CPU con mayor latencia.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML, CoreML, WebGPU), Transformers.js para navegador, y cualquier framework compatible con ONNX (por ejemplo, integraciones en Python, C++ o JavaScript).
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del backend y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| sam2.1-hiera-large-ONNX (esta ficha) | no disponible (variante large) | no aplica (visión) | Segmentación imagen/vídeo | Apache 2.0 | ONNX |
| facebook/sam2.1-hiera-large | no disponible (variante large) | no aplica (visión) | Segmentación imagen/vídeo | Apache 2.0 | PyTorch (safetensors) |
| facebook/sam2.1-hiera-small | no disponible (variante small) | no aplica (visión) | Segmentación imagen/vídeo | Apache 2.0 | PyTorch |
| facebook/sam2.1-hiera-tiny | no disponible (variante tiny) | no aplica (visión) | Segmentación imagen/vídeo | Apache 2.0 | PyTorch |

La comparativa relevante es frente a otras variantes de tamaño de SAM 2.1 (tiny, small, base, large): a mayor tamaño, mayor precisión de segmentación pero también mayor coste computacional. Los datos numéricos de rendimiento por variante no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de segmentación visual: no genera texto, no razona lingüísticamente y no admite tool calling.
- Puede fallar en objetos muy pequeños, muy ocluidos o con bordes ambiguos, aunque SAM 2.1 mejora respecto a 2.0 en este aspecto.
- El seguimiento en vídeo puede derivar (drift) en secuencias largas o con cambios bruscos de escena.
- No se han documentado sesgos específicos en la información disponible, pero al ser un modelo entrenado con datos web puede heredar sesgos de representación visual.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base original por si hubiera términos adicionales no reflejados aquí.
- La conversión ONNX puede introducir pequeñas diferencias numéricas frente al modelo PyTorch original; conviene validar la calidad de las máscaras en el caso de uso concreto.
- No está pensado para decisiones críticas sin supervisión humana (por ejemplo, diagnóstico médico automático).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onnx-community/sam2.1-hiera-large-ONNX
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-large
- Repositorio oficial de SAM 2 (Meta AI): https://github.com/facebookresearch/sam2
- Paper de SAM 2: https://arxiv.org/abs/2408.00714
- Blog de Meta sobre SAM 2: https://ai.meta.com/blog/segment-anything-2/
- ONNX Runtime: https://onnxruntime.ai/
- Transformers.js: https://huggingface.co/docs/transformers.js
