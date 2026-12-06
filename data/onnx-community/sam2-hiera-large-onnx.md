# onnx-community/sam2-hiera-large-ONNX

## Resumen

SAM 2 (Segment Anything Model 2) es el modelo de segmentación de imágenes y vídeo desarrollado por Meta AI, sucesor del SAM original. La variante `sam2-hiera-large` emplea un backbone Hiera (un transformer jerárquico) y añade un módulo de memoria que permite propagar máscaras a través de fotogramas de vídeo, lo que lo convierte en un modelo de segmentación promptable tanto en imagen estática como en secuencia temporal.

Este repositorio concreto, `onnx-community/sam2-hiera-large-ONNX`, es una conversión a formato ONNX del modelo original de Meta, publicada por la comunidad onnx-community. El objetivo es facilitar el despliegue en entornos que consumen ONNX Runtime (navegador mediante Transformers.js, aplicaciones de escritorio, servicios backend sin dependencia de PyTorch), a la vez que se ofrecen pesos cuantizados para reducir el tamaño y el coste de inferencia.

Es relevante porque SAM 2 se ha consolidado como referencia en segmentación promptable, y disponer de una versión ONNX lista para usar elimina la fricción de exportación manual. El repo ocupa aproximadamente 2,4 GB e incluye los pesos del modelo base convertidos, con licencia Apache 2.0 heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiera (transformer jerárquico) con encoder de imagen, encoder de prompt, decodificador de máscaras y módulo de memoria para vídeo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; procesa imágenes y secuencias de vídeo) |
| Tipos de cuantizacion | pesos en formato ONNX; el repo incluye variantes cuantizadas (según tags `quantized`) |
| Idiomas soportados | no disponible (modelo multimodal sin salida de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

SAM 2 combina un encoder de imagen basado en Hiera, un encoder de prompt que procesa puntos, cajas o máscaras de entrada, y un decodificador de máscaras que produce las segmentaciones. Para vídeo, incorpora un módulo de memoria que almacena representaciones de fotogramas anteriores y condiciona la predicción del fotograma actual, permitiendo el seguimiento de objetos a lo largo del tiempo con correcciones puntuales del usuario.

El modelo original fue entrenado por Meta AI sobre un conjunto de datos masivo de imágenes y vídeos (SA-V para vídeo, además de datos de imagen), con un esquema de entrenamiento promptable en el que se simulan distintos tipos de prompts. Esta conversión a ONNX no reentrena el modelo: reproduce la arquitectura y los pesos de `facebook/sam2-hiera-large` en formato ONNX Runtime, con variantes cuantizadas para despliegue ligero. No se dispone de detalles adicionales sobre el proceso de exportación en la información proporcionada.

## Capacidades

- Segmentación de imágenes promptable mediante puntos, cajas o máscaras.
- Segmentación y seguimiento de objetos en vídeo con propagación de máscaras entre fotogramas.
- Refinamiento iterativo de máscaras con prompts adicionales del usuario.
- Generación automática de máscaras (modo "segmentar todo") sobre una imagen.
- Ejecución en ONNX Runtime, incluyendo navegador vía Transformers.js y backends nativos.
- Variantes cuantizadas para reducir requisitos de memoria.
- No genera texto ni razonamiento lingüístico; su salida son máscaras de segmentación.

## Casos de uso

- Edición de imagen asistida: integrar el modelo en una herramienta de recorte o retoque donde el usuario hace clic sobre un objeto y obtiene la máscara al instante, sin necesidad de PyTorch en el cliente.
- Rotoscopia y postproducción de vídeo: propagar una máscara inicial a lo largo de una secuencia para aislar un sujeto, reduciendo el trabajo manual de seguimiento fotograma a fotograma.
- Análisis médico o científico de imágenes: segmentar regiones de interés en imágenes (microscopía, satélite, etc.) como paso previo a mediciones cuantitativas.
- Visión por computador en el navegador: desplegar segmentación interactiva en una webapp usando Transformers.js y ONNX Runtime Web, sin backend de GPU dedicado.
- Preprocesado para pipelines de IA generativa: generar máscaras de objetos para inpainting o composición en flujos de edición automática.
- Automatización de anotación de datasets: producir máscaras candidatas que un humano revisa, acelerando el etiquetado de datos de segmentación.
- Aplicaciones de realidad aumentada: separar el sujeto del fondo en tiempo real para efectos de sustitución de fondo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repo completo ocupa unos 2,4 GB, por lo que la variante cuantizada puede ejecutarse con bastante menos memoria que los pesos en precisión completa.
- GPU recomendadas: no especificadas por el autor; en general, cualquier GPU con soporte de ONNX Runtime (CUDA, DirectML, CoreML, WebGPU) puede ejecutar el modelo.
- GPU de consumo: plausible en GPUs consumer modernas con la variante cuantizada, aunque no hay cifras oficiales de VRAM mínima.
- Despliegue: ONNX Runtime (CPU, CUDA, DirectML, CoreML), ONNX Runtime Web (WebGPU/WASM) y Transformers.js.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| sam2-hiera-large-ONNX (este repo) | no disponible | no aplica | Segmentación imagen/vídeo | apache-2.0 | ONNX |
| facebook/sam2-hiera-large | no disponible | no aplica | Segmentación imagen/vídeo | apache-2.0 | PyTorch (safetensors) |
| SAM original (facebook/sam-vit-large) | no disponible | no aplica | Segmentación de imagen | apache-2.0 | PyTorch |
| Otros wrappers ONNX de SAM 2 de la comunidad | no disponible | no aplica | Segmentación imagen/vídeo | variable | ONNX |

La diferencia principal frente al modelo original de Meta es el formato (ONNX frente a PyTorch) y la existencia de variantes cuantizadas; las capacidades de segmentación son las mismas. Frente al SAM original, SAM 2 añade soporte de vídeo mediante el módulo de memoria.

## Limitaciones y advertencias

- Es una conversión de la comunidad, no una publicación oficial de Meta AI; la fidelidad de la exportación no está avalada por el autor original.
- No es un modelo de lenguaje: no genera texto, no responde preguntas y no tiene capacidades de razonamiento lingüístico.
- La calidad de la segmentación depende de la calidad del prompt (punto, caja o máscara); prompts ambiguos pueden producir máscaras incorrectas.
- En vídeo, la propagación de máscaras puede acumular errores en secuencias largas u objetos que se ocluyen o salen del encuadre.
- No hay información publicada sobre sesgos específicos de esta conversión; el modelo hereda los sesgos del dataset de entrenamiento original de SAM 2.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base y de los datos de entrenamiento originales.
- El número de descargas y likes es muy bajo (6 y 0 respectivamente), lo que sugiere poca validación por parte de la comunidad; conviene verificar la calidad antes de usarlo en producción.
- No se especifican requisitos mínimos de hardware ni cifras de rendimiento; el despliegue requiere pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onnx-community/sam2-hiera-large-ONNX
- Modelo base: https://huggingface.co/facebook/sam2-hiera-large
- Repositorio oficial de SAM 2 (Meta AI): https://github.com/facebookresearch/sam2
- Paper de SAM 2: https://arxiv.org/abs/2408.00714
- Organización onnx-community: https://huggingface.co/onnx-community
- ONNX Runtime: https://onnxruntime.ai/
- Transformers.js: https://github.com/huggingface/transformers.js
