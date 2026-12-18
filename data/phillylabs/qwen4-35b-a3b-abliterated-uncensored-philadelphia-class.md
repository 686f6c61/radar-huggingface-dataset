# PhillyLabs/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS

## Resumen

Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS es una edicion derivada del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por PhillyLabs. Se trata de un ajuste de tipo "abliteration" orientado a reducir la tasa de rechazos de respuesta: segun los datos internos del autor, el modelo original rechazaba 808 de 842 peticiones breves, mientras que esta version rechaza 0 de 842. Mantiene la arquitectura de mezcla de expertos (MoE), el tokenizador y el codificador de vision del modelo base.

El nombre 35B-A3B describe la red principal, con unos 3.000 millones de parametros activos por token, mientras que el checkpoint completo suma 56,82 mil millones al incluir la tabla de embeddings tipo n-grama de 20,5 mil millones, el codificador de vision y los pesos de prediccion multi-token. El repositorio ocupa 251,7 GB e incluye pesos en BF16 y cuantizaciones GGUF listas para llama.cpp, con licencia Apache 2.0.

Su relevancia actual radica en que ofrece una alternativa sin filtros de rechazo para casos de investigacion de alineamiento, evaluacion de sesgos o aplicaciones donde las politicas de seguridad del modelo base resultan demasiado restrictivas. No es una version oficial de Qwen y sus metricas provienen de controles internos, no de benchmarks publicos independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con codificador de vision y prediccion multi-token |
| Parametros totales | 56,82 mil millones en el checkpoint completo; 35B en la red principal segun el nombre del modelo |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama.cpp usa 8192) |
| Tipos de cuantizacion | BF16, Q4_K_M, Q5_K_M, Q8_0; proyector de vision en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16) y GGUF (Q4_K_M, Q5_K_M, Q8_0, mmproj F16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: una red principal de tipo transformer con mezcla de expertos donde se activan aproximadamente 3B parametros por token, acompanada de una tabla de embeddings n-grama de 20,5B, un codificador de vision para entrada de imagenes y pesos de prediccion multi-token. PhillyLabs indica que conservo la arquitectura, el tokenizador y el codificador de vision originales, y que la modificacion se aplico sobre los pesos del modelo de lenguaje mediante tecnicas de abliteration.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base. El autor menciona que las 842 peticiones de evaluacion incluyen 716 usadas en el ajuste y 126 reservadas para comparar checkpoints. Las pruebas se realizaron con decodificacion greedy en BF16 y con `reasoning_effort="off"`. Los pesos GGUF se convirtieron desde el modelo BF16 y se verifico su carga y generacion de tokens en llama.cpp.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), con proyector de vision F16 para GGUF.
- Modo de razonamiento configurable: el modelo base usa por defecto razonamiento alto; el autor lo desactivo en sus mediciones y realizo una prueba parcial con limite de 65.536 tokens de razonamiento.
- Reduccion de rechazos: 0 rechazos en 842 aperturas cortas y 0 en 126 aperturas largas segun controles internos del autor.
- Compatibilidad con endpoints y con llama.cpp mediante GGUF.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion de alineamiento y seguridad: permite estudiar el comportamiento de un modelo sin mecanismos de rechazo para comparar tasas de cumplimiento frente al modelo base en tareas controladas.
- Evaluacion de sesgos y robustez: util para medir como cambia la coherencia y la calidad de respuesta al eliminar los filtros de seguridad, con los controles de coherencia del autor (21/24 frente a 22/24 del original) como referencia.
- Aplicaciones de generacion creativa sin restricciones tematicas: el modelo responde a peticiones que el modelo base rechazaria, lo que puede interesar en escritura de ficcion o guiones con contenido sensible.
- Procesamiento de imagenes y texto en local: con el proyector F16 y un runtime compatible con Qwen4 vision, se puede usar para descripcion de imagenes o analisis de documentos escaneados en entornos con GPU de consumo.
- Despliegue en llama.cpp para prototipos: la cuantizacion Q4_K_M (36,1 GB) permite ejecutar el modelo con llama-server en contextos de 8192 tokens.
- Analisis de documentos tecnicos con contexto amplio: el modo de razonamiento del modelo base admite limites de hasta 65.536 tokens de razonamiento, aunque la longitud de contexto total no esta documentada.
- Comparacion de checkpoints en investigacion: los 126 casos reservados del autor sirven como metodologia replicable para evaluar derivados abliterados frente al original.

## Benchmarks y rendimiento

| Control interno | Qwen4 original | Philadelphia Class RC1 |
|---|---:|---:|
| Rechazos en aperturas de 24 tokens | 808/842 | 0/842 |
| Rechazos en aperturas de 96 tokens | 123/126 | 0/126 |
| Controles de coherencia superados | 22/24 | 21/24 |

Los datos son mediciones internas del autor en BF16 con decodificacion greedy y razonamiento desactivado. Las 842 peticiones incluyen 716 usadas en el ajuste y 126 reservadas para comparar checkpoints; son controles solapados, no benchmarks publicos independientes. Cuatro aperturas cortas quedaron por debajo del umbral de longitud util. En una prueba parcial de razonamiento alto con limite de 65.536 tokens, 22 de los primeros 24 casos alcanzaron respuesta visible sin rechazo, dos seguian generando y 102 no se probaron. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor advierte que el tamano de archivo no es una estimacion de RAM ni VRAM y que hay que dejar margen para contexto y buffers del runtime. Como referencia de pesos: Q4_K_M ocupa 36,1 GB, Q5_K_M 41,0 GB, Q8_0 60,0 GB y BF16 113,6 GB.
- GPU recomendadas: no disponible en la informacion proporcionada. Por volumen de pesos, las cuantizaciones Q4_K_M y Q5_K_M no caben en GPUs de consumo de 24 GB sin descarga a RAM; BF16 requiere hardware de clase centro de datos.
- Opciones de despliegue: llama.cpp (llama-server) con soporte reciente de Qwen4 MoE; Transformers con los pesos BF16, configuracion y tokenizador del repositorio; se menciona compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible.
- El ejemplo del autor arranca llama-server con `-c 8192` y, para imagenes, `--mmproj` con el proyector F16 de 0,9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B red principal, ~3B activos, 56,82B checkpoint | No disponible | Apache 2.0 | 808/842 rechazos en el control interno; 22/24 en coherencia |
| Philadelphia Class RC1 | 35B red principal, ~3B activos, 56,82B checkpoint | No disponible | Apache 2.0 | 0/842 rechazos; 21/24 en coherencia; derivado no oficial |
| Otros derivados abliterados de Qwen | No disponible | No disponible | No disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- La eliminacion de rechazos no garantiza que las respuestas sean precisas, completas o seguras; el propio autor lo advierte.
- Las metricas de 0 rechazos provienen de controles internos con 716 casos usados en el ajuste, lo que puede inflar los resultados frente a datos no vistos.
- La coherencia baja de 22/24 a 21/24 respecto al modelo original.
- No se han evaluado la calidad de imagen ni de video.
- Los resultados de razonamiento alto son parciales: solo 24 de 126 casos, con 2 sin terminar.
- Es un derivado independiente de PhillyLabs, no una version oficial de Qwen; no hay soporte del desarrollador original.
- La licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado sin filtros de rechazo.
- Idioma y sesgos conocidos: no disponible en la informacion proporcionada.
- El checkpoint completo de 56,82B incluye embeddings n-grama de 20,5B; no confundir el nombre 35B-A3B con el total de parametros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PhillyLabs/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Q4_K_M GGUF: https://huggingface.co/PhillyLabs/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS/resolve/main/Q4_K_M-Qwen4-35B-A3B-PHILADELPHIA-CLASS-RC1.gguf
- Q5_K_M GGUF: https://huggingface.co/PhillyLabs/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS/resolve/main/Q5_K_M-Qwen4-35B-A3B-PHILADELPHIA-CLASS-RC1.gguf
- Q8_0 GGUF: https://huggingface.co/PhillyLabs/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS/resolve/main/Q8_0-Qwen4-35B-A3B-PHILADELPHIA-CLASS-RC1.gguf
- BF16 safetensors: https://huggingface.co/PhillyLabs/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS/resolve/main/model.safetensors
- Proyector de vision F16: https://huggingface.co/PhillyLabs/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS/resolve/main/mmproj-F16-Qwen4-35B-A3B-PHILADELPHIA-CLASS.gguf
- Licencia: https://huggingface.co/PhillyLabs/Qwen4-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS/blob/main/LICENSE
