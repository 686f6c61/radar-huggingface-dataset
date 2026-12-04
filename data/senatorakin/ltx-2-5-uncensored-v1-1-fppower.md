# Senatorakin/LTX-2.5-uncensored-v1.1-FPpower

## Resumen

LTX-2.5-uncensored-v1.1-FPpower es una compilación de pesos en formato GGUF del modelo de generación de vídeo LTX Video 2.5 de Lightricks, publicada por el usuario Senatorakin. Se trata de un modelo de difusión vídeo nativo que fusiona cinco fine-tunes distintos sobre los pesos base: un LoRA NSFW (Eros10), un LoRA destilado DMD para acelerar la generación, dos LoRA de contexto (IC-LoRA y Detailer) y un adaptador específico para imagen-a-vídeo. El resultado es un modelo "todo en uno" orientado a la generación de vídeo sin censura con tan solo 4 pasos de muestreo.

El modelo hereda la arquitectura del LTX Video 2.5 original, un transformer de difusión con codificador de texto integrado (el autor menciona un "Gemma4 12B" como text encoder con proyecciones LTX incorporadas). Soporta múltiples modos de generación: texto-a-vídeo, imagen-a-vídeo, vídeo-a-vídeo, audio-a-vídeo y variantes con audio (FL2VA, T2VA, I2VA, REF2VA). El repositorio ocupa 166,9 GB y contiene pesos cuantizados con licencia no especificada.

La relevancia de esta ficha es doble: por un lado, documenta un caso de compilación comunitaria de pesos con múltiples LoRA fusionados, una práctica cada vez más habitual en el ecosistema de modelos generativos; por otro, advierte de las limitaciones de trazabilidad, licencia y reproducibilidad de este tipo de publicaciones no oficiales. El recuento de parámetros reportado en safetensors (21.004.025.600) corresponde al modelo base, no necesariamente al conjunto completo de pesos empaquetados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión para vídeo (LTX Video 2.5) con text encoder Gemma4 12B integrado |
| Parámetros totales | 21.004.025.600 (según safetensors del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (FPpower), fp8_scaled, int8 (text encoder) |
| Idiomas soportados | no disponible |
| Licencia | unknown (no especificada) |
| Formato de pesos | GGUF, safetensors (FP8) |

## Arquitectura y entrenamiento

El modelo base LTX Video 2.5 de Lightricks es un transformer de difusión diseñado específicamente para generación de vídeo, con un text encoder de gran tamaño (Gemma4 12B según la model card) cuyas proyecciones están incorporadas en los pesos. Sobre esta base, el autor ha fusionado cinco adaptadores con intensidades declaradas: Eros10 NSFW LoRA (0,7), DMD Distilled LoRA (1,0), LTX Video IC-LoRA oficial (0,7), LTX Video IC-LoRA Detailer (0,45) e Img2Vid LoRA (0,45). No se especifican los datos de entrenamiento originales ni el número de tokens utilizados.

La innovación principal es la destilación DMD (Distribution Matching Distillation), que permite generar vídeo con tan solo 4 pasos de muestreo (8 pasos para mejores resultados). El IC-LoRA incorporado habilita control de vídeo-a-vídeo y una mayor adherencia a imágenes de referencia, mientras que el Detailer añade control estructural sobre el resultado generado. El modelo soporta además generación de audio sincronizado con el vídeo, incluyendo diálogo con etiquetas de sonido entre corchetes (por ejemplo, [screams], [laughs]).

## Capacidades

- Generación de texto a vídeo (T2V) con tan solo 4 pasos de muestreo y calidad óptima a 8 pasos.
- Generación de imagen a vídeo (I2V) con preservación facial mejorada gracias al LoRA DMD.
- Generación de vídeo a vídeo (V2V) mediante el IC-LoRA Detailer incorporado.
- Generación de audio a vídeo (A2V) y variantes con audio: FL2VA, T2VA, I2VA, REF2VA.
- Generación de audio sincronizado con el vídeo, incluyendo diálogo hablado y efectos de sonido.
- Soporte de multi-shot: el prompt puede describir cortes de cámara ("start off front view close-up, then cut to a rear wide-view").
- Control de cámara mediante lenguaje natural (drone shot, zoom out, aerial view, etc.).
- Formato de prompt estructurado opcional con etiquetas [VISUAL], [SPEECH] y [SOUNDS] para el IC-LoRA.
- Generación sin censura (NSFW) gracias al LoRA Eros10 incorporado.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso (no aplica a un modelo de difusión de vídeo).

## Casos de uso

- Previsualización de guiones audiovisuales: el modelo puede generar clips de 4 a 8 pasos a partir de descripciones textuales detalladas, permitiendo a guionistas y directores visualizar escenas antes de rodar. La capacidad multi-shot permite simular cortes de cámara dentro de un mismo clip.
- Creación de contenido para redes sociales: generación rápida de vídeos cortos con audio sincronizado (diálogo y efectos) a partir de un prompt, adecuado para prototipado de anuncios o contenido viral.
- Animación de ilustraciones y personajes: el modo imagen-a-vídeo con el LoRA Img2Vid permite dar movimiento a personajes estáticos manteniendo coherencia facial, útil en animación 2D/3D y cómics.
- Doblaje y localización de vídeo: el modo audio-a-vídeo y las variantes con audio permiten generar labios sincronizados con una pista de voz, aplicable a doblaje automatizado de clips.
- Edición y retocado de vídeo existente: el IC-LoRA Detailer habilita vídeo-a-vídeo para aplicar transformaciones estilísticas o estructurales sobre material ya grabado sin rehacer la grabación.
- Prototipado de videojuegos y cinemáticas: generación de secuencias de vídeo de referencia para cinemáticas o tráilers internos, con control de cámara y composición multi-plano.
- Investigación en generación de vídeo sin censura: el modelo sirve como banco de pruebas para estudiar el comportamiento de LoRA NSFW fusionados y su impacto en la coherencia temporal y la calidad visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 166,9 GB, lo que sugiere que los pesos completos en FP8/GGUF requieren almacenamiento considerable; la VRAM dependerá de la cuantización GGUF concreta y de la resolución y duración del vídeo.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del modelo base (21B parámetros) y el text encoder (12B), se requiere hardware de gama alta; probablemente A100 80GB, H100 o múltiples RTX 4090.
- ¿Cabe en GPU consumer?: no disponible. Con cuantizaciones GGUF agresivas podría intentarse en RTX 4090 (24 GB), pero no hay confirmación del autor.
- Opciones de despliegue: ComfyUI (los ejemplos de la model card usan ComfyUI), llama.cpp/GGUF para los pesos cuantizados, y potencialmente otros runners compatibles con LTX Video.
- Latencia y throughput: no disponibles. El autor indica 4 pasos para generación rápida y 8 para mejor calidad, lo que sugiere latencias reducidas en comparación con modelos de difusión de 20-50 pasos, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LTX-2.5-uncensored-v1.1-FPpower (este) | 21B (base) | no disponible | unknown | GGUF/FP8 en HF | Compilación comunitaria con 5 LoRA fusionados |
| Lightricks/LTX-2.5 (base) | 21B | no disponible | no disponible | HF oficial | Modelo original sin fine-tunes NSFW |
| TenStrip/LTX2.3-10Eros | no disponible | no disponible | no disponible | HF | Fine-tune NSFW previo del mismo ecosistema |
| Otros modelos de vídeo open source (p. ej. Wan, HunyuanVideo) | no disponible | no disponible | varía | HF | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia "unknown": no se especifican los términos de uso comercial. Es imprescindible contactar con el autor o consultar la licencia del modelo base Lightricks/LTX-2.5 antes de cualquier uso en producción.
- Contenido NSFW: el modelo incorpora un LoRA explícito para contenido para adultos; no es apto para todos los públicos y su uso puede infringir las políticas de plataformas de distribución.
- Trazabilidad limitada: el autor no documenta los datos de entrenamiento de los LoRA fusionados, ni el proceso exacto de fusión, ni las versiones concretas de los adaptadores.
- Riesgo de alucinación visual: como todo modelo generativo de vídeo, puede producir artefactos, incoherencias temporales, deformaciones anatómicas y fallos de sincronización labial.
- Sin benchmarks publicados: no hay métricas objetivas de calidad (FVD, CLIP score, etc.) que permitan comparar con el modelo base u otras alternativas.
- Idiomas no especificados: se desconoce si el text encoder y el generador de audio soportan castellano u otros idiomas distintos del inglés.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad; el modelo es muy reciente y sin retroalimentación.
- El recuento de parámetros (21B) corresponde al safetensors del modelo base, no necesariamente al conjunto de pesos GGUF empaquetados, que pueden incluir componentes adicionales.
- Requisitos de hardware no documentados: la ausencia de guía de VRAM y de configuración recomendada dificulta el despliegue reproducible.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Senatorakin/LTX-2.5-uncensored-v1.1-FPpower
- Modelo base Lightricks/LTX-2.5: https://huggingface.co/Lightricks/LTX-2.5
- Modelo base TenStrip/LTX2.3-10Eros: https://huggingface.co/TenStrip/LTX2.3-10Eros
- Modelo base TenStrip/LTX2.3_DMD_Lora: https://huggingface.co/TenStrip/LTX2.3_DMD_Lora
- Repositorio de referencia FP8 del mismo autor (citado en la model card): https://huggingface.co/ChrisColeTech/LTX-2.5-uncensored-v1.1-FP8
