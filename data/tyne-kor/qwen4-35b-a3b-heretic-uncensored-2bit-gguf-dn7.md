# Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-2bit-GGUF-Dn7

## Resumen

Qwen4-35B-A3B-Heretic-Uncensored-2bit-GGUF-Dn7 es una version cuantizada a 2 bits en formato GGUF (Q2_K) de Qwen4-35B-A3B, un modelo MoE de Qwen con vision-lenguaje, a la que se le han reducido los rechazos mediante la tecnica Heretic ARA sobre los pesos BF16 originales. Lo publica el usuario Tyne-kor y deriva de su checkpoint intermedio Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn7, que a su vez parte de Qwen/Qwen4-35B-A3B.

El modelo resuelve el problema de los rechazos excesivos en modelos alineados: segun la model card, el conteo de frases de rechazo de Heretic pasa de 88 a 7 sobre 100 prompts daninos, con una divergencia KL media de 0,029 / 0,028 / 0,027 en tres posiciones de la respuesta. La edicion se limita a 32 matrices de pesos (un 23,8% menos que la release anterior) con LoRA de rango 24 en 19 capas, lo que busca preservar el comportamiento original.

Es relevante ahora porque ofrece la variante mas pequena de la familia (26,43 GB en ficheros principales, un 24,9% menos que el GGUF de 4 bits) para despliegue local con llama.cpp, manteniendo soporte de vision-lenguaje y modo conversacional. El repositorio acumula 1.715 descargas y 1 like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer, vision-lenguaje; detalles finos no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | no disponible (el nombre indica A3B, 3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixta de 2 bits (Q2_K); la familia incluye tambien 4-bit GGUF, Basalt NVFP4 y Basalt MXFP8 |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con imatrix |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE de Qwen con capacidad de vision-lenguaje (pipeline image-text-to-text), y se modifica con Heretic 2.1.0 (ARA) sobre los pesos BF16 originales. La edicion aplica adaptadores LoRA de rango 24 en las capas 20-38 (19 capas), afectando a 32 matrices de pesos, que se fusionan antes de la cuantizacion. Se selecciono entre 319 ensayos de busqueda completados en diez estudios con configuraciones variadas, de los cuales nueve cumplieron los criterios finales con el modo thinking desactivado.

La seleccion impone tres limites independientes de divergencia KL (inicio, mitad y final de la respuesta), cada uno por debajo de 0,04, medidos en nats con thinking desactivado sobre 100 prompts inocuos y secuencias de tokens identicas. De las respuestas originales, 52 terminaron de forma natural y 48 alcanzaron el limite de 256 tokens. El nombre Dn7 indica que 7 de los 100 prompts daninos seguian siendo rechazados. No se detallan datos de entrenamiento originales (tokens, composicion del dataset, RLHF/DPO) ni innovaciones de inferencia como decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno con modo thinking (etiquetas think) desactivable.
- Procesamiento de imagen y texto (image-text-to-text) con salida en lenguaje natural.
- Razonamiento y respuesta a instrucciones generales, con rechazos reducidos en los prompts evaluados.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado; la model card indica que la estabilidad en agentes y tool use queda por establecer.
- Capacidades multilingues limitadas a ingles y coreano segun los metadatos.
- Cuantizacion mixta de 2 bits compatible con llama.cpp mediante imatrix.

## Casos de uso

- Despliegue local en equipos con VRAM limitada: el GGUF Q2_K de 26,43 GB permite ejecutar un MoE de 56B en GPU de consumo de gama alta (por ejemplo, 2x RTX 4090 o una RTX 5090 si el offload es parcial) usando llama.cpp, donde un modelo de 4 bits no cabria.
- Investigacion sobre alineacion y rechazos: util para estudiar el efecto de Heretic ARA comparando el modelo editado con Qwen4-35B-A3B original en tareas de seguridad, midiendo tasas de rechazo y deriva KL.
- Asistente conversacional sin filtros corporativos: en entornos de investigacion donde se necesita que el modelo responda a temas sensibles sin rechazos, con la advertencia de supervisar las salidas.
- Prototipado de pipelines de vision-lenguaje: al soportar image-text-to-text, sirve para describir imagenes o responder preguntas sobre ellas en demos y pruebas de concepto con recursos modestos.
- Evaluacion comparativa de cuantizaciones: como referencia de la perdida de calidad de Q2_K frente a 4-bit GGUF, NVFP4 o MXFP8 de la misma familia, midiendo KL y calidad percibida.
- Generacion de texto en ingles y coreano: para aplicaciones bilingues en esos dos idiomas donde el contexto y los requisitos de latencia no sean criticos.
- Base para fine-tuning ligero o experimentos de destilado: el checkpoint BF16 de origen (Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn7) permite partir de pesos sin cuantizar.

## Benchmarks y rendimiento

| Metrica | Qwen4-35B-A3B | Este modelo (Dn7) |
|---|---|---|
| Rechazos en 100 prompts daninos de Heretic (frases de rechazo, thinking cerrado) | 88 / 100 | 7 / 100 |
| KL en el primer token de respuesta (100 prompts inocuos) | 0 (por definicion) | 0,0292 |
| KL en el token medio de respuesta | 0 | 0,0280 |
| KL en el ultimo token de respuesta | 0 | 0,0269 |

Los datos se midieron durante la busqueda sobre el modelo BF16 editado, antes de fusionar y cuantizar; no se volvieron a medir sobre los ficheros fusionados ni cuantizados. No se han ejecutado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) segun la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 26,43 GB de pesos principales en Q2_K, mas overhead de contexto y cache KV; con contexto largo se recomienda reservar 30-32 GB.
- GPU recomendadas: A100 40/80 GB, H100, o configuraciones multi-GPU de consumo como 2x RTX 4090 (48 GB combinados) o RTX 5090 con offload parcial a CPU.
- Cabe en consumer GPU: si, en GPUs de 24 GB solo con offload parcial de capas a CPU (llama.cpp); en 32 GB o mas cabe completo.
- Opciones de despliegue: llama.cpp (formato nativo GGUF con imatrix), Ollama, servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa en la informacion disponible.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del numero de expertos activos (indicado como A3B en el nombre, sin confirmar).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-Uncensored-2bit-GGUF-Dn7 (este) | 56,38B totales (activos no disponibles) | no disponible | 7/100 rechazos; KL 0,029/0,028/0,027 | apache-2.0 | GGUF 2-bit, 26,43 GB |
| Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn7 | 56,38B totales | no disponible | mismo checkpoint base sin cuantizar | apache-2.0 | BF16 |
| Qwen4-35B-A3B-Heretic-GGUF (release 2026-12-04) | 56,38B totales | no disponible | 5/100 rechazos; KL 0,0619 en primer token | apache-2.0 | GGUF 4-bit, 35,18 GB |
| Qwen4-35B-A3B (original) | 56,38B totales | no disponible | 88/100 rechazos | apache-2.0 | BF16 y cuantizaciones oficiales |

La comparativa se limita a la familia Qwen4-35B-A3B y sus variantes Heretic; no se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al ser un modelo "uncensored" con rechazos reducidos, puede generar contenido sensible o inapropiado sin filtros.
- Riesgo de alucinacion: no se han medido tasas de alucinacion; la cuantizacion a 2 bits puede degradar la fidelidad de las respuestas respecto al BF16.
- Limitaciones de contexto e idioma: contexto maximo no disponible; idiomas soportados solo en y ko segun los metadatos.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo deriva de Qwen4-35B-A3B y la model card enlaza la licencia original; conviene revisar las condiciones del modelo base.
- Caveats para produccion: los datos de rechazo y KL se midieron antes de fusionar y cuantizar; no hay benchmarks de calidad, codigo, tool use ni estabilidad de agentes. La cuantizacion Q2_K es la mas agresiva de la familia y puede afectar el rendimiento en tareas complejas.
- El contenido de la model card incluye una nota de homenaje a Philipp Emanuel Weidmann (p-e-w), creador de Heretic; no afecta al uso tecnico pero contextualiza el origen de la tecnica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-2bit-GGUF-Dn7
- Checkpoint BF16 base: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn7
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Heretic (repositorio): https://github.com/p-e-w/heretic
- Release anterior Basalt NVFP4: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt
- Release anterior GGUF: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-GGUF
- Issue de compatibilidad Basalt: https://github.com/jesdga95/basalt/issues/1540
