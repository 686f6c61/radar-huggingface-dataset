# umarrasydan/meannit-4b

## Resumen

Meannit 4B es un modelo de lenguaje de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) obtenido por ajuste fino supervisado del modelo base Qwen/Qwen3.5-4B de Alibaba Cloud. Lo desarrolla umarrasydan para Meannit, una aplicación de grabación y resumen de reuniones para macOS. El modelo está especializado en tres tareas concretas: pulido de transcripciones de reuniones, generación de resúmenes estructurados en JSON y redacción de guiones de briefing hablado, además del pulido de texto dictado, todo ello en modo offline sobre la GPU del Mac mediante llama.cpp.

La relevancia del modelo reside en su enfoque de despliegue en el dispositivo: se distribuye únicamente como GGUF en cuantización Q8_0 (4.482.403.200 bytes, 426 tensores, 32 bloques, solo texto) y está diseñado para ejecutarse con una ventana de contexto de 65.536 tokens, Flash Attention y caché KV cuantizada en Q8_0, con un consumo medido de 6,34 GB de RAM residente activa sobre una transcripción real de 33.790 tokens en Apple Silicon. Es, por tanto, una alternativa local y de baja memoria a los modelos frontera en la nube para tareas de actas y notas de voz.

El ajuste se realizó con LoRA sobre 1.856 ejemplos verificados de pesos abiertos, con mezcla multilingüe (inglés, malayo y manglish, indonesio y chino) y sin solapamiento con los conjuntos de evaluación reservados. La licencia es propia (Meannit Model License 1.0), con uso personal y comercial gratuito pero con obligación de atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-4B); detalles internos de la arquitectura base no disponibles en la informacion proporcionada |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 mil millones) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 65.536 tokens (configuracion de ejecucion en Meannit) |
| Tipos de cuantizacion | Q8_0 (unica cuantizacion publicada en el repositorio) |
| Idiomas soportados | Entrenado con datos en ingles (1.352 ejemplos), malayo y manglish (234), indonesio (172) y chino (98); lista oficial de idiomas no disponible |
| Licencia | Meannit Model License, Version 1.0 (license_name: meannit-model-license-1.0) |
| Formato de pesos | GGUF (meannit-4b-v2-q8_0.gguf y meannit-4b-v1-q8_0.gguf); el adaptador LoRA se fusiono en safetensors bfloat16 antes de la conversion |
| Modelo base | Qwen/Qwen3.5-4B (Alibaba Cloud, Apache License 2.0) |
| Tamano del repositorio | 9,0 GB |
| Libreria | gguf |
| Descargas | 587 |
| Fecha de creacion | 2026-11-22 |
| Ultima actualizacion | 2026-12-09 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de aproximadamente 4,2 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado con LoRA de rango 64 y alpha 128, tasa de aprendizaje 1,2e-4, 0,86 épocas (paso 200) y un peso de pérdida de diferencias de pulido de 2,2, todo en bfloat16 puro. El conjunto de entrenamiento consta de 1.856 ejemplos verificados de pesos abiertos: 1.352 en inglés, 234 en malayo y manglish, 172 en indonesio y 98 en chino; por tarea, 858 ejemplos de resúmenes con razonamiento, 79 de resúmenes directos y 919 de pulido de transcripciones. No hay solapamiento con las suites de evaluación reservadas.

Tras el entrenamiento, el adaptador LoRA se fusionó en safetensors bfloat16 y se convirtió directamente a GGUF Q8_0 con llama.cpp (commit d81235049384534c167caea52b85a694f6103d14). La innovación técnica principal no está en la arquitectura sino en el pipeline de inferencia: Meannit emplea una gramática GBNF dispersa que bloquea los turnos de 40 o más caracteres y permite descartar turnos de relleno cortos, junto con dos modos de resumen (Medium, con un presupuesto de razonamiento de 1.024 tokens mediante etiquetas think, y Off, con salida JSON directa). El pulido de transcripciones se ejecuta sin razonamiento en fragmentos de 1.200 tokens con dos líneas previas de contexto de solo lectura.

## Capacidades

- Generación de resúmenes de reuniones en JSON estructurado, tanto en modo directo como con razonamiento previo (etiquetas think con presupuesto configurable).
- Pulido de transcripciones de voz: corrección de puntuación, muletillas y formato, con control de gramática GBNF para preservar turnos largos.
- Generación de guiones de briefing hablado a partir de transcripciones.
- Pulido de texto dictado en local.
- Soporte multilingüe limitado a los idiomas del entrenamiento: inglés, malayo, manglish, indonesio y chino.
- Ejecución offline en el dispositivo mediante llama.cpp, sin dependencia de servicios en la nube.
- Manejo de transcripciones largas: ventana de 65.536 tokens y procesamiento por fragmentos en el caso del pulido.
- Salida estructurada fiable gracias a la gramática GBNF y al parser propio de Meannit.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Actas automáticas de reuniones en macOS: la aplicación graba, transcribe y pasa la transcripción al modelo, que genera un resumen JSON estructurado con 65.536 tokens de contexto, suficiente para reuniones de hasta 41.409 tokens verificadas en las pruebas de calidad.
- Pulido de transcripciones en tiempo real o diferido: el modelo corrige puntuación y elimina muletillas en fragmentos de 1.200 tokens con dos líneas de contexto previo, lo que permite procesar reuniones largas de forma incremental con una tasa de error de palabra media de 0,0589 en el conjunto de evaluación de pulido.
- Notas de voz y dictado: pulido de texto dictado offline en el propio Mac, sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Briefings hablados: generación de guiones de resumen para lectura o síntesis de voz a partir de la transcripción de una reunión, útil para preparar el día o resumir una sesión anterior.
- Despliegue en portátiles de 8 GB o más de memoria unificada: con 6,34 GB de RAM residente activa sobre una transcripción real de 33.790 tokens, el modelo cabe en equipos Apple Silicon de gama de entrada, lo que permite integrarlo en aplicaciones de escritorio sin GPU dedicada.
- Procesamiento por lotes de reuniones archivadas: al ser offline y con velocidad de 4.131 tok/s de prefill y 115,9 tok/s de decodificación en un Apple M5 Ultra, puede reprocesar lotes de transcripciones históricas para generar resúmenes o pulir textos de forma masiva.
- Integración en productos de terceros: la licencia permite uso comercial en aplicaciones y servicios siempre que se atribuya a Meannit, por lo que sirve como motor local de resumen para herramientas de productividad.

## Benchmarks y rendimiento

Resultados publicados por el autor para la versión v2 en Q8_0, evaluados con el pipeline real de Rust, gramática GBNF y parser de Meannit:

| Metrica | Resultado |
|---|---|
| Suite estructural (225 comprobaciones) | 225/225 (100 %), 223 al primer intento |
| Resúmenes rápidos estructurales (75 reuniones) | 75/75 analizados, 0 defectos |
| Resúmenes con razonamiento (b=1024, 75 reuniones) | 75/75 al primer intento, 4 avisos de formato de marca temporal, 0 otros defectos |
| Pulido GBNF estructural (75 casos) | 0/75 rechazos, 0 segmentos retenidos, WER medio 0,0173 |
| Resumen de calidad (b=1024, 28 reuniones completas) | 28/28 al primer intento, 5 avisos de marca temporal, 0 etiquetas desnudas, 0 idioma incorrecto |
| Pulido GBNF de calidad (12 transcripciones, 40 fragmentos) | 0/40 rechazos (12/12 sin rechazos), 0 segmentos retenidos, WER medio 0,0589 |
| Tasa de edición en transcripción limpia (qp_12) | 0,0 % |
| RAM activa a 65.536 de contexto (KV Q8_0, transcripción real de 33.790 tokens) | 6,34 GB (5,9 GiB) |
| Velocidad en Apple M5 Ultra (transcripción real de 33.790 tokens) | 4.131 tok/s de prefill, 115,9 tok/s de decodificación |

Comparación ciega por pares frente a modelos frontera en la nube, con dos jueces independientes y atribución eliminada:

| Enfrentamiento | Tarea | Juez | Victorias | Empates | Derrotas | Victoria o empate |
|---|---|---|---:|---:|---:|---:|
| Meannit 4B v2 (b=1024) vs Claude Opus 5.5 medium | Resumen, 28 reuniones | GPT-6.2 Sol high | 3 | 2 | 23 | 17,9 % |
| Meannit 4B v2 (b=1024) vs Claude Opus 5.5 medium | Resumen, 28 reuniones | Gemini 4 Neon high | 0 | 2 | 26 | 7,1 % |
| Meannit 4B v2 (GBNF dispersa) vs Claude Opus 5.5 low | Pulido, 12 transcripciones | GPT-6.2 Sol high | 3 | 1 | 8 | 33,3 % |
| Meannit 4B v2 (GBNF dispersa) vs Claude Opus 5.5 low | Pulido, 12 transcripciones | Gemini 4 Neon high | 1 | 2 | 9 | 25,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 6,34 GB de RAM residente activa con contexto de 65.536 tokens y caché KV en Q8_0, medida sobre una transcripción real de 33.790 tokens en Apple Silicon. El archivo GGUF Q8_0 ocupa 4.482.403.200 bytes, por lo que el peso de los parámetros ronda los 4,5 GB.
- Memoria mínima recomendada: Macs con 8 GB o más de memoria unificada, según el autor.
- GPU recomendadas: Apple Silicon (medido en Apple M5 Ultra); no se documentan requisitos para GPU NVIDIA o AMD en la información disponible.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de gama de entrada; no hay datos sobre GPUs de consumo discretas (RTX 4090, etc.).
- Opciones de despliegue: llama.cpp (API C) con Flash Attention y caché KV Q8_0; el repositorio está etiquetado como compatible con endpoints. No se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: 4.131 tok/s de prefill y 115,9 tok/s de decodificación en Apple M5 Ultra con una transcripción real de 33.790 tokens. Límite de salida configurado en 8.192 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| Meannit 4B v2 | 4,2 mil millones | 65.536 tokens | GGUF Q8_0 | Meannit Model License 1.0 (atribucion) | Resumen de reuniones y pulido de transcripciones en local |
| Qwen/Qwen3.5-4B (modelo base) | 4,2 mil millones | No disponible en la informacion proporcionada | Pesos originales del autor | Apache 2.0 | Modelo generalista multilingue |
| Claude Opus 5.5 medium/low | No disponible | No disponible | API en la nube | Propietaria | Modelo frontera en la nube, usado como referencia de calidad |

En la comparación ciega por pares, Meannit 4B v2 obtiene entre un 7,1 % y un 17,9 % de victorias o empates frente a Claude Opus 5.5 medium en resumen de 28 reuniones, y entre un 25,0 % y un 33,3 % frente a Claude Opus 5.5 low en pulido de 12 transcripciones, según el juez. No se dispone de comparaciones con otros modelos locales del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- En transcripciones largas con múltiples hablantes, la atribución de roles y el formato de las marcas temporales son más débiles que en modelos locales o en la nube de mayor tamaño; se documentan avisos de formato de marca temporal en las suites de evaluación.
- El modelo está diseñado como una capa rápida y de baja memoria para Macs de 8 GB o más, no como sustituto de modelos frontera en la nube para audiencias densas con muchos hablantes.
- Las métricas de memoria se midieron en un Apple M5 Ultra; la verificación en un MacBook físico de 16 GB durante una videollamada activa es un proceso separado no incluido en esas cifras.
- Riesgo de alucinación: no cuantificado en la información disponible; el uso de salida JSON estructurada y gramática GBNF reduce el riesgo de formato, no el de contenido.
- Idiomas: el entrenamiento cubre inglés, malayo, manglish, indonesio y chino; no se garantiza un comportamiento correcto fuera de esos idiomas.
- Licencia: el uso personal y comercial es gratuito, pero integrar el modelo en una aplicación, producto o servicio, o distribuir un modelo derivado, exige atribución clara a Meannit con enlaces a meannit.com y al repositorio.
- Solo se publica la cuantización Q8_0; no hay versiones Q4 o Q5 para equipos con menos memoria.
- No se documentan capacidades de tool calling, agentes ni visión, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/umarrasydan/meannit-4b
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Sitio de Meannit: https://meannit.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia del modelo: LICENSE (incluida en el repositorio)
- Aviso de atribución: NOTICE (incluido en el repositorio)
- Licencia del modelo base: LICENSE-qwen3.5.txt (incluida en el repositorio)
