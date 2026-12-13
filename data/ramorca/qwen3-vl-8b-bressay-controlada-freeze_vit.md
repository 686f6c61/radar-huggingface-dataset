# ramorca/qwen3-vl-8b-bressay-controlada-freeze_vit

## Resumen

El modelo `ramorca/qwen3-vl-8b-bressay-controlada-freeze_vit` es un ajuste fino mediante LoRA del checkpoint base `Qwen/Qwen3-VL-8B-Instruct`, publicado por el usuario ramorca en Hugging Face. Su propósito es la transcripción de texto manuscrito en portugués brasileño, concretamente redacciones escolares del dataset BRESSAY. El modelo conserva la arquitectura multimodal del Qwen3-VL original (transformer con torre de visión) y añade adaptadores LoRA sobre las proyecciones de atención y del bloque MLP, manteniendo el codificador visual congelado durante el entrenamiento.

El ajuste se realizó sobre 19.561 muestras de entrenamiento del split `training` de BRESSAY, con validación sobre 256 líneas del split `validation`. La receta emplea LoRA con r=16, alpha=32, dropout de 0,05, learning rate de 1e-4, scheduler coseno con warmup del 5 % y dos épocas. El resultado es un adaptador especializado en una tarea muy concreta de OCR de escritura manual, no un modelo de propósito general.

Es relevante por su carácter de experimento reproducible y acotado: documenta la receta completa, el hash del dataset y las métricas de validación. Sin embargo, los resultados obtenidos son modestos (exactitud de validación del 13,28 % y CER de 0,213), lo que sugiere que la especialización no ha alcanzado un rendimiento de producción. El repositorio ocupa 17,5 GB y contiene pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL) con torre de visión; ajuste LoRA sobre el modelo base |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del Qwen3-VL-8B-Instruct base) |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible de forma explicita; la tarea de ajuste es portugues brasileno |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-VL-8B-Instruct`, un transformer multimodal con codificador visual y lenguaje. Sobre esa base se aplica un ajuste LoRA con rango 16, alpha 32 y dropout 0,05 sobre los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. La torre de visión permanece congelada (`freeze_vit=True`), de modo que el entrenamiento solo actualiza los adaptadores de las capas de lenguaje. La resolución de imagen se mantiene en el valor por defecto del modelo base (mínimo 1024 px, máximo 16.777.216 px).

El entrenamiento usó 19.561 muestras del dataset BRESSAY (recortes de línea del split `training`, con hash sha256 documentado) y dos épocas con learning rate 1e-4, scheduler coseno y warmup del 5 %. Se emplearon tres plantillas de prompt (faithful, simple, strict) y la evaluación se hizo con la plantilla faithful, que pide transcribir fielmente el texto manuscrito sin explicaciones. No se documentan fases de RLHF ni DPO; el ajuste es supervisado sobre pares imagen-texto.

## Capacidades

- Transcripción de texto manuscrito en portugués brasileño a partir de imágenes de líneas de redacción.
- Procesamiento multimodal: entrada de imagen y texto, salida de texto.
- Generación de transcripciones en modo "faithful", devolviendo solo el texto transcrito sin comentarios adicionales.
- Capacidad heredada del modelo base Qwen3-VL-8B-Instruct para tareas generales de visión-lenguaje, aunque no evaluada en esta ficha.
- Soporte de tool calling y agentes: no verificado en este ajuste concreto.
- Capacidades multilingües: no documentadas para este ajuste; la especialización es en portugués brasileño.

## Casos de uso

- Digitalización de redacciones escolares: el modelo puede transcribir líneas manuscritas de exámenes o cuadernos en portugués brasileño, aunque el CER de 0,213 exige revisión humana posterior.
- Preservación de archivos manuscritos: útil como primer paso de un pipeline de OCR para convertir documentos históricos o escolares en texto editable, combinado con corrección ortográfica.
- Investigación en OCR de escritura manual: sirve como punto de partida reproducible para experimentar con LoRA sobre Qwen3-VL y comparar recetas de ajuste.
- Evaluación de datasets de transcripción: permite medir el rendimiento de un ajuste LoRA sobre BRESSAY y contrastarlo con otros modelos.
- Prototipado de asistentes educativos: integrado en una aplicación que ayude a profesores a revisar redacciones, siempre con validación humana dada la exactitud limitada.
- Generación de datos sintéticos de entrenamiento: las transcripciones pueden usarse como etiquetas preliminares para ampliar corpus, filtrando por confianza.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Mejor epoca | 2 |
| Exactitud de validacion | 0,1328125 (13,28 %) |
| CER de validacion | 0,21268855864479105 (21,27 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las métricas anteriores son las únicas reportadas por el autor y corresponden a la tarea específica de transcripción sobre 256 líneas de validación de BRESSAY.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 8.767 millones de parámetros, en fp16 se requieren aproximadamente 17,5 GB solo para pesos, más memoria para activaciones y torre de visión.
- En cuantización de 8 bits, la estimación ronda los 9-10 GB; en 4 bits, alrededor de 5-6 GB, aunque el repositorio no incluye variantes cuantizadas.
- GPU recomendadas: A100 40 GB, H100 80 GB o RTX 4090 24 GB para fp16; GPUs consumer de 12-16 GB podrían funcionar con cuantización, no verificada.
- Opciones de despliegue: al ser safetensors de un modelo Qwen3-VL, es compatible con frameworks que soporten dicha arquitectura (vLLM, TGI, transformers), aunque no se documenta compatibilidad con llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ramorca/qwen3-vl-8b-bressay-controlada-freeze_vit | 8,77 B | no disponible | Transcripcion manuscrita (BRESSAY) | no disponible | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct | ~8 B | no disponible en esta ficha | Vision-lenguaje general | no disponible en esta ficha | Hugging Face |
| Otros ajustes LoRA sobre Qwen3-VL para OCR | no disponible | no disponible | OCR / transcripcion | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Exactitud de validación baja (13,28 %) y CER elevado (21,27 %): no es apto para producción sin revisión humana.
- Especializado en un único dataset (BRESSAY) y en portugués brasileño; su generalización a otros dominios o idiomas no está verificada.
- La licencia no está disponible, lo que impide confirmar si se permite uso comercial.
- El modelo base Qwen3-VL puede heredar sesgos de sus datos de entrenamiento; no se documentan evaluaciones de sesgo para este ajuste.
- Riesgo de alucinación en la transcripción: el modelo podría inventar palabras o caracteres no presentes en la imagen.
- El repositorio no incluye variantes cuantizadas ni documentación de despliegue, lo que dificulta su uso en entornos con recursos limitados.
- El hash del dataset y la receta están documentados, pero no se especifica la composición completa del corpus ni el proceso de filtrado.

## Enlaces

- Hugging Face: https://huggingface.co/ramorca/qwen3-vl-8b-bressay-controlada-freeze_vit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Dataset BRESSAY: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
