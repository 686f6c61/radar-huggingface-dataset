# noorfa/NorskMate-7B-tutor

## Resumen

NorskMate-7B-tutor es un modelo de lenguaje de 7.104 millones de parámetros especializado en corrección gramatical y tutoría de noruego bokmål. Lo desarrolla Noor Fatima (equipo TNN) en el marco del curso IN5640 de la Universidad de Oslo, y se distribuye como un fine-tuning LoRA fusionado sobre el modelo base noorfa/NorskMate-7B. Su función principal es recibir una frase escrita por un estudiante de noruego y devolver una versión corregida, además de responder preguntas breves sobre la lengua.

El modelo parte de una arquitectura transformer de tipo Qwen3 (según los tags del repositorio) y se ha afinado con LoRA de rango 64 sobre las proyecciones de atención y MLP. El entrenamiento se realizó íntegramente en CPU con 3.024 ejemplos durante 2 épocas, seleccionando el checkpoint de la primera época. Es relevante como ejemplo de adaptación de un modelo de 7B a una tarea lingüística muy concreta con recursos de cómputo mínimos y datos públicos.

Se trata de un prototipo de investigación, no de un producto. Su rendimiento en la tarea de corrección es modesto (F0.5 de 0,282 a nivel de palabra en el test de ASK-GEC), con alta precisión pero baja exhaustividad: corrige bien cuando detecta un error, pero pasa por alto la mayoría. La licencia CC BY-SA 4.0 permite uso comercial con atribución y compartir igual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según tags) |
| Parámetros totales | 7.104.444.416 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con max length 768) |
| Tipos de cuantización | no disponible (pesos en safetensors, probablemente bfloat16) |
| Idiomas soportados | noruego bokmål (nb), inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 7B parámetros, base de la familia Qwen3 según los tags del repositorio, sobre el que se aplicó un adaptador LoRA de rango 64, alpha 128 y dropout 0,05 en todas las proyecciones de atención y MLP. El adaptador se fusionó en el modelo base tras su primera fase de cooldown (iteración 58.937); el modelo base final del proyecto (iteración 76.506) no se usó para este tutor. El entrenamiento se hizo solo en CPU (un nodo de 128 núcleos), con learning rate 1e-4, longitud máxima de 768 tokens y cálculo de pérdida únicamente sobre los tokens de respuesta.

Los datos de entrenamiento son 3.024 ejemplos y 2 épocas, con el checkpoint de la época 1 seleccionado sobre una partición reservada del split de entrenamiento de ASK-GEC. Las fuentes son todas públicas: ASK-GEC (frases reales de aprendices con correcciones docentes), norwegian_qa de Språkrådet, Tatoeba, OASST1 (parte en bokmål traducida automáticamente), Dolly-15k y norwegian-alpaca. Solo se conservaron correcciones pequeñas (1-3 ediciones de como máximo 2 palabras) para que el modelo aprenda a corregir en lugar de reescribir, y se filtró el solapamiento con los datos de evaluación mediante n-gramas de 13. Las porciones generadas o traducidas automáticamente son minoritarias (75 y 50 de 3.024 ejemplos).

## Capacidades

- Corrección de frases en noruego bokmål: devuelve una versión corregida de la frase de entrada, con ediciones pequeñas y localizadas.
- Respuesta a preguntas breves sobre la lengua noruega (basadas en el corpus de Språkrådet).
- Conversación cotidiana sencilla en bokmål e inglés, heredada de OASST1 y Dolly.
- Instrucciones generales en noruego e inglés (norwegian-alpaca, Dolly).
- Formato de prompt específico con cabecera de sistema y turnos `### Bruker:` / `### NorskMate:`.
- No dispone de tool calling, function calling, modo de razonamiento explícito, visión ni audio.
- No se ha entrenado para explicar errores gramaticales de forma fiable, solo para corregirlos.

## Casos de uso

- Corrección de redacciones de estudiantes de noruego: el modelo recibe una frase de un aprendiz y devuelve una versión corregida con ediciones mínimas, adecuado porque se entrenó con frases reales de ASK-GEC y aprende a no reescribir en exceso.
- Asistente de práctica de escritura en bokmål: integrado en un editor o chat, sugiere correcciones puntuales mientras el usuario escribe, aprovechando su alta precisión (0,550) cuando detecta un error.
- Respuesta a dudas lingüísticas concretas: puede responder preguntas breves sobre normas del noruego a partir del corpus de Språkrådet, útil en un chatbot de consulta rápida.
- Generación de ejercicios de lengua: a partir de frases de Tatoeba se pueden construir pequeños ejercicios de corrección, ya que el modelo fue entrenado con ese formato.
- Prototipo de herramienta educativa en cursos de noruego como segunda lengua: sirve para experimentar con retroalimentación automática en un entorno controlado, dado su carácter de investigación.
- Filtro de primera pasada en pipelines de revisión: por su alta precisión y baja exhaustividad, encaja como detector conservador de errores que luego revisa un humano o un modelo mayor.
- Conversación básica de apoyo en bokmål e inglés: puede mantener diálogos cotidianos sencillos gracias a los datos de OASST1 y Dolly, aunque sin afinado de seguridad.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el test de ASK-GEC (4.754 frases reales de aprendices):

| Métrica | Valor |
|---|---|
| F0.5 a nivel de palabra | 0,282 (IC bootstrap 95%: 0,263–0,302) |
| Precisión | 0,550 |
| Exhaustividad (recall) | 0,096 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 14-15 GB para los pesos (7,1B parámetros), más overhead de activaciones y caché KV; con 16 GB de VRAM es ajustado, 24 GB es cómodo.
- En cuantización de 8 bits: aproximadamente 8-9 GB de VRAM; en 4 bits: unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; RTX 3090, RTX 4080 o RTX 4070 Ti Super (16 GB) para 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en bfloat16 y en GPUs de 8-12 GB con cuantización 4 bits.
- Opciones de despliegue: transformers (probado por el autor), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp u Ollama si se convierten los pesos a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento se hizo en CPU, pero no se documentan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NorskMate-7B-tutor | 7,1B | no disponible | Corrección y tutoría de bokmål | CC BY-SA 4.0 | Hugging Face |
| NorMistral-7B-warm (NbAiLab) | 7B | no disponible | Modelo general en noruego | Apache 2.0 | Hugging Face |
| NorGPT-3B (Nasjonalbiblioteket) | 3B | no disponible | Generación en noruego | no disponible | Hugging Face |
| noorfa/NorskMate-7B (base) | 7,1B | no disponible | Modelo base del proyecto | CC BY-SA 4.0 | Hugging Face |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Prototipo de investigación de un proyecto de curso; no sustituye a un profesor ni a una herramienta de corrección profesional.
- Baja exhaustividad (0,096): pasa por alto la mayoría de errores, especialmente en frases con varios errores o errores grandes.
- Corrige pero no explica de forma fiable los errores gramaticales.
- Solo bokmål; no cubre nynorsk ni otros dialectos o variantes.
- Sin afinado de seguridad: puede generar contenido inapropiado o sesgado.
- Parte de los datos de entrenamiento son generados o traducidos automáticamente (norwegian-alpaca y OASST1 en bokmål), lo que puede introducir artefactos.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y obligación de compartir igual las obras derivadas; revisar compatibilidad en productos propietarios.
- El modelo tutor se basa en un checkpoint intermedio del modelo base (iteración 58.937), no en la versión final (76.506); puede haber divergencias respecto al modelo base publicado.
- Longitud de contexto no documentada; el entrenamiento usó 768 tokens, por lo que frases o conversaciones largas pueden degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noorfa/NorskMate-7B-tutor
- Modelo base: https://huggingface.co/noorfa/NorskMate-7B
- Código: https://github.uio.no/noorfa/NorskMate
- Dataset ASK-GEC: https://huggingface.co/datasets/ltg/ask-gec
- Dataset norwegian_qa: https://huggingface.co/datasets/hhval/norwegian_qa
- Dataset norwegian-alpaca: https://huggingface.co/datasets/NbAiLab/norwegian-alpaca
- Dataset OASST1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Dataset Dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Tatoeba: https://tatoeba.org
