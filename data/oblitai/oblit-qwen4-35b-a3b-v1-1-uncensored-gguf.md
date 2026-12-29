# oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-GGUF

## Resumen
Oblit-Qwen4-35B-A3B-v1.1-Uncensored-GGUF es una colección de cuantizaciones GGUF del modelo multimodal Qwen4-35B-A3B con el comportamiento de rechazo (refusals) eliminado mediante técnicas de abliteración y decensura, publicada por el usuario oblitai. El modelo base es Qwen/Qwen4-35B-A3B, un modelo de arquitectura MoE con aproximadamente 55.518 millones de parámetros totales según los metadatos del Hub (de ahí el nombre A3B, que sugiere 35.000 millones con escala MoE activa). Incluye el proyector multimodal mmproj para tareas de image-text-to-text, así como el cabezal MTP (multi-token prediction) de Qwen para decodificación especulativa.

El modelo es relevante por su enfoque en eliminación de filtros de contenido para uso local en llama.cpp, Ollama y LM Studio, ofreciendo cuantizaciones desde IQ3_XXS (28,9 GB) hasta Q8_0 (59,4 GB) en 7 tamaños. Está orientado a desarrolladores que necesitan modelos capaces en imagen y texto sin restricciones de contenido impuestas por defecto, manteniendo licencia Apache 2.0. Soporta inglés y chino (en, zh).

El autor ofrece además endpoints compatibles con OpenAI en api.oblit.ai (modelo `oblit-35b`) con capa gratuita y tarifas de pago, y un portal web de prueba en oblit.ai/chat. El repositorio también contiene el proyector de imágenes y el cabezal especulativo MTP, lo que permite implementaciones de alta velocidad en GPU de consumo con memoria de sistema suficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) basada en transformer multimodal, con cabezal MTP para decodificación especulativa |
| Parametros totales | 55.518.065.792 (según metadatos del Hub); nombre de modelo sugiere familia 35B-A3B |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos) |
| Longitud de contexto | 32.768 tokens en los ejemplos de ejecución (`-c 32768`) |
| Tipos de cuantizacion | GGUF: IQ3_XXS, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (7 tamaños, de 28,9 GB a 59,4 GB); mmproj BF16 (0,9 GB); MTP Q8_0 (2,0 GB) y BF16 (3,8 GB) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio); pesos completos BF16 safetensors en el repositorio oblitai/Oblit-35B-A3B-v1.1 |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con capacidad multimodal image-text-to-text. El proceso de cuantización emplea imatrix para las cuantizaciones IQ, y se incluye el proyector visual mmproj en BF16 para el procesamiento de imágenes. La cuantización no modifica el proyector multimodal ni el cabezal MTP, según la model card: "el corte no tocó ninguno de ellos". El cabezal MTP permite decodificación especulativa para acelerar la inferencia en llama.cpp.

La modificación "uncensored" se realizó mediante abliteración y decensura (tags: abliterated, decensored, heretic), eliminando el comportamiento de rechazo del modelo alineado original. No se especifican en la información disponible detalles sobre el dataset de entrenamiento, número de tokens, ni procesos de RLHF/DPO del modelo base. El cabezal MTP utiliza los pesos actualizados por Qwen el 8 de diciembre.

## Capacidades
- Generación de texto en inglés y chino con razonamiento (tag: reasoning)
- Procesamiento de imágenes y texto (pipeline: image-text-to-text, mmproj BF16)
- Decodificación especulativa mediante cabezal MTP incluido
- Conversación multi-turno (tag: conversational)
- Comportamiento "uncensored" (abliterated, decensored, heretic) sin rechazos por defecto
- Compatible con endpoints estilo OpenAI (api.oblit.ai, modelo oblit-35b)
- Compatible con llama.cpp, Ollama y LM Studio (tags gguf, llama.cpp, ollama)
- Soporte de tool calling no confirmado explícitamente en la información disponible
- Capacidades de agente/multi-step reasoning no confirmadas explícitamente

## Casos de uso
- Generación creativa sin restricciones: el modelo ha sido purgado de rechazos, lo que permite aplicaciones de escritura creativa, guiones y narrativa sin bloqueos por contenido sensible, ejecutándose localmente con llama.cpp.
- Análisis de imagen en local: con el proyector mmproj (0,9 GB BF16) se pueden procesar imágenes y texto en tareas de descripción y VQA sobre hardware de consumer, sin enviar datos a servicios en la nube.
- Investigación en seguridad de IA: evaluar cómo la abliteración afecta la capacidad de seguimiento de instrucciones, conversación multi-turno (tag conversational) y alineación en modelos de 55B parámetros MoE.
- Despliegue en servidor local vía OpenAI API: el endpoint api.oblit.ai/v1 permite integrar el modelo en aplicaciones existentes usando clientes OpenAI, con modelo `oblit-35b` y tarifas de $0,08/M tokens entrada y $0,40/M salida.
- Razonamiento de contexto medio: con 32.768 tokens de contexto (`-c 32768`), puede mantener conversaciones largas o procesar documentos extensos en inglés o chino.
- Hosting descentralizado con pago en cripto: el proyecto oblit.ai/host permite a operadores con NVIDIA 16 GB (o 12 GB en Linux) servir el modelo y cobrar en SOL.
- Pruebas de decodificación especulativa: el cabezal MTP incluido permite comparar rendimiento con y sin speculative decoding en llama.cpp.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (según tabla del autor, tamaños tras descargar la tabla de tokens de Qwen4 fuera de VRAM):
  - IQ3_XXS: 14,4 GB (16 GB de VRAM; "claramente más débil")
  - Q3_K_M: 17,5 GB (20 GB de VRAM)
  - IQ4_XS: 19,5 GB (24 GB de VRAM, recomendado con margen para contexto largo)
  - Q4_K_M: 21,9 GB (24 GB de VRAM)
  - Q5_K_M: 25,4 GB (32 GB de VRAM)
  - Q6_K: 27 GB (32 GB de VRAM)
  - Q8_0: 37,6 GB (48 GB de VRAM)
- GPUs mencionadas en pruebas del autor: RTX 5080, RTX 5070 Ti, RTX 50 (NVFP4 para Basalt con archivo específico)
- En consumer GPU: sí, a partir de 16 GB VRAM con IQ3_XXS o IQ4_XS en 24 GB (RTX 4090, 3090, etc.)
- Opciones de despliegue: llama.cpp (b13602 probado), Ollama, LM Studio; servidor: `llama-server -hf oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-GGUF:IQ4_XS`
- Ajustes de memoria: `--moe-cache-fit -lm mmap` en GPU de 16 GB con ~23 GB de memoria RAM libre
- Latencia y throughput medidos por el autor: RTX 5080 con `--moe-cache-fit -lm mmap` 117–140 tok/s en preguntas distintas, 163–166 tok/s en preguntas repetidas, 27 tok/s en la primera respuesta; servidor dual Xeon E5-2680 v4 + RTX 5070 Ti con 23 GB libres pasó de 49 a 105 tok/s en 20 preguntas distintas (última 59 tok/s); con 14 GB libres: 12–82 tok/s (mediana 52). Con 18 GB libres sin `-lm mmap` el autor agotó la memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oblit-Qwen4-35B-A3B-v1.1-Uncensored | 55.518.065.792 totales (MoE) | 32.768 (según ejemplos) | sin benchmarks publicados | Apache 2.0 | GGUF en HF; endpoint api.oblit.ai; repo BF16 en oblitai/Oblit-35B-A3B-v1.1 |
| Qwen/Qwen4-35B-A3B (base) | ~55B totales MoE | no disponible en la info | con comportamiento de rechazo activo | Apache 2.0 | Hugging Face |
| Otros modelos de la familia Qwen4 similares | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El modelo ha sido abliterated/decensored: no aplica filtros de contenido por defecto, lo que implica riesgo de generar contenido sensible, sesgado o inapropiado sin advertencia; el autor advierte que los archivos en HF no tienen filtro, mientras que su servicio hosted sí aplica uno para contenido sexual con menores.
- Solo idiomas en y zh: calidad en otros idiomas (incluido español) no está garantizada ni documentada.
- Riesgo de alucinación inherente a los LLMs, agravado por el proceso de abliteración, que puede degradar la adherencia a instrucciones.
- Contexto limitado a 32.768 tokens en los ejemplos; no se confirma soporte de ventanas mayores.
- La cuantización IQ3_XXS se describe como "claramente más débil" según el autor.
- Tamaño de repositorio 280,3 GB; requiere disco rápido pues llama.cpp lee la tabla de tokens de 20.000 millones de números desde disco.
- En tarjetas de 16 GB con memoria de sistema insuficiente la velocidad puede caer drásticamente (12–82 tok/s frente a 105 tok/s con 23 GB libres).
- Licencia Apache 2.0 en el repo, pero los pesos derivados de Qwen4 están sujetos a la licencia del modelo base (enlace a LICENSE de Qwen4-35B-A3B).
- Descargas: 39.061 y solo 2 likes, lo que indica adopción aún limitada en la comunidad.

## Enlaces
- Repositorio GGUF: https://huggingface.co/oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Pesos completos BF16: https://huggingface.co/oblitai/Oblit-35B-A3B-v1.1
- Versión NVFP4 para RTX 50: https://huggingface.co/oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-Basalt
- Chat web del autor: https://oblit.ai/chat
- Space de Hugging Face: https://huggingface.co/spaces/oblitai/uncensored-chat
- API: https://api.oblit.ai/v1 (clave gratuita en https://oblit.ai/api)
- Hosting: https://oblit.ai/host
- Mediciones de VRAM: https://oblit.ai/qwen4-35b-vram
- Mediciones `--moe-cache-fit`: https://oblit.ai/moe-cache-fit
- llama.cpp: https://github.com/ggml-org/llama.cpp
