# pgopalan/Tamil_base_model_100m

## Resumen

Tamil_base_model_100m es un modelo de lenguaje base, solo en tamil, entrenado desde cero por el autor de Hugging Face pgopalan sobre 100 millones de tokens de texto web en tamil procedente del conjunto FineWeb-2. Se trata de un modelo decoder-only de estilo Llama (`LlamaForCausalLM`) con 12 capas, dimensión oculta 512, 8 cabezas de atención, MLP de 2048 y una ventana de contexto de 512 tokens, con un total de 184.562.176 parámetros.

El modelo no ha recibido ajuste por instrucciones: su única función es continuar texto en tamil, no responder preguntas ni seguir órdenes. Su relevancia es metodológica: documenta de forma exhaustiva el pipeline de filtrado de datos, la configuración de entrenamiento, el coste computacional (unos 38 minutos en una única NVIDIA A100 80GB) y las métricas de evaluación, lo que lo convierte en una referencia reproducible para investigación sobre preentrenamiento monolingüe de bajo coste.

Utiliza el tokenizador y el vocabulario de 262.144 tokens de `google/gemma-3-1b-pt`, aunque no carga ningún peso preentrenado de Gemma: el entrenamiento parte de un estado sin entrenar. La mayor parte de los parámetros (unos 134 millones) reside en la tabla de embeddings, con unos 50 millones en las capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal, estilo Llama (`LlamaForCausalLM`), 12 capas, hidden size 512, 8 cabezas de atención, MLP 2048, embeddings de entrada y salida atados |
| Parametros totales | 184.562.176 (aproximadamente 134M en la tabla de embeddings y 50M en las capas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (el autor no publica variantes cuantizadas; los pesos se distribuyen en safetensors en bfloat16) |
| Idiomas soportados | Tamil (`ta`) únicamente |
| Licencia | CC BY 4.0 para pesos y configuración; los ficheros del tokenizador (`tokenizer.json`, `tokenizer_config.json`) son de Google, copiados sin cambios de `google/gemma-3-1b-pt`, y siguen bajo los Gemma Terms of Use |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only causal de arquitectura Llama estándar: 12 capas, dimensión oculta de 512, 8 cabezas de atención, tamaño de MLP de 2048 y embeddings de entrada y salida atados, con una ventana de contexto de 512 tokens. El tokenizador y el vocabulario de 262.144 tokens provienen de `google/gemma-3-1b-pt`, pero no se carga ningún peso preentrenado de Gemma: el modelo se inicializa sin entrenar. La tabla de embeddings concentra unos 134 millones de los 184,5 millones de parámetros.

Los datos proceden exclusivamente del subconjunto tamil (`tam_Taml`) del split de entrenamiento de FineWeb-2. Antes del entrenamiento se aplicaron filtros automáticos: se eliminaron documentos de sitios de traducción automática o que declaraban serlo, solo se conservaron párrafos con al menos el 90% de palabras en escritura tamil (se admiten dígitos y una o dos palabras en alfabeto latino como nombres de marca), se descartaron párrafos que el modelo de identificación de idioma fastText `lid.176` no etiquetaba con confianza como tamil y se retiraron las frases de FLORES-200 dev y devtest. El resultado fueron exactamente 100.000.000 tokens Gemma procedentes de 153.960 documentos muestreados aleatoriamente (41.773.557 palabras).

El entrenamiento consistió en una única pasada sobre los datos, sin épocas repetidas: 12.207 pasos de 8.192 tokens (16 ventanas de 512 tokens). Se usó AdamW con betas 0,9 y 0,95, tasa de aprendizaje máxima de 8e-4 elegida entre cuatro configuraciones (2e-4, 4e-4, 8e-4, 1,6e-3) por pérdida de validación, calentamiento lineal de 600 pasos seguido de decaimiento coseno hasta cero, weight decay de 0,1 en las matrices de pesos, recorte de gradiente de 1,0, sin dropout, precisión mixta bfloat16 y semilla 1. El coste fue de aproximadamente 38 minutos en una NVIDIA A100 80GB.

## Capacidades

- Generación y continuación de texto en tamil: es un modelo base, por lo que produce continuaciones plausibles del texto de entrada.
- Modelado de lenguaje con contexto corto: ventana de 512 tokens.
- Conocimiento limitado de escritura tamil gracias al entrenamiento exclusivo y al filtrado por script.
- No soporta instrucciones ni respuesta a preguntas: no ha habido ajuste por instrucciones.
- No dispone de soporte de tool calling ni function calling.
- No dispone de soporte de agentes ni de razonamiento multi-paso explícito.
- Capacidad multilingüe muy reducida o nula: el modelo está entrenado solo en tamil y su rendimiento en otros idiomas es muy inferior.
- No tiene modo de razonamiento, ni visión, ni audio; solo texto. El tokenizador de Gemma contiene un token de imagen extra (id 262144) fuera del vocabulario del modelo, que no debe usarse.
- Añade automáticamente el token de inicio de texto (id 2), lo que replica el formato con el que empezaba cada documento de entrenamiento.

## Casos de uso

- Investigación sobre preentrenamiento monolingüe de bajo coste: el modelo sirve como caso reproducible para estudiar cómo escala la pérdida en tamil con 100 millones de tokens, con pipeline de datos, manifiestos y métricas publicados.
- Análisis de filtrado de datos para lenguas de bajos recursos: permite comparar el efecto de los filtros de script, de idioma y de eliminación de sitios de traducción automática sobre la calidad de las continuaciones generadas.
- Evaluación de modelos por bits por carácter: al ir acompañado de resultados en FLORES+ devtest y de un script de comparación, se puede usar para reproducir y calibrar evaluaciones independientes del tokenizador sobre tamil.
- Estudio de tokenizadores multilingües pesados: al usar el vocabulario de 262.144 tokens de Gemma con 134M de parámetros en embeddings, es útil para analizar el coste de un vocabulario grande en modelos pequeños.
- Generación experimental de texto en tamil para pruebas de sistemas de modelado de lenguaje: útil para prototipados y análisis de naturalidad lingüística, no para producción.
- Base de partida para experimentos de ajuste posterior en tamil: su tamaño (184,6M de parámetros) permite explorar ajuste por instrucciones o continuación de preentrenamiento en un único GPU de gama alta.
- Validación de pipelines de inferencia con `transformers` y text-generation-inference: el tag `endpoints_compatible` y el pipeline `text-generation` permiten probar despliegues sencillos en un entorno de investigación.

## Benchmarks y rendimiento

| Medido en | Tokens | Loss | Perplexity | Bits por carácter |
|---|---|---|---|---|
| Validación: porción reservada del split de entrenamiento, nunca entrenada | 1.069.039 | 3,1085 | 22,39 | 1,194 |
| Test: todo el split de test filtrado de FineWeb-2 | 26.161.134 | 3,0587 | 21,30 | 1,171 |

La loss es la entropía cruzada media por token Gemma; la perplexity es por token Gemma y no es comparable directamente con modelos que usan otro tokenizador. El split de test se usó solo para esta medición final. Los resultados están en `eval_results.json`.

FLORES+ devtest: bits por carácter sobre las 1.012 frases en tamil de FLORES+ devtest (`openlanguagedata/flores_plus`), puntuando cada frase por separado tras el token de inicio. Los bits por carácter no dependen del tokenizador, por lo que permiten comparación entre modelos. Los modelos tamil de Goldfish se midieron sobre las mismas frases con el mismo script.

| Modelo | Texto | Bits por carácter |
|---|---|---|
| Este modelo | Tamil | 1,467 |
| goldfish-models/tam_taml_5mb | Tamil | 1,881 |
| goldfish-models/tam_taml_10mb | Tamil | 1,790 |
| goldfish-models/tam_taml_100mb | Tamil | 1,435 |
| goldfish-models/tam_taml_1000mb | Tamil | 1,280 |
| Este modelo | Inglés | 3,421 |
| Este modelo | Hindi | 4,950 |
| Este modelo | Urdu | 6,062 |
| Este modelo | Malayalam | 6,179 |

Las frases de FLORES fueron eliminadas del texto de entrenamiento. En otros idiomas el modelo es muy inferior, como cabe esperar de un modelo exclusivamente tamil. Los números están en `configs/train_manifest.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 184.562.176 parámetros; en bfloat16 o float16, unos 0,37 GB, más el estado de atención y un KV cache reducido dado el contexto de 512 tokens, lo que deja el total muy por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre (T4, L4, RTX 3060, RTX 4090); el entrenamiento se hizo en una NVIDIA A100 80GB en unos 38 minutos.
- Cabe sin problema en GPU de consumo: incluso en GPUs integradas o en ejecución en CPU el modelo es manejable.
- Opciones de despliegue: `transformers` (compatible con text-generation-inference y con endpoints compatibles, según los tags del Hub); llama.cpp, Ollama, vLLM o TGI son opciones viables, aunque el autor no publica variantes GGUF ni cuantizadas.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento en tamil (bits por carácter en FLORES+ devtest) |
|---|---|---|---|---|
| pgopalan/Tamil_base_model_100m | 184,6M totales (134M embeddings, 50M capas) | 512 tokens | CC BY 4.0 (tokenizador bajo Gemma Terms of Use) | 1,467 |
| goldfish-models/tam_taml_100mb | No disponible | No disponible | No disponible en la información proporcionada | 1,435 |
| goldfish-models/tam_taml_1000mb | No disponible | No disponible | No disponible en la información proporcionada | 1,280 |
| goldfish-models/tam_taml_10mb | No disponible | No disponible | No disponible en la información proporcionada | 1,790 |

Los modelos de Goldfish mencionados se midieron con el mismo script sobre las mismas frases; el modelo de 100MB de Goldfish obtiene 1,435 bits por carácter frente a 1,467 de este modelo, y el de 1000MB baja a 1,280. No se dispone de datos de parámetros, contexto ni licencia de los modelos de Goldfish en la información proporcionada.

## Limitaciones y advertencias

- Modelo pequeño entrenado con 100 millones de tokens: escribe tamil que parece fluido, pero lo que escribe suele ser factualmente incorrecto.
- Entrenado sobre texto web: puede repetir errores y sesgos presentes en la fuente; los filtros son automáticos y no detectan todo.
- Orientado a investigación sobre preentrenamiento de modelos de lenguaje, no al uso en aplicaciones.
- No sigue instrucciones ni responde preguntas; cualquier uso como asistente requiere ajuste posterior.
- Solo admite texto; el tokenizador de Gemma incluye un token de imagen extra (id 262144) fuera del vocabulario del modelo que no debe utilizarse.
- Contexto muy corto (512 tokens), insuficiente para tareas que requieran contexto largo.
- Rendimiento muy bajo en otros idiomas (3,421 bits por carácter en inglés, 4,950 en hindi, 6,062 en urdu, 6,179 en malayalam).
- Restricciones de licencia: los pesos y la configuración son CC BY 4.0, pero los ficheros del tokenizador son de Google y permanecen bajo los Gemma Terms of Use; el texto de entrenamiento proviene de FineWeb-2, publicado bajo ODC-By 1.0 y construido a partir de Common Crawl.
- Riesgo de alucinación alto para cualquier uso factual, dada la escala del modelo y los datos de entrenamiento.
- La perplexity publicada es por token Gemma y no es comparable directamente con modelos que usan otro tokenizador; para comparaciones, usar bits por carácter.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pgopalan/Tamil_base_model_100m
- Código y registros completos: https://github.com/ponyta3/Nulliglot/tree/main/Praveen_model
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Tokenizador de origen: https://huggingface.co/google/gemma-3-1b-pt
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Dataset FLORES+: https://huggingface.co/datasets/openlanguagedata/flores_plus
- Modelos de comparación (Goldfish): https://huggingface.co/goldfish-models
- Manifiestos de entrenamiento y datos (en el repositorio del modelo): `configs/train_manifest.json`, `configs/data_manifest.json`
- Resultados de evaluación: `eval_results.json` (en el repositorio del modelo)
