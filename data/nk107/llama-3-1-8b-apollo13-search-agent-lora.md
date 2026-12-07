# Nk107/Llama-3.1-8B-Apollo13-search-agent-lora

## Resumen

Llama-3.1-8B-Apollo13-search-agent-lora es un adaptador LoRA de rango 64 sobre Llama 3.1 8B Instruct, desarrollado por el usuario Nk107 y entrenado con GRPO (Group Relative Policy Optimization) para especializar al modelo en el uso de una única herramienta de búsqueda, `search_corpus`, sobre el informe de la misión Apollo 13 de la NASA (documento MSC-02680). El adaptador no modifica el modelo base: se carga sobre la versión cuantizada a 4 bits de Unsloth y aporta la política de uso de herramienta y la generación de respuestas fundamentadas en los dos fragmentos recuperados por un retriever BGE-M3.

El interés del artefacto es metodológico más que de producto: demuestra que un ciclo de RL con verificación (GRPO sin término KL, hasta 5 turnos, 8 generaciones por pregunta) puede convertir a un modelo de 8B en un agente de búsqueda competente sobre un corpus cerrado en unos 75 minutos de entrenamiento en una GPU de consumo (RTX 5090 Laptop, 24 GB). El adaptador mejora la recompensa de respuesta de 0,161 a 0,558 y el exact match de 0,103 a 0,444 sobre 126 preguntas retenidas, reduciendo además el número medio de turnos de 2,60 a 2,01.

Se trata de un experimento acotado: un solo documento, preguntas generadas por el propio Llama 3.1 8B y sin verificación humana exhaustiva. No es un modelo generalista ni un agente de búsqueda web; es una pieza reproducible de un pipeline de entrenamiento de agentes con herramientas (run 3 del repositorio NeMo_Search_Agent).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 8B en el modelo base; el adaptador LoRA es de rango 64 sobre q, k, v, o, gate, up y down |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 000 tokens en el modelo base (no verificado para este adaptador; no disponible en la model card) |
| Tipos de cuantizacion | Base entrenado y evaluado en 4 bits (unsloth-bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponible (hereda los del modelo base Llama 3.1, sin evaluacion especifica) |
| Licencia | Llama 3.1 Community License, sujeta a la Acceptable Use Policy de Meta |
| Formato de pesos | safetensors (adapter_model.safetensors, ~0,7 GB de repositorio) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/meta-llama-3.1-8b-instruct-unsloth-bnb-4bit`, un Llama 3.1 8B Instruct cuantizado a 4 bits con Unsloth. El entrenamiento usa GRPO con TRL y Unsloth: batch 4 con acumulación de gradiente 2, 8 generaciones por pregunta, learning rate 5e-6 con decaimiento coseno, sin término KL, hasta 5 turnos por episodio y temperatura 0,9. El LoRA tiene rango 64 y alpha 64 sobre las proyecciones q, k, v, o, gate, up y down. La recompensa combina la calidad de la respuesta (answer reward) con el comportamiento de uso de la herramienta.

Los datos de entrenamiento son 510 fragmentos del informe Apollo 13 (MSC-02680) más pares pregunta-respuesta generados por Llama 3.1 8B a partir de esos fragmentos. La evaluación usa un retriever BGE-M3 con los 2 mejores fragmentos y decodificación greedy. El run 3 completo requirió unas 200 pasos y 75 minutos en una RTX 5090 Laptop de 24 GB; el checkpoint del paso 100 (unos 46 minutos) ya alcanzaba 0,531 ± 0,038 de recompensa. El adaptador espera el servidor de herramientas del repositorio GitHub del autor para funcionar; `trainer/eval.py` muestra cómo se carga.

## Capacidades

- Generación de texto fundamentada en un corpus cerrado: responde a partir de los dos fragmentos devueltos por `search_corpus`.
- Uso de herramienta (tool calling) limitado a una única función, `search_corpus`, con un máximo de 5 turnos por episodio.
- Razonamiento multi-turno: decide cuándo buscar, formula la consulta y sintetiza la respuesta final.
- Reducción de turnos: pasa de 2,60 a 2,01 turnos medios respecto al modelo base, es decir, busca de forma más eficiente.
- Cobertura de respuesta: responde el 100 % de las preguntas evaluadas, frente al 96,0 % del base.
- No incluye visión, audio ni modo de razonamiento extendido (thinking mode).
- Capacidades multilingües: no evaluadas; hereda las del modelo base sin verificación.

## Casos de uso

- Agente de búsqueda documental sobre un corpus fijo: el adaptador sirve como referencia para construir agentes que consultan un único índice (normativas, manuales técnicos, informes) y responden citando los fragmentos recuperados.
- Reproducción de experimentos de RL para agentes: el repositorio NeMo_Search_Agent incluye código de entrenamiento, entorno, servidor de herramientas y evaluación, lo que permite replicar el pipeline con otro corpus.
- Prototipado de asistentes RAG con tool calling: integrado con un retriever (BGE-M3 en el experimento) y un servidor de herramientas, sirve para validar arquitecturas de agente antes de invertir en modelos mayores.
- Docencia e investigación en RLHF/RLVR: el caso ilustra GRPO sin KL sobre un modelo de 8B en hardware de consumo, con métricas de recompensa, exact match y turnos medios.
- Evaluación de pipelines de recuperación: al fijar el modelo y la política de búsqueda, permite medir el impacto de cambiar el retriever o el número de fragmentos recuperados.
- Base para fine-tuning sobre dominios concretos: el adaptador y sus hiperparámetros (rango 64, lr 5e-6, 8 generaciones) son un punto de partida para especializar Llama 3.1 8B en otros corpus cerrados.

## Benchmarks y rendimiento

Evaluación sobre 126 preguntas retenidas, decodificación greedy, retriever BGE-M3 con los 2 mejores fragmentos. La recompensa de respuesta se reporta con un error estándar.

| Metrica | Base | Adaptador |
|---|---|---|
| Answer reward | 0,161 ± 0,028 | 0,558 ± 0,038 |
| Exact match | 0,103 | 0,444 |
| Respondio la pregunta | 96,0 % | 100 % |
| Turnos medios | 2,60 | 2,01 |

La ganancia emparejada sobre el base es de +0,397 ± 0,041. Los mismos pesos puntuaron 0,554 y 0,558 en dos entradas de evaluación, por lo que la variación entre ejecuciones es de aproximadamente 0,004. El autor indica que un verificador perfecto puntuaría alrededor de 0,68 sobre las respuestas etiquetadas, lo que acota el techo alcanzable con estas referencias.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador se distribuye como LoRA y se carga sobre el base en 4 bits; el modelo base cuantizado a 4 bits ocupa del orden de 5-6 GB de pesos, más overhead de contexto y del servidor de herramientas.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA GeForce RTX 5090 Laptop (24 GB). Para inferencia, una GPU de 8-12 GB debería bastar con el base en 4 bits y contexto moderado; para contexto largo conviene 24 GB o más.
- Cabe en GPU de consumo: sí, el propio entrenamiento se ejecutó en una GPU de portátil de 24 GB; tarjetas como RTX 3090, 4090 o 5090 son suficientes.
- Opciones de despliegue: PEFT sobre el base de Unsloth; el repositorio incluye el servidor de herramientas y `trainer/eval.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles. El entrenamiento de 200 pasos tardó unos 75 minutos, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Apollo13-search-agent-lora | 8B (LoRA r64) | 128k (base) | Agente de búsqueda sobre corpus cerrado con GRPO | Llama 3.1 Community | Hugging Face (0 descargas, 0 likes) |
| Llama 3.1 8B Instruct (base) | 8B | 128k | Instrucción general | Llama 3.1 Community | Amplia |
| AutoDidact (referencia del autor) | 8B | No disponible | GRPO para buscar el informe Apollo 13 | Sin archivo de licencia en el repo | GitHub |

No se dispone de datos de benchmarks comparables con otros adaptadores de agente de búsqueda de la misma categoría en la información proporcionada. El propio autor reconoce que la tarea, los prompts y los ajustes de entrenamiento siguen a AutoDidact, del que este trabajo se diferencia en el bucle de entrenamiento, el servidor de herramientas, la recompensa y la evaluación.

## Limitaciones y advertencias

- Un solo documento: el adaptador solo se ha probado sobre el informe Apollo 13 (MSC-02680); no hay evidencia de generalización a otros corpus.
- Calidad de los datos: las preguntas y respuestas de referencia fueron generadas por un modelo de 8B y no todas se revisaron. En una comprobación manual de 52 respuestas, 15 tenían una referencia o una pregunta defectuosa.
- Techo de rendimiento: un verificador perfecto puntuaría alrededor de 0,68 sobre las etiquetas, lo que limita la interpretación de la recompensa de 0,558.
- Sesgos: no documentados; hereda los del modelo base Llama 3.1, sin evaluación específica.
- Alucinación: el modelo responde el 100 % de las preguntas, lo que puede inducir respuestas incluso cuando los fragmentos recuperados no contienen la información; no se reportan métricas de abstención.
- Dependencia de infraestructura: requiere el servidor de herramientas del repositorio GitHub del autor; sin él, el adaptador no funciona como agente.
- Una sola semilla de entrenamiento: el autor indica que no hay varianza entre semillas porque solo se hizo un run.
- Licencia: Llama 3.1 Community License, con obligaciones de atribución y sujeción a la Acceptable Use Policy de Meta; revisar `LICENSE` y `NOTICE` antes de uso comercial.
- Integridad: el SHA-256 de `adapter_model.safetensors` es 7c5e0441c44e3b6f22f1dc2dca7fd0621f1e845abcb9ddbe4d73eebfffb457ae.
- Idiomas: sin evaluación multilingüe específica.

## Enlaces

- Hugging Face: https://huggingface.co/Nk107/Llama-3.1-8B-Apollo13-search-agent-lora
- Repositorio de entrenamiento, entorno y evaluación: https://github.com/Muteki7/NeMo_Search_Agent
- Proyecto de referencia AutoDidact: https://github.com/dCaples/AutoDidact
- Modelo base: https://huggingface.co/unsloth/meta-llama-3.1-8b-instruct-unsloth-bnb-4bit
