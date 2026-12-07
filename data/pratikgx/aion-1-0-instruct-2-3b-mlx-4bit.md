# pratikgx/Aion-1.0-Instruct-2.3B-MLX-4bit

## Resumen

Aion-1.0-Instruct-2.3B-MLX-4bit es una conversión cuantizada a 4 bits para MLX del modelo instructivo microsoft/Aion-1.0-Instruct-2.3B, desarrollado originalmente por el grupo Windows Applied Sciences de Microsoft. El modelo base es un transformer denso de aproximadamente 2.288 millones de parámetros (2,29B) con una ventana de contexto de 32K tokens, orientado a generación de texto y conversación. Esta versión concreta la publica el usuario pratikgx y está pensada para ejecutarse en Apple Silicon mediante la librería mlx-lm.

La relevancia de esta ficha radica en que el modelo base no es cargable con mlx-lm estándar (0.32.2), por lo que el autor incluye un port propio en `aion_instruct.py` que replica el código PyTorch de Microsoft y que se ha validado contra la referencia oficial (coincidencia top-1 en el último token y coseno de 0.99997, 0.99995 y 0.99988 en BF16 frente a la referencia MPS de Microsoft). La cuantización es afín de 4 bits con tamaño de grupo 64, lo que da 4,501 bits por peso y unos 1,20 GiB de pesos.

El interés práctico es claro: permite ejecutar un modelo instructivo de contexto largo en hardware de consumo Apple con un consumo de memoria pico medido de 1,89-3,17 GiB y velocidades de 100-155 tokens por segundo en un Mac mini con M5 Pro de 64 GB. Ahora bien, las pruebas del autor muestran una caída notable en tareas de recuperación de contexto largo (0/3 en needle test a 32K), lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tipo `aion_instruct`, port MLX del código PyTorch de Microsoft) |
| Parametros totales | 2.288.831.488 (2,29B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (32K) |
| Tipos de cuantizacion | Afín 4-bit, group size 64 (4,501 bpw); repo solo en 4-bit |
| Idiomas soportados | No disponible |
| Licencia | MIT (Copyright Microsoft Corporation; port MLX también MIT, layout de mlx-lm MIT Apple Inc.) |
| Formato de pesos | safetensors (MLX), repo de 1,3 GB |
| Libreria | mlx, mlx-lm |
| Modelo base | microsoft/Aion-1.0-Instruct-2.3B |
| Descargas / likes | 65 / 0 |
| Fecha de creacion | 2026-11-26 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 2,29B parámetros con contexto de 32K, desarrollado por el grupo Windows Applied Sciences de Microsoft y publicado bajo licencia MIT. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; estos datos figuran en la model card del modelo base, no en esta conversión.

La aportación técnica de esta ficha es el port MLX incluido en el repositorio. Stock mlx-lm 0.32.2 no reconoce el tipo de modelo `aion_instruct`, por lo que el autor incluye `aion_instruct.py` (también en `port/aion_instruct.py`) y lo referencia desde `config.json` mediante el campo `model_file`. El port se validó contra el código PyTorch de Microsoft con prompts de 49, 53 y 2308 tokens, obteniendo coincidencia en el top-1 del último token y cosenos de 0.99997, 0.99995 y 0.99988 en BF16 frente a la referencia MPS. La cuantización es afín de 4 bits con group size 64, lo que produce 4,501 bits por peso y 1,20 GiB de pesos en disco.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat aplicable mediante `apply_chat_template`.
- Instrucciones generales en inglés (idiomas no declarados en la model card).
- Contexto de hasta 32.768 tokens en teoría, aunque el rendimiento real en recuperación de información a esa distancia es deficiente (ver limitaciones).
- Carga mediante `trust_remote_code=True` con mlx-lm, usando el port incluido.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso con agentes.
- No se documenta capacidad de visión, audio ni modo thinking.
- No se documenta decodificación especulativa ni técnicas de aceleración más allá de la cuantización.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con mlx-lm en Apple Silicon con un pico de memoria de 1,89 GiB a 512 tokens de prompt y 155 tok/s, lo que lo hace adecuado para un chatbot de escritorio sin conexión.
- Prototipado rápido de aplicaciones de chat: la licencia MIT y el tamaño reducido permiten iterar sobre prompts y plantillas de chat en local sin coste de API.
- Generación de texto en lotes pequeños: con 147,66 tok/s a 4096 tokens de prompt, sirve para tareas de redacción y resumen de documentos cortos en un portátil o mini.
- Evaluación comparativa de cuantizaciones: el repositorio incluye un dataset de benchmarks y notas de campo, útil para reproducir mediciones de velocidad y memoria en distintos equipos Apple.
- Educación y experimentación con MLX: el port `aion_instruct.py` sirve como ejemplo de cómo adaptar un modelo no soportado por mlx-lm y validarlo contra la implementación de referencia.
- Filtrado y clasificación de texto ligera: para tareas de etiquetado o reformulación con prompts cortos, el coste de memoria y la latencia son bajos.
- No recomendado para recuperación de información en contextos largos ni para agentes que dependan de tool calling, dada la ausencia de soporte documentado y los resultados del needle test.

## Benchmarks y rendimiento

Datos de velocidad y memoria medidos por el autor el 25 de noviembre de 2026 en un Mac mini con M5 Pro de 64 GB, macOS 27.0.1, mlx 0.32.4 y mlx-lm 0.32.2, temperatura 0, 256 tokens generados, mediana de 3 ejecuciones tras un calentamiento:

| Tokens de prompt | Generación (tok/s) | Memoria pico (GiB) |
|---:|---:|---:|
| 512 | 155,00 | 1,89 |
| 4096 | 147,66 | 2,40 |
| 32512 | 99,92 | 3,17 |

Verificación cruzada con `mlx_lm.benchmark` sobre prompts aleatorios de 512/256: 168,49 tok/s de media. En un set de sanidad de 10 ítems, esta build de 4 bits obtuvo 9/10. En una prueba needle a 32K, 0/3.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: pesos de 1,20 GiB; pico medido de 1,89 GiB con prompt de 512 tokens y 3,17 GiB con prompt de 32.512 tokens.
- Hardware probado: Mac mini con M5 Pro de 64 GB (Apple Silicon). Cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada debería poder cargar los pesos, aunque no se han publicado mediciones en esos equipos.
- GPU NVIDIA: no aplica, al ser un formato MLX exclusivo para Apple Silicon. Para CUDA habría que usar el modelo base en PyTorch o una conversión GGUF (por ejemplo, AtomicChat/Aion-1.0-Instruct-2.3B-GGUF).
- Despliegue: mlx-lm con `trust_remote_code=True` y el port incluido. No es compatible con vLLM, TGI, llama.cpp ni Ollama en este formato.
- Latencia y throughput: 155 tok/s con 512 tokens de prompt, 147,66 tok/s con 4096 y 99,92 tok/s con 32.512 en el equipo de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| pratikgx/Aion-1.0-Instruct-2.3B-MLX-4bit | 2,29B | 32K | 4-bit afín, gs 64 | MIT | MLX / Apple Silicon |
| Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit | 2,29B (base) | 32K | 4-bit | MIT | MLX / Apple Silicon |
| AtomicChat/Aion-1.0-Instruct-2.3B-GGUF | 2,29B (base) | 32K | GGUF (varias) | MIT | GGUF / llama.cpp, Ollama |
| microsoft/Aion-1.0-Instruct-2.3B | 2,29B | 32K | BF16 (original) | MIT | PyTorch / safetensors |

Las tres conversiones comparten el mismo modelo base, por lo que las diferencias se limitan al formato, la herramienta de inferencia y la validación del port. El autor indica que no probó las otras dos builds, por lo que no hay comparación de rendimiento entre ellas en la información disponible.

## Limitaciones y advertencias

- Recuperación de contexto largo deficiente: 0/3 en needle test a 32K, pese a declarar 32K de contexto. No usar para tareas que dependan de localizar información en documentos largos.
- Solo formato MLX: no se puede desplegar en GPU NVIDIA, servidores CUDA ni en llama.cpp/Ollama sin convertir el modelo base.
- Requiere `trust_remote_code=True` y el port `aion_instruct.py` incluido; mlx-lm estándar no lo carga. Esto implica ejecutar código del repositorio, con el riesgo de seguridad asociado.
- Idiomas soportados no declarados; la model card está en inglés y no hay evidencia de calidad multilingüe.
- No hay soporte documentado de tool calling, function calling ni agentes multi-paso.
- Riesgo de alucinación no cuantificado: no hay benchmarks estándar publicados para esta build.
- Sesgos: no documentados en la información disponible.
- Licencia MIT permite uso comercial, pero conviene conservar el aviso de copyright de Microsoft Corporation y de Apple Inc. (mlx-lm) incluido en el repositorio.
- Build de la comunidad con 65 descargas y 0 likes; no es una publicación oficial de Microsoft. Para producción, valorar el modelo base oficial o una conversión GGUF con más adopción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pratikgx/Aion-1.0-Instruct-2.3B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Conversión MLX alternativa: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit
- Conversión GGUF alternativa: https://huggingface.co/AtomicChat/Aion-1.0-Instruct-2.3B-GGUF
- Dataset de benchmarks: https://huggingface.co/datasets/pratikgx/aion-1.0-instruct-2.3b-m5-pro-mac-mini-bench
- Nota de campo: https://github.com/pratikgx/local-ai-field-notes/blob/main/notes/2026-11-25-microsoft-aion-1.0-instruct-2.3b.md
- Repositorio de notas: https://github.com/pratikgx/local-ai-field-notes
- mlx-lm: https://github.com/ml-explore/mlx-lm
