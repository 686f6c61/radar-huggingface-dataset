# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl5-s20

## Resumen
Qwen3.5-0.8B-JRAG-Reader-rl5-s20 es un modelo derivado de Qwen/Qwen3.5-0.8B (Apache-2.0) publicado por el usuario ryusuke8318 en Hugging Face. Se trata de un lector especializado para tareas de RAG (generación aumentada por recuperación) sobre Wikipedia en japones: recibe un conjunto de chunks recuperados y una pregunta, y devuelve un JSON con la respuesta y el identificador del chunk que la respalda. El autor solo documenta el idioma `ja` y un pipeline de `text-generation` orientado a conversación.

El modelo resulta relevante porque aplica un ajuste fino muy específico, con GRPO (optimización de política por grupo con recompensa por refuerzo) y LoRA, sobre un checkpoint previo del mismo autor (s3r8). La recompensa combina coincidencia exacta de la respuesta y coincidencia del `chunk_id` de evidencia, lo que empuja al modelo a producir respuestas verificables con su cita de fuente, algo poco común en modelos de menos de 1.000 millones de parámetros.

Con 873.438.784 parámetros (según metadatos del Hub), pesos en safetensors y un tamaño de repositorio de 1,8 GB, es un modelo pequeño desplegable en hardware modesto. Su uso está claramente acotado a la tarea de lectura extractiva de contexto en japones; no se ha publicado información sobre arquitectura interna del modelo base ni sobre benchmarks formales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (brazo derivado de Qwen3.5-0.8B; no se especifica el detalle interno en la ficha) |
| Parametros totales | 873.438.784 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE según la información publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en safetensors) |
| Idiomas soportados | japones (`ja`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-0.8B (Apache-2.0) y se ajusta con LoRA, integrando las adaptaciones en los pesos finales. El autor indica que el punto de partida es su modelo previo `Qwen3.5-0.8B-JRAG-Reader-s3r8`, a su vez construido como un "model soup": la media elemento a elemento (1/3 cada uno) de tres variantes ajustadas con LoRA sobre Qwen3.5-0.8B (r6, r11, r8), sin entrenamiento adicional en esa fase.

Sobre s3r8 se aplica un entrenamiento de refuerzo de 20 pasos con GRPO y LoRA. La función de recompensa es `0,5 × coincidencia exacta de la respuesta + 0,5 × coincidencia del chunk_id de evidencia`, lo que obliga al modelo a emitir no solo la respuesta sino también la referencia correcta del pasaje. La salida esperada es un JSON con las claves `answer` y `chunk_id`, en el mismo formato de prompt (`answer_prompt`) que el cuaderno de envío del autor.

Los datos de entrenamiento de las variantes previas provienen de JSQuAD (JGLUE, CC BY-SA 4.0, conjunto train), JEMHopQA (CC BY-SA 4.0, conjunto train), JaQuAD (CC BY-SA 3.0, conjunto train) y auto-wiki-qa de cl-nagoya (CC BY-SA 4.0), combinados con chunks derivados de Wikipedia en japones (CC BY-SA 4.0). r6 usa 7.048 ejemplos de preguntas en dos pasos unidas por nombre de artículo; r11 añade 3.090 preguntas en dos pasos encadenados con negativos del mismo artículo; r8 añade preguntas en dos pasos con material de contexto confuso. El autor afirma que ninguno de los conjuntos incluye preguntas ni chunks del conjunto de evaluación propio.

## Capacidades
- Respuesta extractiva a preguntas sobre contexto proporcionado (lectura de chunk recuperado).
- Emisión estructurada en JSON con dos campos: `answer` y `chunk_id`.
- Selección del chunk de evidencia correcto dentro de un conjunto de candidatos, incluyendo casos con chunks negativos o confusos.
- Formato conversacional (`conversational` en los tags del Hub).
- Razonamiento de dos pasos en las variantes de entrenamiento (preguntas encadenadas), aunque la ficha no lo declara como capacidad explícita del checkpoint final.
- Multilingüe: no disponible; los tags solo declaran `ja`.
- Tool calling, agentes, visión o audio: no disponibles en la información publicada.
- Modo de razonamiento (etiquetas think): no disponible en la información publicada.

## Casos de uso
- Atención al cliente sobre base documental propia: el modelo recibe los chunks recuperados por el retriever y devuelve la respuesta junto con el `chunk_id`, permitiendo al operador citar la fuente exacta.
- Sistemas RAG de intranet corporativa en japones: sustituyendo a un lector genérico, reduce la latencia y el coste al usar 0,87 B de parámetros, y produce salida JSON fácil de parsear en el pipeline.
- Verificación de citas documentales: el `chunk_id` devuelto permite comprobar automáticamente que la respuesta procede de un fragmento real del corpus y descartar respuestas sin respaldo.
- Asistente de búsqueda sobre Wikipedia en japones: para apps o plugins que ya tienen un índice de Wikipedia y solo necesitan un lector ligero que elija el chunk correcto y responda.
- Evaluación automática de pipelines de recuperación: tratando al modelo como oráculo de "¿este chunk contiene la respuesta?", el `chunk_id` sirve para medir recall/precisión del retriever.
- Procesado batch en CPU o GPU pequeña: con menos de 900 M de parámetros y pesos en safetensors, es viable procesar miles de consultas por noche en una sola GPU consumer.
- Punto de partida para ajustes específicos de dominio: el autor publica el pipeline completo de GRPO + LoRA con la función de recompensa, replicable para otras tareas extractivas sobre corpus privados en japones.
- Clasificación documental en dos pasos (variantes r11/r8): el esquema de preguntas encadenadas permite plantear al modelo una segunda pregunta condicionada por la primera respuesta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor documenta la existencia de un conjunto de evaluación propio (mencionado en la descripción de los datos de entrenamiento), pero no incluye cifras de métricas ni comparativa con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la ficha; por tamaño de pesos (873 M de parámetros, ~1,8 GB en safetensors fp16/bf16) el modelo cabe en menos de 2 GB en fp16, ~1 GB en int8, ~0,5 GB en int4.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM para fp16 (RTX 3050, GTX 1650, Jetson Orin). No se proporciona recomendación explícita del autor.
- Cabe en GPU consumer: sí, en línea general dado el tamaño; no confirmado con mediciones del autor.
- Opciones de despliegue: al ser un modelo de Qwen3.5, encaja en cualquiera de los runtimes estándar para esa familia (Transformers, vLLM, llama.cpp con conversión a GGUF, Ollama, TGI). El autor no publica configuraciones de despliegue.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-rl5-s20 (este) | 873 M | no disponible | RAG extractivo ja | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B (ficha) | no disponible | LM generativo | Apache-2.0 | Hugging Face |
| Qwen3.5-0.8B-JRAG-Reader-s3r8 (mismo autor) | 873 M | no disponible | RAG extractivo ja | Apache-2.0 (por herencia) | Hugging Face |
| Otros lectores RAG ja de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La información publicada no permite comparar rendimiento cuantitativo frente al modelo base ni frente a la variante s3r8, ya que el autor no incluye números de evaluación. Las diferencias documentadas son cualitativas: rl5-s20 añade 20 pasos de GRPO sobre s3r8 con la recompensa descrita.

## Limitaciones y advertencias
- Uso acotado: el modelo está entrenado específicamente para la tarea de lectura sobre chunks de Wikipedia en japones; no se declara su comportamiento fuera de esa distribución.
- Idioma: solo japonés según los tags del Hub; no se ha verificado su rendimiento en otros idiomas.
- Salida JSON: el formato esperado es `{"answer", "chunk_id"}`; no hay documentación de robustez ante prompts con otros formatos.
- Sin benchmarks públicos: no hay evidencia numérica del autor sobre mejora frente a s3r8 o frente al modelo base.
- Datos de entrenamiento bajo licencias CC BY-SA (3.0 y 4.0): aunque los pesos se distribuyen como Apache-2.0, los datos derivados de Wikipedia y JGLUE/JaQuAD/JEMHopQA conllevan obligaciones de atribución y share-alike en el corpus de origen; conviene revisar el encaje en uso comercial si se redistribuyen los datasets.
- Riesgo de alucinación no cuantificado: como modelo de menos de 1.000 M de parámetros, es probable que produzca respuestas coherentes pero sin respaldo cuando el chunk correcto no esté presente; el `chunk_id` devuelto debe validarse.
- Sin información sobre sesgos, longitud de contexto o cuantizaciones soportadas.
- El autor no aporta README de monitorización, prompts canónicos completos ni configuración de generación recomendada, lo que dificulta reproducir las condiciones de entrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl5-s20
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante s3r8 del mismo autor: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-s3r8 (referenciada en la ficha; no verificada como URL directa)
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
