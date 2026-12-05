# pranil00/ONIX-DeepSeek-R1-Distill-Llama-8B-GGUF

## Resumen

ONIX-DeepSeek-R1-Distill-Llama-8B-GGUF es una cuantización en formato GGUF del modelo DeepSeek-R1-Distill-Llama-8B, publicada por el usuario pranil00 bajo la etiqueta "ONIX Community". No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos del destilado oficial de DeepSeek a cuantización Q4_K_M, realizada con llama.cpp y verificada según la model card. El modelo base es un destilado de razonamiento de DeepSeek que combina la arquitectura Llama 3 de 8.030 millones de parámetros con el pipeline de generación de cadenas de razonamiento de DeepSeek-R1.

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento de 8B parámetros en hardware de consumo, gracias a un peso de 4,58 GB en Q4_K_M. Es una opción práctica para desarrolladores que quieren probar razonamiento multi-paso, matemáticas y código en local sin depender de infraestructura en la nube, aunque con las limitaciones propias de una cuantización agresiva y de un modelo destilado.

El repositorio tiene 231 descargas y 0 likes en el momento de la consulta, lo que indica una adopción limitada. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), destilado de DeepSeek-R1 |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base DeepSeek-R1-Distill-Llama-8B soporta 131.072 tokens, pero la model card de esta cuantizacion no lo confirma) |
| Tipos de cuantizacion | Q4_K_M (unico publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tamano del fichero: 4,58 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only con la arquitectura Llama 3, de 8.030 millones de parametros, que DeepSeek destilo a partir de su modelo R1 de razonamiento. El proceso de destilacion transfiere las capacidades de generacion de cadenas de razonamiento del modelo profesor a un modelo alumno mas pequeno, de modo que el alumno aprende a producir trazas de razonamiento antes de dar la respuesta final. La model card de esta cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card del modelo base.

La contribucion de esta publicacion es puramente de conversion: los pesos originales se han convertido a GGUF y cuantizado a Q4_K_M con llama.cpp, con verificacion de conversion de tensores segun el autor. No se documentan innovaciones adicionales de arquitectura, decodificacion especulativa ni atencion lineal en esta ficha.

## Capacidades

- Generacion de texto conversacional y de respuesta a instrucciones.
- Razonamiento multi-paso mediante cadenas de pensamiento (el modelo base usa etiquetas think para delimitar el razonamiento interno).
- Resolucion de problemas matematicos y de logica, heredada del entrenamiento de razonamiento del modelo base.
- Generacion y explicacion de codigo en lenguajes habituales, con capacidad de razonamiento previo sobre el problema.
- Soporte de conversaciones multi-turno (pipeline text-generation con tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su despliegue en servicios de inferencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni tool calling en la model card de esta cuantizacion.

## Casos de uso

- Razonamiento local en portatil: con 4,58 GB de pesos en Q4_K_M, el modelo se puede cargar en un portatil con 8-16 GB de RAM o en una GPU de consumo con 6-8 GB de VRAM, lo que permite probar razonamiento multi-paso sin conexion.
- Asistente de matematicas y logica: el modelo genera trazas de razonamiento antes de la respuesta, util para explicar paso a paso la resolucion de problemas en entornos educativos o de analisis.
- Generacion de codigo en local: se puede integrar en editores o scripts de automatizacion mediante llama.cpp u Ollama para autocompletar funciones, explicar errores y proponer refactorizaciones sin enviar codigo a la nube.
- Prototipado de agentes conversacionales: su naturaleza conversacional y el tag endpoints_compatible permiten montar un endpoint de chat rapido para validar flujos de atencion al cliente o asistentes internos antes de escalar a un modelo mayor.
- Analisis de documentos con contexto medio: aunque el contexto efectivo no esta confirmado en esta cuantizacion, el modelo base soporta ventanas amplias; en la practica se puede usar para resumir y razonar sobre fragmentos de texto de varios miles de tokens.
- Educacion y divulgacion: sirve para demostrar como funciona un modelo de razonamiento destilado, comparando sus trazas internas con las de modelos mayores, en talleres o cursos de IA open source.
- Inferencia en CPU: al ser GGUF, se puede ejecutar en servidores sin GPU mediante llama.cpp, adecuado para tareas por lotes de baja concurrencia donde la latencia no es critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta cuantizacion no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes, y no se deben atribuir a esta conversion los resultados del modelo base sin verificacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con Q4_K_M (pesos de 4,58 GB mas overhead de contexto y KV cache). Con contextos largos, la KV cache puede anadir varios GB adicionales.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en el entorno profesional, A100 o H100 para despliegues con concurrencia. Cabe en GPUs de consumo de 8 GB con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM; con 6 GB puede funcionar con contexto reducido.
- Opciones de despliegue: Ollama (`ollama run pranil00/ONIX-DeepSeek-R1-Distill-Llama-8B-GGUF`), llama.cpp (`llama-cli -m DeepSeek-R1-Distill-Llama-8B-Q4_K_M.gguf`), y servidores compatibles con GGUF como llama-cpp-python o LM Studio. vLLM y TGI no consumen GGUF de forma nativa sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia cualitativa, un 8B en Q4_K_M en una RTX 4090 suele generar decenas de tokens por segundo, pero no se aporta medicion verificada para esta conversion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| ONIX-DeepSeek-R1-Distill-Llama-8B-GGUF (esta ficha) | 8,03B | no disponible en esta cuantizacion | GGUF Q4_K_M, 4,58 GB | Apache 2.0 | Hugging Face, 231 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Llama-8B (base) | 8,03B | 131.072 tokens segun el modelo base | safetensors | Apache 2.0 (heredada) | Hugging Face, ampliamente descargado |
| DeepSeek-R1-Distill-Qwen-7B | 7B aprox. | no disponible | safetensors y GGUF comunitarios | Apache 2.0 | Hugging Face |
| Llama 3.1 8B Instruct | 8,03B | 131.072 tokens | safetensors y GGUF | Llama 3.1 Community License | Hugging Face, Meta |

La comparativa se limita a parametros, contexto, formato y licencia porque no hay benchmarks publicados para esta cuantizacion concreta. Frente al modelo base, esta version pierde precision por la cuantizacion Q4_K_M pero gana en facilidad de despliegue local. Frente a Llama 3.1 8B Instruct, la diferencia principal es el entrenamiento orientado a razonamiento y la licencia Apache 2.0, mas permisiva para uso comercial.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos originales en safetensors; puede degradar tareas de razonamiento fino, matematicas complejas y generacion de codigo largo.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar hechos, citas o APIs; las trazas de razonamiento no garantizan correccion y pueden contener errores plausibles.
- Sesgos conocidos: no documentados en esta model card; el modelo base hereda los sesgos de sus datos de entrenamiento, no auditados aqui.
- Idiomas soportados: no disponibles; no se debe asumir un rendimiento multilingue solido sin evaluacion previa.
- Contexto efectivo: no confirmado en esta cuantizacion; usar ventanas muy largas puede degradar la calidad y aumentar el consumo de memoria.
- Licencia Apache 2.0 declarada, permisiva para uso comercial, pero conviene verificar la licencia del modelo base y de los datos de destilacion antes de un despliegue en produccion.
- Repositorio con 0 likes y 231 descargas: no hay evidencia de validacion comunitaria amplia; la verificacion de autenticidad la aporta solo el autor.
- El autor no publica otras cuantizaciones (Q5, Q8, etc.) en este repo, lo que limita el ajuste fino entre calidad y memoria.
- No se documentan capacidades de tool calling ni de agentes; no conviene asumirlas sin pruebas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-DeepSeek-R1-Distill-Llama-8B-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
- Repositorio de DeepSeek-R1 (modelo profesor): https://huggingface.co/deepseek-ai/DeepSeek-R1
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
