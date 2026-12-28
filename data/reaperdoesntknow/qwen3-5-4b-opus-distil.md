# reaperdoesntknow/Qwen3.5-4B-Opus-Distil

## Resumen
Qwen3.5-4B-Opus-Distil es un ajuste fino (finetune) del modelo Qwen3.5-4B de Qwen, publicado por el usuario reaperdoesntknow en Hugging Face y convertido a formato GGUF con Unsloth. Se trata de una variante destilada ("Opus-Distil") del modelo base, aunque la model card no detalla el procedimiento de destilación ni el profesor empleado. La arquitectura subyacente es un transformer de tipo vision-language model, conforme a la etiqueta "vision-language-model" del repositorio.

El modelo resuelve la necesidad de ejecutar un model rolingüe multimodal de aproximadamente 4,2 mil millones de parámetros en entornos locales mediante llama.cpp, con un fichero cuantizado Q4_K_M y un proyector multimodal BF16. Su relevancia actual radica en que combina una ventana de contexto amplia del linaje Qwen3.5 con un formato GGUF ligero (3,4 GB de repositorio), lo que permite inferencia en GPU de gama consumer y CPU. La model card no aporta información sobre contexto, licencia ni idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer vision-language model (según etiquetas del repositorio); detalles internos no disponibles |
| Parámetros totales | 4.205.751.296 (~4,2 B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M y BF16 (proyector multimodal mmproj) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-4B, un transformer multimodal del linaje Qwen3.5, y se presenta como un ajuste fino "Opus-Distil". La model card indica únicamente que el ajuste fino y la conversión a GGUF se realizaron con Unsloth, que aceleró el entrenamiento "2x". No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o RL de algún tipo.

Los artefactos publicados son dos ficheros GGUF: uno principal cuantizado en Q4_K_M (`unsloth_Qwen3.5-4B__project-opus-distil_1783098194.Q4_K_M.gguf`) y un proyector multimodal `BF16-mmproj.gguf` que habilita el procesamiento de imágenes mediante `llama-mtmd-cli`. No hay más detalle arquitectónico en la información disponible.

## Capacidades
- Generación de texto conversacional (etiqueta "conversational").
- Procesamiento multimodal de imágenes mediante el proyector mmproj y `llama-mtmd-cli` (etiqueta "vision-language-model").
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que sugiere despliegue vía API compatible con OpenAI.
- Uso con plantilla Jinja mediante `--jinja` en `llama-cli` y `llama-mtmd-cli`.
- Capacidades de razonamiento, código y matemáticas del modelo base Qwen3.5-4B: no documentadas explícitamente en la model card.
- Etiquetas think del modelo base: no se mencionan en la información disponible.
- Tool calling / function calling: no documentado.
- Idiomas: no disponibles.

## Casos de uso
- Asistente conversacional local: desplegable con `llama-cli` o `llama-server` con `--jinja` sobre GGUF Q4_K_M de ~2,5 GB efectivos, adecuado para equipos con 8-12 GB de VRAM.
- Análisis de imágenes en local: mediante `llama-mtmd-cli` y el proyector BF16, útil para descripción de capturas, extracción de texto de capturas de pantalla o clasificación visual sin servicios en la nube.
- Prototipado de agentes con tool calling (si el base lo soporta; no documentado): la etiqueta "endpoints_compatible" permite conectar el modelo a frameworks de orquestación mediante API compatible con OpenAI.
- Generación de código asistida en IDE: el linaje Qwen3.5-4B está orientado a tareas de programación; el GGUF Q4_K_M ofrece latencia baja para autocompletado y revisión en local.
- Evaluación de destilaciones: útil como referencia comparativa para investigadores que quieran medir el efecto de la destilación "Opus" frente a Qwen3.5-4B original.
- Despliegue en entornos sin GPU: al ser GGUF cuantizado (~3 GB), permite inferencia en CPU en portátiles o servidores de bajo presupuesto.
- Chatbot multilingüe (si el base lo soporta; no documentado): no hay confirmación de idiomas en la ficha del autor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada en inferencia: ~3 GB para el fichero Q4_K_M en texto; añadir ~200-400 MB adicionales para el proyector mmproj BF16 en modo multimodal (estimación basada en el tamaño del repositorio y el número de parámetros; no publicada por el autor).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para margen amplio; A100/H100 innecesarias para este tamaño.
- GPU consumer: sí cabe en GPUs de 6 GB o superiores (Q4_K_M); también en CPU con llama.cpp.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`, `llama-mtmd-cli`), y presumiblemente LM Studio, Ollama u otros wrappers GGUF; Unsloth para reentrenamiento o cuantización adicional.
- Latencia y throughput: no publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Opus-Distil | ~4,2 B | No disponible | No disponible | GGUF | Destilación comunitaria en GGUF |
| Qwen3.5-4B (base) | ~4,2 B | No disponible en esta ficha | No disponible en esta ficha | Safetensors / varias | Modelo origen del finetune |
| Qwen3-VL-4B (tamaño similar) | ~4 B | No disponible en esta ficha | No disponible en esta ficha | Safetensors / GGUF | Alternativa multimodal comparable por tamaño |
| Gemma 3 4B IT | ~4 B | No disponible en esta ficha | No disponible en esta ficha | Safetensors / GGUF | Alternativa multimodal de 4 B |

Los datos de los modelos comparativos no proceden de la información proporcionada en esta búsqueda; se incluyen como referencias de categoría. Solo Qwen3.5-4B-Opus-Distil tiene cifras verificadas en esta ficha (parámetros y formato).

## Limitaciones y advertencias
- La licencia no está indicada en la model card; antes de uso comercial hay que consultar los términos heredados de Qwen3.5-4B en Hugging Face.
- No hay información sobre idiomas, por lo que el rendimiento multilingüe no está garantizado.
- No hay información sobre longitud de contexto; asumir un límite estándar del linaje Qwen3.5 sin verificación puede provocar truncamientos inesperados.
- Al ser un finetune comunitario con 1 like y ~7.000 descargas, no existe validación externa de calidad; el riesgo de alucinación y de deriva respecto al base es notable en dominios técnicos.
- La cuantización Q4_K_M introduce pérdida de precisión frente al base en tareas de razonamiento complejo o matemáticas. Solo se publica Q4_K_M, sin variantes Q5/Q6/Q8.
- El proyector multimodal BF16 añade dependencia del fichero mmproj; no se documentan pruebas de calidad de alineación visual.
- El autor no confirma explícitamente soporte de tool calling ni agentes; usar la etiqueta "endpoints_compatible" como pista, no como garantía.
- No se describen técnicas de seguridad (moderación, jailbreak resistance); no apto para producción en dominios regulados sin evaluación adicional.

## Enlaces
- Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-4B-Opus-Distil
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- llama.cpp (implícito por formato GGUF): https://github.com/ggml-org/llama.cpp
