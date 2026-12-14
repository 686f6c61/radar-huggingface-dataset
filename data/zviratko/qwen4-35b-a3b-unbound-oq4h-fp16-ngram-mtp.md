# zviratko/Qwen4-35B-A3B-Unbound-oQ4h-fp16-ngram-mtp

## Resumen

Qwen4-35B-A3B-Unbound-oQ4h-fp16-ngram-mtp es una cuantización de 4 bits del fine-tune Unbound de Qwen4 35B A3B, publicada por el usuario zviratko. El modelo original es un transformer de tipo mezcla de expertos (MoE) desarrollado por Qwen, con un total de 35 000 millones de parámetros y aproximadamente 3 000 millones activos por token (de ahí la denominación A3B), orientado a tareas de visión-lenguaje (pipeline image-text-to-text). El fine-tune Unbound, de nokeepai, es una variante "uncensored" del modelo base.

La relevancia de esta ficha concreta reside en el formato de cuantización: emplea codificación trellis (oQh) con nivel oQ 4, rotación de Hadamard, tamaño de grupo 64 y dtype FP16, manteniendo sin cuantizar la torre de visión, la cabeza de predicción multi-token (MTP) y la tabla de embeddings n-gram (PLE). El objetivo es ejecutar el modelo en Apple Silicon mediante el runtime oMLX, con un tamaño en disco de 59,9 GB y un consumo de memoria residente de 22,9 GB cuando se activa la descarga de la tabla PLE a SSD.

El modelo está pensado para desarrolladores que quieran desplegar localmente un MoE multimodal de gran tamaño en hardware Apple, aceptando la dependencia de un runtime no estándar (oMLX con soporte oQh v2) y la ausencia, por ahora, de mediciones publicadas frente al modelo en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal visión-lenguaje, con cabeza MTP y tabla de embeddings n-gram (PLE) |
| Parametros totales | 35 000 millones (denominación 35B; recuento sin verificar) |
| Parametros activos | ~3 000 millones (denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ nivel 4 (oQh, trellis-coded), grupo 64, rotación Hadamard, imatrix; torre de visión, cabeza MTP y tabla n-gram en FP16 sin cuantizar |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato oMLX/oQh v2, requiere runtime específico) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35 000 millones de parámetros totales y unos 3 000 millones activos por token, según la nomenclatura del autor. Incorpora una torre de visión (pipeline image-text-to-text), una cabeza de predicción multi-token (MTP) para decodificación acelerada y una tabla de embeddings n-gram de gran tamaño (PLE). El fine-tune Unbound de nokeepai modifica el comportamiento del modelo base hacia una variante sin censura; no se dispone de detalles sobre la composición del dataset de ese fine-tune ni sobre si se empleó RLHF o DPO.

La contribución técnica de esta publicación es la cuantización: se aplica oQ nivel 4 con codificación trellis, rotación de Hadamard e imatrix sobre los pesos del transformer, mientras que la torre de visión, la cabeza MTP y la tabla n-gram se conservan en FP16. El autor verificó que la tabla n-gram (20 500 millones de valores) se convierte de BF16 a FP16 con un 99,998 % de valores exactos, sin desbordamientos y con un error RMS relativo de 4e-10. La cabeza MTP se comprobó tensor a tensor contra la versión actualizada de Qwen de diciembre de 2026 (commit e45bb95) y resultó idéntica byte a byte antes de cuantizarse. No se han publicado mediciones de calidad frente al modelo en BF16; la model card indica que están en curso.

## Capacidades

- Generación de texto y razonamiento: el modelo razona por defecto; el modo thinking puede desactivarse por petición mediante el parámetro de plantilla de chat con esfuerzo de razonamiento "off".
- Comprensión de imágenes: pipeline image-text-to-text con torre de visión conservada en FP16.
- Decodificación acelerada mediante cabeza de predicción multi-token (MTP), activable en el runtime.
- Modelado de lenguaje asistido por tabla de embeddings n-gram (PLE) de gran tamaño.
- Comportamiento sin censura (variante Unbound), orientado a usos donde el modelo base aplicaría rechazos.
- Capacidades multilingües: limitadas al inglés según la model card.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local multimodal en Apple Silicon: el modelo permite ejecutar un MoE de 35B con visión en un Mac con memoria unificada, gracias al tamaño de 59,9 GB en disco y 22,9 GB residentes con la tabla PLE descargada a SSD.
- Análisis de documentos con imágenes: al combinar torre de visión y generación de texto, puede describir, resumir o extraer información de capturas, diagramas y páginas escaneadas en flujos locales sin conexión.
- Prototipado de asistentes conversacionales sin restricciones de contenido: la variante Unbound resulta adecuada para investigación sobre comportamiento del modelo y evaluación de sesgos, donde se necesita observar respuestas sin filtros.
- Evaluación de técnicas de cuantización: sirve como caso de estudio para medir el impacto de oQh de 4 bits con rotación de Hadamard sobre un MoE multimodal, comparando contra el BF16 cuando el autor publique las mediciones.
- Desarrollo y pruebas de runtimes: útil para validar el soporte oQh v2 de oMLX (issue jundot/omlx#6211) y el rendimiento de MTP en hardware Apple.
- Experimentación con decodificación especulativa: la cabeza MTP conservada permite probar estrategias de decodificación multi-token en local, comparando latencia con y sin MTP activado.
- Generación de descripciones de imágenes para catalogación: en entornos con requisitos de privacidad, el procesamiento puede realizarse íntegramente en el equipo del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las mediciones frente al modelo en BF16 están en curso y se añadirán próximamente. El autor solo aporta datos de fidelidad de la conversión: 99,998 % de valores exactos en la tabla n-gram, error RMS relativo de 4e-10 y verificación byte a byte de la cabeza MTP.

## Requisitos de hardware

- Memoria residente: 22,9 GB en oMLX con la descarga de la tabla PLE a SSD activada; sin esa opción, el requisito de RAM aumenta de forma significativa por la tabla n-gram en FP16.
- Tamaño en disco: 59,9 GB.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente para alojar los 22,9 GB residentes más el contexto y el resto de estados de inferencia; se recomienda un equipo con al menos 32 GB de memoria unificada.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este formato, que depende del runtime oMLX para Apple Silicon.
- Opciones de despliegue: exclusivamente oMLX con soporte oQh v2 (trellis-coded weights, jundot/omlx#6211). mlx-lm y mlx-vlm estándar no pueden cargarlo; vLLM, llama.cpp, Ollama y TGI no son compatibles con este formato.
- Configuración recomendada: activar trust_remote_code para el tokenizer de Qwen4, activar qwen4_ple_ssd_offload y habilitar MTP para decodificación más rápida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-oQ4h-fp16-ngram-mtp (esta ficha) | 35B totales, ~3B activos | no disponible | Apache 2.0 | oMLX únicamente (formato oQh v2) |
| nokeepai/Qwen4-35B-A3B-Unbound (modelo base del fine-tune) | 35B totales, ~3B activos | no disponible | Apache 2.0 | safetensors estándar, presumiblemente BF16 |
| Qwen/Qwen4-35B-A3B (modelo original) | 35B totales, ~3B activos | no disponible | Apache 2.0 | safetensors estándar |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La model card es preliminar: no hay mediciones de calidad frente al modelo en BF16, por lo que se desconoce la degradación introducida por la cuantización de 4 bits.
- Dependencia crítica de un runtime no estándar: requiere oMLX con soporte oQh v2; mlx-lm y mlx-vlm estándar no pueden cargar los pesos, lo que limita la portabilidad.
- Idioma: solo inglés según la model card; el rendimiento en castellano no está garantizado.
- Variante sin censura: el fine-tune Unbound elimina los rechazos del modelo base, lo que incrementa el riesgo de generar contenido dañino, sesgado o inexacto; no es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se ha evaluado específicamente en esta cuantización.
- Longitud de contexto no documentada: no se puede planificar el uso en tareas de contexto largo sin verificar la configuración del modelo base.
- El recuento de parámetros figura como no verificado en los metadatos de Hugging Face; los tamaños de 35B y 3B activos provienen de la nomenclatura del autor.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base de Qwen y del fine-tune Unbound antes de un uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 13 de diciembre de 2026; se trata de una publicación muy reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/zviratko/Qwen4-35B-A3B-Unbound-oQ4h-fp16-ngram-mtp
- Modelo base del fine-tune: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Commit de la cabeza MTP actualizada: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Runtime oMLX: https://github.com/jundot/omlx
- Issue de soporte oQh v2: jundot/omlx#6211
