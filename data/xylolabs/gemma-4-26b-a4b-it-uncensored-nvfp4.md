# Xylolabs/gemma-4-26B-A4B-it-Uncensored-NVFP4

## Resumen
Gemma-4-26B-A4B-it-Uncensored-NVFP4 es un modelo multimodal (image-text-to-text) derivado de google/gemma-4-26B-A4B-it y redistribuido por Xylolabs. Se trata de una versión "uncensored/abliterated" del modelo base, cuantizada en NVFP4 (formato de coma flotante de 4 bits de NVIDIA) mediante compressed-tensors y ModelOpt, pensada para despliegue en GPU con soporte de FP4 nativo.

El modelo parte de una arquitectura MoE (Mixture of Experts) de la familia Gemma 4, con 26B de parámetros totales y aproximadamente 4B activos por token ("A4B" en el nombre). La cuantización NVFP4 reduce drásticamente la huella de memoria respecto al checkpoint original, permitiendo ejecutar un modelo multimodal de esta escala en hardware con aceleración FP4.

Es relevante ahora para desarrolladores que necesitan un modelo multimodal conversacional sin las capas de rechazo/restricción del modelo original, con licencia Apache 2.0 declarada en el repositorio, y empaquetado como compressed-tensors para integración directa con transformers y servidores de inferencia compatibles. El acceso al repositorio está restringido (gated) y exige aceptar las condiciones en Hugging Face. Los datos de idiomas y de entrenamiento no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) multimodal, derivada de google/gemma-4-26B-A4B-it |
| Parametros totales | 26B (según nombre del modelo; recuento no verificado) |
| Parametros activos | aproximadamente 4B (según sufijo A4B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 / FP4 (compressed-tensors, ModelOpt, etiqueta 8-bit) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (declarada en el repo) |
| Formato de pesos | safetensors (cuantizados con compressed-tensors) |

## Arquitectura y entrenamiento
El modelo base google/gemma-4-26B-A4B-it es un transformer de arquitectura MoE con capacidades multimodales de entrada image-text-to-text. La variante publicada por Xylolabs aplica dos transformaciones sobre ese base: una modificación "abliterated/uncensored" destinada a eliminar comportamiento de rechazo en las respuestas, y una cuantización a NVFP4 mediante compressed-tensors y ModelOpt.

No se dispone en la información proporcionada de datos sobre volumen de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO, ni detalles del procedimiento de abliteración aplicado (capas, direcciones o métricas de sacrificio de rendimiento). Tampoco consta información sobre innovaciones técnicas de atención o decodificación especulativa en esta versión cuantizada.

## Capacidades
- Entrada multimodal image-text-to-text: procesa imágenes junto con texto y genera respuestas en lenguaje natural.
- Generación de texto conversacional multi-turno con pipeline "conversational".
- Razonamiento y respuesta a instrucciones heredados del modelo instructivo base (it).
- Comportamiento "uncensored/abliterated": respuestas sin las capas de rechazo del modelo original.
- Compatible con endpoints de inferencia (etiqueta endpoints_compatible).
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso
- Procesamiento de documentos con imágenes: extracción y resumen de contenido de capturas, escaneos y diagramas combinando texto e imagen, aprovechando la naturaleza image-text-to-text del modelo.
- Asistentes conversacionales de dominio técnico sin restricciones temáticas: aplicaciones donde el filtrado de seguridad del modelo genérico resulta demasiado restrictivo y se requiere control a nivel de aplicación.
- Generación de descripciones y análisis de contenido visual en pipelines de publicación: etiquetado, alts y catalogación de imágenes con salida conversacional.
- Investigación sobre alineación y seguridad: el checkpoint permite estudiar el efecto de la abliteración en modelos MoE multimodales comparándolo con el base original.
- Prototipado rápido en GPU FP4: gracias a NVFP4 y compressed-tensors, permite montar un servicio multimodal de 26B sobre tarjetas con soporte FP4 sin reprocesar la cuantización.
- Evaluación de modelos en entornos restringidos: al estar redistribuido con licencia Apache 2.0 declarada, facilita el despliegue en infraestructura corporativa sujeta a políticas de licencia permisivas (verificar siempre frente a la licencia del base original).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El tamaño del repo (18,8 GB) incluye pesos en formato cuantizado, pero la información no permite inferir con fiabilidad la VRAM de ejecución.
- GPU recomendadas: no disponible. NVFP4/FP4 requiere hardware con soporte nativo de FP4 (arquitecturas NVIDIA recientes); las GPU sin ese soporte necesitan kernels de conversión que no se documentan aquí.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers (librería declarada), compressed-tensors, soporte de endpoints compatibles; vLLM, llama.cpp, Ollama y TGI no figuran como soporte confirmado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-it-Uncensored-NVFP4 | 26B totales / ~4B activos | no disponible | no disponible | apache-2.0 | Gated en Hugging Face |
| google/gemma-4-26B-A4B-it (base) | 26B totales / ~4B activos | no disponible | no disponible | licencia del modelo base (no detallada aquí) | en la organización google |
| Alternativas de 26B MoE multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes en la información proporcionada para comparar rendimiento cuantitativo ni para identificar alternativas concretas de la misma categoría.

## Limitaciones y advertencias
- Alucinaciones: como todo modelo de lenguaje, puede generar contenido plausible pero incorrecto, especialmente en tareas multimodales con imágenes de baja calidad.
- Modificación "abliterated/uncensored": eliminar las capas de rechazo aumenta el riesgo de contenido dañino o inapropiado; cualquier aplicación en producción debe añadir sus propios filtros y políticas de uso.
- Degradación por cuantización: la conversión a NVFP4 puede reducir calidad respecto al checkpoint base en formato de mayor precisión; no se han publicado métricas comparativas en la información disponible.
- Licencia: el repo declara apache-2.0, pero es un derivado de google/gemma-4-26B-A4B-it; conviene verificar los términos del modelo base antes de uso comercial.
- Acceso restringido: el repositorio es gated y exige aceptar condiciones en Hugging Face.
- Idiomas: no disponibles; no se puede garantizar cobertura multilingüe.
- Contexto: longitud de contexto no documentada, lo que complica planificar cargas con ventanas largas.
- Recuento de parámetros no verificado: las cifras de 26B totales y 4B activos provienen del nombre del modelo y no han sido comprobadas por el autor de esta ficha.
- Soporte de despliegue: la disponibilidad en vLLM, llama.cpp, Ollama o TGI no está confirmada.

## Enlaces
- Hugging Face (repositorio, acceso gated): https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-Uncensored-NVFP4
- Modelo base: google/gemma-4-26B-A4B-it (buscable en https://huggingface.co/google)
- Paper referenciado en tags: arxiv:2607.02770 (https://arxiv.org/abs/2607.02770)
- Documentación de compressed-tensors: https://github.com/vllm-project/compressed-tensors (no verificado en la búsqueda)
- NVIDIA ModelOpt: no disponible
