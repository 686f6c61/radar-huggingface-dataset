# SlayerLab/slayer-tokenizer-v9.1-128k

## Resumen

Slayer tokenizer v9.1 (128K) es un tokenizador BPE de nivel de byte desarrollado por SlayerLab (Fabryka AI, Arkadiusz Słota) para polaco, inglés, código, matemáticas y texto de tool calling. No es un modelo de lenguaje, sino el componente de tokenización que acompaña a una familia de modelos aún no publicada. Su vocabulario de 131.072 entradas (130.816 tokens BPE y 256 tokens especiales reservados) está diseñado para maximizar la compresión en polaco, un idioma tradicionalmente mal cubierto por los tokenizadores anglocéntricos.

La innovación principal es un entrenamiento en dos etapas: la primera aprende tokens a nivel de palabra y la segunda añade 32.768 tokens multi-palabra dentro de una línea (por ejemplo ` tego samego` o ` = document.createElement`), lo que reduce el número de tokens necesarios para texto repetitivo en código y diálogos de agente. El tokenizador es sin pérdidas: `decode(encode(text)) == text` para cualquier entrada UTF-8.

Es relevante ahora porque demuestra que un vocabulario de 128K puede superar a GPT-4o, Llama 3 (128K) y Qwen3 (152K) en compresión de polaco (5,02 bytes/token frente a 3,20, 2,83 y 2,94 respectivamente), a costa de un peor rendimiento en inglés y en otros idiomas. Su licencia Apache-2.0 y su compatibilidad con `transformers` lo hacen directamente evaluable, aunque requiere un parche para `llama.cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE de nivel de byte (byte-level BPE), dos etapas (palabra + multi-palabra) |
| Parametros totales | no disponible (no es un modelo de lenguaje) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a un tokenizador) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | polaco (pl), ingles (en); otros idiomas solo de forma residual y costosa |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (SHA-256 `e2637af23648144a486cf602cff3c8ea6ebc22cdfd5b2e78021afe72f03ae04b`), cargable con `transformers` |
| Tamano de vocabulario | 131.072 entradas (130.816 BPE + 256 especiales reservados) |
| Tokens especiales | IDs 65280–65298 (19 tokens: `<|eot|>`, `<|bos|>`, `<|pad|>`, `<|im_start|>`, `<|im_end|>`, `<|fim_prefix|>`, `<|fim_middle|>`, `<|fim_suffix|>`, `<|think_start|>`, `<|think_end|>`, `<|tool_call_start|>`, `<|tool_call_end|>`, `<|tool_result_start|>`, `<|tool_result_end|>`, `<|untrusted_start|>`, `<|untrusted_end|>`, `<|fim_pad|>`, `<|repo_name|>`, `<|file_sep|>`); IDs 65299–65535 reservados |
| Normalizacion Unicode | ninguna |
| BOS/EOS automatico | no (no se anade ninguno por defecto) |

## Arquitectura y entrenamiento

El tokenizador emplea BPE de nivel de byte en dos etapas sobre un corpus de 2,3 GB: polaco 30% (FineWeb-2 `pol_Latn`), ingles 24% (FineWeb-Edu), codigo 23%, dialogos de tool calling y agente 15%, y matematicas 8% (incluido FineMath). Un 20% de los documentos polacos se anadieron por segunda vez en forma Unicode NFD, ademas del presupuesto base. No se incluyo ningun otro idioma natural. La etapa 1 aprende tokens a nivel de palabra; la etapa 2 anade 32.768 tokens multi-palabra dentro de una linea que nunca cruzan un salto de linea, una racha de dos o mas espacios ni numeros de cuatro o mas digitos. La etapa 2 descarta cualquier token que el codificador no pudiera producir, de modo que todas las entradas son alcanzables.

Las reglas de pre-tokenizacion son especificas: un salto de linea absorbe los espacios y tabulaciones previos y los saltos consecutivos forman una sola pieza; la indentacion tras un salto de linea es una pieza separada salvo que su ultimo espacio se une a la palabra siguiente (estilo GPT); la puntuacion nunca se une a un salto de linea; los numeros de cuatro o mas digitos se dividen en grupos de tres desde la derecha (`1`, `234`, `567`); todos los numeros ASCII de 0 a 999 son un unico token. Los IDs 0–48895 y los especiales 65280–65535 coinciden con la version de 64K, pero los IDs 48896–65279 difieren, por lo que el vocabulario de 64K no es prefijo de este y los IDs no son intercambiables.

## Capacidades

- Tokenizacion sin perdidas de texto UTF-8 en polaco, ingles, codigo, matematicas y dialogos de agente.
- Compresion superior a GPT-4o, Llama 3 (128K) y Qwen3 (152K) en polaco (5,02 bytes/token frente a 3,20, 2,83 y 2,94).
- Compresion competitiva en ingles (5,04 bytes/token) y codigo (3,86 bytes/token).
- Soporte nativo de tokens de control para chat (`<|im_start|>`, `<|im_end|>`), razonamiento (etiquetas think), tool calling (`<|tool_call_start|>`, `<|tool_call_end|>`, `<|tool_result_start|>`, `<|tool_result_end|>`), relleno de codigo FIM y contexto no confiable (`<|untrusted_start|>`, `<|untrusted_end|>`).
- Capacidad de aislar texto de usuario no confiable mediante `split_special_tokens=True` en `transformers` o `--no-parse-special` en `llama.cpp`, evitando que un `<|im_start|>` literal se convierta en token de control.
- Tokens multi-palabra que capturan patrones frecuentes de JSON, HTML y dialogos (unos 270 tokens contienen una clave JSON seguida de `": `).

## Casos de uso

- Modelos de lenguaje centrados en polaco: usar este tokenizador como base para entrenar o ajustar un LLM que opere principalmente en polaco, aprovechando la mejora de compresion (5,02 bytes/token) para reducir la longitud efectiva de las secuencias y el coste de atencion.
- Pipelines de RAG multilingue polaco-ingles: la compresion superior en ambos idiomas reduce el numero de tokens por fragmento recuperado, lo que permite incluir mas contexto en la misma ventana del modelo.
- Generacion de codigo asistida: los tokens multi-palabra como ` = document.createElement` y la division controlada de numeros largos reducen la longitud de los prompts de codigo, util en asistentes de IDE con presupuesto de contexto ajustado.
- Agentes con tool calling: los tokens dedicados de llamada y resultado de herramienta, junto con los multi-palabra de JSON, simplifican el formateo de trazas de agente y reducen el coste de tokens en dialogos multi-turno.
- Relleno de codigo (FIM): los tokens `<|fim_prefix|>`, `<|fim_middle|>`, `<|fim_suffix|>` y `<|fim_pad|>` permiten tareas de infill en editores, utiles para completado inline en produccion.
- Preprocesamiento de corpus polacos para investigacion: la inclusion de texto en NFD y las reglas de numeros lo hacen adecuado para normalizar y tokenizar datasets de FineWeb-2 `pol_Latn` con alta fidelidad.
- Moderacion y aislamiento de entrada de usuario: el par `<|untrusted_start|>`/`<|untrusted_end|>` y el modo de no parseo de especiales permiten separar texto no confiable de las instrucciones del sistema en aplicaciones expuestas.

## Benchmarks y rendimiento

Resultados de compresion en bytes UTF-8 por token (mayor es mejor), medidos por el autor con las formulas del Multilingual Tokenizer Leaderboard:

| Tokenizador | Polaco (6 dominios) | Ingles (14 dominios) | Codigo (18 lenguajes) |
|---|---:|---:|---:|
| Slayer v9.1 128K | 5,02 | 5,04 | 3,86 |
| Slayer v9.1 64K | 4,48 | 4,61 | 3,56 |
| GPT-4o (o200k) | 3,20 | 4,33 | 3,65 |
| Llama 3 (128K) | 2,83 | 4,26 | 3,67 |
| Qwen3 (152K) | 2,94 | 4,17 | 3,53 |
| Bielik v3 (32K) | 3,36 | 2,55 | 1,73 |

Ratio de tokens respecto al ingles en textos paralelos FLORES (menor es mejor):

| Idioma | Ratio respecto al ingles |
|---|---:|
| Polaco | 1,14 |
| Aleman, frances, espanol | 2,26–2,36 |
| Checo | 2,60 |
| Ruso, ucraniano | 3,75–3,77 |
| Chino | 2,4 |
| Arabe | 4,3 |

Mejora de compresion del 128K frente al 64K en el conjunto de desarrollo propio (el 64K se selecciono sobre el, por lo que tiene ventaja local): polaco +15%, ingles +11%, codigo +8%, agente +9%, matematicas +9%, chat +11%.

No se han publicado resultados de benchmarks de calidad de modelo (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el 128K no se ha probado aun dentro de un modelo.

## Requisitos de hardware

- VRAM para inferencia: no aplica al tokenizador en si; el coste relevante es la tabla de embeddings del modelo que lo use, de 131.072 entradas (el doble que la version de 64K).
- GPU recomendadas: no aplica; el tokenizador se ejecuta en CPU. La eleccion de GPU depende del modelo de lenguaje que lo integre.
- Cabe en GPU de consumo: si, el tokenizador no requiere GPU.
- Opciones de despliegue: `transformers` (`AutoTokenizer`) de forma nativa; `llama.cpp` requiere el parche `llamacpp/slayer-pretypes-d3-xd3.patch`, que anade el tipo de pre-tokenizador `slayer-clean-lines-xd3`. No se mencionan integraciones con vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Polaco (bytes/token) | Ingles (bytes/token) | Codigo (bytes/token) | Licencia |
|---|---:|---:|---:|---:|---|
| Slayer v9.1 128K | 131.072 | 5,02 | 5,04 | 3,86 | Apache-2.0 |
| Slayer v9.1 64K | 65.536 | 4,48 | 4,61 | 3,56 | Apache-2.0 |
| GPT-4o (o200k) | no disponible | 3,20 | 4,33 | 3,65 | propietaria |
| Llama 3 (128K) | 128.256 (aprox.) | 2,83 | 4,26 | 3,67 | licencia Llama |
| Qwen3 (152K) | 151.936 (aprox.) | 2,94 | 4,17 | 3,53 | Apache-2.0 |
| Bielik v3 (32K) | 32.000 (aprox.) | 3,36 | 2,55 | 1,73 | Apache-2.0 |

## Limitaciones y advertencias

- La compresion no equivale a calidad de modelo: el 128K no se ha probado aun dentro de un modelo y su tabla de embeddings es el doble de grande que la del 64K.
- `llama.cpp` necesita un parche: la regex del pre-tokenizador no esta entre las integradas. El parche anade el tipo `slayer-clean-lines-xd3`; con el, la version de 64K coincide token a token entre HF y `llama-tokenize` en 422 textos de prueba, pero la version de 128K no se sometio a esa comprobacion.
- Riesgo de inyeccion de tokens de control: tokenizar texto de usuario no confiable con el parseo de especiales activado convierte un `<|im_start|>` literal en el token de control. Usar `split_special_tokens=True` en `transformers` o `--no-parse-special` en `llama.cpp`.
- Decodificacion JSON restringida: unos 270 tokens contienen una clave JSON seguida de `": `, lo que puede requerir cuidado con decodificacion gramatical sin token healing.
- Cobertura linguistica limitada: solo polaco e ingles estan bien cubiertos; aleman, frances y espanol cuestan 2,26–2,36 veces mas tokens que el ingles, y ruso, ucraniano y arabe entre 3,75 y 4,3 veces mas.
- Incompatibilidad de IDs con la version de 64K: los IDs 48896–65279 difieren, por lo que no se pueden intercambiar pesos ni secuencias entre ambas versiones.
- Sin normalizacion Unicode: el tokenizador no normaliza, de modo que variantes NFD y NFC del mismo texto producen secuencias distintas salvo que el pipeline lo gestione.
- No se anade BOS ni EOS automaticamente; el pipeline debe gestionarlo explicitamente.
- Sin datos de sesgo, alucinacion ni rendimiento en produccion, al no ser un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/slayer-tokenizer-v9.1-128k
- Version de 64K: https://huggingface.co/SlayerLab/slayer-tokenizer-v9.1-64k
- Parche para llama.cpp: `llamacpp/slayer-pretypes-d3-xd3.patch` (incluido en el repositorio del modelo)
- Benchmark de tokenizadores multilingues: `eduagarcia/multilingual_tokenizer_benchmark`
- FineWeb-2 (`pol_Latn`): no disponible en la informacion proporcionada
- FineWeb-Edu: no disponible en la informacion proporcionada
- FineMath: no disponible en la informacion proporcionada
