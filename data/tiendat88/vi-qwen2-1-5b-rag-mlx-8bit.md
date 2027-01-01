# Tiendat88/Vi-Qwen2-1.5B-RAG-mlx-8bit

## Resumen
Vi-Qwen2-1.5B-RAG-mlx-8bit es una conversion comunitaria a cuantizacion de 8 bits en formato MLX del modelo AITeamVN/Vi-Qwen2-1.5B-RAG, un modelo de generacion de texto en vietnamita orientado a tareas de generacion aumentada por recuperacion (RAG). Lo publica el usuario Tiendat88 y no tiene vinculacion con los autores originales del modelo base. Su proposito es reducir el peso de los pesos de 3,09 GB a 1,64 GB para ejecutar inferencia local en Mac con chip Apple mediante mlx-lm.

El modelo hereda la arquitectura Qwen2 del modelo base, con aproximadamente 1.500 millones de parametros segun el nombre del identificador, y esta especializado en vietnamita. La cuantizacion de 8 bits mantiene una perplejidad de 19,56 frente a 19,54 del original sobre 13.797 tokens de vietnamita del conjunto de test FLEURS, con una concordancia top-1 del 97,6% y una divergencia KL de 0,0019. Se distribuye bajo licencia Apache 2.0, la misma del modelo original.

Su relevancia es limitada y de nicho: se trata de una reempaquetado para inferencia en Apple Silicon de un modelo pequeno en vietnamita, con cero descargas y cero likes en el momento de la consulta, y sin resultados de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, heredada del modelo base) |
| Parametros totales | 1.500 millones (segun el identificador del modelo; no verificado en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX); existe tambien una variante de 6 bits del mismo autor |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

Datos adicionales: tamano del repositorio de 1,7 GB (pesos de 1,64 GB segun la model card), libreria mlx, pipeline text-generation, creado y actualizado el 1 de enero de 2027.

## Arquitectura y entrenamiento
La arquitectura corresponde a Qwen2, un transformer decoder-only con atencion por causalidad, tal como se indica en los tags del repositorio. Se trata de una cuantizacion de 8 bits en formato MLX del modelo AITeamVN/Vi-Qwen2-1.5B-RAG; no hay informacion en la model card sobre el proceso de cuantizacion (calibracion, grupo de cuantizacion, metodo exacto) ni sobre los datos de entrenamiento originales, que el autor remite a la ficha del modelo base.

La model card unicamente documenta la fidelidad de la cuantizacion frente al original, medida sobre 13.797 tokens de vietnamita procedentes de frases del conjunto de test FLEURS: perplejidad de 19,56 frente a 19,54 del original, divergencia KL de 0,0019 y concordancia top-1 del 97,6%. La variante de 6 bits presenta perplejidad 19,60, KL 0,0119 y concordancia del 93,6%. El autor advierte expresamente que estas cifras miden la deriva respecto al original y no la calidad de las respuestas, y que no se han medido para idiomas distintos del vietnamita.

## Capacidades
- Generacion de texto conversacional en vietnamita, con plantilla de chat aplicada mediante el tokenizer (apply_chat_template).
- Orientacion a tareas de generacion aumentada por recuperacion (RAG), segun el nombre y el modelo base del que deriva.
- Ejecucion local en Apple Silicon mediante mlx-lm, tanto en modo chat interactivo (mlx_lm.chat) como mediante la API de generacion (load y generate).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo vietnamita declarado; el autor no ha medido el comportamiento en otros idiomas.
- Modo de razonamiento, vision o audio: no disponible.

## Casos de uso
- Asistente conversacional local en vietnamita sobre Mac: el modelo puede ejecutarse con mlx_lm.chat en un único equipo con chip Apple, sin GPU dedicada, lo que resulta adequado para prototipos y uso personal en ese ecosistema.
- Prototipado de pipelines RAG en vietnamita: al estar etiquetado como modelo RAG, sirve para experimentar con generacion condicionada a contexto recuperado en un entorno de desarrollo local antes de pasar a modelos mayores.
- Pruebas de integracion de mlx-lm: el peso reducido (1,64 GB) y la concordancia top-1 del 97,6% con el original permiten validar flujos de carga, tokenizacion y generacion en Apple Silicon sin consumir el espacio del modelo de 3,09 GB.
- Evaluacion comparativa de cuantizacion: la pareja de variantes de 8 y 6 bits, con metricas de deriva documentadas, permite estudiar el compromiso entre tamano y fidelidad en modelos Qwen2 pequenos para vietnamita.
- Despliegue en entornos con memoria unificada limitada: al reducir el peso a la mitad, el modelo cabe en equipos Apple con menos memoria que los necesarios para el original, con una perdida de fidelidad minima medida.
- Generacion de texto en aplicaciones de bajo volumen en vietnamita: la licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, aunque la calidad del modelo de 1.500 millones de parametros no ha sido evaluada con benchmarks en la informacion disponible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye metricas de deriva de la cuantizacion frente al modelo original:

| Modelo | Tamano | Perplejidad (menor es mejor) | KL (menor es mejor) | Concordancia top-1 (mayor es mejor) |
|---|---|---|---|---|
| Original (AITeamVN/Vi-Qwen2-1.5B-RAG) | 3,09 GB | 19,54 | no disponible | no disponible |
| 8-bit (este modelo) | 1,64 GB | 19,56 | 0,0019 | 97,6% |
| 6-bit (Tiendat88/Vi-Qwen2-1.5B-RAG-mlx-6bit) | 1,25 GB | 19,60 | 0,0119 | 93,6% |

Medicion realizada sobre 13.797 tokens de vietnamita del conjunto de test FLEURS. El autor indica que estas cifras muestran la deriva respecto al original y no la calidad de las respuestas, y que solo se ha medido en vietnamita.

## Requisitos de hardware
- VRAM/VRAM estimada: no disponible en la informacion proporcionada; el repositorio ocupa 1,7 GB y los pesos 1,64 GB. No se infieren requisitos de memoria a partir del numero de parametros.
- GPU compatibles: el modelo usa el formato MLX, disenado para Apple Silicon (chips de la serie M de Apple); no hay informacion sobre compatibilidad con GPU NVIDIA o AMD.
- Cabe en GPU consumer: si, en equipos Apple con memoria unificada, segun el propio formato MLX; el autor no indica modelos concretos de chip ni configuraciones minimas.
- Opciones de despliegue: mlx-lm (mlx_lm.chat para chat interactivo y la API de load/generate en Python). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato MLX no es directamente compatible con ellos segun la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vi-Qwen2-1.5B-RAG-mlx-8bit (este) | 1.500 M (segun identificador) | no disponible | Perplejidad 19,56 en vietnamita (FLEURS); sin benchmarks de tarea | Apache 2.0 | Hugging Face, formato MLX, 8 bits |
| AITeamVN/Vi-Qwen2-1.5B-RAG (original) | 1.500 M (segun identificador) | no disponible | Perplejidad 19,54 en vietnamita (FLEURS) | Apache 2.0 | Hugging Face, formato original, 3,09 GB |
| Vi-Qwen2-1.5B-RAG-mlx-6bit | 1.500 M (segun identificador) | no disponible | Perplejidad 19,60 en vietnamita (FLEURS) | Apache 2.0 | Hugging Face, formato MLX, 6 bits, 1,25 GB |

No hay informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Es una conversion comunitaria: la model card indica explicitamente que no esta afiliada a los autores originales del modelo base.
- Solo se distribuye en formato MLX para Apple Silicon; no es utilizable directamente con vLLM, llama.cpp, Ollama o TGI en GPU NVIDIA.
- Solo se ha declarado y medido el vietnamita; el comportamiento en otros idiomas es desconocido y no evaluado por el autor.
- Las metricas publicadas (perplejidad, KL y concordancia top-1) miden la deriva de la cuantizacion, no la calidad de las respuestas ni el rendimiento en tareas.
- No hay datos de longitud de contexto ni de soporte de tool calling o agentes en la informacion disponible.
- Riesgo de alucinacion: no disponible de forma especifica; es un riesgo general de los modelos de lenguaje de este tamano, pero no hay evaluacion publicada.
- Sesgos conocidos: no disponible; el autor remite a la ficha del modelo base para las limitaciones de entrenamiento.
- Licencia Apache 2.0 segun la model card, la misma del original; no se documentan restricciones adicionales para uso comercial.
- El modelo tiene cero descargas y cero likes en el momento de la consulta y fue subido el 1 de enero de 2027, por lo que no hay evidencia de uso en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Tiendat88/Vi-Qwen2-1.5B-RAG-mlx-8bit
- Modelo base: https://huggingface.co/AITeamVN/Vi-Qwen2-1.5B-RAG
- Variante de 6 bits: https://huggingface.co/Tiendat88/Vi-Qwen2-1.5B-RAG-mlx-6bit
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
