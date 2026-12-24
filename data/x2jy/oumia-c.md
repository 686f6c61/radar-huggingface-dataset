# x2jy/Oumia.c

## Resumen

Oumia.c es un modelo de generacion de texto en formato GGUF derivado de Qwen2.5-3B-Instruct, publicado por el usuario x2jy en Hugging Face. La model card lo presenta como una familia de variantes pensadas para despliegue en movil y CPU, resultado de un proceso de destilacion con datos generados por modelos fuertes, ajuste LoRA en CPU, fusion de adaptadores y cuantizacion posterior. El repositorio agrupa multiples artefactos: modelos de 3B para codigo y razonamiento, variantes multimodales basadas en Qwen2.5-VL y Moondream2, y configuraciones de agente local.

La relevancia reside en que empaqueta un asistente de codigo y razonamiento de bajo peso (ficheros GGUF de 1,7 GiB en Q3_K_M) cargable con llama.cpp sin modificaciones, y anade variantes con vision. El modelo base ofrece arquitectura Transformer con 3.000 millones de parametros y ventana de contexto de 32.768 tokens, aunque la model card no documenta estos datos explicitamente y recomienda contextos de 2048 tokens en las pruebas con vision.

El repositorio tiene 5.123 descargas y 20,6 GB de tamano total, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen2.5-3B-Instruct); variantes multimodales basadas en Qwen2.5-VL-3B, Moondream2 y Qwen3VL-2B |
| Parametros totales | 3B en las variantes principales (segun nombre del modelo base); 2B y 4B en algunas variantes derivadas |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card para el modelo de texto; las pruebas con vision usan -c 2048 y --image-max-tokens 512 |
| Tipos de cuantizacion | Q3_K_M (variantes de texto de 3B), Q4_K_M (variantes de 2B/3B/4B y vision), proyecciones mmproj en BF16 y F16 |
| Idiomas soportados | no disponible en la informacion proporcionada (la model card esta en chino, pero no se declaran idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

La variante base hereda la arquitectura Transformer de Qwen2.5-3B-Instruct. Segun la model card, el pipeline de entrenamiento parte de datos generados por modelos fuertes, seguido de un ajuste LoRA de rango 8 sobre las proyecciones de atencion (attn_q, attn_k, attn_v, attn_o) con loss solo en turnos del asistente, ejecutado en CPU. Posteriormente se fusiona el adaptador con la base y se cuantiza desde el maestro F16.

La model card indica que la variante de codigo se ajusto con 66 ejemplos de alta calidad de codigo y razonamiento, con salidas estructuradas como "idea → complejidad → codigo". Tambien se modifica el chat_template para inyectar una personalidad por defecto ("You are Oumia, a concise and helpful AI assistant. Be direct.") y, en la variante `oumia-pro-thinking`, un proceso de cinco pasos fijado en el bloque system: analizar la entrada, precisar la peticion, fijar el objetivo, pensar la solucion y ejecutar. La cuantizacion pasa de Q4_K_M a Q3_K_M con una mejora reportada del 37% en velocidad y una reduccion del 18% en tamano.

La variante Oumia-codemax2-3B anade seis parametros de comportamiento en el chat_template (`oum_persona`, `oum_thinking`, `oum_style`, `oum_code`, `oum_agent`, `oum_format`) que se pueden sobrescribir en ejecucion mediante `chat_template_kwargs`, sin reentrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Generacion de codigo con una estructura de salida fija: idea, complejidad y codigo.
- Razonamiento guiado mediante un flujo de cinco pasos fijado en el system prompt.
- Variante multimodal Oumia-Vision con dos backends (Qwen2.5-VL-3B y Moondream2) para descripcion de imagenes y OCR.
- Variante Oumia-Omni-2B/3B con vision nativa y capacidades de conversacion, escritura, calculo y razonamiento.
- Variante Oumia-CodeMax como cerebro de un agente local que combina un modelo de codigo con un modelo de vision.
- Parametrizacion de comportamiento en Oumia-codemax2-3B sin reentrenamiento.
- Compatible con llama.cpp y endpoints compatibles con API de chat.
- No se documenta soporte explicito de tool calling ni function calling en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en movil: los ficheros Q3_K_M de 1,7 GiB caben en telefonos con 8 GB de RAM y ofrecen entre 4 y 5 tokens por segundo en un Snapdragon 4 Gen 1, adecuado para consultas puntuales de codigo sin conexion.
- Generacion de codigo asistida en portatiles sin GPU: llama.cpp en CPU con AVX-512 rinde 12,5 tokens por segundo en el 3B y 8,6 en el 4B, suficiente para autocompletado y explicaciones de codigo.
- Revision guiada de codigo con estructura fija: el modelo produce automaticamente un plan de cinco pasos seguido de la implementacion, util para pipelines de documentacion o revision que esperan ese formato.
- OCR y descripcion de imagenes en local con Oumia-Vision sobre Qwen2.5-VL-3B: permite extraer texto de capturas o fotografias sin enviar datos a la nube; en maquinas con 8 GB conviene limitar el contexto a 2048 y los tokens de imagen a 512.
- Agente local con vision y codigo: el script `codemax-agent.sh` combina el cerebro CodeMax con la vision de Oumia-VL para resolver tareas que requieren leer una imagen y producir codigo, por ejemplo a partir de un diagrama o una captura.
- Prototipado de asistentes con parametros de comportamiento ajustables: con Oumia-codemax2-3B se puede cambiar la persona, el estilo (brief, concise, detailed) o desactivar el razonamiento de cinco pasos mediante chat_template_kwargs, sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible de MMLU, HumanEval, GSM8K ni similares.

Si se reportan mediciones internas de velocidad:

| Medicion | Valor |
|---|---|
| Generacion en CPU AVX-512, 5 hilos, 3B Q3_K_M | ~20 t/s |
| Oumia-codemax-3B en CPU AVX-512 | 12,5 t/s |
| Oumia-codemax-4B en CPU AVX-512 | 8,6 t/s |
| Oumia-codemax-3B en Snapdragon 4 Gen 1 | 4-5 t/s |
| Oumia-codemax-4B en Snapdragon 4 Gen 1 | 2-3 t/s |
| Oumia-Omni en CPU AVX-512 | 24,97 t/s |
| Oumia-Omni en movil | 7-10 t/s |

## Requisitos de hardware

- Inferencia de texto de 3B en Q3_K_M: aproximadamente 1,7 GiB de peso; con contexto de 2048-4096 tokens cabe en 4-6 GB de RAM total.
- Variantes de 4B en Q4_K_M: 2,9 GB de peso; recomendable 8 GB de RAM.
- Variantes con vision: 1,8 GB de peso (Omni-3B Q4_K_M) mas 1,3 GB de proyector mmproj BF16; la model card advierte que con 8 GB de memoria hay que reducir el contexto y limitar los tokens de imagen (recomienda -c 2048 y --image-max-tokens 512) para evitar OOM.
- Cabe en GPUs de consumo, aunque el proyecto esta orientado a CPU y movil; no se publican requisitos de VRAM especificos para A100, H100 ni RTX 4090.
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli con patch del repositorio para vision), Ollama y servidores compatibles con la API de chat.
- Rendimiento estimado: 20 t/s en CPU AVX-512 con 5 hilos para el 3B; 4-10 t/s en moviles segun el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Oumia.c (3B) | 3B | no disponible en la model card (base Qwen2.5-3B-Instruct) | apache-2.0 | Variantes GGUF optimizadas para movil con flujo de cinco pasos |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens (documentado por el fabricante del base) | Apache 2.0 | Modelo base de referencia, sin las modificaciones de Oumia |
| Qwen2.5-Coder-3B-Instruct | 3B | 32.768 tokens (documentado por el fabricante) | Apache 2.0 | Alternativa especifica de codigo |
| Llama 3.2 3B Instruct | 3B | 128.000 tokens | Llama 3.2 Community License | Licencia mas restrictiva que Apache 2.0 |

## Limitaciones y advertencias

- Los resultados derivan de un ajuste con solo 66 ejemplos en la variante de codigo; el riesgo de sobreajuste y de generalizar mal a dominios de codigo no cubritos es elevado.
- No se publican benchmarks ni evaluaciones estandar, por lo que no hay evidencia cuantitativa de calidad frente al modelo base.
- Los idiomas soportados no se declaran; la model card esta en chino y no se documenta cobertura multilingue.
- La longitud de contexto efectiva no esta documentada; las pruebas con vision usan 2048 tokens.
- Riesgo de alucinacion presente al ser un derivado de un modelo de 3B con ajuste ligero.
- La variante Oumia-Vision requiere una bifurcacion de llama.cpp (llama-mtmd-cli modificado) con un parche externo, lo que anade mantenimiento.
- La licencia Apache 2.0 permite uso comercial sin restricciones, pero conviene verificar la licencia del modelo base y de los modelos multimodales (Qwen2.5-VL-3B, Moondream2, Qwen3VL-2B) que se empaquetan.
- La model card menciona variantes derivadas de Qwen3.5-4B y Qwen3VL-2B cuyo origen y disponibilidad no estan verificados en la informacion proporcionada.
- El recuento de parametros no esta verificado; la model card indica que no se debe inferir tamano de pesos o VRAM a partir de esa cifra.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/x2jy/Oumia.c
- Codigo fuente y plan de RAG: https://github.com/xjywetyv/Oumia.c
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
