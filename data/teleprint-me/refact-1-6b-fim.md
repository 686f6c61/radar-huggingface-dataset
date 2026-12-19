# teleprint-me/refact-1.6b-fim

## Resumen

Refact-1.6B-fim es un modelo de lenguaje especializado en código, desarrollado originalmente por Small Magellanic Cloud AI Ltd. (SmallCloud AI) y distribuido en formato GGUF por el usuario teleprint-me. Está diseñado para asistencia de programación: autocompletado de código, refactorización y conversaciones técnicas, con soporte explícito de Fill-in-the-Middle (FIM), la técnica que permite insertar código en mitad de un contexto existente.

El modelo parte de la arquitectura de Refact-1_6B-fim (smallcloudai/Refact-1_6B-fim), un transformer de tipo LLaMA con multi-query attention y 1.585.842.176 parámetros, entrenado con 1,2 billones de tokens de preentrenamiento y 40.000 millones de tokens de ajuste fino. Su relevancia radica en que ofrece un rendimiento en HumanEval (32,0 % pass@1) superior al de modelos de código más grandes de su época, como StableCode 3B (20,2 %) o ReplitCode v1 3B (21,9 %), con un coste de inferencia muy reducido.

Esta ficha se centra en la variante cuantizada GGUF publicada por teleprint-me, pensada para ejecutarse con llama.cpp en hardware modesto, con licencia BigScience OpenRAIL-M y soporte únicamente de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo LLaMA con multi-query attention |
| Parametros totales | 1.585.842.176 (1,6 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF bf16 (fichero de 3,17 GB); otras cuantizaciones GGUF no especificadas en la model card |
| Idiomas soportados | Ingles (en) |
| Licencia | bigscience-openrail-m |
| Formato de pesos | GGUF (conversion desde Hugging Face via llama.cpp) |
| Precision de entrenamiento | bfloat16 |
| Modelo base | smallcloudai/Refact-1_6B-fim |
| Tamano del repositorio | 24,4 GB |
| Descargas / likes | 99 / 5 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo LLaMA con multi-query attention, con 1,6 B de parámetros en precisión bfloat16. Según la model card, el entrenamiento combinó 1,2 billones de tokens de preentrenamiento con 40.000 millones de tokens de ajuste fino, en un proceso de 28 días. Los datos de preentrenamiento incluyen libros, arXiv, C4, Falcon RefinedWeb, Wikipedia, github-issues, stack_markdown y un conjunto propio de código de GitHub con licencias permisivas. Los conjuntos de datos de ajuste fino citados en los metadatos son bigcode/the-stack-dedup, rombodawg/2XUNCENSORED_MegaCodeTraining188k y bigcode/commitpackft.

La característica técnica diferencial es el soporte nativo de Fill-in-the-Middle (FIM), que permite al modelo completar código entre un prefijo y un sufijo, lo que lo hace apto para autocompletado en editores e IDE. No se documentan en la información disponible detalles sobre RLHF, DPO u otras técnicas de alineación, ni innovaciones adicionales como decodificación especulativa o attention lineal.

## Capacidades

- Generación de código en múltiples lenguajes de programación, con énfasis en Python (el widget de ejemplo usa Python).
- Autocompletado con modo Fill-in-the-Middle (FIM) para insertar código entre contexto previo y posterior.
- Refactorización de código y generación de funciones a partir de descripciones en lenguaje natural.
- Conversaciones técnicas de tipo chat orientadas a programación.
- Comprensión de lenguaje natural relacionada con código (explicaciones, documentación, issues).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada: el modelo está entrenado principalmente en inglés, con menor rendimiento esperado en otros idiomas.

## Casos de uso

- Autocompletado en IDE: integrar el modelo en un editor o plugin (el propio plugin de Refact o cualquier cliente compatible con llama.cpp) para sugerir líneas y bloques de código mientras se escribe, aprovechando el modo FIM para completar entre el código anterior y el posterior.
- Refactorización asistida: pedir al modelo que reescriba funciones existentes con mejor estructura, nombres más claros o patrones idiomáticos, dado su entrenamiento sobre commitpackft y código permisivo de GitHub.
- Generación de tests unitarios: a partir de una función Python, solicitar casos de prueba y aserciones; el modelo puede producir borradores que el desarrollador revisa y ejecuta en CI.
- Documentación de código: generar docstrings y comentarios explicativos para funciones y módulos, útil en tareas de mantenimiento de bases de código heredadas.
- Asistente de chat técnico en local: desplegar el modelo con llama.cpp en una máquina de desarrollo para responder preguntas sobre APIs, sintaxis y errores comunes sin enviar código a servicios externos.
- Enseñanza de programación: usar el modelo como tutor local que explique fragmentos de código o proponga ejercicios, con la ventaja de que el despliegue es autocontenido y sin coste de API.
- Prototipado en entornos con recursos limitados: al ser un modelo de 1,6 B en GGUF, puede ejecutarse en portátiles o equipos sin GPU dedicada para tareas de completado de código de baja latencia.

## Benchmarks y rendimiento

Datos publicados en la model card para el modelo base Refact-1.6-fim:

| Modelo | Tamano | HumanEval pass@1 | HumanEval pass@10 |
|---|---|---|---|
| Refact-1.6-fim | 1,6 B | 32,0 % | 53,0 % |
| StableCode | 3 B | 20,2 % | 33,8 % |
| ReplitCode v1 | 3 B | 21,9 % | No disponible |

No se han publicado en la información disponible resultados de MMLU, GSM8K ni otros benchmarks adicionales para esta variante GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3,2 GB en bf16 (fichero GGUF de 3,17 GB) más overhead de contexto; con cuantizaciones de menor precisión (Q4, Q5) el requisito bajaría a aproximadamente 1-1,5 GB, aunque la model card solo documenta explícitamente el fichero bf16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16 (por ejemplo, RTX 3050, RTX 3060, RTX 4060); en GPUs de gama alta como A100, H100 o RTX 4090 el modelo ocupa una fracción mínima de memoria y el cuello de botella será el ancho de banda, no la capacidad.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer con 4 GB o más de VRAM; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (formato nativo del repositorio), y por extensión cualquier frontend compatible con GGUF como Ollama o servidores basados en llama.cpp. No se documenta soporte de vLLM ni TGI para esta variante.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Refact-1.6-fim (esta variante GGUF) | 1,6 B | No disponible | 32,0 % | bigscience-openrail-m | Hugging Face (GGUF) |
| StableCode | 3 B | No disponible | 20,2 % | No disponible en la informacion | Hugging Face |
| ReplitCode v1 | 3 B | No disponible | 21,9 % | No disponible en la informacion | Hugging Face |

Refact-1.6-fim supera en HumanEval pass@1 a ambos modelos de 3 B pese a tener aproximadamente la mitad de parámetros, lo que lo hace especialmente atractivo para despliegues con restricciones de memoria. Los datos de contexto y licencia de los modelos comparados no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card, pero al entrenarse con código de GitHub y datasets de texto web puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: como todo modelo generativo de código, puede producir APIs, funciones o librerías inexistentes; conviene validar el código generado antes de ejecutarlo.
- Limitaciones de idioma: el modelo está orientado al inglés y puede rendir peor en otros idiomas, tanto en prompts como en documentación generada.
- Limitaciones de contexto: la longitud de contexto no está especificada; el ejemplo de la model card usa `-c 256`, lo que sugiere ventanas moderadas, pero no confirma el máximo.
- Restricciones de licencia: BigScience OpenRAIL-M incluye cláusulas de uso restringido (uso responsable); es necesario revisar los términos antes de un uso comercial en producción.
- Caveat de producción: esta variante GGUF es una conversión de terceros (teleprint-me) del modelo original de SmallCloud AI; para producción conviene verificar la paridad de comportamiento frente al modelo base y fijar una versión concreta del fichero.
- El modelo tiene 1,6 B de parámetros y está especializado en código; no debe usarse como asistente generalista ni para tareas de razonamiento complejo fuera del dominio de programación.

## Enlaces

- Hugging Face (esta variante GGUF): https://huggingface.co/teleprint-me/refact-1.6b-fim
- Modelo base original: https://huggingface.co/smallcloudai/Refact-1_6B-fim
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
- Issue de llama.cpp #3061: https://github.com/ggerganov/llama.cpp/issues/3061
- Pull request de conversión a GGUF: https://github.com/ggerganov/llama.cpp/pull/3329
- Plugin de Refact: https://refact.ai/
- Contenedor Docker open source de Refact: https://github.com/smallcloudai/refact
