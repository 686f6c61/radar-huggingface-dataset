# yhavinga/gemma-4-31b-it-en-nl-GGUF

## Resumen

Gemma 4 31B-it English→Dutch (GGUF) es una adaptación especializada del modelo google/gemma-4-31B-it de Google, publicada por el usuario yhavinga. Se trata de un modelo de traducción inglés→neerlandés que incorpora un adaptador LoRA de traducción fusionado en los pesos base en bf16 y posteriormente cuantizado para su uso con llama.cpp y LM Studio. El resultado es un modelo de solo texto, con la plantilla de chat del modelo base incluida, orientado exclusivamente a la traducción directa en y nl.

El modelo resuelve el problema de la traducción automática de alta calidad entre inglés y neerlandés, un par de idiomas con menor cobertura en los grandes modelos generalistas. Con 30.697.345.596 parámetros totales, se distribuye en dos cuantizaciones GGUF (Q4_K_M de 18,7 GB y Q8_0 de 32,6 GB) y está pensado para ejecutarse localmente mediante llama.cpp o LM Studio. La relevancia actual radica en que ofrece una alternativa de código abierto (licencia Apache 2.0) para traducción especializada, con evaluación frente al modelo base en conjuntos como WMT24++, FLORES-200 y NTREX-128.

El adaptador subyacente se entrenó mediante SFT con filtrado por juez (best-of-8) sobre pasajes fuente en inglés de cinco conjuntos de datos neerlandeses, usando como objetivos las propias traducciones seleccionadas por el modelo base, no la columna original en neerlandés. El modelo fue entrenado sin modo de razonamiento y con secuencias de como máximo 4.096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de google/gemma-4-31B-it) con adaptador LoRA fusionado |
| Parametros totales | 30.697.345.596 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenado con secuencias de maximo 4.096 tokens) |
| Tipos de cuantizacion | Q4_K_M (18,7 GB), Q8_0 (32,6 GB) |
| Idiomas soportados | en, nl |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido con llama.cpp v1.0.0) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it, un transformer de aproximadamente 30.700 millones de parámetros, al que se le fusiona un adaptador LoRA de traducción inglés→neerlandés en precisión bf16. Posteriormente, los pesos fusionados se convierten a GGUF mediante `convert_hf_to_gguf.py` y se cuantizan con `llama-quantize` de llama.cpp v1.0.0, sin matriz de importancia. El adaptador subyacente se entrenó mediante SFT con selección best-of-8 filtrada por juez sobre pasajes fuente en inglés de cinco conjuntos de datos (fineweb-2-nl-en-gemma4, handelingen-tweede-kamer-nl-en-gemma4, openraadsinformatie-nl-en-gemma4, rijksoverheid-websites-nl-en-gemma4 y rechtspraak-nl-en-gemma4) más flan-nl. Solo se usó la columna inglesa como entrada; los objetivos neerlandeses fueron las traducciones seleccionadas por el propio modelo base, no la columna original en neerlandés.

Una innovación destacable es el uso de objetivos on-policy (traducciones generadas y filtradas por el propio modelo base) en lugar de SFT de retro-traducción directa. El modelo se entrenó sin modo de razonamiento y con secuencias de hasta 4.096 tokens. Existe una variante complementaria entrenada con RL online GRPO (yhavinga/gemma-4-31b-it-en-nl-grpo-GGUF y su LoRA), que emplea un clasificador ModernBERT neerlandés como modelo de recompensa.

## Capacidades

- Traducción de texto inglés→neerlandés con foco en fluidez idiomática y fidelidad al original.
- Generación de texto de solo texto (sin visión ni audio).
- Conservación de nombres, números, detalles, matices, tono, párrafos, saltos de línea y formato.
- Salida directa de la traducción sin explicaciones ni comentarios, según el prompt recomendado.
- Decodificación greedy (temperatura 0) con razonamiento desactivado.
- Plantilla de chat del modelo base incluida.
- Compatible con endpoints (endpoints_compatible) y con el servidor OpenAI-compatible de llama.cpp.
- Capacidades multilingües limitadas al par en→nl.

## Casos de uso

- Traducción de documentación técnica: el modelo traduce manuales y guías del inglés al neerlandés manteniendo terminología, números y formato, adecuado por su entrenamiento en pasajes técnicos y su instrucción de conservar detalles.
- Localización de sitios web institucionales: permite traducir contenidos de administraciones públicas (rijksoverheid, openraadsinformatie) al neerlandés con tono formal, gracias a que el adaptador se entrenó sobre corpus de este dominio.
- Traducción de textos legales y judiciales: útil para volcar resoluciones y documentos de rechtspraak al neerlandés, con la advertencia de revisión humana por la sensibilidad del dominio.
- Subtitulado y traducción de contenido editorial: la instrucción de concisión y conservación de saltos de línea facilita generar traducciones alineadas con el original para publicaciones.
- Procesamiento por lotes en pipelines locales: al ejecutarse con llama-server en modo OpenAI-compatible, puede integrarse en flujos automatizados de traducción masiva sin depender de APIs externas.
- Traducción de actas parlamentarias: el entrenamiento sobre handelingen-tweede-kamer lo hace adecuado para volcar debates y actas del inglés al neerlandés con registro institucional.
- Evaluación y experimentación en investigación de MT: sirve como modelo de referencia reproducible (Apache 2.0) para comparar métricas como MetricX-24 y COMET-22 frente al modelo base.

## Benchmarks y rendimiento

Evaluación sobre el modelo sin cuantizar (bf16), frente al modelo base con el mismo prompt y decodificación greedy, en particiones reservadas. MetricX-24 QE (menor es mejor) y COMET-22:

| Conjunto | n | QE este modelo | QE base | QE referencia humana | COMET-22 este modelo | COMET-22 base |
|---|---:|---:|---:|---:|---:|---:|
| WMT24++ en-nl | 480 | 2,167 | 2,276 | 2,463 | 0,8519 | 0,8502 |
| FLORES-200 en-nl | 504 | 1,105 | 1,115 | 1,493 | 0,8892 | 0,8895 |
| NTREX-128 en-nl | 999 | 1,498 | 1,547 | 1,874 | 0,8818 | 0,8820 |

En comparaciones por pares ciegas con el modelo base, un revisor LLM (Claude) prefirió este modelo en 39 y el base en 22 de 100 pasajes (39 empates); un revisor humano no vio preferencia clara (18 / 16 / 6 sobre 40 pares). En WMT24++ (480) + FLAN (500) reservados, el clasificador independiente C1 (ModernBERT neerlandés de 230M) califica el 32,0% de las salidas de este modelo como neerlandés original frente al 30,0% del base (+2,0 pp); el clasificador C2 lo califica en 15,0% frente al 16,5% del base. Las cuantizaciones se comprobaron sobre 8 frases de FLORES con decodificación greedy: chrF 93,5 (Q4_K_M) y 98,3 (Q8_0), con todas las salidas en neerlandés.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18,7 GB para Q4_K_M y 32,6 GB para Q8_0 (tamaño de los ficheros GGUF).
- GPU recomendadas: para Q8_0 se requiere una GPU con al menos 33-40 GB de VRAM (A100 40GB, H100, RTX A6000 48GB). Para Q4_K_M basta con unas 20-24 GB (RTX 3090, RTX 4090, A5000).
- Cabe en GPU de consumo: Q4_K_M en RTX 3090 o RTX 4090 (24 GB); Q8_0 no cabe en GPU de consumo estándar.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server con API OpenAI-compatible) y LM Studio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yhavinga/gemma-4-31b-it-en-nl-GGUF | 30,7B | no disponible (entrenado a 4.096) | Traducción en→nl (LoRA fusionado, GGUF) | Apache 2.0 | Hugging Face |
| yhavinga/gemma-4-31b-it-en-nl-grpo-GGUF | 30,7B (base) | no disponible | Traducción en→nl (RL GRPO, GGUF) | Apache 2.0 | Hugging Face |
| yhavinga/gemma-4-31b-it-en-nl-lora | 30,7B (base) | no disponible | Adaptador LoRA para transformers + peft | Apache 2.0 | Hugging Face |
| google/gemma-4-31B-it | 30,7B | no disponible | Modelo base generalista multilingüe | no disponible | Hugging Face |

## Limitaciones y advertencias

- La mejora se limita a traducción fiel y fluida según MetricX y un revisor LLM; un revisor humano no vio diferencia clara y las traducciones no suenan mediblemente más como neerlandés original.
- Los objetivos de entrenamiento fueron elegidos por el propio modelo base, lo que puede introducir sesgos del modelo en las traducciones.
- Modelo de solo texto; no admite visión ni audio.
- Solo cubre el par inglés→neerlandés; no es un traductor general multilingüe.
- Entrenado con secuencias de como máximo 4.096 tokens; textos más largos deben dividirse.
- Debe usarse decodificación greedy (temperatura 0) y razonamiento desactivado (`--reasoning off`), ya que llama.cpp activa el razonamiento por defecto para esta plantilla de chat.
- Riesgo de alucinación y de omisión o adición de contenido en pasajes largos o ambiguos; se recomienda revisión humana en dominios sensibles (legal, judicial, administrativo).
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-31B-it.
- Las cuantizaciones se validaron solo sobre 8 frases de FLORES; el rendimiento puede degradarse en otros dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Adaptador LoRA: https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-lora
- Variante GRPO GGUF: https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-grpo-GGUF
- Variante GRPO LoRA: https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-grpo-lora
- Colección de traductores en→nl: https://huggingface.co/collections/yhavinga/gemma-4-31b-it-englishdutch-translators-6b0953b29019075d9704f0a0
- Colección de datasets: https://huggingface.co/collections/yhavinga/dutch-originals-with-english-translations-gemma-4-6af71821b216382e74d50896
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Clasificador dmbert-230m-culturax: https://huggingface.co/yhavinga/dmbert-230m-culturax
