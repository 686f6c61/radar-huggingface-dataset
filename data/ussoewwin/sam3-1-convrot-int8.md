# ussoewwin/SAM3.1-ConvRot-INT8

## Resumen

SAM3.1-ConvRot-INT8 es una versión cuantizada a INT8 del modelo SAM 3.1 Multiplex (Segment Anything Model 3.1), la arquitectura de segmentación de imagen y vídeo desarrollada por el equipo Segment Anything de Meta. La cuantización la firma el usuario independiente ussoewwin mediante su framework HSWQ (Hybrid-Sensitivity-Weighted-Quantization), que aplica una selección de capas basada en sensibilidad y una transformación rotacional (ConvRot) antes de la cuantización tensorwise.

El modelo resuelve el problema del coste de memoria y cómputo en la inferencia de SAM 3.1, orientándose a su uso dentro de ComfyUI como nodo de segmentación de imagen y vídeo. Es relevante porque permite cargar los pesos con el `UNetLoader` estándar de ComfyUI y aprovechar operaciones INT8 en Tensor Cores sin necesidad de un runtime alternativo.

Conviene subrayar que la reducción real de tamaño es marginal: el checkpoint pasa de unos 1.745,5 MB en FP16 a unos 1.738,2 MB, apenas un 0,4 %, porque solo 41 de las 221 capas Linear activas en tiempo de ejecución se cuantizan y el resto permanece en FP16. No es, por tanto, un modelo pensado para ahorrar VRAM de forma drástica, sino para acelerar selectivamente las capas más costosas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 3.1 Multiplex (Segment Anything Model 3.1), segmentación imagen/vídeo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | INT8 tensorwise con ConvRot, aplicado a 41 de 221 capas Linear; resto en FP16 |
| Idiomas soportados | no disponible (modelo de segmentación, sin interfaz de lenguaje) |
| Licencia | SAM License (Meta); scripts de cuantización HSWQ bajo AGPL-3.0 |
| Formato de pesos | safetensors (`sam3.1_multiplex_hswq_convrot_int8.safetensors`, ~1.738,2 MB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es SAM 3.1 Multiplex, la evolución del modelo Segment Anything de Meta orientada a segmentación de imagen y vídeo con capacidad de seguimiento de múltiples objetos (multiplex). El checkpoint cuantizado no incorpora reentrenamiento: parte de los pesos de Comfy-Org/sam3.1 y facebook/sam3.1 y aplica una transformación de cuantización post-entrenamiento.

La innovación técnica de esta versión es el pipeline HSWQ con ConvRot: se calcula la sensibilidad de cada capa Linear en tiempo de ejecución, se seleccionan las 41 más sensibles al error de cuantización y se les aplica una rotación de pesos (ConvRot) que reduce los valores atípicos antes de cuantizar a INT8 tensorwise. El resto del checkpoint se conserva en FP16 para preservar la fidelidad. El fichero incluye metadatos `comfy_quant` en la cabecera que ComfyUI detecta automáticamente para ejecutar las capas cuantizadas con operaciones INT8 nativas. No se dispone de información sobre el dataset de entrenamiento original de SAM 3.1 ni sobre procesos de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Segmentación de imagen a partir de prompts (puntos, cajas, máscaras) mediante la arquitectura SAM.
- Segmentación y seguimiento de vídeo con la variante Multiplex, que gestiona múltiples objetos simultáneamente.
- Generación de máscaras de alta fidelidad en escenarios de segmentación abierta (zero-shot).
- Integración nativa en ComfyUI mediante `UNetLoader`, `Load Diffusion Model` o el nodo `HSWQ SAM3 Loader`.
- Ejecución de capas cuantizadas con Tensor Cores INT8 en GPU compatibles.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de lenguaje: es un modelo puramente visual.

## Casos de uso

- Segmentación interactiva en flujos de edición de imagen dentro de ComfyUI: el modelo permite seleccionar objetos con clics o cajas y generar máscaras precisas que alimentan nodos de inpainting o composición.
- Rotoscopia y seguimiento de objetos en vídeo: la variante Multiplex mantiene la identidad de varios objetos a lo largo de fotogramas, útil para postproducción y efectos visuales.
- Preprocesado para pipelines de generación aumentada: generar máscaras de sujeto para ControlNet o para sustitución de fondos en lotes de imágenes.
- Anotación semiautomática de datasets de visión: el modelo acelera el etiquetado de máscaras de segmentación, que después se revisan manualmente.
- Segmentación en herramientas de análisis médico o industrial (con validación adicional): separar regiones de interés en imágenes donde se requiere una máscara por instancia.
- Automatización de recorte de producto en catálogos de e-commerce: extraer el objeto principal de cada fotografía con máscaras de alta calidad para fondos transparentes.
- Experimentación con cuantización en investigación: sirve como caso de estudio para medir el impacto de INT8 selectivo en modelos de segmentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de IoU, mAP ni comparativas de calidad frente al modelo FP16 original; únicamente documenta el tamaño del fichero y el número de capas cuantizadas.

## Requisitos de hardware

- VRAM estimada: al conservar la mayor parte del checkpoint en FP16, el consumo es prácticamente idéntico al del SAM 3.1 original; el fichero ocupa ~1,74 GB, por lo que se necesita espacio de VRAM suficiente para cargar los pesos completos más las activaciones.
- GPU recomendadas: cualquier GPU con soporte de Tensor Cores INT8 para aprovechar la aceleración (A100, H100, L40S, RTX 4090, RTX 4080, RTX 3090). En GPUs sin soporte INT8 el modelo funciona igualmente, pero sin la ventaja de rendimiento.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 4-6 GB de VRAM libres para el modelo y el margen de activaciones del pipeline de segmentación.
- Opciones de despliegue: ComfyUI (soporte nativo mediante `UNetLoader`), nodo `HSWQ SAM3 Loader` del repositorio del autor. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card no publica mediciones comparativas frente a FP16.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ussoewwin/SAM3.1-ConvRot-INT8 | SAM 3.1 Multiplex | INT8 selectivo (41/221 capas) + FP16 | ~1,74 GB | SAM License | Hugging Face |
| Comfy-Org/sam3.1 | SAM 3.1 Multiplex | FP16 | ~1,75 GB | SAM License | Hugging Face |
| facebook/sam3.1 | SAM 3.1 Multiplex | FP32/FP16 original | no disponible | SAM License | Hugging Face |
| SAM 2 (Meta) | Segmentación vídeo previa generación | FP16 | no disponible | Apache 2.0 / SAM License según versión | Hugging Face |

La diferencia práctica frente al checkpoint FP16 de Comfy-Org es mínima en tamaño (0,4 %); la ventaja declarada es la ejecución acelerada de las capas cuantizadas en ComfyUI. No se dispone de datos de calidad comparada entre estas variantes.

## Limitaciones y advertencias

- La reducción de tamaño es marginal (~0,4 %), por lo que no resuelve problemas de VRAM en GPUs limitadas.
- Solo 41 de 221 capas Linear están cuantizadas; el resto sigue en FP16, lo que limita la ganancia de rendimiento global.
- No hay benchmarks publicados que verifiquen la fidelidad de las máscaras frente al modelo original; el riesgo de degradación en casos límite (objetos pequeños, oclusiones, texturas finas) no está cuantificado.
- El autor es un particular, no Meta ni Comfy-Org; la trazabilidad y el mantenimiento del repositorio no están garantizados.
- La licencia SAM License de Meta impone restricciones de uso comercial y de redistribución; los scripts de cuantización HSWQ están bajo AGPL-3.0, lo que puede afectar a la integración en productos propietarios.
- El modelo no procesa lenguaje ni instrucciones textuales; cualquier uso requiere un pipeline visual externo.
- La auditoría de backdoors citada en la model card corresponde al framework del autor y no sustituye una validación independiente de los pesos.
- No se documentan sesgos específicos, pero al ser un modelo de segmentación hereda los sesgos del dataset de entrenamiento original de SAM 3.1, no disponible en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ussoewwin/SAM3.1-ConvRot-INT8
- Modelo base Comfy-Org: https://huggingface.co/Comfy-Org/sam3.1
- Modelo base Meta: https://huggingface.co/facebook/sam3.1
- Framework HSWQ: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization
- Loader para ComfyUI: https://github.com/ussoewwin/ComfyUI-HSWQ-Loader-and-Tools
- Auditoría de backdoors: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization/blob/main/md/backdoor/Backdoor_Audit_Verdicts.md
- Licencia SAM: https://github.com/facebookresearch/sam3/blob/main/LICENSE
- Licencia del modelo base en HF: https://huggingface.co/Comfy-Org/sam3.1/blob/main/LICENSE
