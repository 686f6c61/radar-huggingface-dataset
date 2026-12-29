# UnimeType/Transliteration-3.4-4B-GGUF

## Resumen
UnimeType Transliteration 3.4 4B GGUF es un modelo especializado en transliteracion para teclados (IME) desarrollado por UnimeType, orientado a la conversion en el dispositivo de texto romanizado a escritura nativa en 12 idiomas y 13 modos (pinyin chino, romaji japones natural y kana, hinglish, arabizi, translit ruso, greeklish, vietnamita, espanol, frances, portugues, aleman e italiano), mezclados con ingles, codigo, identificadores y URLs.

Deriva del modelo base Qwen/Qwen3.5-4B (4.205 millones de parametros) mediante ajuste fino supervisado de parametros completos y entrenamiento consciente de cuantizacion (QAT) de 6 bits, y se distribuye en formato GGUF con las cuantizaciones Q4_K_M y Q8_0 para su ejecucion local mediante llama.cpp, Ollama o LM Studio.

Su relevancia reside en que unifica el cambio de teclado entre aplicaciones y a mitad de frase: el autor reporta un 74,0% en su benchmark interno de 12 idiomas (1.941 escenarios y 2.342 variantes) con cero variantes danadas, lo que supone +22,6 puntos frente a la version 3.0-4B y +14,6 puntos frente a la 3.0-9B, con aproximadamente la mitad de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B (no se detalla la arquitectura interna en la informacion disponible) |
| Parametros totales | 4.205.751.296 (~4,2 mil millones) |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits k-quant, 2,55 GB) y Q8_0 (8 bits, 4,17 GB); el entrenamiento uso QAT de 6 bits y se ofrecen variantes MLX 6-bit y BF16 Safetensors de forma separada |
| Idiomas soportados | Zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it, en (12 idiomas y 13 modos de transliteracion) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repositorio); MLX 6-bit y BF16 safetensors en repositorios hermanos |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B en precision BF16 y se entrena con ajuste fino supervisado de parametros completos (SFT full-parameter) seguido de entrenamiento consciente de cuantizacion (QAT) a 6 bits. El objetivo de la tarea es la transliteracion de pulsaciones de teclado romano a escritura nativa, con soporte de regimen mixto junto a ingles inline, codigo, menciones `@handles`, URLs y LaTeX.

En inferencia, el autor describe un protocolo `unimetype-convert-short-v3` que se apoya en rejillas de palabras binarias compactas `UMLT` v1 en el cliente (2,76 MiB en total para ja/vi/el/hi). Los modos cubiertos incluyen pinyin chino, romaji japones natural y kana, hinglish, arabizi, translit ruso, greeklish y vietnamita, ademas de espanol, frances, portugues, aleman e italiano. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

## Capacidades
- Transliteracion multi-idioma en el dispositivo con 13 modos: pinyin, romaji (natural y kana), hinglish, arabizi, translit ruso, greeklish, vietnamita y latines europeos.
- Generacion de texto conversacional (etiqueta `conversational` en los metadatos y pipeline `text-generation`).
- Procesamiento de texto mixto con ingles inline, codigo, `@handles`, URLs y LaTeX sin cambiar de modo.
- Soporte de funcionamiento on-device mediante GGUF en llama.cpp, Ollama y LM Studio, y mediante MLX en Apple Silicon.
- Compatibilidad con endpoints conversacionales (etiqueta `endpoints_compatible`).
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento o etiquetas think: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso
- Escritura multilingue en sistemas de entrada (IME) de escritorio y movil: conversion de pulsaciones romanas a caracteres nativos en pinyin, romaji, hinglish, arabizi o greeklish con un unico teclado, sin alternar entre aplicaciones ni a mitad de frase. El repositorio incluye Modelfiles de Ollama y herramientas de ejecucion local.
- Autocompletado y sugerencia de texto en editores: el modelo puede proponer la escritura nativa de una palabra romanizada en tiempo real, manteniendo el contexto mixto con codigo e identificadores, lo que es adecuado para editores de Markdown, IDE y chats.
- Normalizacion de entrada de usuario en back ends de chat: antes de alimentar a un modelo mayor, se translitera la consulta romanizada a la escritura del idioma de destino, reduciendo la necesidad de heurísticas por idioma.
- Procesamiento de mensajes de redes sociales y formularios: manejo de texto con arabizi, greeklish o hinglish mezclado con menciones y URLs, preservando esos elementos sin modificarlos.
- Traduccion asistida por teclado: generacion de candidatos nativos a partir de texto romanizado para revision humana en interfaces de traduccion o correccion.
- Prototipado y evaluacion en navegador: el espacio de Hugging Face del autor permite probar el comportamiento de transliteracion sin instalacion local; la variante 3.0-0.8B cubre entornos WASM del propio ecosistema.
- Integracion en pipelines offline o de bajo consumo: las cuantizaciones Q4_K_M y Q8_0 permiten ejecutar la transliteracion en portatiles y equipos sin GPU dedicada, manteniendo el texto dentro del dispositivo.

## Benchmarks y rendimiento
El autor publica una evaluacion determinista (`temperature = 0`, 0 tokens de prompt de sistema, protocolo `unimetype-convert-short-v3` con rejillas `UMLT` v1 en cliente) sobre 1.941 escenarios y 2.342 variantes en Apple M5 Pro con MLX 6-bit (`g=64`) y sin solapamiento entre entrenamiento y evaluacion (`leaks=0`). Los resultados comparan con las versiones 3.0-4B y 3.0-9B del mismo autor:

| Idioma | Escenarios | 3.0-4B (MLX) | 3.0-9B (MLX) | 3.4-4B (MLX) | Ganancia vs 3.0-4B | Ganancia vs 3.0-9B |
|---|---:|---:|---:|---:|---:|---:|
| Espanol | 97 | 79,4% (77) | 82,5% (80) | 90,7% (88) | +11,3 pp | +8,2 pp |
| Frances | 97 | 83,5% (81) | 89,7% (87) | 90,7% (88) | +7,2 pp | +1,0 pp |
| Ruso (+`phonetic`) | 141 | 70,9% (100) | 73,0% (103) | 90,1% (127) | +19,2 pp | +17,1 pp |
| Portugues | 97 | 81,4% (79) | 85,6% (83) | 89,7% (87) | +8,3 pp | +4,1 pp |
| Aleman | 97 | 82,5% (80) | 88,7% (86) | 88,7% (86) | +6,2 pp | 0,0 pp |
| Italiano | 97 | 87,6% (85) | 84,5% (82) | 88,7% (86) | +1,1 pp | +4,2 pp |
| Vietnamita (+`UMLT`) | 141 | 51,1% (72) | 68,8% (97) | 85,1% (120) | +34,0 pp | +16,3 pp |
| Chino (+`seg`/`v4`) | 265 | 67,5% (179) | 71,7% (190) | 83,8% (222) | +16,3 pp | +12,1 pp |
| Griego (+`phon`+`UMLT`) | 114 | 29,8% (34) | 50,9% (58) | 72,8% (83) | +43,0 pp | +21,9 pp |
| Hindi (+`UMLT`) | 265 | 46,0% | No disponible | No disponible | No disponible | No disponible |

La media agregada reportada por el autor es del 74,0% en los 12 idiomas, con 0 de 2.342 variantes danadas. La tabla de benchmark en la informacion proporcionada esta truncada tras el hindi, por lo que faltan los resultados de japones, arabe y la agregacion completa. No hay resultados de MMLU, HumanEval ni GSM8K, ya que el modelo esta orientado a transliteracion y no a tareas generales de razonamiento o codigo.

## Requisitos de hardware
- VRAM o memoria unificada para inferencia: aproximadamente 2,55 GB con Q4_K_M y 4,17 GB con Q8_0 (tamanos de fichero GGUF); el autor indica un rango de ~2,7 a 3,4 GB para la variante universal 3.4-4B en su lineup.
- GPUs recomendadas: el fabricante evalua sobre Apple M5 Pro con MLX 6-bit; no se publican recomendaciones especificas de GPU NVIDIA o AMD. Por tamanos, el modelo cabe en cualquier GPU consumer con 4 GB o mas de VRAM en Q4_K_M, y con 6 GB o mas en Q8_0 (por ejemplo, RTX 3050 6 GB, RTX 4060, RTX 4090, A100 o H100, aunque en estas ultimas no se aprovecha la capacidad masiva).
- Cabe en GPU consumer: si, y tambien en portatiles sin GPU dedicada gracias a la ejecucion en CPU mediante llama.cpp u Ollama; el autor incluye en su lineup una variante 3.0-0.8B (~0,5-0,7 GB) para RAM muy baja.
- Opciones de despliegue: llama.cpp, Ollama (con Modelfiles del repositorio github.com/UnimeType/transliteration), LM Studio, MLX en Apple Silicon, y BF16 Safetensors en PyTorch o vLLM en el repositorio hermano.
- Latencia y throughput: no disponible para esta variante GGUF. El autor reporta 197 ms de latencia P50 en el especialista hermano 3.5-zh-4B, no en este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark 12 idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 3.4-4B (este, GGUF) | ~4,2 B | No disponible | 74,0% (0/2.342 danadas) | Apache 2.0 | Hugging Face (GGUF Q4_K_M y Q8_0) |
| UnimeType Transliteration 3.0-9B | ~9 B (estimado) | No disponible | 59,4% implicito (+14,6 pp por debajo de 3.4-4B) | Apache 2.0 | Hugging Face (MLX, Safetensors, GGUF) |
| UnimeType Transliteration 3.0-4B | ~4 B | No disponible | 51,4% implicito (+22,6 pp por debajo de 3.4-4B) | Apache 2.0 | Hugging Face (MLX, Safetensors, GGUF) |
| UnimeType Transliteration 3.5-zh-4B | ~4 B | No disponible | Especialista chino-ingles: 85,0% en stress60 (no comparable en 12 idiomas) | Apache 2.0 | Hugging Face (MLX, Safetensors, GGUF) |

Las cifras de 3.0-9B y 3.0-4B se derivan de las ganancias declaradas por el autor sobre el 74,0% de 3.4-4B. No se dispone de comparativas frente a modelos de transliteracion de otros fabricantes.

## Limitaciones y advertencias
- Evaluacion propia del autor: los benchmarks proceden del fabricante, con su protocolo `unimetype-convert-short-v3` y rejillas `UMLT` v1 en cliente; los resultados de otras configuraciones de inferencia (sin rejillas, por ejemplo) pueden diferir.
- Rendimiento desigual por idioma: el griego (72,8%) y el hindi (46,0% en la version 3.0-4B, sin dato publicado para 3.4-4B) son los puntos mas debiles; en hindi no se dispone de medicion de esta version.
- Dependencia de componentes auxiliares: varios modos (vietnamita, griego, hindi, japones) usan rejillas `UMLT` v1 especificas; sin el cliente adecuado, la precision puede reducirse.
- Alucinacion: no se publican tasas de alucinacion; al ser un modelo generativo de 4B, la salida en contextos ambiguos o fuera de los modos entrenados puede no ser fiable.
- Longitud de contexto no documentada: no hay dato publicado, por lo que no se recomienda su uso en tareas que requieran ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo deriva de Qwen/Qwen3.5-4B, cuyos terminos deben verificarse en el repositorio base.
- Idiomas fuera de la lista de 12 no estan cubiertos ni evaluados.
- El repositorio tiene 0 descargas y 0 likes en los metadatos proporcionados; el ecosistema es reciente y no hay evidencia independiente de calidad en produccion.

## Enlaces
- Repositorio GGUF (este modelo): https://huggingface.co/UnimeType/Transliteration-3.4-4B-GGUF
- Repositorio MLX 6-bit de 3.4-4B: https://huggingface.co/UnimeType/Transliteration-3.4-4B
- Repositorio BF16 Safetensors de 3.4-4B: https://huggingface.co/UnimeType/Transliteration-3.4-4B-Safetensors
- Especialista chino-ingles 3.5-zh-4B: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B
- Especialista chino-ingles 3.5-zh-9B: https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B
- Variante ligera 3.0-2B: https://huggingface.co/UnimeType/Transliteration-3.0-2B
- Variante micro 3.0-0.8B: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B
- Playground en navegador: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Toolkit de ejecucion local y Modelfiles de Ollama: https://github.com/UnimeType/transliteration
- Descarga de la aplicacion UnimeType: https://unimetype.com/download
