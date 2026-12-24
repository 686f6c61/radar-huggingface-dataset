# Szarywilk/SAPIO-PIEROGI-3M

## Resumen

SAPIO-PIEROGI-3M es un modelo de lenguaje de 3.083.008 parametros con arquitectura tipo Llama (LlamaForCausalLM) entrenado desde cero por Filip Majchrzak (usuario Szarywilk) sobre 10.002.432 tokens del dataset Cosmopedia. Fue disenado como banco de pruebas para estudiar el comportamiento del indice de eficiencia E = S / (P × T) en la clase de modelos de menos de 10 millones de parametros, situandose justo por encima del limite inferior de esa clase con un entrenamiento de solo 19 minutos en una CPU de 4 nucleos.

El modelo no tiene como objetivo generar texto util: su propia model card lo califica explicitamente como un juguete de investigacion cuyos resultados en benchmarks estan cerca del azar. Aun asi resulta relevante como referencia metodologica, ya que documenta de forma exhaustiva el plan de entrenamiento fijado a priori (sin ajuste sobre benchmarks), el analisis de contaminacion por n-gramas y la comparacion frente a una linea base de bigramas construida con los mismos tokens de entrenamiento, lo que permite calibrar cuanto de la puntuacion obtenida puede atribuirse a comprension real frente a estadistica superficial.

Con 5 capas, dimension oculta de 256, 8 cabezas de atencion (4 cabezas KV) y una ventana de contexto de 256 tokens, el modelo es util unicamente como objeto de estudio academico sobre escalado, eficiencia de entrenamiento y metricas en regimen de azar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (LlamaForCausalLM) con embeddings de entrada y salida atados |
| Parametros totales | 3.083.008 (embeddings atados contados una vez; coincide con el total de safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | No disponible (la evaluacion documentada usa float32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Detalles adicionales de configuracion: 5 capas, hidden size 256, 8 cabezas de atencion con 4 cabezas KV y tamano de cabeza 32, MLP de 512 con activacion SwiGLU, vocabulario de 512 tokens byte-level BPE con digitos separados.

## Arquitectura y entrenamiento

El modelo sigue el patron clasico de decoder-only transformer introducido por Llama: atencion multi-cabeza con GQA (8 cabezas de consulta y 4 de clave-valor, tamano de cabeza 32), normalizacion y MLP con activacion SwiGLU (tamano 512), todo ello en 5 capas con dimension oculta 256. Los embeddings de entrada y salida estan atados, lo que reduce el recuento de parametros. El tokenizador es un BPE byte-level propio de 512 tokens, con separacion de digitos, entrenado sobre los primeros 2.000 documentos de cada uno de los cuatro archivos de Cosmopedia utilizados.

El entrenamiento consumio 10.002.432 tokens en una sola pasada sin repeticiones: 1.221 pasos de 32 secuencias de 256 tokens. Los datos provienen del primer archivo parquet de cuatro subconjuntos de Cosmopedia (stories, openstax, stanford y web_samples_v2), con documentos separados por el token `<|endoftext|>` y 8 secuencias de cada subconjunto en cada paso. La receta combina el optimizador Muon (momento 0.95, Nesterov, actualizacion escalada para igualar el RMS de AdamW) para las matrices ocultas y AdamW (beta 0.9, 0.95) para embeddings y pesos de normalizacion; learning rate 0.002 con 100 pasos de warm-up y decaimiento coseno hasta 0.0002, weight decay 0.1 en matrices, gradient clipping 1.0 y batch de 32 en float32 con semilla 1. La configuracion completa se fijo en un plan escrito antes del entrenamiento y no se ajusto contra ningun benchmark; es la unica ejecucion de la receta.

Se realizo una comprobacion de contaminacion comparando 13-gramas de palabras de los cuatro conjuntos de evaluacion con el texto decodificado de las 117.184 secuencias tokenizadas: 0 coincidencias en 10.042 preguntas de HellaSwag, 0 de 2.376 en ARC-Easy, 0 de 1.172 en ARC-Challenge y 0 de 1.838 en PIQA. El proceso de entrenamiento, evaluacion y redaccion de la ficha se preparo con asistencia de IA (Claude, de Anthropic) bajo la direccion del autor.

## Capacidades

- Generacion de texto autoregresiva a nivel basico, condicionada a un prompt de hasta 256 tokens.
- Evaluacion zero-shot sobre tareas de opcion multiple mediante lm-evaluation-harness (formato de continuacion y `acc_norm`).
- Reproduccion de la receta de entrenamiento y del pipeline de evaluacion como referencia metodologica.
- No se documentan capacidades de razonamiento, matematicas, generacion de codigo fiable, tool calling, function calling, uso de agentes ni capacidades multimodales.
- Soporte multilingue limitado al ingles declarado en los metadatos; el vocabulario de 512 tokens restringe severamente la cobertura linguistica.
- No dispone de modo de pensamiento (thinking mode) ni de etiquetas think.

## Casos de uso

- Estudio de la curva de escalado en regimen de modelos por debajo de 10 millones de parametros: permite reproducir en una CPU de 4 nucleos un entrenamiento completo en unos 19 minutos y analizar como evoluciona el score E = S / (P × T) cuando se varian parametros y tokens.
- Banco de pruebas para metricas en regimen de azar: las puntuaciones del modelo (S = 2.34) frente a la linea base de bigramas (S = 0.72) sirven para validar formulas de correccion por azar y estudios de intervalos de confianza (IC bootstrap del 95 % [0.63, 4.03]) sin necesidad de GPUs.
- Investigacion sobre contaminacion de benchmarks: la metodologia de comparacion de 13-gramas documentada se puede replicar y contrastar con este checkpoint como caso de referencia con cero coincidencias registradas.
- Docencia sobre arquitecturas transformer: la configuracion minima (5 capas, 256 de oculta, GQA con 4 cabezas KV, embeddings atados) permite inspeccionar en detalle cada componente con un coste de computo trivial.
- Comparacion de optimizadores con Muon y AdamW: la receta mixta documentada (Muon para matrices, AdamW para embeddings y normas) sirve como caso base reproducible para experimentos comparativos sobre optimizadores de segunda generacion.
- Pruebas de integracion de pipelines de evaluacion: el ejemplo de ejecucion de lm-evaluation-harness con `max_length=1024` y los 27 ítems de PIQA que exceden el contexto de 256 tokens actuan como casos limite para validar arneses de evaluacion.

## Benchmarks y rendimiento

Evaluacion zero-shot con lm-evaluation-harness 0.4.13, `acc_norm` en porcentaje. HellaSwag y PIQA en validacion; ARC-Easy y ARC-Challenge en test. Los datos provienen de la model card del autor.

| Modelo | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | S |
|---|---|---|---|---|---|
| SAPIO-PIEROGI-3M (seed 1) | 25.45 | 28.20 | 26.02 | 51.80 | 2.34 |
| Linea base de bigramas (mismos 10.002.432 tokens, add-1) | 25.01 | 26.98 | 27.05 | 49.73 | 0.72 |

S se calcula como media corregida por azar: ((HS−25)/0.75 + ((ARC-E−25)/0.75 + (ARC-C−25)/0.75)/2 + (PIQA−50)/0.5) / 3. El error estandar de S en estos conjuntos es de aproximadamente ±0.87; el intervalo bootstrap del 95 % para este checkpoint es [0.63, 4.03] y en el 0.4 % de las muestras bootstrap S ≤ 0. En PIQA, 27 opciones de respuesta (en 15 preguntas) superan el contexto de 256 tokens y se puntuan fuera del rango entrenado.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en float32 (unos 12,3 MB solo de pesos; el overhead de runtime domina el consumo). La evaluacion documentada se ejecuto en float32.
- GPU recomendadas: ninguna en particular; el modelo es tan pequeno que puede correr en CPU.
- Cabe en cualquier GPU de consumo, e incluso en CPUs modestas: el entrenamiento completo se realizo en 19 minutos sobre una CPU de 4 nucleos.
- Opciones de despliegue: transformers (referencia documentada), text-generation-inference (etiqueta de pipeline declarada en el Hub) y endpoints compatibles; llama.cpp, Ollama o vLLM no estan documentados para este checkpoint.
- Latencia y throughput: no disponible. No se han publicado mediciones de latencia ni de tokens por segundo para inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAPIO-PIEROGI-3M | 3.083.008 | 256 tokens | S = 2.34; HellaSwag 25.45; ARC-E 28.20; ARC-C 26.02; PIQA 51.80 | Apache 2.0 | Hugging Face (Szarywilk/SAPIO-PIEROGI-3M) |
| Linea base de bigramas (mismos tokens) | No aplica (tabla de conteos) | No aplica | S = 0.72; HellaSwag 25.01; ARC-E 26.98; ARC-C 27.05; PIQA 49.73 | No disponible | Referencia interna del autor |
| Szarywilk/Bitkiwolowe (tokenizador compartido) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Otros SLM de menos de 10M | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica alternativa cuantificada que documenta el autor es la linea base estadistica de bigramas; no se han publicado comparaciones con otros modelos de la misma clase de tamano.

## Limitaciones y advertencias

- Calidad de generacion: el modelo esta cerca del azar en las cuatro tareas evaluadas y produce texto repetitivo y agramatical; no debe usarse para comprension de texto.
- Sesgos: los sesgos derivados de Cosmopedia no se han analizado; no hay evaluacion de sesgo o toxicidad publicada.
- Alucinacion: por su nivel de calidad, cualquier salida es ruido estadistico; no es apto para aplicaciones que requieran factualidad.
- Contexto e idioma: ventana de 256 tokens y vocabulario de 512 tokens, lo que limita severamente la expresividad; solo se declara ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la propia model card advierte que el modelo no sirve como generador de texto util.
- Caveats de produccion: 27 ítems de PIQA se puntuan fuera de la longitud entrenada; no se han publicado mediciones de rendimiento en inferencia; es la unica ejecucion de la receta y no hay seleccion de checkpoint.
- Trazabilidad: el codigo de entrenamiento, los experimentos y la model card se prepararon con asistencia de IA (Claude, Anthropic) bajo la direccion del autor, quien asume la responsabilidad de la publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/Szarywilk/SAPIO-PIEROGI-3M
- Tokenizador relacionado: https://huggingface.co/Szarywilk/Bitkiwolowe
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- ORCID del autor (Filip Majchrzak): 0009-0007-3475-8900
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
