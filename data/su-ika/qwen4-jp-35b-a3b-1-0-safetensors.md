# SU-IKA/Qwen4-JP-35B-A3B-1.0-safetensors

## Resumen

Qwen4-JP-35B-A3B 1.0 es un ajuste fino del modelo Qwen/Qwen4-35B-A3B orientado al japones, publicado por el usuario SU-IKA bajo licencia Apache 2.0. El modelo sustituye el tokenizador original por uno adaptado al japones: elimina 60.601 tokens poco usados en ese idioma e incorpora 51.575 compuestos japoneses, manteniendo los identificadores de token estables para no romper el mecanismo de embeddings n-gram. Segun el autor, una misma frase japonesa requiere aproximadamente un 10 % menos de tokens que con el modelo base.

Arquitectonicamente es un transformer de mezcla de expertos (MoE) con 40 capas, 256 expertos por capa y 8 expertos activos por token. El nombre comercial indica 35B de parametros y unos 3B activos por token, aunque el recuento real de safetensors asciende a 55.518.065.792 parametros totales, incluyendo los embeddings n-gram (PLE) y el modulo MTP. El contexto declarado en config.json es de 1.048.576 posiciones, si bien el autor solo ha verificado 32.768 tokens en llama.cpp.

La relevancia del modelo radica en su enfoque de adaptacion linguistica: en lugar de reentrenar el modelo completo, se reemplaza el vocabulario y se ajustan selectivamente los embeddings, el router, adaptadores LoRA de los expertos y 31 de las 40 capas de expertos. Los resultados publicados muestran una mejora clara en japones (JMMLU +6,13 puntos) a costa de una ligera perdida en tareas en ingles (MMLU −0,67 puntos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4MoeForCausalLM, model_type qwen4_moe_text), 40 capas, 256 expertos, 8 activos por token |
| Parametros totales | 55.518.065.792 (recuento real de safetensors) |
| Parametros activos | Aproximadamente 3B por token (segun model card) |
| Longitud de contexto | 1.048.576 en config.json (max_position_embeddings); verificado hasta 32.768 tokens en llama.cpp |
| Tipos de cuantizacion | GGUF en el repositorio hermano SU-IKA/Qwen4-JP-35B-A3B-1.0; evaluado en Q8_0; otras cuantizaciones no disponibles |
| Idiomas soportados | Japones e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards + model-mtp.safetensors, 112,75 GB en total); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con 40 capas y 256 expertos, de los que se activan 8 por token. Incorpora un modulo MTP (multi-token prediction) distribuido en model-mtp.safetensors con 31 tensores, ademas de embeddings n-gram (PLE) de 160.003.584 entradas, de las cuales se actualizaron 5 millones durante el ajuste. El vocabulario se mantiene en 248.320 tokens: se retiraron 60.601 tokens poco frecuentes en japones y se insertaron 51.575 compuestos japoneses sin alterar los identificadores, requisito imprescindible porque los embeddings n-gram se indexan por secuencia de IDs.

El ajuste fino actualizo tres bloques: los embeddings de entrada y salida de los tokens sustituidos, el cuerpo del modelo, el router y adaptadores LoRA de los expertos; los embeddings n-gram seleccionados; y los pesos de expertos de 31 de las 40 capas (las 9 restantes conservan los pesos con LoRA integrada). El corpus de entrenamiento suma 173.846 documentos y 180.022.767 tokens, repartidos en cuatro categorias: texto japones (60,9 M tokens, con Wikipedia japonesa), dialogo y razonamiento en japones (56,8 M), ejemplos de los tokens nuevos (17,3 M) y texto en ingles y codigo (45,0 M, con LongBlocks, wikitext y the-stack-smol-xl). No se documenta el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en japones e ingles, con plantilla de chat incluida en chat_template.jinja.
- Comprension lectora y respuesta a preguntas de opcion multiple (evaluado en MMLU, ARC-Challenge, HellaSwag y JMMLU).
- Razonamiento matematico basado en texto, con formato de respuesta extraible (evaluado en MATH-500 en japones).
- Generacion de codigo en el marco del entrenamiento mixto ingles-codigo; sin evaluacion especifica publicada.
- Tokenizacion optimizada para japones: aproximadamente un 10 % menos de tokens por frase respecto al modelo base.
- Soporte de decodificacion multi-token a traves del modulo MTP (sin verificar su uso en transformers ni vLLM).
- Capacidades multimodales no disponibles: el repositorio incluye ficheros de preprocesado de imagen y video, pero no los pesos correspondientes.

## Casos de uso

- Asistencia conversacional en japones: el tokenizador adaptado reduce el coste por turno y mejora la coherencia en dialogos multi-turno, aprovechando el ajuste sobre 56,8 M tokens de dialogo y razonamiento en japones.
- Procesamiento de documentacion tecnica japonesa: con contexto verificado de 32.768 tokens puede resumir o extraer informacion de manuales y articulos largos, aunque conviene validar el comportamiento mas alla de esa longitud.
- Analisis de textos legales o administrativos japoneses: la mejora de 6,13 puntos en JMMLU indica un mejor conocimiento factual del dominio japones frente al modelo base.
- Tutoria de matematicas en japones: el modelo resuelve problemas tipo MATH-500 con instrucciones en japones y formato de respuesta estructurado, adecuado para generar soluciones paso a paso.
- Generacion de codigo en entornos bilingues japones-ingles: el entrenamiento incluye 45 M tokens de ingles y codigo, por lo que puede asistir en tareas de programacion con comentarios o requisitos en japones.
- Traduccion y adaptacion de contenido entre japones e ingles: el modelo maneja ambos idiomas, aunque no se han publicado metricas de traduccion y la calidad debe validarse por dominio.
- Prototipado de agentes con contexto largo: el modulo MTP y la ventana declarada de 1.048.576 posiciones permiten experimentar con decodificacion especulativa, siempre que el runtime lo soporte.

## Benchmarks y rendimiento

Evaluacion realizada por el autor sobre la version GGUF Q8_0 (no sobre este repositorio safetensors), comparando con el modelo base Qwen/Qwen4-35B-A3B convertido con el mismo procedimiento:

| Tarea | Muestras | Este modelo | Modelo base | Diferencia |
|---|---:|---:|---:|---:|
| MMLU (5-shot) | 14.042 | 0,8121 | 0,8188 | −0,0067 |
| ARC-Challenge (25-shot) | 1.172 | 0,9505 | 0,9590 | −0,0085 |
| HellaSwag (10-shot) | 10.042 | 0,8924 | 0,9025 | −0,0101 |
| JMMLU (0-shot) | 1.420 | 0,6852 | 0,6239 | +0,0613 |
| MATH-500 | 500 | 0,5980 | 0,5700 | +0,0280 |

Medicion de bits per byte en el conjunto de desarrollo (120 documentos no vistos, menor es mejor):

| Conjunto | Base BF16 | Este modelo | Variacion |
|---|---:|---:|---:|
| Texto japones | 0,86505 | 0,83473 | −3,5 % |
| Dialogo japones | 0,68059 | 0,53139 | −21,9 % |
| Ingles y codigo | 0,64152 | 0,55237 | −13,9 % |

Nota metodologica: en MMLU, ARC-Challenge, HellaSwag y JMMLU se compara la probabilidad del token de la opcion correcta (A-D); los casos no puntuables se cuentan como incorrectos (MMLU: 0 omisiones en este modelo y 3 en el base; JMMLU: 22 y 145 respectivamente). Excluyendo omisiones, MMLU del base sube a 0,8189 y JMMLU queda en 0,6960 para este modelo y 0,6949 para el base. No se han publicado resultados de generacion larga, calidad de dialogo ni seguimiento de instrucciones.

## Requisitos de hardware

- VRAM/RAM para cargar los safetensors en BF16: al menos 112,75 GB, mas overhead del runtime; se necesitan varias GPU (por ejemplo, 2 x A100 80 GB o 4 x RTX 4090 24 GB con offload) o un nodo con RAM abundante.
- Inferencia cuantizada: usar el repositorio GGUF SU-IKA/Qwen4-JP-35B-A3B-1.0; Q8_0 requiere del orden de 56-60 GB, por lo que cabe en una A100 80 GB o H100 80 GB.
- Cuantizaciones de 4 bits (Q4_K_M y similares, si estan disponibles en el repositorio GGUF): permitirian ejecucion en una RTX 4090 24 GB o en configuraciones consumer de 32 GB, con perdida de calidad no documentada.
- Despliegue: transformers (requiere soporte de Qwen4MoeForCausalLM y transformers 5.27.0.dev0 segun config.json), vLLM (compatibilidad con qwen4_moe_text no verificada por el autor), llama.cpp, Ollama, LM Studio y llama-cpp-python mediante los GGUF del repositorio hermano.
- Latencia y throughput: no disponibles; el autor no publica mediciones. Al activar solo unos 3B parametros por token, el coste por token es inferior al de un modelo denso de 55B, pero no hay cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Qwen4-JP-35B-A3B 1.0 (este) | 55,5B totales, ~3B activos | 1.048.576 declarados, 32.768 verificados | Apache 2.0 | ja, en | Ajuste japones con tokenizador propio; JMMLU 0,6852 |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, ~3B activos | 1.048.576 | Apache 2.0 (segun modelo base) | multilingue | Referencia directa; MMLU 0,8188, JMMLU 0,6239 |
| Qwen3.8-JP-9B-Distill (mismo autor) | 9B | no disponible | no disponible | ja | Modelo previo del autor, usado para construir el tokenizador japones |
| Alternativas densas de ~30-35B en japones | no disponible | no disponible | no disponible | ja | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- La evaluacion se hizo unicamente sobre GGUF Q8_0; este repositorio safetensors no tiene mediciones propias.
- No se evaluaron generacion de texto largo, calidad de dialogo ni seguimiento de instrucciones, que son precisamente los usos previstos.
- El autor advierte de mezcla de ingles y caracteres chinos simplificados en respuestas en japones, con mayor propension al ingles que al chino simplificado.
- En temas relacionados con China, el modelo podria alinearse con la posicion del gobierno chino; el autor no lo ha verificado.
- El volumen de conocimiento factual es limitado segun la propia model card.
- El rendimiento en idiomas distintos del japones no se ha medido; el ajuste puede degradar el ingles (MMLU −0,67 puntos).
- El contexto maximo verificado es de 32.768 tokens pese a que config.json declara 1.048.576; no hay garantias de calidad mas alla de esa longitud.
- El uso del modulo MTP en inferencia no esta verificado en transformers ni en vLLM; la compatibilidad de vLLM con qwen4_moe_text tampoco esta confirmada.
- Los ficheros de preprocesado de imagen y video estan presentes pero sin pesos asociados: el modelo no procesa imagenes.
- 9.026 IDs de token no contienen cadena de texto (1.000 reservados para digitos, 8.026 sin asignar) y nunca se emiten como salida.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantias del autor sobre calidad en produccion; se recomienda evaluacion propia por dominio.
- Riesgo de alucinacion no cuantificado; la model card no incluye estudios de sesgo.

## Enlaces

- Repositorio Hugging Face (safetensors): https://huggingface.co/SU-IKA/Qwen4-JP-35B-A3B-1.0-safetensors
- Repositorio GGUF del mismo autor: https://huggingface.co/SU-IKA/Qwen4-JP-35B-A3B-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo previo usado para el tokenizador: https://huggingface.co/SU-IKA/Qwen3.8-JP-9B-Distill
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset LongBlocks: https://huggingface.co/datasets/utter-project/LongBlocks
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset the-stack-smol-xl: https://huggingface.co/datasets/bigcode/the-stack-smol-xl
