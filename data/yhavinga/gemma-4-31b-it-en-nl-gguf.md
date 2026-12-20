# yhavinga/gemma-4-31b-it-en-nl-GGUF

## Resumen

`yhavinga/gemma-4-31b-it-en-nl-GGUF` es un modelo especializado en traducción inglés→neerlandés, derivado de `google/gemma-4-31B-it` mediante la fusión de un adaptador LoRA entrenado específicamente para esa dirección de traducción. Lo publica el usuario `yhavinga` en Hugging Face y lo distribuye en formato GGUF cuantizado para su uso con llama.cpp y LM Studio, con dos variantes disponibles (Q4_K_M y Q8_0).

El modelo cuenta con 30.697.345.596 parámetros (aproximadamente 31B) en pesos completos y está orientado a un caso de uso muy concreto: traducción de textos en inglés a neerlandés natural e idiomático, preservando nombres, números, matices, tono y formato. La ventana de contexto efectiva durante el entrenamiento fue de 4.096 tokens, y el modelo se entrenó sin modo de razonamiento (thinking), por lo que debe invocarse con decodificación greedy (temperatura 0) y razonamiento desactivado.

Su relevancia radica en que ofrece una alternativa afinada y cuantizada para pipelines de traducción EN→NL ejecutables en hardware de consumo (la variante Q4_K_M ocupa 18,7 GB), con evaluación publicada frente al modelo base en WMT24++, FLORES-200 y NTREX-128 usando métricas MetricX-24 QE y COMET-22. La licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Gemma 4 31B-it); detalles internos no disponibles |
| Parámetros totales | 30.697.345.596 (~31B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens de entrenamiento; longitud máxima de contexto del modelo base no disponible |
| Tipos de cuantización | Q4_K_M (18,7 GB) y Q8_0 (32,6 GB); convertido con llama.cpp v1.0.0 sin importance matrix |
| Idiomas soportados | Inglés (entrada) y neerlandés (salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / LM Studio); el adaptador LoRA original está en formato para transformers + peft |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it` y le fusiona un adaptador LoRA de traducción inglés→neerlandés en pesos bf16, que posteriormente se convierte a GGUF y se cuantiza. El adaptador subyacente es un SFT con filtrado best-of-8 mediante un juez (judge-filtered SFT). El entrenamiento utilizó como entradas únicamente la columna en inglés de cinco datasets de back-translation EN→NL de la colección del autor (`fineweb-2-bt-en-nl-gemma4`, `handelingen-tweede-kamer-bt-en-nl-gemma4`, `openraadsinformatie-bt-en-nl-gemma4`, `rijksoverheid-websites-bt-en-nl-gemma4`, `rechtspraak-bt-en-nl-gemma4`) más `yhavinga/flan-nl`. Los objetivos en neerlandés no fueron la columna `nl` original de esos datasets, sino las propias traducciones del modelo base seleccionadas por el juez (enfoque on-policy).

El entrenamiento se realizó sobre secuencias de como máximo 4.096 tokens y sin modo de razonamiento (thinking). La conversión a GGUF se hizo con `convert_hf_to_gguf.py` y `llama-quantize` de llama.cpp v1.0.0. Existe un adaptador LoRA original (`yhavinga/gemma-4-31b-it-en-nl-lora`) y una variante complementaria entrenada con RL online GRPO (`yhavinga/gemma-4-31b-it-en-nl-grpo-lora` y su versión GGUF). El modelo es solo texto y conserva la plantilla de chat del modelo base.

## Capacidades

- Traducción inglés→neerlandés con foco en fluidez idiomática, preservando nombres, números, detalles, matices, tono y formato (párrafos, saltos de línea).
- Generación de texto conversacional (se mantiene la plantilla de chat del modelo base).
- Capacidad de razonamiento (thinking) heredada del modelo base, aunque el modelo fue entrenado sin thinking y se recomienda desactivarlo en inferencia.
- No dispone de capacidades de visión, audio ni tool calling documentadas en la información disponible.
- Multilingüismo limitado a la dirección EN→NL documentada; no se especifican otras direcciones ni pares de idiomas.

## Casos de uso

- Traducción de documentación técnica EN→NL: el modelo puede traducir manuales, guías y documentación manteniendo formato, listas y bloques de código, gracias a la instrucción de preservar párrafos y saltos de línea y a su ventana de 4.096 tokens.
- Localización de sitios web y contenido institucional: dado que parte de datos de `rijksoverheid-websites` y `openraadsinformatie`, es adecuado para traducir páginas de organismos públicos y actas municipales del inglés al neerlandés con registro formal.
- Traducción de textos legales y parlamentarios: los datasets `rechtspraak` y `handelingen-tweede-kamer` orientan el afinado hacia lenguaje jurídico y actas parlamentarias, útil para traducir expedientes y transcripciones.
- Pipelines de traducción automatizada en producción: integrable como servidor compatible con OpenAI (`llama-server`) para alimentar servicios de traducción por lotes con temperatura 0 y salida determinista.
- Traducción de artículos y contenido editorial: la instrucción enfatiza naturalidad idiomática y concisión equivalente al original, apta para textos periodísticos o de divulgación.
- Evaluación y comparación de sistemas de traducción: las métricas publicadas (MetricX-24 QE, COMET-22) frente al modelo base permiten usarlo como referencia en experimentos de traducción automática EN→NL.
- Ejecución local en estaciones de trabajo: la variante Q4_K_M (18,7 GB) permite desplegar traducción de calidad en equipos con GPU de consumo alta (por ejemplo, RTX 4090 de 24 GB) mediante llama.cpp o LM Studio.

## Benchmarks y rendimiento

Evaluación sobre el modelo sin cuantizar (bf16), frente al modelo base con el mismo prompt y decodificación greedy, en splits de validación. MetricX-24 QE (menor es mejor) y COMET-22 (mayor es mejor):

| Conjunto | n | QE este modelo | QE base | QE referencia humana | COMET-22 este modelo | COMET-22 base |
|---|---:|---:|---:|---:|---:|---:|
| WMT24++ en-nl | 480 | 2.167 | 2.276 | 2.463 | 0.8519 | 0.8502 |
| FLORES-200 en-nl | 504 | 1.105 | 1.115 | 1.493 | 0.8892 | 0.8895 |
| NTREX-128 en-nl | 999 | 1.498 | 1.547 | 1.874 | 0.8818 | 0.8820 |

En comparaciones por pares a ciegas frente al modelo base, un revisor LLM (Claude) prefirió este modelo en 39 casos y al base en 22 de 100 pasajes (39 empates); un revisor humano no vio preferencia clara (18/16/6 sobre 40 pares).

Clasificadores independientes de neerlandés ModernBERT 230M: C1 (entrenado para distinguir neerlandés original de traducido automáticamente, nunca usado en entrenamiento) puntúa el 32,0 % de las salidas greedy de este modelo como neerlandés original frente al 30,0 % del base (+2,0 pp). C2 (entrenado con neerlandés original frente a neerlandés round-trip de Gemma 4) puntúa 15,0 % frente al 16,5 % del base.

Verificación de cuantizaciones sobre 8 frases de FLORES con decodificación greedy frente al modelo sin cuantizar: chrF 93,5 (Q4_K_M) y 98,3 (Q8_0), con todas las salidas en neerlandés.

## Requisitos de hardware

- VRAM estimada para inferencia: ~19-20 GB para Q4_K_M (archivo de 18,7 GB) y ~33-35 GB para Q8_0 (archivo de 32,6 GB), incluyendo overhead de contexto y KV cache.
- GPU recomendadas: para Q4_K_M, RTX 4090 (24 GB) o A6000 (48 GB); para Q8_0, A100 40/80 GB o H100. En GPUs de 16 GB no cabe la variante Q4_K_M completa sin offloading.
- Cabe en GPU de consumo: sí, la variante Q4_K_M en RTX 4090 (24 GB) o GPUs con 24 GB o más; Q8_0 requiere hardware profesional.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server` con API compatible OpenAI), LM Studio; el adaptador LoRA original es para transformers + peft.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Parámetros de ejecución recomendados: temperatura 0 (greedy), razonamiento desactivado (`--reasoning off` en llama.cpp), un único turno de usuario con el prompt de traducción publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yhavinga/gemma-4-31b-it-en-nl-GGUF` (este) | ~31B | 4.096 tokens de entrenamiento | Traducción EN→NL afinada (SFT con juez best-of-8) | Apache 2.0 | GGUF en Hugging Face |
| `google/gemma-4-31B-it` (base) | ~31B | No disponible | Modelo generalista instruct | No disponible en la información | Hugging Face |
| `yhavinga/gemma-4-31b-it-en-nl-grpo-GGUF` | ~31B | 4.096 tokens (mismo esquema) | Traducción EN→NL con RL online GRPO | Apache 2.0 | GGUF en Hugging Face |
| `yhavinga/gemma-4-31b-it-en-nl-lora` | Adaptador sobre 31B | No disponible | Adaptador LoRA EN→NL para transformers + peft | Apache 2.0 | Hugging Face |

Frente al modelo base, este modelo mejora en MetricX-24 QE en los tres conjuntos evaluados (por ejemplo, 2,167 frente a 2,276 en WMT24++) y en COMET-22 en WMT24++ (0,8519 frente a 0,8502), con resultados prácticamente equivalentes en FLORES-200 y NTREX-128. No se dispone de comparativas con otros modelos de traducción EN→NL de terceros en la información proporcionada.

## Limitaciones y advertencias

- La mejora se concentra en traducción fiel y fluida según MetricX y un revisor LLM; un revisor humano no apreció diferencia clara, y las traducciones no se leen de forma medible más como neerlandés original (C2 muestra incluso una ligera desventaja: 15,0 % frente a 16,5 %).
- El modelo se entrenó sin modo de razonamiento; llama.cpp activa thinking por defecto para esta plantilla de chat, por lo que es imprescindible desactivarlo (`--reasoning off`) para obtener el comportamiento esperado.
- Ventana de entrenamiento limitada a 4.096 tokens: textos más largos deben dividirse en fragmentos.
- Solo texto; no soporta visión ni audio.
- El prompt de traducción publicado es parte del contrato de uso: desviarse de él o usar temperatura distinta de 0 puede degradar la calidad.
- Riesgo de alucinación inherente a modelos generativos de 31B; no se documentan sesgos específicos en la información disponible.
- Licencia Apache 2.0 declarada, pero el modelo base es Gemma 4 de Google; conviene verificar las condiciones de uso del modelo base antes de un despliegue comercial.
- Las cuantizaciones se convirtieron sin importance matrix y solo se validaron sobre 8 frases de FLORES, por lo que la pérdida de calidad en dominios especializados (legal, parlamentario) no está cuantificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Adaptador LoRA original: https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-lora
- Variante GRPO (GGUF): https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-grpo-GGUF
- Adaptador GRPO (LoRA): https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-grpo-lora
- Colección de datasets de back-translation EN→NL: https://huggingface.co/collections/yhavinga/englishdutch-back-translation-datasets-gemma-4-6af71821b216382e74d50896
- Colección de traductores EN→NL Gemma 4 31B-it: https://huggingface.co/collections/yhavinga/gemma-4-31b-it-englishdutch-translators-6b0953b29019075d9704f0a0
- Dataset `yhavinga/fineweb-2-bt-en-nl-gemma4`: https://huggingface.co/datasets/yhavinga/fineweb-2-bt-en-nl-gemma4
- Dataset `yhavinga/handelingen-tweede-kamer-bt-en-nl-gemma4`: https://huggingface.co/datasets/yhavinga/handelingen-tweede-kamer-bt-en-nl-gemma4
- Dataset `yhavinga/openraadsinformatie-bt-en-nl-gemma4`: https://huggingface.co/datasets/yhavinga/openraadsinformatie-bt-en-nl-gemma4
- Dataset `yhavinga/rijksoverheid-websites-bt-en-nl-gemma4`: https://huggingface.co/datasets/yhavinga/rijksoverheid-websites-bt-en-nl-gemma4
- Dataset `yhavinga/rechtspraak-bt-en-nl-gemma4`: https://huggingface.co/datasets/yhavinga/rechtspraak-bt-en-nl-gemma4
- Dataset `yhavinga/flan-nl`: https://huggingface.co/datasets/yhavinga/flan-nl
- Clasificador `yhavinga/dmbert-230m-culturax`: https://huggingface.co/yhavinga/dmbert-230m-culturax
- llama.cpp: https://github.com/ggml-org/llama.cpp
