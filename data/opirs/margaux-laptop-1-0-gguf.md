# opirs/Margaux-Laptop-1.0-GGUF

## Resumen

Margaux Laptop 1.0 es un modelo de generacion de texto en formato GGUF publicado por OPIRS (operado por SILPION LIMITED), derivado del modelo base Qwen/Qwen3.5-4B mediante un ajuste fino con LoRA en bf16 (rango 16, 2 epocas, tasa de aprendizaje 0,0001, mezcla balanceada y calculo de perdida solo sobre las respuestas, posteriormente fusionado). El modelo resultante conserva la arquitectura y el tamano del original: 4.205.751.296 parametros, es decir, aproximadamente 4,2 mil millones.

La propuesta del autor no es crear un modelo nuevo desde cero, sino mejorar de forma verificable el comportamiento del base mediante un proceso automatizado denominado "Mother", que entrena una version candidata, la evalua contra la version en uso y solo la publica cuando la mejora es estadisticamente significativa. Segun la model card, la version supero una suite retenida de 4.227 preguntas de benchmarks publicos con 432 aciertos ganados y 128 perdidos (p = 0,000), ademas de mejoras en pruebas selladas internas (sealed_v2 y sealed_v3) y un resultado practicamente neutro en gsm8k_200 (33 ganados, 35 perdidos).

Es relevante porque documenta un ciclo de publicacion con criterios de aceptacion explicitos y resultados auditables, y porque distribuye el modelo unicamente en cuantizacion de 4 bits (Q4_K_M) con verificacion de huella digital a traves de un catalogo firmado. El repositorio ocupa 4,5 GB y esta pensado para ejecucion en equipos de consumo, con instrucciones directas para Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B; detalles especificos no disponibles) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,2 mil millones de parametros. La model card no detalla la composicion interna (numero de capas, dimension oculta, mecanismo de atencion ni ventana de contexto), por lo que esos datos deben consultarse en la documentacion del modelo base. El ajuste realizado por OPIRS es un LoRA de rango 16 en precision bf16, durante 2 epocas con tasa de aprendizaje 0,0001, sobre una "mezcla balanceada" de datos no especificada, con la perdida calculada unicamente sobre las respuestas (loss on answers only) y posterior fusion de los adaptadores en los pesos base.

El proceso de seleccion es el elemento diferencial: cada version candidata se evalua contra la version en produccion sobre 4.227 preguntas retenidas de benchmarks publicos nunca vistas en entrenamiento, sobre pruebas selladas propias (sealed_v2, sealed_v3) y sobre una prueba de seguridad. Solo se libera si la mejora es significativa. La model card no especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; tampoco menciona innovaciones de decodificacion o atencion.

## Capacidades

- Generacion de texto conversacional (pipeline declarado: text-generation, tag "conversational").
- Razonamiento y respuesta a preguntas de conocimiento general, evaluado en la suite retenida de 4.227 preguntas.
- Razonamiento cientifico con respuestas redactadas, evaluado sobre 1.172 preguntas.
- Razonamiento matematico de nivel escolar, evaluado en gsm8k_200.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision, audio o modo thinking: no disponible (la model card indica explicitamente "text only").

## Casos de uso

- Asistente conversacional local: el formato GGUF Q4_K_M y sus 4,2 B de parametros permiten ejecutarlo en un portatil con GPU de consumo o incluso en CPU, gestionando dialogos multi-turno sin conexion a servicios externos.
- Generacion de texto en aplicaciones de escritorio: integrable mediante Ollama con el comando indicado por el autor, adecuado para funciones de redaccion, resumen o reescritura dentro de herramientas ofimaticas.
- Prototipado rapido de productos conversacionales: al ser un unico archivo de 4 bits con licencia Apache 2.0, sirve para validar flujos de producto antes de invertir en modelos mayores.
- Educacion y tutoria automatizada: sus resultados en pruebas de ciencia y matematicas de nivel escolar lo hacen util para responder preguntas y explicar conceptos en entornos de aprendizaje.
- Evaluacion de pipelines de ajuste fino: el modelo es un caso documentado de comparacion estadistica entre versiones, util para equipos que quieran replicar una metodologia de aceptacion basada en suites retenidas.
- Despliegue con verificación de integridad: el cliente voluntario de OPIRS descarga el archivo a traves de un catalogo firmado y rechaza copias cuya huella digital no coincida, lo que encaja en entornos que exigen cadena de custodia del modelo.
- Filtrado y clasificacion de texto ligera: con 4,2 B de parametros y cuantizacion de 4 bits, puede ejecutarse en paralelo a otras tareas para tareas auxiliares de preprocesado.

## Benchmarks y rendimiento

La model card no publica puntuaciones absolutas, sino comparaciones por pares contra el modelo base Qwen/Qwen3.5-4B sobre conjuntos retenidos:

| Conjunto de evaluacion | Ganadas | Perdidas | Total | Notas |
|---|---|---|---|---|
| Suite retenida (benchmarks publicos) | 432 | 128 | 4.227 | p = 0,000 |
| Ciencia (respuestas redactadas) | 3 | 6 | 1.172 | — |
| Ciencia (verosimilitud) | 17 | 22 | 1.172 | — |
| sealed_v2 | 8 | 7 | no disponible | — |
| sealed_v3 | 16 | 9 | no disponible | — |
| gsm8k_200 | 33 | 35 | 200 | Respondido en el pod de entrenamiento contra el mismo modelo |

No se han publicado resultados absolutos de MMLU, HumanEval, GSM8K u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa aproximadamente 4,5 GB, por lo que la inferencia requiere del orden de 5-6 GB de VRAM contando cache de contexto y overhead del runtime (estimacion, no dato del autor).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores son suficientes. Para mayor contexto o lotes grandes, RTX 4090 o GPU de datacenter (A100, H100) aportan margen.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6 GB o mas; tambien puede ejecutarse en CPU con llama.cpp u Ollama, a menor velocidad.
- Opciones de despliegue: Ollama (comando oficial `ollama run hf.co/opirs/Margaux-Laptop-1.0-GGUF:Q4_K_M`), llama.cpp y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requeririan conversion a safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Margaux Laptop 1.0 | 4,2 B | no disponible | GGUF Q4_K_M | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4,2 B | no disponible | safetensors (y derivados) | Apache 2.0 | Hugging Face |
| OPIRS Child 0.9 Laptop (predecesor) | no disponible | no disponible | no disponible | no disponible | segun OPIRS |

La comparacion con otras familias de modelos de tamano similar (por ejemplo, Llama 3.2 3B o Gemma 2 2B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se distribuye en cuantizacion Q4_K_M; no hay pesos en safetensors ni otras precisiones en el repositorio, lo que limita el ajuste fino posterior sobre estos pesos.
- La model card no documenta la composicion del dataset de entrenamiento ni el volumen de tokens, lo que dificulta auditar sesgos o riesgo de contaminacion.
- Los idiomas soportados no estan declarados; el rendimiento fuera del ingles (y posiblemente del chino, segun el base) es incierto.
- Las mejoras reportadas son relativas al base y en conjuntos internos; en ciencia y en gsm8k_200 el resultado es neutro o ligeramente negativo, por lo que no cabe esperar mejoras uniformes.
- Riesgo de alucinacion propio de un modelo de 4,2 B: no se han publicado evaluaciones de factualidad ni de calibracion.
- La model card no incluye resultados de la prueba de seguridad mencionada en el proceso, solo indica que se realiza.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia; no hay evidencia de uso comunitario ni de mantenimiento a largo plazo.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara no estar afiliado a Alibaba Cloud; conviene conservar el aviso de atribucion incluido en `LICENSE`.
- El modelo esta marcado como "text only": no admite vision ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opirs/Margaux-Laptop-1.0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Resultados de todas las versiones de OPIRS: https://opirs.org
