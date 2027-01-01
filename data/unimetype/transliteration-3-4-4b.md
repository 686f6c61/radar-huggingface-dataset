# UnimeType/Transliteration-3.4-4B

## Resumen

UnimeType Transliteration 3.4 · 4B es un modelo especializado en transliteración para teclados virtuales (IME, *input method editor*) desarrollado por UnimeType. Parte del modelo base Qwen/Qwen3.5-4B y se entrena con SFT de parámetros completos más cuantización consciente de cuantización (QAT) a 6 bits, con el objetivo de convertir texto romanizado (pinyin, romaji, hinglish, arabizi, greeklish y transliteraciones de ruso, vietnamita y lenguas europeas) a su escritura nativa sin cambiar de teclado ni de aplicación.

El modelo cubre 12 idiomas y 13 modos de forma simultánea (chino, japonés, hindi, árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano), admitiendo mezcla en línea con inglés, código, menciones a usuarios, URLs y LaTeX. Su relevancia radica en que la versión 3.4-4B alcanza un 74,0 % de acierto agregado en la batería de 12 idiomas (1.941 escenarios / 2.342 variantes), superando al anterior 3.0-4B en +22,6 puntos porcentuales y al 3.0-9B en +14,6 puntos con aproximadamente la mitad de memoria.

El modelo se distribuye en formato MLX 6-bit con cuantización afín y tamaño de grupo 64, orientado a ejecución local en Apple Silicon, con repositorios hermanos en BF16 (safetensors) y GGUF (Q4_K_M y Q8_0). La longitud de contexto no se especifica en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-4B (detalle arquitectónico exacto no disponible) |
| Parametros totales | 4B (según denominación del modelo; recuento no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6-bit afín con tamaño de grupo 64 (MLX); versiones BF16 y GGUF Q4_K_M y Q8_0 en repositorios hermanos |
| Idiomas soportados | zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it, en (12 idiomas, 13 modos) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX 6-bit (safetensors); BF16 safetensors y GGUF en repositorios derivados |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-4B, con ajuste supervisado (SFT) de parámetros completos seguido de cuantización consciente de cuantización (QAT) a 6 bits con cuantización afín y tamaño de grupo 64. No se especifica en la documentación disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación principal descrita por el autor es la integración del modelo con rejillas binarias compactas de palabras del protocolo cliente `UMLT` v1 (2,76 MiB en total para ja/vi/el/hi), que actúan como sugerencias de decodificación en lado cliente. La evaluación se realizó de forma determinista con temperatura 0, sin tokens de sistema y con el protocolo `unimetype-convert-short-v3` sobre Apple M5 Pro con MLX 6-bit, con solapamiento cero entre entrenamiento y evaluación.

## Capacidades

- Transliteración de texto romanizado a escritura nativa en 12 idiomas: pinyin a chino, romaji a japonés (modos Natural y Kana), hinglish a hindi, arabizi a árabe, transliteración rusa, greeklish a griego, vietnamita y lenguas europeas (español, francés, portugués, alemán, italiano).
- Mezcla en línea sin fricción con inglés, código, menciones a usuarios, URLs y LaTeX en un mismo texto.
- Soporte de modo conversacional (etiqueta `conversational` en los metadatos del pipeline `text-generation`).
- Integración con rejillas binarias de palabras en cliente mediante el protocolo `UMLT` v1.
- Ejecución en local mediante la librería MLX y versión para modelos GGUF / vLLM / llama.cpp / Ollama según el autor.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Teclado universal en escritorio y móvil: el modelo actúa como motor IME que convierte texto romanizado en escritura nativa sin cambiar de teclado entre aplicaciones, gracias a sus 12 idiomas y 13 modos.
- Entrada mixta en chats multi-idioma: permite escribir en pinyin, romaji o hinglish mientras se incluyen referencias a usuarios, URLs o fragmentos de código sin romper la transliteración, pues el entrenamiento cubre mezcla en línea.
- Asistentes de escritura multilingües en local: en portátiles con Apple Silicon o sistemas con GGUF, el modelo genera la escritura nativa a partir de entrada romanizada con baja latencia, al no requerir conexión a la nube.
- Navegador y dispositivos con poca RAM: la variante 3.0-2B o 3.0-0.8B (mencionadas en la model card) permite ejecuciones en WASM en el navegador o en portátiles de gama baja, mientras que el modelo 4B sirve de referencia de calidad.
- Investigación y evaluación comparativa: el protocolo `unimetype-convert-short-v3` y los escenarios `product-v2` documentados permiten reproducir la evaluación determinista del autor con temperatura 0 y sin tokens de sistema.
- Traducción de tomas de contacto o formularios: convierte datos romanizados de clientes a escritura nativa en flujos de ingestión de textos multilingües.

## Benchmarks y rendimiento

Resultados publicados por el autor en la evaluación 12-lenguaje (`product-v2`, 1.941 escenarios / 2.342 variantes), determinista,党的领导 leído con temperatura 0, Apple M5 Pro, MLX 6-bit (`g=64`), con solapamiento cero entre entrenamiento y evaluación:

| Idioma | Escenarios | 3.0-4B (MLX) | 3.0-9B (MLX) | 3.4-4B (MLX, esta versión) | Ganancia vs 3.0-4B | Ganancia vs 3.0-9B |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Español | 97 | 79,4 % (77) | 82,5 % (80) | 90,7 % (88) | +11,3 pp | +8,2 pp |
| Francés | 97 | 83,5 % (81) | 89,7 % (87) | 90,7 % (88) | +7,2 pp | +1,0 pp |
| Ruso (+`phonetic`) | 141 | 70,9 % (100) | 73,0 % (103) | 90,1 % (127) | +19,2 pp | +17,1 pp |
| Portugués | 97 | 81,4 % (79) | 85,6 % (83) | 89,7 % (87) | +8,3 pp | +4,1 pp |
| Alemán | 97 | 82,5 % (80) | 88,7 % (86) | 88,7 % (86) | +6,2 pp | 0,0 pp |
| Italiano | 97 | 87,6 % (85) | 84,5 % (82) | 88,7 % (86) | +1,1 pp | +4,2 pp |
| Vietnamita (+`UMLT`) | 141 | 51,1 % (72) | 68,8 % (97) | 85,1 % (120) | +34,0 pp | +16,3 pp |
| Chino (+`seg`/`v4`) | 265 | 67,5 % (179) | 71,7 % (190) | 83,8 % (222) | +16,3 pp | +12,1 pp |
| Griego (+`phon`+`UMLT`) | 114 | 29,8 % (34) | 50,9 % (58) | 72,8 % (83) | +43,0 pp | +21,9 pp |
| Hindi (+`UMLT`) | 265 | 46,0 % (122) | 59,6 % (158) | 70,6 % (187) | +24,6 pp | +11,0 pp |
| Japonés (+`kana`+`UMLT`) | 265 | 18,5 % (49) | 29,8 % (79) | 65,3 % (173) | +46,8 pp | +35,5 pp |
| Árabe (+`phon`) | 265 | 15,1 % (40) | 18,9 % (50) | 33,6 % (89) | +18,5 pp | +14,7 pp |
| **Total 12 idiomas** | **1.941** | **51,4 % (998)** | **59,4 % (1.153)** | **74,0 % (1.436)** | **+22,6 pp** | **+14,6 pp** |

La model card también menciona que el modelo alcanza 0 / 2.342 variantes dañadas, es decir, ninguna salida corrupta en la batería de evaluación. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La evaluación es específica del protocolo `unimetype-convert-short-v3` con sugerencias de rejilla UMLT en cliente, por lo que no es directamente comparable con benchmarks generales de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: el tamaño del repositorio es 3,4 GB, por lo que se necesita al menos ese espacio en memoria (MLX 6-bit). En BF16, la variante safetensors ocupa aproximadamente 8 GB.
- GPU recomendadas: Apple Silicon (M5 Pro, M4, M3, M2, M1) para MLX; GPU NVIDIA con soporte vLLM o llama.cpp para safetensors/GGUF (A100, H100, RTX 4090, RTX 3090 documentación no disponible).
- Cabida en GPU de consumo: sí, en modelos consumer con al menos ~4 GB dedicados o memoria unificada; también en portátiles con RAM baja usando la variante 3.0-2B o 3.0-0.8B descritas en la model card.
- Opciones de despliegue: MLX (Apple Silicon), vLLM / PyTorch con BF16 safetensors, llama.cpp / LM Studio / Ollama con GGUF Q4_K_M y Q8_0, y el toolkit local del autor (`github.com/UnimeType/transliteration`).
- Latencia y throughput: el autor reporta 197 ms P50 para la variante `3.5-zh-4B` sobre Apple M5 Pro; no se publica latencia específica del modelo `3.4-4B`. Se desconocen valores de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Evaluación 12-lang | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 3.4-4B | 4B | No disponible | 74,0 % | Apache-2.0 | MLX 6-bit, BF16, GGUF |
| UnimeType Transliteration 3.0-9B | 9B | No disponible | 59,4 % | Apache-2.0 | MLX 6-bit, BF16, GGUF |
| UnimeType Transliteration 3.5-zh-4B (especialista zh+en) | 4B | No disponible | No mide 12-lang, 85,0 % en blind stress60 | Apache-2.0 | MLX 6-bit, BF16, GGUF |
| UnimeType Transliteration 3.0-2B | 2B | No disponible | No disponible | Apache-2.0 | MLX 6-bit, BF16, GGUF |

No se han encontrado modelos comparables de otros fabricantes en la información disponible. El 3.4-4B ofrece el mejor rendimiento agregado de la gama de 12 idiomas descrita, incluyendo al 3.0-9B; el especialista 3.5-zh-4B se posiciona para máxima precisión en chino + inglés.

## Limitaciones y advertencias

- El modelo está especializado en transliteración IME, no en razonamiento o generación general, por lo que no debe usarse como LLM de propósito general.
- La evaluación `74,0 %` se realizó con sugerencias de rejilla UMLT en cliente y protocolo específico; sin ese contexto, el rendimiento puede degradarse.
- Árabe (33,6 %) y japonés (65,3 %) presentan aciertos notablemente inferiores a idiomas europeos, por lo que la precisión en producción variará por idioma.
- No se han publicado datos de contexto máximo, sesgos, toxicidad ni robustez fuera del equipo del autor.
- Riesgo de alucinación en salidas fuera de distribución: no hay evidencia publicada de comportamientos erráticos en otros dominios.
- Licencia Apache-2.0 permite uso comercial, pero las condiciones de redistribución de los pesos base y los datos del cliente UMLT deben revisarse con el autor.
- Las variantes MLX están atadas a Apple Silicon; para Linux/Windows hay que usar BF16 o GGUF.
- El autor no indica si el entrenamiento incluyó datos con derechos o límites regionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-3.4-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio BF16 Safetensors: https://huggingface.co/UnimeType/Transliteration-3.4-4B-Safetensors
- Repositorio GGUF: https://huggingface.co/UnimeType/Transliteration-3.4-4B-GGUF
- Especialistas chino + inglés 4B: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B
- Especialistas chino + inglés 9B: https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B
- Versión 3.0-2B: https://huggingface.co/UnimeType/Transliteration-3.0-2B
- Versión 3.0-0.8B: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B
- Playground: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Toolkit local y modelfiles de Ollama: https://github.com/UnimeType/transliteration
- Descarga de la aplicación UnimeType: https://unimetype.com/download
