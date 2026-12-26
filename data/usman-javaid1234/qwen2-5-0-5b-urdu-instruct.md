# Usman-Javaid1234/qwen2.5-0.5b-urdu-instruct

## Resumen

Qwen2.5-0.5B Urdu-English Instruct es un modelo de lenguaje de 0,5B parámetros derivado de Qwen2.5-0.5B (Qwen Team) y adaptado por Usman Javaid, Moneeb ur Rahman y Muhammad Hammad Irfan (NUST SEECS, curso CS 417). El objetivo es un modelo bilingüe urdu-inglés con capacidades conversacionales, algo que el modelo base no ofrece de fábrica para el urdu ni para el formato de chat.

El proceso combina dos fases: un preentrenamiento continuado (CPT) sobre 20 millones de tokens con un mix 75 % urdu / 25 % inglés, y un fine-tuning supervisado (SFT) sobre 11.135 ejemplos bilingües en formato ChatML. La arquitectura subyacente es el transformer Qwen2.5-0.5B con ventana de contexto de 32.768 tokens (heredada del modelo base).

Es relevante porque demuestra que un ajuste con LoRA (r=64 para CPT, r=32 para SFT) sobre un modelo muy pequeño produce mejoras medibles: la perplejidad en urdu baja un 55,4 % respecto al base en la versión final (sft_cpt), y la tasa de coincidencia de idioma en las respuestas llega al 100 % en las pruebas publicadas. Su uso queda restringido al ámbito de investigación y docencia por la licencia CC BY-NC-SA 4.0 del dataset XL-Sum empleado en la fase de resumen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2.5 (decoder-only), ajustado con LoRA y fusionado |
| Parametros totales | 0,5B (heredados del modelo base Qwen2.5-0.5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (ventana del modelo base Qwen2.5-0.5B) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizaciones estándar de peso) |
| Idiomas soportados | Urdu (ur), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Biblioteca | transformers |
| Dataset de entrenamiento | wikimedia/wikipedia, statmt/cc100, HuggingFaceFW/fineweb-edu, large-traversaal/urdu-instruct, CohereLabs/aya_dataset, csebuetnlp/xlsum, yahma/alpaca-cleaned, databricks/databricks-dolly-15k |
| Tamaño del repositorio | 1,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder-only de 0,5B parámetros con atención causal estándar y tokenizador específico de Qwen. Sobre esa base se aplican dos etapas de ajuste con LoRA:

- **CPT (preentrenamiento continuado):** predicción del siguiente token sobre 20 millones de tokens con una mezcla del 75 % en urdu y el 25 % en inglés. El corpus urdu incluye Wikipedia, una muestra de CC-100 y noticias autocorregidas de Express Urdu; el inglés de repetición (replay) proviene de FineWeb-Edu. Se usa LoRA con r=64 y alpha=128 en todas las proyecciones de atención y MLP, tasa de aprendizaje 0,0002 con programa coseno y secuencias de 1.024 tokens.
- **SFT (fine-tuning supervisado):** 11.135 ejemplos de instrucciones bilingües procedentes de Urdu-Instruct, Aya Urdu, XL-Sum Urdu (filtrado por resúmenes fieles), Alpaca-cleaned y Dolly. Formato ChatML, pérdida solo sobre las respuestas, 2 épocas y LoRA con r=32. Además se entrenan las filas de embedding de los tokens especiales `<|im_start|>` y `<|im_end|>`, no entrenadas en el modelo base de Qwen2.5.

La innovación principal es el uso de LoRA de alto rango (r=64) para el CPT, lo que permite adaptar un modelo de 0,5B a un idioma de bajos recursos sin reentrenar todos los pesos. El adaptador LoRA de la fase SFT se distribuye aparte en `lora_adapter/` y debe aplicarse sobre el modelo CPT fusionado.

## Capacidades

- Generación de texto conversacional bilingüe urdu-inglés en formato ChatML.
- Respuestas en el idioma del usuario (coincidencia de idioma del 100 % en las pruebas publicadas).
- Preguntas y respuestas (QA) en ambos idiomas.
- Resumen de texto (summarization) en urdu e inglés.
- Traducción inglés→urdu y urdu→inglés.
- Capacidad de parada controlada: tasa de parada del 95 %, frente al 62 % del modelo base.
- Capacidad de cambio de idioma (code-switching) reducida: 0 % de respuestas en urdu con mezcla de inglés, frente al 27 % del base.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- **Atención al cliente en urdu:** el modelo puede gestionar conversaciones multi-turno en urdu gracias a su ventana de contexto de 32.768 tokens y a la tasa de coincidencia de idioma del 100 %. Adecuado para prototipos de chatbots en mercados de habla urdu.
- **Traducción inglés↔urdu en pipelines de contenido:** con un chrF de 19,27 en en→ur y 24,56 en ur→en, puede integrarse en flujos de traducción automática de documentación técnica o noticias.
- **Resumen de noticias urdu:** entrenado con XL-Sum Urdu filtrado, sirve para generar resúmenes de artículos periodísticos, un caso de uso con buena puntuación en las pruebas (3,23 en summarization/ur frente a 2,10 del base).
- **Asistente de estudio bilingüe:** para estudiantes que necesitan explicaciones en urdu o inglés sobre contenidos educativos, aprovechando la ventana larga para incluir apuntes o capítulos como contexto.
- **Investigación en modelos de bajos recursos:** como línea base reproducible para estudios de CPT y SFT con LoRA sobre idiomas con poca representación, especialmente urdu.
- **Evaluación de artefactos de estilo:** el modelo permite estudiar cómo los datos SFT generados por máquina (Urdu-Instruct) dejan huellas estilísticas, útil para investigación en calidad de datos.

## Benchmarks y rendimiento

**Perplejidad (PPL) y bits por byte (BPB):**

| Modelo | Urdu PPL | Urdu BPB | Δ Urdu PPL | English PPL | English BPB | Δ English PPL |
|---|---:|---:|---:|---:|---:|---:|
| base | 13,86 | 1,412 | – | 14,84 | 0,839 | – |
| cpt_u100_5M | 7,25 | 1,064 | -47,7 % | 15,87 | 0,860 | +6,9 % |
| cpt_u50_5M | 8,10 | 1,123 | -41,6 % | 14,73 | 0,837 | -0,7 % |
| cpt_u75_20M | 5,69 | 0,934 | -59,0 % | 14,97 | 0,842 | +0,9 % |
| cpt_u75_5M | 7,64 | 1,091 | -44,9 % | 14,87 | 0,840 | +0,2 % |
| instruct | 14,83 | 1,448 | +7,0 % | 15,70 | 0,857 | +5,8 % |
| sft_base | 10,71 | 1,273 | -22,8 % | 15,54 | 0,853 | +4,7 % |
| sft_cpt | 6,19 | 0,979 | -55,4 % | 15,66 | 0,856 | +5,5 % |

**LLM-as-judge (puntuación media):**

| Modelo | Corrección | Fluidez | Idioma | Global |
|---|---:|---:|---:|---:|
| base | 1,53 | 2,07 | 3,65 | 2,42 |
| instruct | 1,72 | 3,50 | 3,78 | 3,00 |
| sft_base | 1,73 | 3,27 | 4,98 | 3,33 |
| sft_cpt | 1,83 | 3,73 | 5,00 | 3,52 |

**Métricas automáticas:**

| Modelo | chrF en→ur | chrF ur→en | Coincidencia de idioma | Code-switching (urdu) | Tasa de parada | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|
| base | 8,79 | 1,83 | 75 % | 27 % | 62 % | 103,5 |
| instruct | 14,73 | 24,35 | 78 % | 43 % | 92 % | 64,2 |
| sft_base | 16,82 | 20,31 | 100 % | 0 % | 93 % | 55,9 |
| sft_cpt | 19,27 | 24,56 | 100 % | 0 % | 95 % | 56,2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia:** no disponible en la model card; al tratarse de un modelo de 0,5B, la inferencia en FP16 o BF16 cabe holgadamente en GPU de gama media, y en cuantización de 8 o 4 bits cabe en GPU de gama de entrada o incluso en CPU.
- **GPU recomendadas:** no especificadas por el autor. Por tamaño (0,5B), resulta ejecutable en RTX 3060, RTX 4090, A10, A100 o H100 sin problemas de memoria.
- **Cabe en GPU consumer:** sí, previsiblemente en cualquier GPU consumer con al menos 4 GB de VRAM en cuantización de 4 bits; el dato no está confirmado en la model card.
- **Opciones de despliegue:** transformers (verificado por el autor); también compatible con text-generation-inference y endpoints compatibles según las etiquetas del repositorio. No se mencionan vLLM, llama.cpp ni Ollama.
- **Latencia y throughput:** no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Qwen2.5-0.5B (base) | 0,5B | 32.768 | Multilingüe | Apache 2.0 | Hugging Face (Qwen) |
| Qwen2.5-0.5B Urdu-English Instruct | 0,5B | 32.768 | ur, en | Apache 2.0 | Hugging Face (Usman-Javaid1234) |
| Modelos urdu de 0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas específicas para urdu no está documentada en la información proporcionada. Respecto al modelo base, la mejora medida en urdu es sustancial (PPL de 13,86 a 6,19 en la versión sft_cpt), a costa de una ligera regresión en inglés (PPL de 14,84 a 15,66).

## Limitaciones y advertencias

- Modelo de 0,5B: comete errores factuales y puede alucinar; no debe usarse como fuente fiable de información.
- Entrenado principalmente con urdu formal escrito (enciclopedia, noticias, web): rendimiento débil en urdu romanizado, poesía y texto de redes sociales.
- Parte de los datos de SFT son generados por máquina (Urdu-Instruct) o traducidos automáticamente, lo que deja artefactos de estilo.
- El dataset XL-Sum, usado para resúmenes en urdu, tiene licencia CC BY-NC-SA 4.0: el uso debe limitarse a investigación y docencia, no a producción comercial.
- Es un modelo de trabajo de curso: no tiene ajuste de seguridad más allá de lo que contienen los datos de entrenamiento.
- La licencia del modelo es Apache 2.0, pero las restricciones del dataset XL-Sum pueden afectar al uso comercial derivado.
- La etiqueta de cuantización no está documentada y no se han publicado mediciones de latencia o throughput.

## Enlaces

- Hugging Face: https://huggingface.co/Usman-Javaid1234/qwen2.5-0.5b-urdu-instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Datasets citados: https://huggingface.co/datasets/wikimedia/wikipedia, https://huggingface.co/datasets/statmt/cc100, https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu, https://huggingface.co/datasets/large-traversaal/urdu-instruct, https://huggingface.co/datasets/CohereLabs/aya_dataset, https://huggingface.co/datasets/csebuetnlp/xlsum, https://huggingface.co/datasets/yahma/alpaca-cleaned, https://huggingface.co/datasets/databricks/databricks-dolly-15k
