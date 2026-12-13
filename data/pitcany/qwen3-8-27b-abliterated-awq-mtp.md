# pitcany/Qwen3.8-27B-abliterated-AWQ-MTP

## Resumen

Qwen3.8-27B-abliterated-AWQ-MTP es una cuantización AWQ de 4 bits (W4A16) del modelo Qwen3.8-27B en su variante abliterated (sin mecanismos de rechazo), publicada por el usuario pitcany. El modelo base es JonathanColetti/Qwen3.8-27B-Uncensored, una abliteración en bf16 del Qwen3.8-27B original de Alibaba Qwen, y conserva el módulo MTP (multi-token prediction) para decodificación especulativa. Se distribuye con licencia Apache-2.0.

La relevancia de esta build es concreta: según el autor, es la única cuantización AWQ/W4A16 de un Qwen3.8-27B abliterated disponible en el momento de su publicación, y una de las dos únicas builds abliterated de cualquier formato que preservan el módulo MTP. Esto la convierte en una opción para servir el modelo en vLLM sobre GPUs Ampere con un camino de pesos de 4 bits rápido, algo que las alternativas GGUF, MLX, NVFP4, MXFP4, BF16 o INT8 no ofrecen en ese escenario.

Arquitectónicamente es un VLM híbrido de 64 capas (48 de atención lineal Qwen3_5GatedDeltaNet y 16 de atención completa intercaladas cada cuatro), torre de visión de 27 capas, contexto de 262.144 tokens y 27.356 millones de parámetros totales. El repositorio ocupa 19,6 GB y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5 híbrida (48 capas linear_attention + 16 full_attention), VLM con torre de visión de 27 capas |
| Parametros totales | 27.356.728.560 (27,36 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | AWQ W4A16 asimétrica, group size 128; vision tower, lm_head, mtp.* e in_proj_a/in_proj_b en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo es un transformer híbrido de la familia qwen3_5: 64 capas en total, de las cuales 48 usan atención lineal con Qwen3_5GatedDeltaNet y 16 usan atención completa, intercaladas cada cuatro capas. Incluye una torre de visión de 27 capas que se mantiene en bf16 tras la cuantización. El módulo MTP tiene una capa oculta (mtp_num_hidden_layers: 1) y se conserva sin cuantizar en model-mtp.safetensors, lo que permite decodificación especulativa con una longitud de aceptación medida de 2,96 sobre 3.

La cuantización se realizó con llm-compressor 0.13.0 aplicando AWQ + W4A16_ASYM con group size 128, calibrada con 128 muestras de 1.024 tokens procedentes de HuggingFaceH4/ultrachat_200k. Se dejaron deliberadamente en bf16 el conjunto de la torre de visión, lm_head, mtp.*, in_proj_a e in_proj_b (los escalares por cabeza de 48 anchos que gobiernan la delta rule, donde 4 bits resulta destructivo y no ahorra espacio). El smoothing v_proj a o_proj se omitió porque GQA hace que v_proj emita 1024 mientras o_proj recibe 6144, de modo que las formas no encajan para una escala por canal. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 262.144 tokens.
- Razonamiento con modo thinking, con etiquetas think, y sampling recomendado específico para ese modo.
- Comprensión de imágenes: descripción de formas y colores y lectura de texto incrustado en imágenes (verificado tras la cuantización).
- Tool calling / function calling con argumentos JSON correctos (verificado tras la cuantización).
- Recuperación de aguja en contexto largo: verificado con una prueba de needle retrieval de 250.060 tokens.
- Decodificación especulativa mediante MTP, con aceleración medida de 1,45x frente a MTP desactivado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Comportamiento sin rechazo (abliterated), orientado a contenido sin censura.

## Casos de uso

- Servicio de inferencia en producción sobre GPUs Ampere: la build W4A16 permite servir el modelo en vLLM con 9,37 GiB de pesos por GPU en TP=2, frente a 15,11 GiB de la versión FP8 oficial, lo que libera memoria para caché KV.
- Procesamiento de documentos largos con imágenes: con 262.144 tokens de contexto y torre de visión en bf16, se pueden ingerir contratos, informes o expedientes completos con figuras y tablas y hacer preguntas sobre ellos en una sola pasada.
- Asistentes conversacionales de alta concurrencia: la caché KV de 560.900 tokens permite 2,14x de concurrencia máxima a contexto completo respecto a FP8, adecuado para atender múltiples sesiones simultáneas sin degradar la latencia.
- Generación de código con tool calling: los argumentos JSON verificados y el soporte de function calling permiten integrarlo en pipelines que invocan APIs, ejecutan tests o consultan repositorios.
- Investigación sobre alineación y censura: al ser una variante abliterated, sirve para estudiar qué comportamientos se eliminan con la abliteración y cómo afecta la cuantización AWQ a esa eliminación.
- Despliegue en laboratorio con hardware de consumo: dos RTX 3090 en TP=2 sostienen el modelo con 84 t/s de mediana en single-stream, una configuración asequible para prototipado e investigación.
- Extracción de información de capturas y documentos escaneados: la lectura de texto incrustado en imágenes verificada tras la cuantización habilita tareas de OCR semántico y clasificación documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se midió perplejidad ni comparación de benchmarks contra la fuente bf16, y que la regresión de calidad por W4 no está cuantificada. Los únicos datos de rendimiento publicados son de throughput y memoria, medidos en 2x RTX 3090 con TP=2 y vLLM, single-stream (c=1), 600 tokens de salida y thinking desactivado:

| Metrica | Este modelo (W4A16) | FP8 oficial |
|---|---|---|
| Throughput c=1 | 84 t/s mediana (mejor 93) | 57 t/s |
| Pesos por GPU | 9,37 GiB | 15,11 GiB |
| Cache KV | 560.900 tokens | 266.537 tokens |
| Concurrencia maxima a 262.144 | 2,14x | 1,02x |
| Longitud de aceptacion MTP | 2,96 / 3 (~60%) | 2,80 |

| Estado de MTP | Mediana | Respecto a sin MTP |
|---|---|---|
| Desactivado | 57,9 t/s | 1,00x |
| Activado (funcionando) | 84 t/s | 1,45x |
| Activado pero pesos no cargados | 33 t/s | 0,57x |

El autor advierte que el throughput absoluto varía en torno a un 30% según la carga (95,9 t/s en texto expositivo frente a 74,3 t/s en prosa creativa en una medición con protocolo fijado), por lo que las cifras solo son comparables internamente.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,37 GiB de pesos por GPU en TP=2 con W4A16; el repo completo ocupa 19,6 GB en disco.
- GPUs recomendadas: RTX 3090 (verificado por el autor en configuración 2x con TP=2), y por extensión otras Ampere como A100; el camino W4A16 es especialmente relevante en Ampere según la model card.
- Cabe en GPU de consumo: sí, con dos RTX 3090 en tensor parallel; no se documenta una configuración de una sola GPU.
- Opciones de despliegue: vLLM (verificado, con --speculative-config para MTP), transformers; el formato compressed-tensors es compatible con el ecosistema vLLM. No se mencionan llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: 84 t/s de mediana en single-stream con MTP activo; 57,9 t/s sin MTP; con MTP mal cargado cae a 33 t/s. Desactivar MTP amplía la caché KV a 677.958 tokens (2,59x de concurrencia a 262.144).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | MTP | Licencia |
|---|---|---|---|---|---|
| Este modelo (pitcany) | 27,36 B | 262.144 | AWQ W4A16, safetensors | Sí | Apache-2.0 |
| JonathanColetti/Qwen3.8-27B-Uncensored | 27,36 B (no confirmado en la informacion) | no disponible | bf16 | Sí | no disponible |
| Qwen/Qwen3.8-27B (oficial) | 27,36 B (no confirmado en la informacion) | 262.144 | FP8 oficial | Sí | Apache-2.0 |
| Otras builds abliterated de Qwen3.8-27B | no disponible | no disponible | GGUF, MLX, NVFP4, MXFP4, BF16, INT8 | La mayoría no | no disponible |

La comparativa directa de rendimiento solo está disponible frente al FP8 oficial (ver tabla de benchmarks). Frente a las demás builds abliterated, la diferencia documentada es el formato: ninguna de las alternativas citadas ofrece un camino W4A16 rápido en vLLM sobre Ampere, y solo una de ellas además preserva MTP.

## Limitaciones y advertencias

- No usar decodificación greedy (temperature 0): el autor documenta un modo de repetición degenerada en el que el modelo repite la misma frase hasta agotar el límite de tokens sin emitir stop. Es reproducible y determinista.
- repetition_penalty de 1.05 incluido en generation_config.json para evitar el bucle; no bajarlo de 1.02. Temperatura 1.0 (por defecto) o 0.6, top_p 0.95, top_k 20.
- Regresión de calidad por cuantización no cuantificada: no se midió perplejidad ni benchmarks contra la fuente bf16; el autor advierte que W4 cuesta algo de precisión y que solo se verificó comportamiento, no calidad.
- MTP mal cargado degrada el rendimiento por debajo de no usar MTP (33 t/s frente a 57,9 t/s) y se manifiesta como una regresión de throughput sin error de carga; conviene verificar la carga de model-mtp.safetensors.
- Throughput dependiente de la carga en torno a un 30%: no comparar cifras absolutas con mediciones de otros entornos.
- Modelo abliterated: elimina los mecanismos de rechazo, lo que implica ausencia de salvaguardas de contenido y riesgos de uso indebido; requiere moderación externa en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; la cobertura multilingüe no está documentada.
- Licencia Apache-2.0 permite uso comercial, pero la build deriva de un modelo abliterated de terceros; conviene revisar los términos del modelo base.
- Repositorio sin descargas ni likes en el momento de la consulta, creado y actualizado el mismo día (13 de diciembre de 2026): trazabilidad y mantenimiento no contrastados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pitcany/Qwen3.8-27B-abliterated-AWQ-MTP
- Modelo base (abliterated bf16): https://huggingface.co/JonathanColetti/Qwen3.8-27B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Herramienta de cuantización llm-compressor: https://github.com/vllm-project/llm-compressor
- Dataset de calibración: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
