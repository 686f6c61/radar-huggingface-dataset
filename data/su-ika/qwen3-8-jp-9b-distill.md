# SU-IKA/Qwen3.8-JP-9B-Distill

## Resumen

Qwen3.8-JP-9B-Distill es un ajuste fino en japonés del modelo empero-ai/Qwen3.8-9B-Distill (revisión 0934f3d), publicado por el usuario SU-IKA bajo licencia Apache 2.0. El trabajo principal consiste en una adaptación del tokenizador al japonés: sustituye tokens del vocabulario original poco útiles en japonés por palabras japonesas seleccionadas para aparecer seguidas con frecuencia y no encadenarse con caracteres chinos, lo que reduce el número de tokens necesarios para el mismo texto en aproximadamente un 9 %. Además del modelo principal, se distribuyen un vector de control y un LoRA orientados a mitigar la repetición de texto.

El modelo conserva la arquitectura del base (transformer denso de aproximadamente 8.950 millones de parámetros, vocabulario de 248.320 entradas) y se publica exclusivamente en formato GGUF, con cinco cuantizaciones entre Q4_K_M y BF16, pensadas para su uso con llama.cpp. El contexto de referencia documentado en los ejemplos de despliegue es de 32.768 tokens, aunque la model card no especifica la longitud máxima nativa del modelo base.

Su relevancia práctica es acotada pero concreta: es una de las pocas adaptaciones japonesas de la familia Qwen 3.x con tokenizador modificado y artefactos anti-repetición publicados junto al modelo, lo que permite ejecutarlo en GPUs de consumo y en GPUs de datacenter antiguas como la Tesla P100 de 12 GB. El autor advierte de limitaciones notables en conocimiento factual (historia de Japón), presencia residual de caracteres simplificados chinos y problemas de repetición no resueltos del todo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen 3.8, familia Qwen 3.x); número de capas: 32 |
| Parametros totales | 8.953.803.264 (≈ 9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en la configuración de referencia documentada (llama.cpp con `-c 32768`); longitud nativa máxima no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 (GGUF) |
| Idiomas soportados | Japonés (ja); otros idiomas no evaluados |
| Licencia | Apache 2.0 (modelo, vector de control y LoRA) |
| Formato de pesos | GGUF (llama.cpp); no se publican safetensors |
| Vocabulario | 248.320 tokens (mismo tamaño que el modelo base, con sustituciones) |
| Tamaño del repo | 47,0 GB |
| Descargas (HF) | 2.369 |

## Arquitectura y entrenamiento

El modelo parte de empero-ai/Qwen3.8-9B-Distill, un transformer denso de 32 capas y aproximadamente 9B parámetros, y aplica un ajuste fino en cinco etapas. La etapa 1 entrena únicamente los embeddings de salida de los tokens añadidos y de los tokens existentes que los componen, inicializando los embeddings de entrada como la media de los embeddings de los subtokens originales. La etapa 2 entrena todas las 32 capas junto con los embeddings de entrada y salida, usando Wikipedia en japonés (volcado del 1 de noviembre de 2023) y LongBlocks traducido al japonés con Tencent Hy-MT3; dado que muchos tokens nuevos aparecen poco en texto ordinario, se extrajeron frases que los contienen y se mezclaron hasta constituir una cuarta parte del corpus de entrenamiento.

Las etapas 3 a 5 abordan el problema de la repetición. La etapa 3 actualiza solo los pesos de salida de 68 tokens identificados como desencadenantes de bucles, a partir de 109 ejemplos de repetición recogidos de las propias respuestas del modelo. La etapa 4 deriva un vector de control calculado como la diferencia de representaciones internas en la capa 24 entre la primera aparición de una frase y el momento previo a su repetición; se aplica con factor -1 durante la inferencia. La etapa 5 entrena un LoRA sobre la capa de salida para suprimir repeticiones y corregir la respuesta cuando se pregunta por el nombre del modelo. El vector de control y el LoRA se distribuyen como archivos independientes y son compatibles con cualquier cuantización del modelo principal. No se documenta el número total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en japonés, con soporte de plantilla de chat vía `--jinja` en llama.cpp.
- Razonamiento básico y respuesta a preguntas de cultura general, cocina, keigo (lenguaje honorífico), refranes y relatos cortos, según el conjunto de evaluación del autor.
- Modo de razonamiento (etiquetas think) activable, aunque el autor documenta fallos: en problemas de multiplicación el razonamiento no termina y agota el límite de 1.024 tokens; limitándolo a 128 tokens responde en 3 de 3 casos con 2 aciertos.
- Tokenizador adaptado al japonés con aproximadamente un 9 % menos de tokens para el mismo texto que el modelo base.
- Artefactos anti-repetición: vector de control en la capa 24 y LoRA de identidad/repetición sobre la capa de salida.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue en llama.cpp.
- No verificado: llamada a herramientas (tool calling) y entrada de imágenes; el autor indica explícitamente que no las ha probado.

## Casos de uso

- Asistentes conversacionales en japonés sobre GPU de gama media: con Q4_K_M (5,68 GB) o Q5_K_M (6,49 GB) cabe en GPUs de 8-12 GB y permite conversaciones multi-turno con contexto de hasta 32.768 tokens, suficiente para hilos largos de atención al cliente.
- Procesamiento de documentos japoneses con ventana amplia: el tokenizador reducido (~9 % menos tokens) abarata el coste por documento en tareas de resumen, extracción o clasificación sobre textos largos, y el contexto de 32K permite tratar informes completos sin truncado agresivo.
- Generación de contenido editorial en japonés (borradores, reescritura, variaciones de estilo) en entornos con requisitos de licencia permisiva, gracias a Apache 2.0 tanto del modelo como de los artefactos auxiliares.
- Despliegue en infraestructura antigua o de bajo presupuesto: el autor validó la inferencia en una Tesla P100 de 12 GB con Q8_0, contexto de 32.768 y dos peticiones concurrentes, lo que lo hace apto para servidores heredados.
- Investigación sobre tokenizadores multilingües: el modelo y su proceso de sustitución de tokens (con inicialización por media de subtokens y ajuste en cinco etapas) sirven como caso de estudio reproducible para adaptar tokenizadores de familias Qwen a idiomas con escritura no latina.
- Evaluación de técnicas de supresión de repetición: el par vector de control + LoRA sobre la capa de salida, con los datos de entrenamiento descritos (109 ejemplos, 68 tokens), es un banco de pruebas concreto para estudiar mitigación de bucles en modelos pequeños.
- Fine-tuning posterior en dominios japoneses específicos: al ser un modelo de 9B con licencia Apache 2.0 y pesos GGUF, es viable como base para ajustes ligeros en entornos con una sola GPU.

## Benchmarks y rendimiento

Evaluación del autor sobre 100 documentos japoneses no vistos (35.973 bytes) y un examen de 27 preguntas en japonés, comparando el modelo base, la versión anterior 1125 y esta versión, todos en Q8_0:

| Metrica | Modelo base | 1125 | Este modelo |
|---|---:|---:|---:|
| Tokens para 100 documentos japoneses | 6.624 | 6.225 | 6.027 |
| Bits per byte (menor es mejor) | 0,93603 | 0,95005 | 0,96248 |
| Aciertos en 27 preguntas (temperatura 0) | 26 | 24 | 25 |
| Aciertos en 3 preguntas x 3 generaciones | no medido | 8 / 9 | 8 / 9 |

El modelo reduce un 9,0 % el número de tokens frente al base y un 3,2 % frente a 1125, pero empeora la perplejidad medida en bits per byte un 2,8 % respecto al base y un 1,3 % respecto a 1125. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, JGLUE u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M 5,68 GB; Q5_K_M 6,49 GB; Q6_K 7,36 GB; Q8_0 9,53 GB; BF16 17,92 GB (tamaños de archivo; la VRAM real debe sumar caché KV y overhead).
- Configuración validada por el autor: Tesla P100 de 12 GB con Q8_0, contexto 32.768, dos peticiones concurrentes, caché KV en q8_0 y flash attention activada.
- GPU de consumo: Q4_K_M y Q5_K_M caben en GPUs de 8 GB con contexto moderado; Q6_K y Q8_0 requieren 12 GB o más; BF16 requiere 24 GB o más (RTX 3090/4090, A100, H100).
- GPUs de datacenter recomendadas: A100 40/80 GB y H100 para BF16 y alto throughput; P100 12 GB, T4 16 GB o L4 24 GB para cuantizaciones Q4-Q8.
- Opciones de despliegue: llama.cpp (versión con soporte Qwen 3.5; probado con build `b54752d`), `llama-server` con `--jinja`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints genéricos, pero no se documentan integraciones con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles; el autor solo reporta que la configuración indicada funciona en P100 12 GB con dos peticiones simultáneas.
- Es necesario cargar conjuntamente el vector de control (`--control-vector-scaled ...:-1`) y el LoRA (`--lora ...`) para reproducir la evaluación publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3.8-JP-9B-Distill (este) | 8,95B | 32.768 (config. documentada) | ja | Apache 2.0 | GGUF | Tokenizador japonés modificado; artefactos anti-repetición |
| empero-ai/Qwen3.8-9B-Distill (base) | ≈9B | no disponible | multilingüe (no detallado) | no disponible en la información | no disponible | Sin adaptación japonesa; mejor bits per byte (0,93603) |
| Qwen3.8-JP-9B-Distill-1125 (versión previa del autor) | ≈9B | no disponible | ja | no disponible en la información | GGUF | Mejor bits per byte (0,95005) y 24/27 aciertos; 8/9 en repeticiones |

No se dispone de datos de benchmarks estándar ni de comparaciones con otros modelos japoneses de tamaño similar en la información proporcionada, por lo que no es posible establecer una comparativa de rendimiento frente a alternativas como llm-jp o Swallow.

## Limitaciones y advertencias

- Alucinación factual en historia de Japón: el autor documenta errores concretos, como afirmar que Ashikaga Takauji puso fin al período Nanboku-chō o que el Kubō de Kamakura pertenece al clan Hōjō.
- Contenido alineado con posturas del gobierno chino en algunas respuestas, según advierte el propio autor.
- Mezcla de caracteres simplificados chinos en respuestas en japonés.
- Repetición no resuelta: persisten bucles en temas como descripciones de Lawson o relatos sobre ir a la biblioteca en un día de lluvia, que agotan el límite de generación.
- Autopresentación defectuosa: al pedir "preséntate", el modelo se identifica como Qwen 3.8 JP, atribuye el desarrollo a un laboratorio de Alibaba y enumera capacidades de audio y vídeo que no posee, repitiendo frases.
- Modo de razonamiento (etiquetas think) inestable: en multiplicaciones no termina dentro de 1.024 tokens; con límite de 128 tokens responde en 3 de 3 con 2 aciertos.
- Rendimiento degradado en modelado de lenguaje: 0,96248 bits per byte frente a 0,93603 del base (2,8 % peor), pese a la mejora en eficiencia de tokens.
- Solo se evaluó la cuantización Q8_0; las demás (Q4_K_M a BF16) no fueron medidas y su calidad es desconocida.
- No se han medido rendimiento ni calidad en idiomas distintos del japonés; tool calling y visión no han sido probados.
- Token reservado `[PAD5092]` (ID 5092) y 1.000 IDs (247.320-248.319) reservados para futuros tokens numéricos; hay 8.025 tokens sin uso que no se generan.
- Licencia Apache 2.0 para modelo y artefactos, pero los datos de entrenamiento tienen condiciones propias: LongBlocks es CC BY-SA 4.0 con posibles condiciones adicionales por fuente; conviene revisar `LICENSES.md` antes de uso comercial.
- El repositorio ocupa 47 GB, lo que puede complicar la descarga en entornos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SU-IKA/Qwen3.8-JP-9B-Distill
- README en inglés: https://huggingface.co/SU-IKA/Qwen3.8-JP-9B-Distill/blob/main/README.en.md
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-9B-Distill
- Versión previa 1125: https://huggingface.co/ikatrik/Qwen3.8-JP-9B-Distill-1125
- Dataset LongBlocks: https://huggingface.co/datasets/utter-project/LongBlocks
- Wikipedia en japonés (dataset): https://huggingface.co/datasets/wikimedia/wikipedia
- Modelo de traducción Tencent Hy-MT3: https://huggingface.co/tencent/Hy-MT3-30B-A3B-FP8
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Wikipedia en japonés: https://ja.wikipedia.org/
- Apoyo al autor (Ko-fi): https://ko-fi.com/su_ika
