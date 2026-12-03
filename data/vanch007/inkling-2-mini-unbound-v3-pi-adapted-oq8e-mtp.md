# vanch007/Inkling-2-Mini-Unbound-v3-pi-adapted-oQ8e-mtp

## Resumen

Inkling-2-Mini-Unbound-v3-pi-adapted-oQ8e-mtp es una conversión cuantizada en formato MLX del modelo multimodal Inkling-2-Mini, publicada por el usuario vanch007. El modelo parte de la rama "Unbound" (nokeepai/Inkling-2-Mini-Unbound v3, con los rechazos eliminados y entrenamiento de refuerzo Prime RL) a la que se le ha fusionado un LoRA agéntico AsyncGRPO de harness-hub. El resultado es un modelo de imagen-texto a texto que combina capacidades de visión con razonamiento y comportamiento agéntico, distribuido con licencia Apache 2.0.

Se trata de una cuantización de precisión mixta (denominada oQ8e-mtp) que reparte los pesos entre NVFP4, MXFP8, affine 8-bit, BF16 y FP32, con un promedio efectivo de 5,619 bits por peso para el modelo de lenguaje y el codificador visual. Incluye además el borrador especulativo DSpark (mtp.safetensors) para decodificación especulativa. El repositorio ocupa 18,8 GB.

Con 26.388 millones de parámetros en el modelo de lenguaje y unos 318 millones adicionales en el codificador visual, está pensado para ejecutarse en hardware Apple Silicon mediante la librería MLX (oMLX 0.8.4+ o Splash 1.7.4 con el borrador DFlash2). Es relevante para desarrolladores que quieran desplegar un modelo multimodal agéntico de tamaño medio en Mac con memoria unificada, sin depender de GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje + codificador visual + borrador especulativo MTP); detalles internos no disponibles |
| Parametros totales | 26.388.646.400 (modelo de lenguaje); 27.024B incluyendo visión y borrador DSpark |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta oQ8e-mtp: NVFP4 (grupo 16), MXFP8 (grupo 32), affine 8-bit (grupo 64), BF16 y FP32; media efectiva 5,619 bits/peso (5,741 con el borrador) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx), con mtp.safetensors para el borrador DSpark |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada de una cadena de derivados: parte de thinkingmachines/Inkling-2-Mini, sobre el que nokeepai/Inkling-2-Mini-Unbound v3 aplicó un proceso de eliminación de rechazos y entrenamiento de refuerzo Prime RL. Después se fusionó el LoRA agéntico AsyncGRPO de harness-hub/Inkling-2-Mini-pi-adapted (r=32, alpha=64, escala 2,0), entrenado sobre el modelo oficial con reasoning_effort=high. La fusión se aplicó sobre 96 matrices de atención BF16 (wq_du, wk_dv, wv_dv, wo_ud) con un delta relativo máximo de 0,00202.

La cuantización se realizó con oMLX v0.8.5.dev1 usando calibración de imatriz oQe sobre 128 muestras de 512 tokens del dataset oqe_code_multilingual. La distribución de pesos lógicos es: 76,3 % en NVFP4, 15,3 % en MXFP8, 5,9 % en affine 8-bit, 2,4 % en BF16 y 0,1 % en FP32. El modelo incluye decodificación especulativa mediante el borrador DSpark (MTP), lo que permite acelerar la generación en MLX. No se dispone de información sobre el número de tokens de entrenamiento ni la composición completa del dataset original.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, con soporte de un modo de razonamiento de alta intensidad (reasoning_effort=high) heredado del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text): acepta entradas visuales junto con prompts textuales.
- Comportamiento agéntico y multi-step reasoning, incorporado mediante el LoRA AsyncGRPO fusionado.
- Capacidades de código, potenciadas por la calibración de cuantización sobre un dataset de código multilingüe (oqe_code_multilingual).
- Decodificación especulativa con el borrador DSpark (MTP) para acelerar la inferencia.
- Modelo "uncensored": la rama Unbound v3 ha eliminado los rechazos del modelo original.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar diálogos multi-turno con entradas de imagen y texto directamente en Apple Silicon mediante MLX, sin necesidad de GPU dedicada, gracias a su cuantización de ~5,6 bits/peso y 18,8 GB de repositorio.
- Análisis de documentos e imágenes en escritorio: al aceptar entradas image-text-to-text, se puede usar para extraer información de capturas, diagramas o documentos escaneados en flujos de trabajo locales.
- Agentes autónomos de múltiples pasos: el LoRA AsyncGRPO fusionado está orientado a comportamiento agéntico, lo que lo hace adecuado para pipelines que requieren planificación y ejecución secuencial de tareas.
- Generación y revisión de código en local: la calibración sobre código multilingüe sugiere un rendimiento razonable en tareas de programación, útil para asistentes de código en entornos de desarrollo sobre macOS.
- Prototipado e investigación en entornos sin censura: la variante Unbound elimina los rechazos, lo que puede interesar a investigadores que estudian el comportamiento de modelos sin filtros de seguridad, siempre con las advertencias legales y éticas correspondientes.
- Despliegue con decodificación especulativa: el borrador DSpark incluido permite acelerar la generación en oMLX o Splash, útil para aplicaciones interactivas donde la latencia importa.
- Evaluación de técnicas de cuantización: sirve como caso de estudio de precisión mixta (NVFP4 + MXFP8 + affine 8-bit) para quienes investigan el equilibrio entre tamaño y calidad en MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 18,8 GB; para cargar el modelo completo en memoria se necesitan aproximadamente 18-19 GB de memoria unificada, más overhead de inferencia.
- Hardware objetivo: Apple Silicon con MLX (oMLX 0.8.4+ o Splash 1.7.4 con incoai/Inkling-2-Mini-DFlash2). Se requiere un Mac con memoria unificada suficiente (por ejemplo, configuraciones de 32 GB o superiores) para acomodar el modelo y el contexto.
- GPU NVIDIA: no disponible; la conversión está empaquetada para MLX, no para CUDA.
- Cabe en GPU de consumo: no aplica en el sentido tradicional; está pensado para Mac con memoria unificada, no para GPUs discretas.
- Opciones de despliegue: oMLX (nativo MLX) o Splash 1.7.4 con el borrador DFlash2. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible; la inclusión del borrador especulativo DSpark sugiere mejoras de velocidad, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-v3-pi-adapted-oQ8e-mtp (este) | 26,4B (LM) + 0,3B visión + 0,3B borrador | no disponible | MLX safetensors, precisión mixta ~5,6 bits/peso | Apache 2.0 | Multimodal, agéntico, uncensored, decodificación especulativa |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | Apache 2.0 | Modelo base original, con rechazos |
| nokeepai/Inkling-2-Mini-Unbound | no disponible | no disponible | no disponible | Apache 2.0 | Variante sin rechazos con Prime RL |
| harness-hub/Inkling-2-Mini-pi-adapted | no disponible | no disponible | no disponible | Apache 2.0 | LoRA agéntico AsyncGRPO sobre el modelo oficial |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Al ser una variante "uncensored" (Unbound v3), el modelo puede generar contenido que otros modelos rechazarían; es responsabilidad del desplegador aplicar salvaguardas y cumplir la legislación aplicable.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad.
- La cuantización de precisión mixta (76 % de pesos en NVFP4) puede degradar la calidad respecto al modelo en BF16; no se han publicado métricas de la pérdida de calidad.
- Longitud de contexto e idiomas soportados no documentados; no se debe asumir un contexto largo ni cobertura multilingüe sin verificación.
- Dependencia del ecosistema MLX y Apple Silicon: no es portable directamente a CUDA ni a otros runtimes sin reconversión.
- El modelo es una conversión de terceros (vanch007), no una publicación oficial de thinkingmachines; la trazabilidad de la fusión del LoRA y del proceso de cuantización depende de la documentación del autor.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de los modelos base y del dataset de calibración para uso comercial.
- Solo 113 descargas y 0 likes en el momento de la consulta: comunidad pequeña y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanch007/Inkling-2-Mini-Unbound-v3-pi-adapted-oQ8e-mtp
- Modelo base Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- LoRA agéntico: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Borrador especulativo DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Herramienta de cuantización oMLX: https://github.com/jundot/omlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
