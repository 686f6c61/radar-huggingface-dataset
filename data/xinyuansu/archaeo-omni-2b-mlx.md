# XinyuanSu/Archaeo-Omni-2B-MLX

## Resumen

Archaeo-Omni-2B-MLX es un modelo multimodal de tipo any-to-any publicado por XinyuanSu sobre el modelo base balllvin/LFM3-Omni-2B-Abliterated-NVFP4-MLX, a su vez derivado de la familia LFM3-Omni de 2B parámetros. Se distribuye en formato MLX con cuantización NVFP4 de 4 bits y está orientado a tareas de arqueología, arqueometría y patrimonio cultural, según las etiquetas de la model card.

El modelo hereda la arquitectura de LFM3-Omni, un transformer multimodal con entrada y salida en múltiples modalidades (texto, imagen y audio, según el pipeline any-to-any declarado), y añade un ajuste fino específico para el dominio arqueológico. La variante "Abliterated" del modelo base indica que se han aplicado técnicas de abliteración para reducir los mecanismos de rechazo del modelo original.

Su relevancia es acotada: es un modelo experimental de investigación, no un modelo de producción. Requiere acceso restringido (gated) en Hugging Face, solo soporta inglés y la cuantización NVFP4/MLX limita su despliegue al ecosistema Apple Silicon y a hardware compatible con MLX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (familia LFM3-Omni) |
| Parámetros totales | 2B (según nombre del modelo) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4, 4 bits |
| Idiomas soportados | en (inglés) |
| Licencia | lfm1.0 (licencia LFM 1.0, "other" en la plataforma) |
| Formato de pesos | MLX (cuantizado NVFP4), con custom_code |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia LFM3-Omni en su variante de 2B parámetros, descrita en la model card como multimodal any-to-any, es decir, con capacidad de aceptar y producir contenido en más de una modalidad (texto e imagen, y presumiblemente audio por la nomenclatura Omni, aunque la información disponible no detalla las modalidades exactas). El modelo base emplea cuantización NVFP4 (formato de 4 bits para pesos) y fue convertido a MLX para ejecución en Apple Silicon.

Sobre ese base se aplicó un ajuste fino orientado a arqueología y arqueometría (etiquetas "archaeology", "archaeometry", "cultural-heritage"). La variante de la que desciende, LFM3-Omni-2B-Abliterated, incluye una etapa de abliteración que suprime direcciones de activación asociadas a rechazos, lo que modifica el comportamiento de seguridad del modelo original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se usaron RLHF o DPO.

## Capacidades

- Generación de texto multimodal any-to-any (entrada y salida en varias modalidades; pipeline declarado: any-to-any).
- Procesamiento de imágenes, presumiblemente orientado a documentación de patrimonio y materiales arqueológicos.
- Razonamiento y descripción de contenido visual en contexto arqueológico.
- Capacidad de conversación multi-turno en inglés.
- Modelo "abliterated": presenta una tendencia reducida a rechazar peticiones en comparación con el modelo original.
- Pensamiento en cadena y tool calling: no disponible en la información proporcionada.
- Multilingüe: limitado al inglés ("en").

## Casos de uso

- Catalogación asistida de artefactos: a partir de fotografías de piezas arqueológicas, el modelo puede generar descripciones textuales estructuradas para fichas de catálogo, aprovechando su naturaleza multimodal y el ajuste fino en dominio.
- Arqueometría documental: apoyar la extracción de información de imágenes de láminas de laboratorio (por ejemplo, micrografías o secciones de materiales) para preinformes de investigación exploratoria.
- Análisis preliminar de materiales de campo: procesar fotografías tomadas in situ (estratigrafía, cerámica, lítica) para generar anotaciones textuales que luego revisa un arqueólogo.
- Generación de borradores de informes de excavación: convertir las notas visuales y textuales en párrafos descriptivos en inglés que sirvan de base para Publicaciones internas.
- Educación y divulgación de patrimonio: responder preguntas sobre imágenes de bienes culturales en aplicaciones interactivas de museo o de aula, siempre con revisión humana.
- Investigación exploratoria en modelos ligeros: servir como punto de partida para experimentos con modelos multimodales pequeños en entornos MLX/Apple Silicon, gracias a los 2B de parámetros y su cuantización 4-bit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 2B de parámetros en NVFP4 (4 bits), el peso ocupa aproximadamente 1-1,5 GB, más overhead de activaciones y KV-cache; funciona cómodamente en entornos con 8 GB de memoria unificada.
- Hardware objetivo principal: Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra), dado que el formato es MLX y la cuantización NVFP4 está pensada para el ecosistema de Apple.
- GPU CUDA: no es el objetivo del formato; se requeriría conversión a otro formato de pesos no disponible.
- Opciones de despliegue: librería MLX (Python, mlx-lm / mlx-vlm según soporte), con custom_code. No disponible para vLLM, llama.cpp, Ollama o TGI en el formato publicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Archaeo-Omni-2B-MLX | 2B | no disponible | any-to-any | lfm1.0 | Gated, MLX/NVFP4 |
| Modelo base LFM3-Omni 2B (original de la familia) | 2B | no disponible | any-to-any | lfm1.0 | Público en HF |
| balllvin/LFM3-Omni-2B-Abliterated-NVFP4-MLX | 2B | no disponible | any-to-any | lfm1.0 | Público en HF |

La comparativa con otros modelos de tamaño similar (por ejemplo, Qwen2-VL-2B, InternVL-2B o Gemma 3 4B) no está disponible en la información proporcionada, ya que no hay datos de benchmarks ni de capacidades verificables de esta ficha.

## Limitaciones y advertencias

- Riesgo de alucinación elevado en tareas arqueométricas: el modelo es un ajuste fino de 2B parámetros sin benchmarks publicados; no debe usarse como fuente de diagnóstico o datación sin validación humana.
- La variante "abliterated" elimina mecanismos de seguridad; esto implica mayor probabilidad de respuestas problemáticas y responsabilidad total del usuario en la supervisión de salidas.
- Idioma limitado al inglés; no consta soporte de castellano ni de otros idiomas.
- Contexto y longitud máxima no disponibles en la información publicada, lo que impide garantizar funcionamiento con documentos largos.
- Licencia LFM 1.0: consultar términos exactos (requisitos de atribución y posible restricción de uso comercial) antes de cualquier despliegue. Acceso restringido en Hugging Face (gated).
- Formato MLX/NVFP4 limita el despliegue a Apple Silicon; no hay versiones GGUF o safetensors estándar para CUDA en esta publicación.
- Uso exclusivamente de investigación según las etiquetas del modelo; adecuación para producción no verificada.

## Enlaces

- Hugging Face: https://huggingface.co/XinyuanSu/Archaeo-Omni-2B-MLX
- Modelo base: https://huggingface.co/balllvin/LFM3-Omni-2B-Abliterated-NVFP4-MLX
