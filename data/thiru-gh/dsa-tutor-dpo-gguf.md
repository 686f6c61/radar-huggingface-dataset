# Thiru-gh/dsa-tutor-dpo-GGUF

## Resumen

DSA Tutor es un modelo de lenguaje de 3.085 millones de parametros (3B) especializado en la ensenanza de estructuras de datos y algoritmos (DSA). Lo desarrolla el usuario Thiru-gh y parte de Qwen/Qwen2.5-3B-Instruct, sobre el que se aplica un ajuste fino con LoRA y una posterior optimizacion por preferencias (DPO). El objetivo es ofrecer un tutor conversacional capaz de explicar conceptos, resolver problemas tipo LeetCode paso a paso y corregir errores comunes de estudiantes.

El modelo se distribuye unicamente en formato GGUF cuantizado a 4 bits (Q4_K_M), con un tamano de repositorio de 1,9 GB, lo que lo hace desplegable en hardware de consumo mediante Ollama o llama.cpp. La model card reporta una tasa de exito al primer intento de 39/100 problemas tipo LeetCode en un conjunto de validacion de 100 problemas, frente a 37/100 antes de la fase DPO.

Su relevancia actual reside en el nicho: modelos pequenos y especializados que pueden ejecutarse localmente y que se integran en aplicaciones educativas (el autor menciona una app DSA Tutor con router, planificador, RAG sobre apuntes y verificacion de codigo). No obstante, la ganancia medida del DPO es marginal (2 puntos porcentuales) y no se han publicado benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 (3,09B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (unico formato publicado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-3B-Instruct, con atencion causal estandar y sin innovaciones arquitectonicas propias. El entrenamiento se realizo en tres fases segun la model card: primero un ajuste fino con LoRA sobre 7.334 ejemplos compuestos por pares pregunta-respuesta de apuntes de curso, planes de estudio y soluciones explicadas de problemas LeetCode; despues una fase DPO con 289 pares de preferencia generados automaticamente a partir de errores del propio modelo (ejecutando el codigo contra los ejemplos del problema y usando claves de respuesta en preguntas de opcion multiple); y finalmente la cuantizacion a GGUF Q4_K_M.

No se detalla el numero total de tokens de entrenamiento, la composicion exacta del dataset, el rango del adaptador LoRA ni los hiperparametros del DPO. La innovacion metodologica destacable es el uso de verificacion automatica (ejecucion de codigo y claves de respuesta) para construir los pares de preferencia, lo que evita anotacion humana pero limita la senal a lo que esas comprobaciones pueden capturar.

## Capacidades

- Generacion de texto conversacional orientada a docencia de estructuras de datos y algoritmos.
- Explicacion de soluciones de problemas tipo LeetCode, presumiblemente con analisis de complejidad y alternativas.
- Planificacion de estudio y respuesta a preguntas sobre apuntes de curso (segun el dataset de ajuste fino).
- Generacion de codigo en el contexto de ejercicios algoritmicos.
- Razonamiento multi-paso limitado, apoyado por el uso de un planificador externo en la aplicacion del autor.
- Integracion con Ollama mediante un Modelfile proporcionado por el autor.
- Tool calling / function calling: no confirmado en la informacion disponible (el modelo base lo soporta, pero no se verifica en este fine-tune).
- Capacidades multilingues: no disponibles; el dataset de entrenamiento parece estar en ingles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Tutoria interactiva de algoritmos: el modelo puede mantener conversaciones multi-turno explicando paso a paso un problema de ordenacion o de grafos, corrigiendo el razonamiento del estudiante y proponiendo variantes. Es adecuado por su ajuste especifico sobre apuntes y soluciones explicadas.
- Generacion de pistas progresivas en plataformas de practica: integrado en un backend con verificacion de codigo, el modelo puede producir pistas graduadas en lugar de la solucion completa, reduciendo la dependencia del estudiante de respuestas directas.
- Revision de codigo de ejercicios: dado un fragmento de codigo y los ejemplos del problema, el modelo puede senalar errores logicos y sugerir correcciones, aprovechando que fue entrenado con pares derivados de ejecuciones fallidas.
- Planificacion de temarios: generar planes de estudio semanales sobre DSA a partir de un temario dado, util para cursos introductorios o bootcamps con recursos limitados.
- Asistente local sin conexion para aulas o entornos con privacidad: al ser un GGUF de 1,9 GB, cabe en portatiles con 8 GB de RAM y puede ejecutarse con Ollama sin enviar datos a la nube, lo que encaja en centros educativos con requisitos de privacidad.
- Generacion de preguntas tipo test: el modelo puede redactar preguntas de opcion multiple sobre complejidad, estructuras de datos y patrones algoritmicos, aprovechando el formato de claves de respuesta usado en el DPO.
- Prototipado rapido de asistentes educativos: por su tamano y licencia Apache 2.0, sirve como base para experimentar con pipelines RAG sobre apuntes propios antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Evaluacion | Antes de DPO | Despues de DPO |
|---|---|---|
| Tasa de exito al primer intento en 100 problemas tipo LeetCode (held-out) | 37/100 | 39/100 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica reportada es la tasa de exito en problemas LeetCode, sin detalle sobre el protocolo de evaluacion ni sobre el modelo base sin ajuste fino.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con la cuantizacion Q4_K_M publicada, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 3060, T4); tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU discretas modernas con 4 GB o mas, y en equipos con 8 GB de RAM en modo CPU.
- Opciones de despliegue: Ollama (el autor proporciona un Modelfile), llama.cpp, y cualquier runtime compatible con GGUF (LM Studio, KoboldCpp). vLLM y TGI requeririan convertir los pesos a safetensors, que no se publican en este repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DSA Tutor (este modelo) | 3,09B | No disponible | GGUF Q4_K_M | Apache 2.0 | Fine-tune + DPO sobre Qwen2.5-3B-Instruct, especializado en DSA |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens (segun model card del base) | Safetensors, GGUF | Apache 2.0 | Modelo base, proposito general, sin especializacion en DSA |
| Qwen/Qwen2.5-Coder-3B-Instruct | 3,09B | 32.768 tokens (segun model card del base) | Safetensors, GGUF | Apache 2.0 | Orientado a codigo; probablemente mas fuerte en generacion de codigo, pero sin tutoria pedagogica |
| Modelos de 7B especializados en codigo (p. ej. variantes de CodeLlama o DeepSeek-Coder) | ~7B | Variable | Safetensors, GGUF | Variable | Mayor capacidad pero mas requisitos de hardware; no disponible una comparacion directa publicada |

No se dispone de comparaciones de rendimiento publicadas entre este modelo y alternativas en el mismo conjunto de evaluacion.

## Limitaciones y advertencias

- La mejora tras DPO es marginal (37 a 39 sobre 100), lo que sugiere que la fase de preferencias aporta una senal limitada y que el rendimiento real puede variar mucho segun el problema.
- El conjunto de evaluacion es de solo 100 problemas y no se detalla el protocolo, por lo que la metrica tiene alta incertidumbre estadistica.
- Riesgo de alucinacion en explicaciones algoritmicas y en analisis de complejidad; no hay verificacion automatica en tiempo de inferencia salvo la que anada la aplicacion.
- Solo se publica formato GGUF Q4_K_M; no hay safetensors ni otras cuantizaciones, lo que limita el ajuste fino posterior y el despliegue en vLLM/TGI.
- Idiomas soportados no documentados; el entrenamiento parece centrado en ingles, por lo que el rendimiento en castellano es incierto.
- El dataset de ajuste fino (7.334 ejemplos) y el de DPO (289 pares) son pequenos, lo que puede provocar sobreajuste a los estilos de los apuntes y soluciones concretos usados.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el contenido pedagogico generado.
- No se confirma soporte de tool calling ni de contexto largo en este fine-tune, aunque el modelo base los ofrezca.

## Enlaces

- Hugging Face: https://huggingface.co/Thiru-gh/dsa-tutor-dpo-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
