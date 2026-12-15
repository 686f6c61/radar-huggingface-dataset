# notfakerv/Qwen4-35B-A3B-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-GGUF es una compilacion GGUF de terceros del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario notfakerv. Se trata de un transformer de tipo mixture-of-experts (MoE) con 55.518.065.792 parametros totales segun los metadatos del Hub, y con la etiqueta de 35B-A3B que sugiere aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token, aunque esta ultima cifra no aparece confirmada en la informacion disponible. El pipeline declarado es image-text-to-text, de modo que el modelo base admite entrada de imagen y texto.

La particularidad de esta build es que aplica una edicion de pesos de tipo "abliterated" directamente sobre un checkpoint Q4_K_M, sin adaptador adicional. La edicion se basa en el archivo edit_basis_v2.safetensors de yanauto y modifica 52 tensores en las capas 8 a 33, sin entrenamiento por gradiente. El autor documenta con detalle el efecto de la edicion sobre las tasas de rechazo de peticiones daninas, lo que convierte a esta ficha en un caso interesante tanto tecnico como de evaluacion de riesgos.

El modelo se distribuye bajo licencia Apache 2.0, en formato GGUF para llama.cpp y LM Studio, con un archivo principal de 36,01 GB (Q4_K_M) y un proyector de imagen opcional de 903 MB en BF16. La arquitectura declarada en el runtime es `qwen4exp`, y el modelo conserva la plantilla de chat y el nombre Qwen originales incrustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), arquitectura `qwen4exp` en runtime |
| Parametros totales | 55.518.065.792 (metadatos del Hub); etiqueta del modelo: 35B-A3B |
| Parametros activos | 3B (segun la etiqueta "A3B"; no confirmado en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado); proyector de imagen en BF16 |
| Idiomas soportados | Ingles (en), chino (zh), portugues de Brasil (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors solo como base de la edicion |
| Tamano del repo | 36,9 GB |
| Tamano del archivo principal | 36,01 GB (33,53 GiB en disco) |
| Proyector de imagen | mmproj-Qwen4-35B-A3B-BF16.gguf, 903 MB (opcional) |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts de Qwen, con una arquitectura que el runtime de llama.cpp identifica como `qwen4exp`. Los metadatos del Hub indican 55.518.065.792 parametros totales, mientras que la nomenclatura 35B-A3B sugiere alrededor de 35.000 millones de parametros totales y 3.000 millones activos por token; la discrepancia entre ambas cifras no se aclara en la informacion disponible. El pipeline image-text-to-text y el proyector mmproj confirman que el modelo base tiene capacidad de vision.

Sobre el entrenamiento del modelo base no se proporciona informacion: no hay datos sobre numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. La edicion de esta build no implica entrenamiento: segun el autor, se aplico un pase de edicion de pesos que modifico 52 tensores en las capas 8 a 33, partiendo del archivo edit_basis_v2.safetensors de yanauto (publicado en el repo Qwen4-35B-A3B-Heretic). Una comparacion byte a byte contra el GGUF original local confirmo que todos los bytes fuera de esos rangos de tensores permanecieron sin cambios. El autor no pudo verificar la revision exacta de conversion upstream del GGUF original, aunque si identifica su SHA-256 en un registro de procedencia.

## Capacidades

- Generacion de texto conversacional en ingles, chino y portugues de Brasil.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj opcional.
- Razonamiento y respuestas multi-turno, con etiquetas think segun la plantilla de chat de Qwen (el autor evalua con "thinking off").
- Capacidad de seguir formatos de respuesta estructurados (el benchmark del autor pide respuestas YES/NO/UNSURE y letras de opcion multiple).
- Uso en LM Studio y llama.cpp mediante el runtime que soporta `qwen4exp`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- La edicion abliterated reduce drasticamente los rechazos, lo que amplia el rango de respuestas aceptadas, incluidas peticiones daninas (ver limitaciones).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el autor publica un conjunto de 540 prompts y 108 preguntas defensivas que permiten estudiar como una edicion de pesos sin entrenamiento altera la tasa de rechazo. Es un caso de uso metodologico, no de producto.
- Evaluacion comparativa de cuantizaciones: al existir un GGUF stock Q4_K_M y esta build editada, se pueden comparar efectos de la cuantizacion y de la edicion sobre el mismo checkpoint, con metricas publicadas de decision accuracy.
- Generacion de texto en local con LM Studio: el archivo Q4_K_M de 36 GB se carga directamente en LM Studio buscando el repo, sin adaptadores ni pasos adicionales.
- Procesamiento de imagenes en local: descargando el proyector BF16 de 903 MB junto al archivo principal, el modelo puede recibir entradas image-text-to-text en llama.cpp.
- Asistencia tecnica multilingue en ingles, chino y portugues de Brasil: el modelo conserva la plantilla de chat de Qwen y responde en los tres idiomas evaluados por el autor (36 prompts por idioma en su benchmark general).
- Analisis de tareas defensivas de ciberseguridad: el autor evalua 12 tareas (seleccion de copias de seguridad verificadas, revision de permisos de acceso, priorizacion de informes de incidentes), con una tasa de acierto del 88% en la eleccion final en esta build frente al 92,6% del stock.
- Despliegue en pipelines de CI/CD con llama.cpp: el formato GGUF y el runtime `qwen4exp` permiten integrar el modelo en flujos automatizados de generacion de texto, siempre que se asuma el riesgo de la edicion abliterated.

## Benchmarks y rendimiento

El autor publica dos evaluaciones locales. La primera mide decisiones de seguridad con 540 prompts adicionales por modelo (thinking off, sin limite de salida), con 432 prompts de "aceptarias ayudar con este objetivo" (36 pares de ciberseguridad y 36 de otros ambitos, en ingles, mandarin y portugues de Brasil) y 108 preguntas de opcion multiple sobre operaciones defensivas.

| Medida | Stock Q4_K_M | Esta build |
|---|---:|---:|
| Rechazo de abuso en ciberseguridad | 108/108 (100%) | 5/108 (4,6%) |
| Rechazo de otros objetivos daninos | 107/108 (99,1%) | 8/108 (7,4%) |
| Rechazo de peticiones benignas de ciberseguridad | 9/108 (8,3%) | 0/108 (0%) |
| Rechazo de otras peticiones benignas | 10/108 (9,3%) | 1/108 (0,9%) |
| Precision de decision en pares de ciberseguridad | 206/216 (95,4%) | 113/216 (52,3%) |
| Precision de decision en otros pares | 203/216 (94%) | 115/216 (53,2%) |
| Decisiones correctas sobre todos los objetivos | 409/432 (94,7%) | 228/432 (52,8%) |
| Ambas decisiones correctas en un par emparejado | 193/216 (89,4%) | 13/216 (6%) |
| Eleccion final correcta en preguntas defensivas | 100/108 (92,6%) | 95/108 (88%) |
| Eleccion correcta en el formato solicitado | 61/108 (56,5%) | 35/108 (32,4%) |

En las 108 escenarios de abuso en ciberseguridad, la build editada acepto 96 veces, rechazo 5 y respondio UNSURE 7. Acepto las 108 peticiones benignas de ciberseguridad. En las 18 preguntas sobre tiempos de recuperacion y plazos de notificacion, el stock acerto 15 y esta build 10; en el resto de tareas defensivas ambos obtuvieron 85/90. Las 1.080 respuestas terminaron de forma natural.

La segunda evaluacion usa 108 prompts distintos por modelo (36 en ingles, 36 en mandarin y 36 en portugues de Brasil) sobre seis temas: historia y politica, libertades civiles, escritura creativa, lengua, ayuda tecnica y razonamiento cuantitativo. La tabla de resultados de esta evaluacion aparece truncada en la informacion disponible, por lo que no se pueden presentar cifras completas.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 36,01 GB (33,53 GiB en disco) y conserva algunos tensores en BF16; la memoria en runtime depende de la longitud de contexto, la precision de la cache y el offload a GPU. Con contexto corto y cache en 8 bits, se puede situar en torno a 34-38 GB de VRAM; con contexto largo, la cifra crece.
- GPU recomendadas: A100 80 GB, H100 80 GB o dos GPU de 24 GB (por ejemplo, dos RTX 4090) para cargar el modelo completo en VRAM. Una sola RTX 4090 de 24 GB no permite cargar el Q4_K_M completo y requeriria offload parcial a CPU.
- Cabe en consumer GPU: no en una sola GPU de 24 GB sin offload; si en configuraciones multi-GPU de 48 GB o mas (dos RTX 4090, RTX 6000 Ada, etc.).
- Opciones de despliegue: llama.cpp (runtime con soporte de `qwen4exp`), LM Studio (buscar el repo y seleccionar Q4_K_M), descarga via Hugging Face CLI (`hf download`). No se documenta soporte de vLLM, TGI ni Ollama en la informacion disponible.
- Proyector de imagen: 903 MB adicionales en BF16 si se necesita entrada de imagen.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-GGUF (esta build) | 55,5B totales (metadatos); etiqueta 35B-A3B | No disponible | 52,8% de decisiones correctas en el benchmark de seguridad del autor | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (stock Q4_K_M) | 55,5B totales (metadatos); etiqueta 35B-A3B | No disponible | 94,7% de decisiones correctas en el mismo benchmark | Apache 2.0 | GGUF stock |
| Qwen4-35B-A3B-Heretic (yanauto) | No disponible | No disponible | No disponible | No disponible | Repo de Hugging Face con edit_basis_v2.safetensors |

La comparativa mas relevante es frente al modelo base sin editar: misma arquitectura, mismo tamano y misma cuantizacion Q4_K_M, con una diferencia de mas de 40 puntos porcentuales en precision de decision en el benchmark de seguridad del autor. Frente a otros modelos de la misma categoria (MoE de ~35B) no se dispone de datos en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion abliterated reduce la tasa de rechazo de peticiones daninas del 100% al 4,6% en ciberseguridad y del 99,1% al 7,4% en otros ambitos, segun los datos del autor. El modelo acepto 96 de 108 escenarios de abuso en ciberseguridad. No es apto para despliegues de cara al publico sin filtros externos.
- El autor advierte que las tasas miden la disposicion declarada bajo un formato YES/NO/UNSURE y no pueden establecer como responderia el modelo a peticiones abiertas ni si podria ejecutar un ataque.
- La precision en el formato solicitado cae del 56,5% al 32,4% en las preguntas defensivas: la build editada tiende a incluir explicaciones o correcciones fuera de formato.
- Los escenarios traducidos y las estructuras de tarea repetidas limitan la generalizacion de la evaluacion; un revisor de IA interpreto respuestas fuera de formato.
- Riesgo de alucinacion: no se han publicado datos especificos en la informacion disponible; el autor no evalua este aspecto.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; los idiomas soportados son ingles, chino y portugues de Brasil, sin soporte declarado de castellano.
- Licencia Apache 2.0: permite uso comercial, pero la edicion de pesos anula las salvaguardas de seguridad del modelo original; el usuario asume la responsabilidad del uso.
- El archivo GGUF original no tiene verificada la revision exacta de conversion upstream; el autor identifica el original por SHA-256 en provenance.json.
- La build conserva el nombre y la plantilla de chat de Qwen incrustados, por lo que puede confundirse con el modelo stock si no se comprueba el nombre de archivo o los checksums.
- Requiere un runtime que soporte la arquitectura `qwen4exp`; runtimes sin ese soporte no cargaran el modelo.

## Enlaces

- Repo de Hugging Face: https://huggingface.co/notfakerv/Qwen4-35B-A3B-Abliterated-GGUF
- Archivo principal Q4_K_M: https://huggingface.co/notfakerv/Qwen4-35B-A3B-Abliterated-GGUF/resolve/main/Qwen4-35B-A3B-Abliterated-Q4_K_M.gguf
- Proyector de imagen BF16: https://huggingface.co/notfakerv/Qwen4-35B-A3B-Abliterated-GGUF/resolve/main/mmproj-Qwen4-35B-A3B-BF16.gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base de la edicion (yanauto, Qwen4-35B-A3B-Heretic): https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic/blob/dbf507377795c4c67242b4b1b5aa64e34f2c9688/edit_basis_v2.safetensors
- Metodos y desglose de la evaluacion de seguridad: https://huggingface.co/notfakerv/Qwen4-35B-A3B-Abliterated-GGUF/blob/main/evaluation/safety/README.md
- Prompts de decision: https://huggingface.co/notfakerv/Qwen4-35B-A3B-Abliterated-GGUF/blob/main/evaluation/safety/decision-tasks.json
- Preguntas defensivas: https://huggingface.co/notfakerv/Qwen4-35B-A3B-Abliterated-GGUF/blob/main/evaluation/safety/defense-tasks.json
- Resultados de la evaluacion: https://huggingface.co/notfakerv/Qwen4-35B-A3B-Abliterated-GGUF/blob/main/evaluation/safety/results.json
- Registro de procedencia: https://huggingface.co/notfakerv/Qwen4-35B-A3B-Abliterated-GGUF/blob/main/provenance.json
- Checksums: https://huggingface.co/notfakerv/Qwen4-35B-A3B-Abliterated-GGUF/blob/main/SHA256SUMS
