# yhavinga/gemma-4-31b-it-en-nl-grpo-GGUF

## Resumen

Gemma 4 31B-it English→Dutch GRPO (GGUF) es una adaptación del modelo google/gemma-4-31B-it especializada en traducción del inglés al neerlandés. Lo publica el desarrollador independiente yhavinga en Hugging Face. El modelo parte del checkpoint base de Google, incorpora un adaptador LoRA entrenado con GRPO (Group Relative Policy Optimization) fusionado en los pesos en bf16 y se distribuye cuantizado para llama.cpp y LM Studio. Resuelve un problema concreto: la traducción de alta calidad en, sobre todo, dominios administrativos y jurídicos neerlandeses (actas parlamentarias, documentación gubernamental, resoluciones judiciales). La relevancia actual reside en que aplica aprendizaje por refuerzo en línea con un clasificador de recompensa propio para acercar el registro de la traducción al de un nativo, en lugar del SFT clásico de retrotraducción.

El modelo tiene 30.697.345.596 parámetros totales (aproximadamente 31B) y es de tipo denso. Es multimodal de entrada en su versión base, pero esta adaptación está pensada solo para texto. Se ofrece en dos cuantizaciones GGUF: Q4_K_M (18,7 GB) y Q8_0 (32,6 GB). La licencia es Apache 2.0 y los idiomas declarados son inglés y neerlandés.

El repositorio ocupa 51,3 GB e incluye la plantilla de chat del modelo base. El autor recomienda desactivar el modo de razonamiento (thinking) durante la inferencia, ya que el adaptador se entrenó sin él.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de google/gemma-4-31B-it) |
| Parámetros totales | 30.697.345.596 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M, Q8_0 (GGUF) |
| Idiomas soportados | Inglés (entrada), neerlandés (salida); declarados en, nl |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp v1.0.0) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo google/gemma-4-31B-it, un transformer denso de aproximadamente 31B parámetros. Sobre ese checkpoint se entrenó un adaptador LoRA con GRPO en línea: las prompts son únicamente la columna inglesa de cinco corpus neerlandeses (fineweb-2-nl-en, handelingen-tweede-kamer, openraadsinformatie, rijksoverheid-websites y rechtspraak) más flan-nl, y la actualización se realiza sobre las muestras neerlandesas generadas por el propio modelo, no sobre la columna neerlandesa original de los datasets. La recompensa la proporciona un clasificador C2 (ModernBERT de 230M, yhavinga/dmbert-230m-fineweb2-optout) afinado para distinguir neerlandés original de pares de ida y vuelta generados por Gemma 4. El adaptador se fusionó en bf16 y después se cuantizó con convert_hf_to_gguf.py y llama-quantize, sin matriz de importancia.

La innovación técnica destacable es el uso de RL en línea con un clasificador de naturalidad como función de recompensa, en lugar de SFT de retrotraducción directa. El autor documenta en la LoRA compañera por qué eligió este enfoque. La conversión a GGUF se hizo con llama.cpp v1.0.0 y se incluye la plantilla de chat del modelo base, que activa el razonamiento por defecto, de ahí la recomendación de usar `--reasoning off`.

## Capacidades

- Traducción inglés→neerlandés de pasajes de prosa, con instrucción explícita de naturalidad e idiomaticidad y preservación de nombres, cifras, matices y formato.
- Traducción orientada a dominios administrativos y jurídicos: actas parlamentarias, webs gubernamentales, información municipal y resoluciones judiciales.
- Generación de texto conversacional en formato de un único turno de usuario con plantilla de chat.
- Capacidad multilingüe limitada al par en→nl; el modelo base es más amplio, pero esta adaptación está especializada.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en esta variante.
- Modo thinking disponible en la plantilla, pero el adaptador se entrenó sin él; el autor recomienda desactivarlo.

## Casos de uso

- Traducción de documentación gubernamental neerlandesa al inglés y viceversa en flujos de publicación bilingüe: el modelo se entrenó con corpus de rijksoverheid y openraadsinformatie, por lo que el registro administrativo le resulta familiar.
- Localización de actas parlamentarias (handelingen-tweede-kamer): permite traducir sesiones completas manteniendo terminología institucional y nombres propios, con decodificación greedy para consistencia.
- Traducción jurídica de resoluciones judiciales (rechtspraak): útil para despachos y organismos que necesitan versiones inglesas de sentencias con fidelidad de cifras y referencias.
- Generación de subtítulos o textos bilingües en medios neerlandeses: el prompt exige concisión y preservación de saltos de línea y párrafos, adecuado para contenido editorial.
- Servicio de traducción por API compatible con OpenAI: se puede desplegar con `llama-server` y consumir desde pipelines internos de gestión documental.
- Evaluación y anotación de corpus: el clasificador C2 y la propia salida del modelo permiten construir pares original-traducción para entrenar o validar clasificadores de naturalidad.
- Traducción asistida en escritorio con LM Studio: la cuantización Q4_K_M (18,7 GB) permite uso local en estaciones con GPU de gama alta.

## Benchmarks y rendimiento

Evaluación sobre el modelo sin cuantizar (bf16), con el mismo prompt y decodificación greedy frente al modelo base. MetricX-24 QE (menor es mejor) y COMET-22:

| Conjunto | n | QE este modelo | QE base | QE referencia humana | COMET-22 este modelo | COMET-22 base |
|---|---:|---:|---:|---:|---:|---:|
| WMT24++ en-nl | 480 | 2,249 | 2,276 | 2,463 | 0,8512 | 0,8502 |
| FLORES-200 en-nl | 504 | 1,116 | 1,115 | 1,493 | 0,8889 | 0,8895 |
| NTREX-128 en-nl | 999 | 1,520 | 1,547 | 1,874 | 0,8813 | 0,8820 |

Clasificadores de naturalidad sobre WMT24++ (480) + FLAN (500) retenidos:

| Clasificador | Este modelo | Modelo base | Diferencia |
|---|---:|---:|---:|
| C2 (recompensa GRPO) | 20,1 % | 16,5 % | +3,6 pp |
| C1 (independiente, no usado en RL) | 34,2 % | 30,0 % | +4,2 pp |

Verificación de cuantizaciones sobre 8 frases FLORES con decodificación greedy frente a la salida sin cuantizar: chrF 94,9 (Q4_K_M) y 98,2 (Q8_0), con todas las salidas en neerlandés. Una revisión ciega por LLM (Claude) sobre 100 pasajes no mostró preferencia global frente al modelo base (20 / 23 / 57).

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere alrededor de 19-21 GB contando contexto y overhead; Q8_0 alrededor de 33-35 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para Q8_0; RTX 4090 (24 GB) o RTX 3090 para Q4_K_M.
- En GPU de consumo: Q4_K_M cabe en RTX 4090 y RTX 3090; Q8_0 no cabe en 24 GB.
- Despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio y cualquier runtime compatible con GGUF. No se documenta soporte de vLLM ni TGI para esta variante.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (GRPO GGUF) | ~30,7B | No disponible | Traducción en→nl con RL en línea | Apache 2.0 | GGUF en HF |
| yhavinga/gemma-4-31b-it-en-nl-GGUF | ~30,7B | No disponible | Traducción en→nl con SFT best-of-8 | Apache 2.0 | GGUF en HF |
| yhavinga/gemma-4-31b-it-en-nl-grpo-lora | ~30,7B (base) | No disponible | Adaptador LoRA GRPO para transformers + peft | Apache 2.0 | LoRA en HF |
| google/gemma-4-31B-it | ~30,7B | No disponible | Modelo base multilingüe generalista | Términos Gemma | HF |

## Limitaciones y advertencias

- La revisión ciega por LLM no mostró preferencia global frente al modelo base, y este checkpoint no se ha evaluado con una muestra humana ciega dedicada.
- La cuantización altera la salida; el autor solo verificó 8 frases FLORES, por lo que la degradación en textos largos o dominios específicos no está cuantificada.
- El adaptador se entrenó sin modo thinking; usarlo con razonamiento activado puede degradar la calidad y no está evaluado.
- Especializado en el par en→nl; no se ha evaluado para nl→en ni para otros pares.
- Riesgo de alucinación y de omisión o adición de contenido en pasajes largos, pese a la instrucción explícita del prompt.
- Sesgos heredados del corpus de entrenamiento (textos administrativos y jurídicos neerlandeses) y del clasificador de recompensa C2, que puede favorecer un registro concreto.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base google/gemma-4-31B-it tiene sus propios términos de uso que conviene revisar.
- No se documenta longitud de contexto soportada; conviene validar con pasajes del tamaño previsto antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-grpo-GGUF
- Adaptador LoRA GRPO: https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-grpo-lora
- Variante SFT best-of-8 (GGUF): https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-GGUF
- Adaptador LoRA SFT best-of-8: https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-lora
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Colección de traductores en→nl: https://huggingface.co/collections/yhavinga/gemma-4-31b-it-englishdutch-translators-6b0953b29019075d9704f0a0
- Colección de datasets de origen: https://huggingface.co/collections/yhavinga/dutch-originals-with-english-translations-gemma-4-6af71821b216382e74d50896
- Clasificador de recompensa C2: https://huggingface.co/yhavinga/dmbert-230m-fineweb2-optout
- Clasificador independiente C1: https://huggingface.co/yhavinga/dmbert-230m-culturax
- llama.cpp: https://github.com/ggml-org/llama.cpp
