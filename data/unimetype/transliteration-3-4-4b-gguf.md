# UnimeType/Transliteration-3.4-4B-GGUF

## Resumen

UnimeType Transliteration 3.4 · 4B (GGUF) es un modelo de transliteración para teclados virtuales (IME) desarrollado por UnimeType, pensado para escribir en 12 idiomas sin cambiar de teclado a mitad de frase. Se distribuye en formato GGUF con cuantizaciones Q4_K_M y Q8_0, y está afinado a partir de Qwen/Qwen3.5-4B mediante SFT de parámetros completos y entrenamiento consciente de cuantización (QAT) de 6 bits. El modelo convierte secuencias latinas (pinyin, romaji, hinglish, arabizi, greeklish, translit ruso, etc.) en texto nativo, mezclando inglés, código, handles, URL y LaTeX sin romper el contexto.

Su relevancia radica en que logra un 74,0 % de acierto agregado en 12 idiomas (0 de 2.342 variantes dañadas), superando en +22,6 puntos porcentuales al modelo anterior 3.0-4B y en +14,6 puntos porcentuales al 3.0-9B con la mitad de memoria. Con 4.205.751.296 parámetros y ~2,7–3,4 GB en ejecución, está diseñado para inferencia en dispositivo (portátiles, sobremesa y móvil) con baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (4-bit k-quant) y Q8_0 (8-bit); el autor menciona además QAT de 6 bits y versión MLX 6-bit |
| Idiomas soportados | zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it, en (12 idiomas con inglés inline) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 7,2 GB con dos ficheros); existen variantes BF16 Safetensors y MLX 6-bit en otros repositorios del autor |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B en BF16 nativo y se somete a un ajuste supervisado (SFT) de parámetros completos seguido de entrenamiento consciente de cuantización (QAT) de 6 bits. Para la inferencia se apoya en pistas de red de palabras binarias compactas en el cliente, denominadas UMLT v1, con un total de 2,76 MiB para ja/vi/el/hi; estas pistas se combinan con el protocolo de evaluación `unimetype-convert-short-v3` y con segmentación (`seg`/`v4`) en chino y con pistas fonéticas (`phon`/`phonetic`) en ruso y griego. No se indican datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

La evaluación publicada se realizó de forma determinista (temperatura 0, sin tokens de system prompt) sobre Apple M5 Pro con MLX 6-bit, `g=64`, y con solapamiento cero entre entrenamiento y evaluación (`leaks=0`). El conjunto de prueba `product-v2` comprende 1.941 escenarios y 2.342 variantes.

## Capacidades

- Transliteración de latín a escritura nativa en 12 idiomas y 13 modos: pinyin (chino), romaji natural y kana (japonés), hinglish (hindi), arabizi (árabe), translit (ruso), greeklish (griego), vietnamita, español, francés, portugués, alemán e italiano.
- Mezcla sin costuras con inglés inline, código, `@handles`, URL y LaTeX en una misma frase.
- Soporte de modo conversacional y pipeline de generación de texto (`endpoints_compatible`).
- Capacidad multilingüe amplia (13 códigos de idioma en metadatos).
- Diseño específico para IME en dispositivo, con integración en macOS, Windows, iOS y Android.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso; el modelo está especializado en transliteración.

## Casos de uso

- Teclado virtual universal en movilidad: sustituye el cambio de teclado por una capa de transliteración con Q4_K_M (~2,55 GB), adecuada para portátiles y dispositivos con memoria limitada.
- Entrada de texto para escritores multilingües: permite dictar o teclear en pinyin o romaji y obtener caracteres nativos, manteniendo fragmentos de código y URL sin alterarlos.
- Asistentes en aplicaciones de chat: al ser `endpoints_compatible` con pipeline `text-generation`, puede integrarse tras una API compatible con GGUF para preprocesar mensajes del usuario antes del LLM principal.
- Localización de contenido con código embebido: el modelo preserva `@handles`, URL y LaTeX, útil en documentación técnica y foros multilingües.
- Implantación en iOS y Android: el autor distribuye una aplicación nativa (UnimeType) que consume este modelo en dispositivo, con el fin de evitar teclados alternativos y latencia de red.
- Referencia para investigación en IME: los resultados por idioma y la métrica de 0/2.342 variantes dañadas permiten comparar metodologías de transliteración (UMLT, segmentación, pistas fonéticas) en un banco reproducible.
- Despliegue en portátiles de baja RAM con la variante Q4_K_M: alternativa a modelos 9B con menor huella (2,55 GB frente a 5,7–7,3 GB del 3.5-zh-9B) y mejor rendimiento agregado que el 3.0-9B.

## Benchmarks y rendimiento

El autor publica resultados del conjunto `product-v2` (2.342 variantes) evaluados con MLX 6-bit en Apple M5 Pro, comparando 3.0-4B, 3.0-9B y 3.4-4B:

| Idioma | Escenarios | 3.0-4B (MLX) | 3.0-9B (MLX) | 3.4-4B (MLX) | Ganancia vs 3.0-4B | Ganancia vs 3.0-9B |
|---|---:|---:|---:|---:|---:|---:|
| Español | 97 | 79,4 % (77) | 82,5 % (80) | 90,7 % (88) | +11,3 pp | +8,2 pp |
| Francés | 97 | 83,5 % (81) | 89,7 % (87) | 90,7 % (88) | +7,2 pp | +1,0 pp |
| Ruso (+`phonetic`) | 141 | 70,9 % (100) | 73,0 % (103) | 90,1 % (127) | +19,2 pp | +17,1 pp |
| Portugués | 97 | 81,4 % (79) | 85,6 % (83) | 89,7 % (87) | +8,3 pp | +4,1 pp |
| Alemán | 97 | 82,5 % (80) | 88,7 % (86) | 88,7 % (86) | +6,2 pp | 0,0 pp |
| Italiano | 97 | 87,6 % (85) | 84,5 % (82) | 88,7 % (86) | +1,1 pp | +4,2 pp |
| Vietnamita (+`UMLT`) | 141 | 51,1 % (72) | 68,8 % (97) | 85,1 % (120) | +34,0 pp | +16,3 pp |
| Chino (+`seg`/`v4`) | 265 | 67,5 % (179) | 71,7 % (190) | 83,8 % (222) | +16,3 pp | +12,1 pp |
| Griego (+`phon`+`UMLT`) | 114 | 29,8 % (34) | 50,9 % (58) | 72,8 % (83) | +43,0 pp | +21,9 pp |
| Hindi (+`UMLT`) | 265 | 46,0 % (dato truncado en la model card) | no disponible | no disponible | no disponible | no disponible |

Datos agregados aportados por el autor: 74,0 % en 12 idiomas con 0 de 2.342 variantes dañadas; +22,6 pp frente al 3.0-4B y +14,6 pp frente al 3.0-9B. La model card está truncada a partir de la fila de hindi, por lo que no se dispone de las filas restantes ni de las cifras agregadas verificables en el texto disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M ~2,55 GB de fichero (~2,7–3,4 GB en ejecución según el autor); Q8_0 ~4,17 GB.
- GPU recomendadas: no disponible en la información. El autor reporta evaluación en Apple M5 Pro con MLX 6-bit.
- Compatibilidad con GPU de consumo: sí cabe en GPU de consumo, dado el tamaño de los ficheros (Q4_K_M en ~2,55 GB); no se especifica lista de modelos concretos.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (se distribuyen Modelfiles en github.com/UnimeType/transliteration), MLX 6-bit en Apple Silicon y BF16 Safetensors para PyTorch/vLLM.
- Latencia y throughput: no disponibles para el 3.4-4B. El autor indica 197 ms P50 para el modelo hermano 3.5-zh-4B, no para este.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas / modos | Rendimiento 12 idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---:|---|---|
| **UnimeType Transliteration 3.4-4B (GGUF)** | 4,2 B | 12 idiomas, 13 modos | 74,0 % (0/2.342 dañados) | Apache 2.0 | GGUF Q4_K_M/Q8_0, MLX 6-bit, BF16; repo público |
| UnimeType Transliteration 3.0-4B | 4 B (según nombre) | 12 idiomas | 74,0 − 22,6 pp ≈ 51,4 % | No disponible | GGUF, MLX, BF16 |
| UnimeType Transliteration 3.0-9B | 9 B (según nombre) | 12 idiomas | 74,0 − 14,6 pp ≈ 59,4 % | No disponible | GGUF, MLX, BF16 |
| UnimeType Transliteration 3.5-zh-4B | ~4 B | Especialista zh+en | 85,0 % (stress60), P50 197 ms | No disponible | GGUF, MLX, BF16 |

Los porcentajes de los modelos 3.0 se derivan de las ganancias publicadas en la model card; no se ofrecen directamente como cifras absolutas.

## Limitaciones y advertencias

- Los benchmarks publicados corresponden a MLX 6-bit en Apple M5 Pro con pistas UMLT y protocolo de evaluación del autor; no hay validación independiente para las cuantizaciones Q4_K_M y Q8_0 de este repositorio.
- La model card está truncada (fila de hindi y resto de idiomas), de modo que el dato agregado de 74,0 % no puede comprobarse por completo en el texto disponible.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo de transliteración, el riesgo se centra en selección incorrecta de caracteres o palabras.
- No se indica la longitud de contexto soportada; el uso previsto es de frases y fragmentos, no de documentos largos.
- Licencia Apache 2.0 declarada en metadatos del Hub y en la model card; se recomienda verificar la procedencia del modelo base Qwen/Qwen3.5-4B y de las pistas UMLT distribuidas por el autor antes de uso comercial.
- Los modelos 3.5-zh (4B y 9B) están orientados a chino+inglés; para ese par de idiomas el 3.4-4B no es la opción recomendada por el propio autor.
- El uso está optimizado para aplicaciones de teclado (IME); usarlo como LLM conversacional general no está respaldado por los datos publicados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/UnimeType/Transliteration-3.4-4B-GGUF
- Versión MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-3.4-4B
- Versión BF16 Safetensors: https://huggingface.co/UnimeType/Transliteration-3.4-4B-Safetensors
- Especialista zh 4B: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B
- Especialista zh 9B: https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B
- Playground: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Repositorio de runtime y Modelfiles para Ollama: https://github.com/UnimeType/transliteration
- Descarga de la aplicación: https://unimetype.com/download
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
