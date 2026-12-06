# timiiowolabi/Muta-Tutor-Qwen2.5-1.5B-ADTC-GGUF

## Resumen

Muta Tutor Qwen2.5 1.5B ADTC es un ajuste fino del modelo Qwen2.5-1.5B-Instruct de Alibaba, publicado por el desarrollador timiiowolabi bajo el identificador `timiiowolabi/Muta-Tutor-Qwen2.5-1.5B-ADTC-GGUF`. El modelo está orientado a la tutorización educativa en matemáticas y ciencias, y se distribuye exclusivamente en formato GGUF cuantizado Q4_K_M para su uso con llama.cpp. Se trata de una candidatura de competición (ADTC) más que de un modelo de producción consolidado, y el propio autor lo describe como tal.

El ajuste se realizó mediante LoRA de rango 16 en BF16 durante 500 pasos sobre una mezcla de preguntas de opción múltiple de matemáticas y ciencias con licencia limpia, partiendo del modelo instruct base de 1.540 millones de parámetros. Posteriormente se fusionó el adaptador y se exportó a GGUF Q4_K_M. La variante final del repositorio aplica además una poda de vocabulario que reduce el tokenizador de 151.936 a 32.000 tokens, manteniendo una cobertura del 100% del corpus de entrenamiento (4,05 millones de tokens) y reduciendo el artefacto de 986 MB a 830 MB.

Su relevancia práctica es acotada: es un modelo pequeño, monolingüe en inglés y con una evaluación limitada a una única tarea (ARC-Easy con 500 muestras) sobre un proxy de CPU en la nube. Resulta útil como ejemplo de pipeline de ajuste fino con LoRA y poda de vocabulario sobre un modelo de 1.5B, y como base ligera para experimentación educativa en hardware de consumo, no como sustituto de un tutor de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino con LoRA y fusión del adaptador |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Q4_K_M (única cuantización publicada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador LoRA original en BF16, no publicado como safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atención causal estándar y RoPE. Sobre él se aplicó un adaptador LoRA de rango 16 en precisión BF16, entrenado durante 500 pasos sobre una mezcla de problemas de opción múltiple de matemáticas y ciencias descrita por el autor como "licence-clean". Tras el entrenamiento se fusionó el adaptador en los pesos base y se exportó el resultado a GGUF Q4_K_M.

La innovación técnica destacable no está en la arquitectura sino en el post-procesado del tokenizador: la variante final `vocab32k` poda el vocabulario de 151.936 a 32.000 tokens (merges de 151.387 a 31.722) y recorta las filas correspondientes de embedding y de la capa de salida. El conjunto de tokens conservado cubre el 100% de los 4,05 millones de tokens del corpus de entrenamiento, de modo que la poda no introduce tokens fuera de vocabulario en el dominio objetivo, a costa de degradar la cobertura fuera de ese dominio. El repositorio incluye un manifiesto de poda con hashes del artefacto fuente, del artefacto podado, del corpus y de la revisión del tokenizador. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo instruct base.
- Resolución de preguntas de opción múltiple de matemáticas y ciencias, el dominio concreto del ajuste fino.
- Razonamiento aritmético básico y explicación de conceptos científicos a nivel educativo.
- Formato conversacional con plantilla de chat de Qwen2.5 (el autor indica que aún falta la plantilla de tutor embebida definitiva).
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Qwen2.5-Instruct lo soporta, pero el ajuste no lo valida.
- Capacidades de agente y razonamiento multi-paso: no documentadas ni evaluadas.
- Multilingüismo: limitado al inglés; el modelo base es multilingüe, pero el ajuste y la poda de vocabulario están orientados a inglés.
- Modo thinking, visión y audio: no disponibles.

## Casos de uso

- Práctica de opción múltiple en matemáticas y ciencias: el modelo se entrenó específicamente sobre este formato, por lo que es su uso más directo; se le presenta el enunciado con las alternativas y se compara la respuesta con la clave.
- Generación de explicaciones paso a paso para ejercicios resueltos: útil para producir borradores de solución que un docente revisa antes de publicar, dado el riesgo de error aritmético en un modelo de 1,5B.
- Prototipado de tutores educativos en local: al ocupar menos de 1 GB en Q4_K_M, permite iterar sobre prompts y plantillas de tutor en un portátil sin GPU dedicada antes de escalar a un modelo mayor.
- Evaluación comparativa de pipelines de ajuste fino: sirve como referencia reproducible (LoRA rango 16, 500 pasos, fusión y exportación GGUF) para medir el efecto de la poda de vocabulario frente al modelo sin podar.
- Generación de bancos de preguntas de práctica: el modelo puede reformular o variar enunciados de matemáticas y ciencias dentro del registro de opción múltiple, con revisión humana obligatoria.
- Despliegue en entornos con recursos muy limitados: integrable con llama.cpp u Ollama en dispositivos de bajas prestaciones donde no cabe un modelo de 7B o superior, para tareas acotadas de respuesta a preguntas educativas.
- Filtrado y clasificación de material educativo: usar el modelo para etiquetar preguntas por tema o dificultad aprovechando su familiaridad con el dominio, aunque sin garantías de calibración.

## Benchmarks y rendimiento

Evaluación publicada por el autor, comparando el candidato ajustado con el control sin ajustar, con la misma conversión GGUF, cuantización, formato de prompt y arnés sobre proxy de CPU en GCP:

| Medida | Control (sin ajustar) | Ajustado |
|---|---:|---:|
| ARC-Easy acc_norm, 500 muestras | 74,4% | 77,8% |
| Puntuación total escalar | 65,3277 | 67,0475 |
| Puntuación total vectorial | 82,4386 | 84,1387 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otras baterías estándar en la información disponible. La batería secundaria de validación (held-out) está pendiente: el primer intento se descartó por solaparse con carga de CPU ajena. Las mediciones se realizaron sin control de temperatura y el pico de RSS incluye una estimación de 45 MiB del proceso raíz del generador de perfiles.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para el artefacto Q4_K_M podado (830 MB) más overhead de contexto; alrededor de 1,2 GB para la variante sin podar (986 MB).
- GPU recomendadas: no requiere GPU; el autor midió el rendimiento en un proxy de CPU en la nube. Cualquier GPU consumer con 2 GB o más de VRAM es suficiente.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060, etc.), y también en CPU.
- Opciones de despliegue: llama.cpp y Ollama son las vías naturales dado el formato GGUF; vLLM y TGI no están validados con este artefacto.
- Latencia y throughput: no disponibles. El autor no publica tokens por segundo ni latencia por petición; solo advierte que las mediciones se hicieron sobre un proxy de CPU y que falta el perfilado en el portátil objetivo físico.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| Muta Tutor Qwen2.5 1.5B ADTC | 1,54B | No disponible | GGUF Q4_K_M | Apache 2.0 | Ajuste educativo; ARC-Easy 77,8%; monolingüe inglés |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (según documentación del modelo base) | safetensors, GGUF | Apache 2.0 | Modelo base multilingüe, sin especialización educativa; ARC-Easy 74,4% en el control del autor |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens (según documentación del modelo base) | safetensors, GGUF | Apache 2.0 | Mayor capacidad general y mejor razonamiento, a costa de más memoria |
| SmolLM2-1.7B-Instruct | 1,71B | 8.192 tokens (según documentación del modelo base) | safetensors, GGUF | Apache 2.0 | Alternativa ligera multilingüe para despliegue en dispositivo |

La comparación directa con el modelo base es la más informativa: el ajuste aporta 3,4 puntos de precisión en ARC-Easy a cambio de perder cobertura multilingüe por la poda de vocabulario y de no documentar el contexto efectivo tras la modificación del tokenizador.

## Limitaciones y advertencias

- Modelo en estado de candidatura de competición: el autor indica explícitamente que aún faltan la plantilla de tutor embebida definitiva, la validación de tutorización en vivo, la batería secundaria de validación y el perfilado en el portátil objetivo.
- Evaluación muy limitada: un único benchmark (ARC-Easy, 500 muestras) y dos puntuaciones agregadas de metodología no detallada; no hay MMLU, GSM8K ni evaluación de calidad de explicaciones.
- La poda de vocabulario a 32.000 tokens puede degradar el rendimiento fuera del corpus de entrenamiento, incluyendo texto en otros idiomas, código y vocabulario técnico no presente en las 4,05 millones de tokens del corpus.
- Riesgo de alucinación y de errores aritméticos: con 1,5B de parámetros, los cálculos multi-paso y las derivaciones largas son propensos a fallos; no debe usarse sin verificación en contextos de evaluación real.
- Monolingüe en inglés: no apto para tutorización en castellano sin un ajuste adicional.
- Sin datos publicados sobre sesgos; el corpus es de opción múltiple de matemáticas y ciencias, lo que puede inducir un estilo de respuesta rígido y escasa capacidad de diálogo abierto.
- No hay información sobre el contexto máximo efectivo tras la poda del tokenizador; conviene validarlo empíricamente antes de usarlo con prompts largos.
- Licencia Apache 2.0 permite uso comercial, pero el estado de validación del modelo desaconseja su despliegue en producción sin una evaluación propia.
- El rendimiento declarado se midió en un proxy de CPU sin control de temperatura; las cifras no son directamente comparables con evaluaciones en GPU con decodificación determinista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/timiiowolabi/Muta-Tutor-Qwen2.5-1.5B-ADTC-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- No se han encontrado en la información disponible enlaces a papers, blogs, demos o repositorios adicionales del autor.
