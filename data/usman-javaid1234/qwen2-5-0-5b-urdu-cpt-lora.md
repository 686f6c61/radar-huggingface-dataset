# Usman-Javaid1234/qwen2.5-0.5b-urdu-cpt-lora

## Resumen
Adapter LoRA de pre-entrenamiento continuado (CPT) sobre el modelo base Qwen2.5-0.5B, desarrollado por Usman Javaid, Moneeb ur Rahman y Muhammad Hammad Irfan (NUST SEECS, asignatura CS 417) para mejorar el rendimiento en urdu manteniendo capacidades en inglés. No es un modelo de chat: es un modelo base que continúa texto, pensado para adaptar un modelo pequeño y multilingüe a un idioma de bajos recursos como el urdu mediante una mezcla de datos 75 % urdu / 25 % inglés (20 millones de tokens, aproximadamente).

El problema que aborda es la degradación de idiomas de bajos recursos en modelos preentrenados masivamente en inglés, mitigando el olvido catastrófico mediante el reuso de inglés (replay) con FineWeb-Edu. Los resultados publicados por los autores muestran una reducción de hasta el 59,0 % en perplejidad urdu (de 13,86 a 5,69) con solo un +0,9 % de aumento en perplejidad inglesa en la variante cpt_u75_20M, lo que lo hace interesante como caso de estudio reproducible de CPT con PEFT en modelos de 0,5B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B) con adapter LoRA en todas las proyecciones de atención y MLP |
| Parametros totales | 0,5B en el modelo base; el adapter PEFT se distribuye aparte (tamaño del repo 0,1 GB) |
| Parametros activos | No es MoE |
| Longitud de contexto | No disponible en la información proporcionada (base Qwen2.5-0.5B; el entrenamiento usó secuencias de 1.024 tokens) |
| Tipos de cuantizacion | No disponible de forma explícita; al ser PEFT, la cuantización aplicable dependería del modelo base y del cargador (no confirmado) |
| Idiomas soportados | Urdu (ur) e inglés (en) |
| Licencia | Apache-2.0 (ver advertencia sobre XL-Sum en los datos de entrenamiento) |
| Formato de pesos | safetensors (adapter PEFT/LoRA), librería PEFT |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-0.5B, un transformer decoder-only denso de 0,5B parámetros. Sobre él se aplica un adapter LoRA con rango r=64 y alpha=128 en todas las proyecciones de atención y de MLP, sin modificar los pesos base. El entrenamiento es de tipo CPT con next-token prediction, secuencias de 1.024 tokens, learning rate 2e-4 y schedule coseno.

Los datos de CPT son una mezcla 75 % urdu / 25 % inglés, 20 millones de tokens en total. El corpus urdu proviene de Urdu Wikipedia (limpiado), una muestra de CC-100 en urdu y noticias de Express Urdu recopiladas por los autores; el inglés proviene de FineWeb-Edu como mecanismo de replay. El model card también lista datasets de instrucción y fine-tuning (urdu-instruct, aya_dataset, xlsum, alpaca-cleaned, dolly-15k) usados para las variantes SFT evaluadas, aunque las métricas detalladas de cada ablación se centran en las configuraciones cpt_u75_20M, cpt_u75_5M, cpt_u50_5M y cpt_u100_5M.

## Capacidades
- Generación de texto y continuación de secuencias en urdu y en inglés (no es un modelo de chat; no tiene formato instructivo imprescindible).
- Reducción drástica de la perplejidad en urdu respecto al base: de 13,86 a 5,69 PPL en la configuración cpt_u75_20M (-59,0 %) y BPB de 1,412 a 0,934.
- Mejora de la calidad de texto generado en urdu, medidas por un LLM-as-judge (fluidez, adecuación de idioma y corrección estimada).
- Al mantener el inglés con replay, conserva competencia en inglés con un coste mínimo de perplejidad (+0,9 % en la variante 20M).
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de visión o audio declaradas.
- No es un modelo de agentes ni multétapa; su uso racional es la continuación de texto y el posterior SFT.

## Casos de uso
- Pre-entrenamiento continuado reproducible para investigación en NLP de bajos recursos: sirve como referencia metodológica para ajustar modelos de 0,5B a un idioma concreto con LoRA y una mezcla 75/25 de idioma objetivo y replay de inglés, comparando las perplejidades publicadas.
- Base para fine-tuning supervisado (SFT) en tareas urdu: los autores muestran que, partiendo del CPT y aplicando SFT, la PPL urdu llega a 6,19 y la coincidencia de idioma del 100 %, lo que ayuda a entrenar clasificadores, resúmenes o QA en urdu con menos datos etiquetados.
- Generación de texto en urdu en entornos de recursos muy limitados: al cargar el base de 0,5B más el adapter, cabe en GPUs consumer y en CPU con cuantización del base (no confirmada en la ficha), suficiente para prototipos de generación de contenido en urdu.
- Traducción automática inglés–urdu como punto de partida: las métricas muestran chrF en→ur de 19,27 y ur→en de 24,56 tras SFT sobre el CPT, por lo que es una semilla útil para pipelines de traducción ligera con ajuste posterior.
- Resumización de noticias en urdu: el dataset de evaluación incluye XL-Sum y el modelo SFT sobre CPT obtiene 3,23 de calidad estimada en resumen urdu, adecuado para experimentos académicos de resumen corto.
- Experimentos de olvido catastrófico y replay: permite estudiar con bajo coste (20 millones de tokens y un adapter LoRA) cómo cambia la perplejidad en inglés al ajustar a urdu, útil para diseñar estrategias de balanceo de datos en modelos más grandes.
- Evaluación comparativa de adapters PEFT: ideal como banco de pruebas docente para comparar configuraciones LoRA (rango, alpha) y mezclas de datos en un modelo pequeño y reproducible.

## Benchmarks y rendimiento
El autor publica resultados de perplejidad en urdu e inglés para distintas configuraciones de CPT, SFT y el modelo base:

| Modelo | Urdu PPL | Urdu BPB | Δ Urdu PPL vs base | English PPL | English BPB | Δ English PPL vs base |
|---|---:|---:|---:|---:|---:|---:|
| base | 13,86 | 1,412 | – | 14,84 | 0,839 | – |
| cpt_u100_5M | 7,25 | 1,064 | -47,7 % | 15,87 | 0,860 | +6,9 % |
| cpt_u50_5M | 8,10 | 1,123 | -41,6 % | 14,73 | 0,837 | -0,7 % |
| cpt_u75_20M | 5,69 | 0,934 | -59,0 % | 14,97 | 0,842 | +0,9 % |
| cpt_u75_5M | 7,64 | 1,091 | -44,9 % | 14,87 | 0,840 | +0,2 % |
| instruct | 14,83 | 1,448 | +7,0 % | 15,70 | 0,857 | +5,8 % |
| sft_base | 10,71 | 1,273 | -22,8 % | 15,54 | 0,853 | +4,7 % |
| sft_cpt | 6,19 | 0,979 | -55,4 % | 15,66 | 0,856 | +5,5 % |

Evaluación con LLM-as-judge (corrección, fluidez, idioma y global):

| Modelo | Correctness | Fluency | Language | Overall |
|---|---:|---:|---:|---:|
| base | 1,53 | 2,07 | 3,65 | 2,42 |
| instruct | 1,72 | 3,50 | 3,78 | 3,00 |
| sft_base | 1,73 | 3,27 | 4,98 | 3,33 |
| sft_cpt | 1,83 | 3,73 | 5,00 | 3,52 |

Métricas automáticas (chrF, coincidencia de idioma, code-switching, tasa de parada y longitud media):

| Modelo | chrF en→ur | chrF ur→en | Language match | Code-switching (urdu) | Stop rate | Mean tokens |
|---|---:|---:|---:|---:|---:|---:|
| base | 8,79 | 1,83 | 75 % | 27 % | 62 % | 103,5 |
| instruct | 14,73 | 24,35 | 78 % | 43 % | 92 % | 64,2 |
| sft_base | 16,82 | 20,31 | 100 % | 0 % | 93 % | 55,9 |
| sft_cpt | 19,27 | 24,56 | 100 % | 0 % | 95 % | 56,2 |

## Requisitos de hardware
- El modelo base Qwen2.5-0.5B ocupa alrededor de 1 GB en fp16; el adapter LoRA del repositorio pesa aproximadamente 0,1 GB según el tamaño del repo.
- Inferencia en fp16 o bf16 cabe holgadamente en cualquier GPU consumer (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) e incluso en GPUs de 4-6 GB.
- En CPU la inferencia es viable para prototipos y pruebas de continuación de texto; el throughput esperado no está publicado.
- No se han publicado cifras de latencia ni de throughput; para evaluación de calidad se recomienda medir perplejidad (PPL/BPB) como hace el autor.
- Opciones de despliegue: carga estándar con transformers y PEFT (ejemplo del model card), y brevemente otras integraciones (vLLM, Ollama o llama.cpp) siempre que se exporte el modelo fusionando el adapter con el base, lo cual no está documentado por el autor.
- Al tratarse de un adapter sobre un base pequeño, el coste de entrenamiento fue muy bajo (20 millones de tokens, secuencias de 1.024), reproducible en una GPU moderada; los autores no detallan la GPU usada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen2.5-0.5B (base) | ~0,5B | No disponible aquí (base Qwen2.5-0.5B) | Multilingüe, con urdu limitado | Apache-2.0 | Hugging Face |
| Usman-Javaid1234/qwen2.5-0.5b-urdu-cpt-lora (este) | 0,5B + adapter LoRA | No disponible | Urdu e inglés | Apache-2.0 (con datos XL-Sum CC BY-NC-SA) | Hugging Face, PEFT |
| Variante instruct original | ~0,5B | No disponible | Multilingüe | Apache-2.0 | Hugging Face |
| Alternativas específicas para urdu | No disponible | No disponible | No disponible | No disponible | No disponible |

El valor diferencial frente a Qwen2.5-0.5B base es una mejora sustancial en perplejidad y calidad urdu (PPL urdu de 13,86 a 5,69 en la variante CPT 20M), manteniendo inglés prácticamente intacto; no se han identificado en la información proporcionada otros adapters urdu directamente comparables.

## Limitaciones y advertencias
- Es un modelo de 0,5B parámetros: comete errores factuales y puede alucinar; no debe usarse para respuestas fiables sin verificación.
- Es un modelo base que continúa texto, no un chat instructivo; si se usa como asistente es imprescindible aplicar un formato instructivo y SFT posterior.
- Entrenado principalmente con urdu formal escrito (enciclopedia, noticias y web); rinde peor en Roman Urdu, poesía y texto de redes sociales.
- Parte de los datos de SFT son generados por máquina (Urdu-Instruct) o traducidos automáticamente, con posibles artefactos de estilo.
- El dataset XL-Sum empleado para resúmenes en urdu está bajo CC BY-NC-SA 4.0: el modelo entrenado sobre él debería restringirse a investigación y docencia; conviene revisar el uso comercial pese a la licencia Apache-2.0 del repo.
- Es un modelo de trabajo académico (asignatura CS 417), sin ajuste de seguridad más allá del contenido del propio dataset; no dispone de filtros ni mitigaciones adicionales.
- La calidad en inglés puede degradarse ligeramente tras el CPT y el SFT (PPL inglesa de 14,84 a 15,66 en la variante sft_cpt), por lo que conviene evaluar el impacto si se necesita inglés de precisión.
- No se documentan la ventana de contexto efectiva del modelo adaptado ni los pasos para fusionar el adapter y exportar a GGUF.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Usman-Javaid1234/qwen2.5-0.5b-urdu-cpt-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Datasets citados en el model card: https://huggingface.co/datasets/wikimedia/wikipedia, https://huggingface.co/datasets/statmt/cc100, https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu, https://huggingface.co/datasets/large-traversaal/urdu-instruct, https://huggingface.co/datasets/CohereLabs/aya_dataset, https://huggingface.co/datasets/csebuetnlp/xlsum, https://huggingface.co/datasets/yahma/alpaca-cleaned, https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Librería PEFT: https://huggingface.co/docs/peft/index
