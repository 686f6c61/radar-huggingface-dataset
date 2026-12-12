# wangchong123321/HARP-Math-Llama-3.1-8B-DPO

## Resumen

HARP-Math-Llama-3.1-8B-DPO es un ajuste fino por DPO (Direct Preference Optimization) sobre el modelo base meta-llama/Llama-3.1-8B, desarrollado por el usuario wangchong123321 en el marco del proyecto HARP-Math. Su propósito no es resolver problemas matemáticos, sino generar enunciados de problemas de matemáticas de bachillerato chino a partir de cuatro restricciones de entrada: punto de conocimiento, nivel de dificultad, competencia matemática y categoría de tarea MATH. Es, por tanto, un modelo especializado en generación condicionada de problemas, no un solucionador general.

El modelo parte de una cadena de entrenamiento concreta: el backbone Llama-3.1-8B se sometió primero a un SFT mixto de HARP-Math (25.021 ejemplos) y después a este DPO con 1.500 pares de preferencia. Los pesos se distribuyen fusionados en bf16 completos, listos para cargar con transformers. La relevancia actual es acotada pero clara: cubre un nicho muy específico (generación de ítems matemáticos con control fino de atributos pedagógicos) y lo hace sobre una arquitectura densa de 8B parámetros, con licencia Llama 3.1.

El modelo está etiquetado únicamente para chino (zh) y su ámbito declarado es la matemática de bachillerato china. Con 148 descargas y ningún "like" en el momento de la consulta, se trata de un artefacto de investigación de nicho, no de un modelo de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1) |
| Parametros totales | 8.030.261.248 (8,03B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (cutoff de entrenamiento); el backbone Llama 3.1 soporta hasta 128K, no verificado en este ajuste |
| Tipos de cuantizacion | pesos publicados en bf16; el modelo base admite cuantizaciones GGUF/AWQ/GPTQ de la comunidad, no publicadas en este repo |
| Idiomas soportados | chino (zh) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (bf16 fusionado, 16,1 GB de repo) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B: transformer decoder-only denso con atención por causalidad estándar, sin mezcla de expertos ni mecanismos híbridos. El entrenamiento se realizó en dos fases. Primero, un SFT mixto de HARP-Math con 25.021 ejemplos. Después, un DPO con 1.500 pares de preferencia, donde cada par comparte la misma condición de entrada (punto de conocimiento, dificultad, competencia y categoría MATH): el ejemplo *chosen* es la versión revisada que cumple los criterios y el *rejected* es el candidato original con defectos. Las condiciones de cada backbone son propias y distintas entre los tres backbones del proyecto.

La configuración del DPO es LoRA con r=16, alpha=32, cuantización 4-bit NF4, beta=0,1, pérdida sigmoide y pref_ftx=0,1; learning rate 1e-6, una época, 94 pasos totales, sobre 2×RTX 4090 de 24 GB, con cutoff de 4096 y precisión bf16. El filtrado de preferencias se apoyó en una evaluación de siete dimensiones realizada con qwen-plus, lo que introduce ruido de juicio reconocido por el propio autor. La salida sigue un formato fijo de "enunciado / resolución / respuesta" cerrado con el marcador `【命题结束】`.

## Capacidades

- Generación de enunciados de problemas de matemáticas de bachillerato chino condicionados por cuatro atributos (conocimiento, dificultad, competencia, categoría MATH).
- Producción de la estructura completa enunciado / resolución / respuesta con terminador explícito `【命题结束】`.
- Generación de texto conversacional con la plantilla de chat de Llama 3.
- Especialización en un único idioma: chino.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento explícito (etiquetas think) ni capacidades de visión o audio.
- No es un modelo de resolución de problemas matemáticos; su tarea es la generación de ítems, no la respuesta a los mismos.

## Casos de uso

- Generación de bancos de ejercicios para academias y editoriales: el modelo produce problemas de matemáticas de bachillerato china ajustados a un punto de conocimiento y una dificultad concretos, lo que permite poblar un banco de ítems de forma semiautomática y revisar después con un docente.
- Construcción de evaluaciones estandarizadas: dado un conjunto de categorías MATH y niveles de competencia, se pueden generar ítems alineados con la especificación de un examen, con resolución incluida para la clave de corrección.
- Aumento de datos para entrenar correctores automáticos: los problemas generados con resolución y respuesta sirven como datos sintéticos para modelos de verificación matemática, siempre con filtrado humano.
- Prototipado de tutores conversacionales en chino: integrado en un pipeline mayor, el modelo aporta el enunciado y la resolución paso a paso que el tutor presenta al alumno.
- Investigación en generación condicionada: el formato de cuatro restricciones y el marcador de cierre lo hacen útil como banco de pruebas para estudiar control de atributos en generación de texto.
- Adaptación curricular por dificultad: un sistema puede solicitar variantes de un mismo concepto a distintos niveles, generando progresiones de ejercicios para práctica adaptativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 16 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para inferencia cómoda con contexto de 4096.
- VRAM estimada en cuantización 4-bit (si se genera con herramientas de la comunidad): aproximadamente 5-6 GB de pesos, viable en GPUs de 8-12 GB.
- GPUs recomendadas: A100 40/80 GB o H100 para despliegue concurrente; RTX 4090 24 GB para inferencia individual en bf16; RTX 3090/4080 16 GB con cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16 y en GPUs de 8-12 GB con cuantización 4-bit.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HARP-Math-Llama-3.1-8B-DPO | 8,03B | 4096 (entrenamiento) | Generación de problemas de matemáticas en chino | Llama 3.1 Community | Hugging Face, ModelScope |
| meta-llama/Llama-3.1-8B | 8,03B | 128K | Propósito general, multilingüe | Llama 3.1 Community | Hugging Face |
| Qwen2.5-Math-7B (referencia de la familia) | 7B | 4K-32K según variante | Razonamiento y resolución matemática | Apache 2.0 / Qwen | Hugging Face |

La comparación con Llama-3.1-8B base es directa en tamaño y licencia, pero el ajuste restringe el comportamiento a una tarea y un idioma. Frente a modelos matemáticos como la familia Qwen-Math, la diferencia es de propósito: aquellos resuelven problemas, este los genera bajo restricciones. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Ámbito restringido: solo genera problemas de matemáticas de bachillerato chino; no es un modelo de resolución ni un asistente general.
- Idioma único: etiquetado solo para chino; el rendimiento en castellano u otros idiomas no está garantizado.
- Ruido en las preferencias: el filtrado DPO se basó en juicios de siete dimensiones de qwen-plus, con posible error de evaluación reconocido por el autor.
- Riesgo de alucinación: los enunciados, resoluciones y respuestas generados pueden contener errores matemáticos o inconsistencias; requieren revisión humana antes de su uso educativo.
- Contexto de entrenamiento limitado a 4096 tokens, aunque el backbone soporte ventanas mayores; el comportamiento más allá de ese límite no está validado.
- Licencia Llama 3.1 Community: el uso comercial está sujeto a los términos de dicha licencia, con obligación de conservar la atribución "Built with Llama" y la denominación "Llama".
- Modelo de nicho con muy poca adopción (148 descargas, 0 likes) y sin benchmarks publicados; no se recomienda para producción sin validación propia.
- El marcador de cierre `【命题结束】` es parte del formato esperado; los pipelines deben gestionarlo al parsear la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wangchong123321/HARP-Math-Llama-3.1-8B-DPO
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Dataset de preferencias y auditoría: https://huggingface.co/datasets/wangchong123321/HARP-Math-DPO-1500
- Tabla de auditoría de las 1.500 preferencias: https://huggingface.co/datasets/wangchong123321/HARP-Math-DPO-1500/blob/main/review/audit/llama_1500.csv
- Repositorio en ModelScope: https://www.modelscope.cn/datasets/tjnu_edu_community/HARP-Math-Dataset_qwen3-8B
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
