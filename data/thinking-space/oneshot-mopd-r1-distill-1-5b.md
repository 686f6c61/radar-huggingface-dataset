# Thinking-Space/OneShot-MOPD-R1-Distill-1.5B

## Resumen

OneShot-MOPD-R1-Distill-1.5B es un modelo de lenguaje de 1.777 millones de parametros desarrollado por Thinking-Space, obtenido mediante destilacion on-policy multi-profesor (MOPD) a partir de DeepSeek-R1-Distill-Qwen-1.5B. El modelo se entrena con un unico prompt por dominio (matematicas, codigo e instruction following, en proporcion 1:1:1) y tres profesores especializados, lo que lo convierte en una demostracion practica de destilacion on-policy con un solo ejemplo de entrenamiento por tarea.

La arquitectura subyacente es Qwen2 (transformer decoder-only denso) con 1.777.088.000 parametros en pesos completos, contexto de entrenamiento de hasta 4.096 tokens de prompt y 7.680 de respuesta, y soporte para ingles y chino. Se distribuye en formato safetensors bajo licencia MIT, con 175 descargas y sin likes en el momento de la consulta.

Su relevancia actual reside en el metodo: el paper asociado (arXiv:2609.04172) propone repensar la destilacion on-policy mostrando que un solo ejemplo por dominio, combinado con profesores especializados, mejora de forma medible el rendimiento del estudiante en MATH-500, AMC 2023, AIME 2025, LiveCodeBench v6 y Multi-IF frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens de prompt / 7.680 de respuesta en entrenamiento; no se especifica la ventana maxima de inferencia |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only denso de la familia Qwen2 con 1.777 millones de parametros. Sobre esa base se aplica destilacion on-policy multi-profesor (MOPD) con muestreo de tokens: el estudiante genera rollouts y se alinea con la distribucion de tres profesores especializados segun el dominio. Los profesores son JustRL-DeepSeek-1.5B para matematicas, Nemotron-Research-Reasoning-Qwen-1.5B-v2 para codigo y UltraData-IF-1.5B para instruction following.

El entrenamiento utiliza un unico prompt por dominio (matematicas, codigo e IF en proporcion 1:1:1), 300 pasos, 64 rollouts por paso, optimizador AdamW con tasa de aprendizaje 1e-6 y longitudes maximas de 4.096 tokens de prompt y 7.680 de respuesta. El checkpoint publicado corresponde al paso 300. La innovacion tecnica destacable es precisamente la eficiencia del metodo: un solo ejemplo de entrenamiento por dominio es suficiente para mejorar de forma consistente al estudiante en los benchmarks evaluados, lo que reduce drasticamente el coste de datos frente a enfoques de destilacion clasicos.

## Capacidades

- Generacion de texto y razonamiento en dominios matematicos, con mejoras notables en MATH-500, AMC 2023 y AIME 2025 respecto al modelo base.
- Generacion de codigo, evaluada en LiveCodeBench v6, con soporte para instrucciones de programacion en Python y otros lenguajes.
- Instruction following multi-turno y multilingue, evaluado en Multi-IF con 8 idiomas en el turno final.
- Modo de razonamiento con etiquetas think heredado de la familia DeepSeek-R1, que permite separar el razonamiento interno de la respuesta final.
- Soporte de conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Capacidades multilingues limitadas a ingles y chino segun los metadatos del modelo.
- No se documenta soporte de tool calling, function calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Tutoria matematica automatizada: el modelo puede resolver problemas de competicion (AMC, AIME) y explicar el razonamiento paso a paso gracias a su modo think, con un rendimiento de 31,04 en AIME 2025 y 88,44 en MATH-500, adecuado para asistencia educativa en niveles preuniversitarios.
- Generacion de codigo asistida en entornos de desarrollo: con 22,86 en LiveCodeBench v6, puede emplearse como autocompletado o generador de funciones en pipelines de revision de codigo, aunque su tamano de 1.5B lo hace mas apto para tareas acotadas que para repositorios completos.
- Clasificacion y seguimiento de instrucciones en produccion: su rendimiento de 27,38 en Multi-IF (8 idiomas) permite usarlo en tareas de enrutamiento de peticiones o extraccion estructurada con instrucciones complejas.
- Despliegue en entornos con recursos limitados: al ser un modelo de 1.5B con licencia MIT, es viable en GPUs de consumo (por ejemplo, RTX 4090 o superiores) y en servicios de inferencia como TGI o vLLM, lo que facilita su integracion en aplicaciones on-premise.
- Investigacion en destilacion on-policy: el checkpoint sirve como referencia reproducible para estudiar el efecto de un solo ejemplo por dominio y de profesores especializados en la alineacion del estudiante.
- Generacion de contenido en ingles y chino: su soporte bilingue permite tareas de redaccion, resumen o traduccion asistida entre ambos idiomas, aunque sin garantias de calidad fuera de esos dos idiomas.
- Evaluacion comparativa de metodos de destilacion: al publicarse el checkpoint en el paso 300 junto con el paper, es util como linea base para comparar tecnicas de distillation en modelos pequenos.

## Benchmarks y rendimiento

| Dominio | Benchmark | Estudiante base | OneShot-MOPD-R1-Distill-1.5B | Profesor del dominio |
|---|---|---:|---:|---:|
| Matematicas | MATH-500 | 83,93 | 88,44 | 91,47 |
| Matematicas | AMC 2023 | 70,31 | 80,94 | 88,43 |
| Matematicas | AIME 2025 | 22,92 | 31,04 | 38,33 |
| Codigo | LiveCodeBench v6 | 19,43 | 22,86 | 30,10 |
| Instruction following | Multi-IF (8 idiomas, turno final) | 20,84 | 27,38 | 28,58 |
| Global | Media | 43,5 | 50,1 | 55,4 |

Los datos proceden de la model card del autor. El modelo mejora al estudiante base en todos los benchmarks, con un incremento medio de 6,6 puntos, y se acerca al profesor de dominio sin alcanzarlo.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 3,6 GB de pesos mas overhead de activaciones y KV cache, en torno a 5-6 GB para contextos largos.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB; en 4 bits, alrededor de 1,2 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para fp16; A100, H100 o L40S para despliegues de mayor throughput; RTX 4090, RTX 3090 o RTX 4080 son suficientes para uso en consumer.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en fp16 y en tarjetas con 4 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: transformers (referencia oficial), text-generation-inference (TGI, etiqueta `text-generation-inference` en el Hub), vLLM y llama.cpp/Ollama mediante conversion a GGUF (no se proporciona GGUF oficial).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneShot-MOPD-R1-Distill-1.5B | 1,78B | 4.096 prompt / 7.680 respuesta (entrenamiento) | Media 50,1 en MATH-500, AMC 2023, AIME 2025, LiveCodeBench v6 y Multi-IF | MIT | Hugging Face (175 descargas) |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,78B | No disponible en la informacion | Media 43,5 en los mismos benchmarks | MIT (segun el modelo base) | Hugging Face |
| JustRL-DeepSeek-1.5B | 1,5B (aprox.) | No disponible | 91,47 en MATH-500, 88,43 en AMC 2023, 38,33 en AIME 2025 | No disponible | Hugging Face |
| Nemotron-Research-Reasoning-Qwen-1.5B-v2 | 1,5B (aprox.) | No disponible | 30,10 en LiveCodeBench v6 | No disponible | Hugging Face |
| UltraData-IF-1.5B | 1,5B (aprox.) | No disponible | 28,58 en Multi-IF | No disponible | Hugging Face |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de otros modelos de 1.5B de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al derivar de DeepSeek-R1-Distill-Qwen-1.5B, hereda los sesgos del modelo base.
- Riesgo de alucinacion: presente en tareas de generacion abierta y en dominios fuera de matematicas, codigo e instruction following, donde el entrenamiento no ha incidido.
- Limitaciones de contexto: la ventana de entrenamiento es de 4.096 tokens de prompt y 7.680 de respuesta; no se especifica la ventana maxima de inferencia, por lo que conviene validar el comportamiento en contextos largos.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado ni evaluado.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la obligacion de incluir el aviso de copyright y la licencia.
- Caveats para produccion: el modelo se entrena con un unico prompt por dominio, por lo que su generalizacion fuera de las distribuciones de MATH-500, AMC, AIME, LiveCodeBench y Multi-IF no esta validada; se recomienda evaluacion propia antes de desplegarlo en tareas criticas.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en flujos que requieran invocacion de herramientas.
- El checkpoint corresponde al paso 300 de un entrenamiento corto (300 pasos), por lo que no se ha explorado el efecto de entrenamientos mas largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thinking-Space/OneShot-MOPD-R1-Distill-1.5B
- Paper (arXiv): https://arxiv.org/abs/2609.04172
- PDF del paper: https://arxiv.org/pdf/2609.04172
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2609.04172
- Repositorio GitHub: https://github.com/Thinking-Space/One-Shot-OPD
- Coleccion en Hugging Face: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Profesor de matematicas: https://huggingface.co/hbx/JustRL-DeepSeek-1.5B
- Profesor de codigo: https://huggingface.co/nvidia/Nemotron-Research-Reasoning-Qwen-1.5B-v2
- Profesor de instruction following: https://huggingface.co/Thinking-Space/UltraData-IF-1.5B
- Anuncio en X/Twitter: https://x.com/HBX_hbx/status/2095716853196747175
