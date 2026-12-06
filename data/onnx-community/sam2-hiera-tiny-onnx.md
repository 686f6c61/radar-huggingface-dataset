# onnx-community/sam2-hiera-tiny-ONNX

## Resumen

SAM 2 (Segment Anything Model 2) es el modelo de segmentación de imágenes y vídeo desarrollado por Meta AI, sucesor de SAM original. Esta ficha concreta, `onnx-community/sam2-hiera-tiny-ONNX`, es una conversión a formato ONNX del checkpoint `facebook/sam2-hiera-tiny`, publicada por la comunidad `onnx-community`. No se trata de un modelo de lenguaje, sino de un modelo de visión cuya tarea es generar máscaras de segmentación a partir de puntos, cajas o máscaras de entrada.

El modelo emplea un backbone Hiera (un transformer jerárquico con atención en ventanas) en su variante "tiny", que actúa como codificador de imagen, combinado con un decodificador de máscaras ligero y un módulo de memoria que permite propagar segmentaciones a lo largo de fotogramas de vídeo. La conversión a ONNX facilita su despliegue en entornos de inferencia no dependientes de PyTorch, como ONNX Runtime, Transformers.js o navegadores, lo que lo hace relevante para aplicaciones web y edge.

La relevancia de esta ficha radica en que ofrece una versión portable del modelo más pequeño de la familia SAM 2, con licencia Apache 2.0, un tamaño de repositorio de aproximadamente 0,5 GB y soporte tanto para imagen como para vídeo. Es útil para prototipado rápido de herramientas de segmentación interactiva en producción sin necesidad de infraestructura GPU basada en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2 con backbone Hiera (variante tiny) y decodificador de máscaras con memoria |
| Parametros totales | no disponible (el checkpoint base es "tiny"; cifra exacta no publicada en la información disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje); resolución de imagen dependiente del preprocesado |
| Tipos de cuantizacion | no disponible (el repo es una conversión ONNX; pueden existir variantes cuantizadas dentro del repo, no confirmado) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (repo de 0,5 GB) |

## Arquitectura y entrenamiento

SAM 2 combina un codificador de imagen basado en Hiera, un transformer jerárquico que aplica atención en ventanas a múltiples escalas para extraer características visuales eficientemente, con un decodificador de máscaras que fusiona la información de la imagen con las indicaciones del usuario (puntos, cajas o máscaras). Para vídeo, incorpora un módulo de memoria que almacena representaciones de fotogramas anteriores y las condiciona en la predicción del fotograma actual, permitiendo la propagación temporal de las máscaras.

El entrenamiento original de SAM 2 (Meta AI) se realizó sobre el dataset SA-V, un conjunto a gran escala de vídeos anotados con máscaras, junto con datos de imágenes de SAM. La model card de esta conversión ONNX no aporta detalles adicionales sobre el proceso de entrenamiento, el número de tokens o la composición exacta del dataset. La conversión a ONNX preserva los pesos del checkpoint `facebook/sam2-hiera-tiny` y adapta el grafo para su ejecución con ONNX Runtime.

## Capacidades

- Segmentación de imágenes a partir de indicaciones: puntos positivos/negativos, cajas delimitadoras y máscaras previas.
- Segmentación de vídeo con propagación temporal de máscaras mediante el módulo de memoria.
- Generación de múltiples máscaras candidatas por indicación para resolver ambigüedades.
- Segmentación zero-shot de objetos no vistos durante el entrenamiento.
- Ejecución en entornos ONNX Runtime, incluyendo potencialmente navegador vía Transformers.js.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües (es un modelo puramente visual).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Herramientas de edición de imagen en navegador: integrado vía ONNX Runtime Web o Transformers.js, permite segmentación interactiva por clic sin backend GPU, aprovechando el tamaño reducido de la variante tiny.
- Anotación semiautomática de datasets: acelera el etiquetado de máscaras en pipelines de visión por computador generando propuestas que un humano revisa y corrige.
- Seguimiento de objetos en vídeo: el módulo de memoria propaga una máscara inicial a lo largo de fotogramas, útil en vigilancia, deportes o análisis de tráfico.
- Segmentación en dispositivos edge: al ser ONNX y de tamaño reducido, puede desplegarse en dispositivos con recursos limitados para tareas de recorte o filtrado en tiempo real.
- Preprocesado para otros modelos: generar máscaras de regiones de interés antes de pasar la imagen a clasificadores, detectores o modelos de OCR.
- Eliminación de fondo en aplicaciones móviles o web: la segmentación por caja o punto permite aislar sujetos para composición o sustitución de fondo.
- Investigación en segmentación promptable: base ligera para experimentar con variantes de indicaciones y evaluación comparativa frente a SAM 2 completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversión ONNX no incluye métricas de rendimiento (IoU, J&F, latencia) ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo tiny de segmentación en ONNX se espera un consumo moderado (del orden de pocos GB en FP32, menos en FP16/INT8), pero no se confirma en la información.
- GPU recomendadas: no disponible; por el tamaño del repo (0,5 GB) es plausible su ejecución en GPUs consumer (RTX 3060, RTX 4090) e incluso en CPU para imágenes individuales.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del checkpoint, aunque no confirmado oficialmente.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), Transformers.js (navegador), integración con pipelines de Hugging Face que acepten ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| onnx-community/sam2-hiera-tiny-ONNX | no disponible (variante tiny) | imagen/vídeo | Segmentación promptable | apache-2.0 | Hugging Face (ONNX) |
| facebook/sam2-hiera-tiny | no disponible (variante tiny) | imagen/vídeo | Segmentación promptable | apache-2.0 | Hugging Face (PyTorch) |
| facebook/sam2-hiera-large | no disponible (variante large) | imagen/vídeo | Segmentación promptable | apache-2.0 | Hugging Face (PyTorch) |
| facebook/sam-vit-base (SAM 1) | no disponible | imagen | Segmentación promptable | apache-2.0 | Hugging Face (PyTorch) |

La comparativa se limita a variantes de la misma familia; no se dispone de datos de rendimiento para cuantificar diferencias.

## Limitaciones y advertencias

- Modelo puramente visual: no procesa texto ni mantiene conversaciones; no debe evaluarse como LLM.
- Riesgo de segmentaciones incorrectas en objetos ambiguos, ocluidos o de bajo contraste; el módulo de memoria en vídeo puede acumular errores a lo largo de fotogramas.
- La variante tiny prioriza eficiencia sobre precisión; para tareas que requieran máscaras de alta calidad puede ser preferible la variante large.
- La conversión ONNX puede introducir pequeñas diferencias numéricas respecto al checkpoint PyTorch original.
- No se documentan sesgos específicos en la información disponible, pero al ser un modelo visual puede heredar sesgos del dataset SA-V y de los datos de imagen de SAM.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `facebook/sam2-hiera-tiny` y de los datos de entrenamiento originales.
- No se confirman variantes cuantizadas ni requisitos mínimos de hardware en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onnx-community/sam2-hiera-tiny-ONNX
- Modelo base: https://huggingface.co/facebook/sam2-hiera-tiny
- Repositorio oficial de SAM 2 (Meta AI): https://github.com/facebookresearch/sam2
- Paper SAM 2: https://arxiv.org/abs/2408.00714
- ONNX Runtime: https://onnxruntime.ai/
- Transformers.js: https://huggingface.co/docs/transformers.js
