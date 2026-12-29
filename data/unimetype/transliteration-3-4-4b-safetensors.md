# UnimeType/Transliteration-3.4-4B-Safetensors

## Resumen
UnimeType Transliteration 3.4 · 4B es un modelo de transliteracion y conversion para teclados virtuales (IME) desarrollado por UnimeType sobre la base de Qwen/Qwen3.5-4B. Su funcion es convertir texto introducido en sistemas de romanizacion o transliteracion informal (pinyin, romaji, hinglish, arabizi, greeklish, translit ruso) a la escritura nativa correspondiente, permitiendo escribir en 12 idiomas y 13 modos con un unico teclado, mezclando de forma transparente ingles, codigo, URLs, menciones a usuarios y LaTeX en la misma frase.

El modelo se ha entrenado con SFT de parametros completos y entrenamiento consciente de cuantizacion (QAT) de 6 bits, partiendo del checkpoint nativo en BF16 de Qwen3.5-4B, con 4.205.751.296 parametros. Integra ademas pistas de reticulos de palabras binarios compactos en cliente (UMLT v1) para japonés, vietnamita, griego e hindi (2,76 MiB en total), orientados a ejecucion en dispositivo.

Su relevancia ahora radica en que alcanza un 74,0 % de acierto agregado en el benchmark de 12 idiomas (1.941 escenarios y 2.342 variantes), lo que supone +22,6 pp frente a su predecesor 3.0-4B y +14,6 pp frente al 3.0-9B con la mitad de memoria, con 0 variantes danadas. La licencia Apache 2.0 y su tamano lo hacen desplegable en portatiles y dispositivos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en qwen3_5_text (fine-tuning completo de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en safetensors con QAT de 6 bits; versiones MLX 6 bits y GGUF Q4_K_M / Q8_0 publicadas por el autor |
| Idiomas soportados | zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it, en, con mezcla de ingles, codigo, URLs, menciones y LaTeX |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), con variantes MLX y GGUF |
| Modelo base | Qwen/Qwen3.5-4B |
| Modos de transliteracion | 13 (pinyin chino; romaji japones natural y kana; hinglish; arabizi; translit ruso; greeklish; vietnamita; espanol; frances; portugues; aleman; italiano) |
| Tamano del repositorio | 8,4 GB |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura qwen3_5_text del checkpoint Qwen/Qwen3.5-4B en precision nativa BF16. Sobre esa base se ha aplicado SFT de parametros completos seguido de QAT de 6 bits, de modo que la cuantizacion se integra durante el ajuste y no como un paso posterior. La tarjeta del autor indica que el entrenamiento usa el protocolo `unimetype-convert-short-v3` con pistas de reticulo binario compacto UMLT v1 resueltas en cliente (2,76 MiB en total para ja, vi, el, hi).

No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La evaluacion se declara determinista (temperature = 0, cero tokens de system prompt, `leaks=0`, es decir, sin solapamiento entre entrenamiento y evaluacion) y se ejecuto en Apple M5 Pro con MLX 6 bits.

## Capacidades
- Generacion de texto orientada a transliteracion y conversion de sistemas de escritura: pinyin a hanzi, romaji a kana/kanji, hinglish a devanagari, arabizi a arabe, translit a cirilico, greeklish a griego y entrada romanizada de vietnamita.
- 13 modos de conversion en 12 idiomas, con cambio implicito de modo sin alternar teclados ni interrumpir la frase.
- Manejo de texto mixto: ingles intercalado, fragmentos de codigo, URLs, @handles y LaTeX dentro de la misma linea.
- Soporte bilingue en idiomas latinos: espanol, frances, portugues, aleman e italiano.
- Integracion con pistas de reticulo de palabras en cliente (UMLT v1) para japonés, vietnamita, griego e hindi, y variantes foneticas (`phon`, `phonetic`) para ruso, griego y arabe.
- Funcionamiento en dispositivo (on-device) con variantes para Apple Silicon (MLX), PyTorch/vLLM y llama.cpp/LM Studio/Ollama.
- La etiqueta de pipeline es text-generation, por lo que el modelo es compatible con endpoints y librerias estandar de transformers.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso
- Escritura multilingue en movil y escritorio: el modelo convierte pinyin, romaji o hinglish a la escritura nativa mientras el usuario mantiene un unico teclado fisico o virtual, sin cambiar de distribucion ni de aplicacion.
- Teclado virtual integrado en aplicaciones de chat y mensajeria: se invoca por linea o por segmento y devuelve el candelero de candidatos; su forro de 4B y su cuantizacion son compatibles con ejecucion local en el dispositivo.
- Sistemas de busqueda interna multilingue: se usa para normalizar consultas latinizadas (p. ej. "arigato", "ni hao", "habibi") al estandar local y mejorar la recuperacion.
- Procesado de nombres y direcciones: conversion de nombres en arabizi o greeklish a su forma nativa para formularios, logistica y CRM que exigen alfabeto local.
- Integracion en pipelines de internacionalizacion de software: en los procesos de CI/CD (integracion y entrega continuas) de localizacion se puede usar para normalizar cadenas introducidas por traductores o usuarios en sistemas romanizados.
- Deteccion de modos en documentos: en preprocesado para archivos que combinan romaji, pinyin y texto nativo se identifica y normaliza la escritura antes de la indexacion en un buscador.
- Teclado en navegador o WebAssembly: con la variante 3.0-0.8B del autor se complementa el linaje para entornos sin GPU, y el 3.4-4B se usa donde hay memoria suficiente (2,7–3,4 GB) y se requiere la maxima precision de 12 idiomas.
- Edicion de documentos tecnicos con formulas: al soportar LaTeX y codigo intercalado, evita romper expresiones matematicas y fragmentos de codigo durante la conversion del texto circundante.

## Benchmarks y rendimiento
Evaluacion declarada por el autor con el protocolo `product-v2` (1.941 escenarios, 2.342 variantes, temperature = 0, sin system prompt, con pistas UMLT v1 en cliente) sobre Apple M5 Pro con MLX 6 bits:

| Idioma | Escenarios | 3.0-4B (MLX) | 3.0-9B (MLX) | 3.4-4B (MLX) | Ganancia vs 3.0-4B | Ganancia vs 3.0-9B |
|---|---:|---:|---:|---:|---:|---:|
| Espanol | 97 | 79,4 % (77) | 82,5 % (80) | 90,7 % (88) | +11,3 pp | +8,2 pp |
| Frances | 97 | 83,5 % (81) | 89,7 % (87) | 90,7 % (88) | +7,2 pp | +1,0 pp |
| Ruso (+`phonetic`) | 141 | 70,9 % (100) | 73,0 % (103) | 90,1 % (127) | +19,2 pp | +17,1 pp |
| Portugues | 97 | 81,4 % (79) | 85,6 % (83) | 89,7 % (87) | +8,3 pp | +4,1 pp |
| Aleman | 97 | 82,5 % (80) | 88,7 % (86) | 88,7 % (86) | +6,2 pp | 0,0 pp |
| Italiano | 97 | 87,6 % (85) | 84,5 % (82) | 88,7 % (86) | +1,1 pp | +4,2 pp |
| Vietnamita (+`UMLT`) | 141 | 51,1 % (72) | 68,8 % (97) | 85,1 % (120) | +34,0 pp | +16,3 pp |
| Chino (+`seg`/`v4`) | 265 | 67,5 % (179) | 71,7 % (190) | 83,8 % (222) | +16,3 pp | +12,1 pp |
| Griego (+`phon`+`UMLT`) | 114 | 29,8 % (34) | 50,9 % (58) | 72,8 % (83) | +43,0 pp | +21,9 pp |
| Hindi (+`UMLT`) | 265 | 46,0 % (122) | 59,6 % (158) | 70,6 % (187) | +24,6 pp | +11,0 pp |
| Japones (+`kana`+`UMLT`) | 265 | 18,5 % (49) | 29,8 % (79) | 65,3 % (173) | +46,8 pp | +35,5 pp |
| Arabe (+`phon`) | 265 | 15,1 % (40) | 18,9 % (50) | 33,6 % (89) | +18,5 pp | +14,7 pp |
| **Total 12 idiomas** | **1.941** | **51,4 % (998)** | **59,4 % (1.153)** | **74,0 % (1.436)** | **+22,6 pp** | **+14,6 pp** |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni de megabytes de contexto. La metrica es propia del autor y mide acierto de conversion; los datos de latencia se mencionan solo para el especialista chino 3.5-zh-4B (P50 de 197 ms), no para este modelo.

## Requisitos de hardware
- VRAM estimada: el repositorio en BF16 ocupa 8,4 GB (unos 8,4 GB de pesos), por lo que se necesitan 9–10 GB de VRAM o memoria unificada para inferencia en BF16 sin cuantizar.
- Con cuantizacion de 6 bits (MLX o QAT) se situa en 2,7–3,4 GB; con GGUF Q4_K_M cabe por debajo de 3 GB.
- GPU recomendadas: una A100 o H100 para servicio en BF16 y lotes grandes; una RTX 4090 o RTX 4080 para BF16 con contexto moderado.
- GPU de consumo: si cabe en tarjetas de 8 GB o mas usando GGUF Q4_K_M/Q8_0 o MLX 6 bits, y tambien en Apple Silicon con memoria unificada de 8 GB o superior.
- Opciones de despliegue: transformers y vLLM para BF16 safetensors; llama.cpp, LM Studio y Ollama con los GGUF; MLX para Apple Silicon; TGI si se dispone del soporte correspondiente para la arquitectura qwen3_5_text.
- Latencia y throughput: no disponibles para este modelo (la latencia de 197 ms P50 corresponde a 3.5-zh-4B en un caso distinto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento 12 idiomas | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| UnimeType 3.4-4B (este) | 4,2B | no disponible | 74,0 % (6 bits, MLX) | Apache 2.0 | Safetensors BF16, MLX, GGUF |
| UnimeType 3.0-4B | ~4B | no disponible | 51,4 % (6 bits, MLX) | Apache 2.0 | MLX, Safetensors, GGUF |
| UnimeType 3.0-9B | ~9B | no disponible | 59,4 % (6 bits, MLX) | Apache 2.0 | MLX, Safetensors, GGUF |
| UnimeType 3.5-zh-4B | ~4B | no disponible | solo chino+ingles; 85,0 % en stress60 | Apache 2.0 | MLX, Safetensors, GGUF |
| UnimeType 3.5-zh-9B | ~9B | no disponible | 87,2 % en pv2/zh | Apache 2.0 | MLX, Safetensors, GGUF |

Modelos de terceros comparables en la misma categoria: no disponibles en la informacion proporcionada. El autor declara en la ficha que el especialista 3.5-zh-9B supera a DeepSeek V4.1 Flash en su metrica pv2/zh, pero no incluye la comparacion cifrada.

## Limitaciones y advertencias
- La metrica de 74,0 % es propia del autor y depende de pistas de reticulo calculadas en cliente (UMLT v1) para japones, vietnamita, griego e hindi y de flag fonetico para ruso, griego y arabe; sin esas pistas el rendimiento en esos idiomas sera menor.
- El arabe obtiene el acierto mas bajo (33,6 %), y japones (65,3 %) e hindi (70,6 %) siguen lejos de los idiomas latinos; el modelo no debe usarse como unica garantia en esos idiomas sin revision humana.
- No se documenta la longitud de contexto, por lo que el uso en documentos largos o conversaciones extensas queda sin garantias.
- El modelo esta especializado en transliteracion: no es un asistente generalista y no se reportan capacidades de razonamiento, codigo, tool calling ni matematicas.
- Posibles sesgos por la composicion del dataset de entrenamiento no documentada; se recomienda evaluar sobre el dominio de produccion.
- Aunque la licencia Apache 2.0 es permisiva, el modelo deriva de Qwen/Qwen3.5-4B y conviene revisar las condiciones de la licencia base antes de uso comercial a gran escala.
- Riesgo de alucinacion en palabras de dominio especifico, nombres propios y transliteraciones ambiguas (p. ej. romaji con sino-japonesa multiple), tal como evidencia el 26 % de fallos agregado.
- Las cifras de latencia y throughput no estan publicadas para este modelo concreto.
- El modelo se publico con 0 descargas y 0 likes; no existe todavia validacion independiente de terceros.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-3.4-4B-Safetensors
- Variante MLX 6 bits: https://huggingface.co/UnimeType/Transliteration-3.4-4B
- Variante GGUF: https://huggingface.co/UnimeType/Transliteration-3.4-4B-GGUF
- Playground: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Repositorio de runtime local y Modelfiles de Ollama: https://github.com/UnimeType/transliteration
- Descargas de la aplicacion (macOS, Windows, iOS, Android): https://unimetype.com/download
- Especialista 3.5-zh-4B: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B
- Especialista 3.5-zh-9B: https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
