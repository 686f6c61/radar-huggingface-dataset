# umarrasydan/meannit-4b

## Resumen

Meannit 4B es un modelo de lenguaje de 4.205.751.296 parámetros (~4,2 B) desarrollado por umarrasydan, un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-4B de Alibaba Cloud. Su propósito es muy concreto: pulir transcripciones de reuniones, generar resúmenes estructurados en JSON y producir guiones de briefing hablados, todo ello de forma offline y en el propio dispositivo (on-device) dentro de la aplicación Meannit, un grabador de reuniones para macOS.

El modelo se distribuye exclusivamente en formato GGUF (cuantización Q8_0) y está pensado para ejecutarse a través de llama.cpp sobre la GPU del Mac, con un contexto de 65.536 tokens y cuantización Q8_0 de la caché KV. No es un modelo de propósito general: es una especialización vertical para el dominio de actas y transcripciones, entrenada en modo no-thinking (sin etiquetas think activas) para priorizar la salida estructurada y la fidelidad al texto original.

Su relevancia actual radica en que demuestra que un ajuste fino pequeño y bien dirigido (658 ejemplos verificados, LoRA de rango 32) puede eliminar errores estructurales que el modelo base comete sistemáticamente en tareas de resumen de reuniones, manteniendo el rendimiento de inferencia prácticamente idéntico al base y un consumo de memoria de 6,21 GB en Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B), ajuste fino con LoRA y posterior fusión de pesos |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens (configuración de ejecución en Meannit) |
| Tipos de cuantizacion | Q8_0 (único archivo publicado: `meannit-4b-v1-q8_0.gguf`); caché KV en Q8_0 |
| Idiomas soportados | No declarados oficialmente; el conjunto de entrenamiento incluye 544 ejemplos en inglés, 74 en malayo, 22 en indonesio y 18 en chino |
| Licencia | Meannit Model License, Version 1.0 (licencia `other`, con atribución obligatoria) |
| Formato de pesos | GGUF (32 bloques, 426 tensores, solo texto) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de ~4,2 B de parámetros, y se ajusta mediante LoRA con rango 32, alpha 32 y 3 épocas en precisión bfloat16. El conjunto de entrenamiento consta de 658 ejemplos verificados de resumen y pulido de transcripciones, generados con modelos maestros de pesos abiertos (open-weight teachers), y se entrena en modo no-thinking (`enable_thinking=False`). Posteriormente, los pesos LoRA se fusionan en el modelo base de texto y el checkpoint resultante se convierte a GGUF Q8_0 con `convert_hf_to_gguf.py` de llama.cpp en el commit `d81235049384534c167caea52b85a694f6103d14`, usando las opciones `--no-nextn --outtype q8_0 --model-name "Meannit 4B"`, lo que produce 426 tensores en 32 bloques y descarta las cabezas no textuales.

La innovación técnica no reside en la arquitectura, sino en el pipeline de inferencia con el que se explota el modelo: prompts con el marcado de chat de Qwen3.5 y las etiquetas think cerradas, pulido de transcripciones en fragmentos de 1.200 tokens con 2 líneas previas de contexto de solo lectura, una gramática GBNF dispersa que fija los turnos medidos de 40 o más caracteres y permite omitir turnos de relleno cortos, y reintentos con semilla de muestreo variable cuando un fragmento no supera la validación. La decodificación es greedy con un tope de salida de 8.192 tokens y Flash Attention activado.

## Capacidades

- Pulido de transcripciones de reuniones: corrección de disfluencias, muletillas y errores de reconocimiento de voz preservando el contenido sustantivo.
- Generación de resúmenes estructurados en JSON con secciones, referencias a diapositivas y marcas de tiempo.
- Generación de guiones de briefing hablados a partir de las actas.
- Salida estructurada controlada mediante gramáticas GBNF (formato garantizado en el pipeline de Meannit).
- Procesamiento de conversaciones multi-turno y transcripciones largas (hasta 41.409 tokens en las evaluaciones de reuniones completas).
- Capacidad multilingüe limitada: inglés como idioma principal, con soporte observado en malayo, indonesio y chino.
- Funcionamiento offline y on-device, sin dependencia de servicios en la nube.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Resumen automático de actas de reuniones: el modelo transforma transcripciones completas en resúmenes estructurados en JSON, con un contexto de 65.536 tokens que permite procesar reuniones de más de 40.000 tokens en una sola pasada, como demuestran las evaluaciones sobre 28 reuniones completas.
- Pulido de transcripciones en producción: integrado en un pipeline por fragmentos de 1.200 tokens con gramática GBNF, corrige disfluencias y errores de ASR manteniendo intactos los turnos medidos de 40 o más caracteres, lo que lo hace apto para generar actas legibles de forma automática.
- Grabador de reuniones para Mac: es el caso de uso nativo de Meannit, que lo ejecuta sobre la GPU del Mac vía llama.cpp con 6,21 GB de RAM residente, sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Generación de briefings hablados: a partir del resumen estructurado, produce guiones de briefing que la aplicación puede leer en voz alta, útil para preparar el seguimiento de reuniones.
- Reuniones multilingües: con ejemplos de entrenamiento en malayo, indonesio y chino, puede emplearse en equipos con presencia de esos idiomas, aunque el inglés domina el conjunto de entrenamiento.
- Despliegue en dispositivos con recursos limitados: al ser un GGUF Q8_0 de 4,5 GB, cabe en portátiles Apple Silicon y permite inferencia local a 130 tok/s de decodificación y 4.935 tok/s de prefill en un Apple M5 Ultra.
- Procesamiento por lotes de archivos de audio transcritos: el pipeline de pulido multi-fragmento con reintentos y validación permite procesar lotes de transcripciones de forma desatendida.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparando Meannit 4B (Q8_0) con el base Qwen3.5-4B (Q8_0 o Q6_K según la métrica) a través del pipeline real de Meannit en Rust, con thinking desactivado:

| Métrica | Base Qwen3.5-4B | Meannit 4B (Q8_0) |
|---|---:|---:|
| Errores estructurales de resumen en 75 reuniones | 126 | 0 |
| Etiquetas de hablante desnudas en 75 reuniones estructurales | 121 | 0 |
| Fugas de idioma o malayo vs indonesio en 75 reuniones | 5 | 0 |
| Errores estructurales de resumen de calidad en 28 reuniones completas | 101 (Q6_K) | 3 |
| Referencias inválidas a diapositivas o marcas en 28 reuniones | 35 (Q6_K) | 0 |
| Rechazos de pulido multi-fragmento en 40 fragmentos (pre-GBNF) | 20,0 % (8 de 40) | 7,5 % (3 de 40) |
| Transcripciones de pulido sin rechazos en 12 archivos (pre-GBNF) | 6 de 12 | 9 de 12 |
| Tasa de edición en transcripción limpia | 0,0 % | 0,0 % |
| Profundidad de limpieza de habla ruidosa, WER Rev16 | 2,27 % | 4,54 % |
| RAM residente con contexto de 65.536 en Apple M5 Ultra (KV Q8_0) | 6,21 GB | 6,21 GB |
| Velocidad de prefill en Apple M5 Ultra | 4.935 tok/s | 4.934 tok/s |
| Velocidad de decodificación en Apple M5 Ultra | 129,8 tok/s | 130,5 tok/s |

El mayor WER en habla ruidosa se explica, según el autor, por la eliminación real de disfluencias: el base Q8_0 recurrió al texto en bruto en el 20,0 % de los fragmentos y realizó un 1,13 % de ediciones sustantivas frente al 3,29 % de Meannit 4B. Como referencia externa, Opus 5.5 low midió 5,06 % de WER Rev16 en el mismo conjunto.

Juicio ciego por pares con un juez Opus 5.5 sobre salidas Markdown sin atribución, en orden A/B y B/A:

| Enfrentamiento | Tarea | Victorias | Empates | Derrotas | Victoria o empate |
|---|---|---:|---:|---:|---:|
| Meannit 4B (Q8_0) vs base Qwen3.5-4B (Q6_K) | Resumen, 28 reuniones | 19 | 2 | 7 | 75,0 % |
| Meannit 4B (Q8_0) vs Gemma 4 E4B-SFT (Q4_0) | Resumen, 28 reuniones | 18 | 0 | 10 | 64,3 % |
| Meannit 4B (Q8_0) vs Gemma 4 E4B-SFT (Q4_0) | Pulido, 12 transcripciones | 7 | 3 | 2 | 83,3 % |

Frente al base Qwen3.5-4B, ganó 7 de 8 audiencias de MeetingBank, 6 de 7 reuniones multipartitas AMI y ganó o empató 8 de 12 reuniones cortas personalizadas y multilingües. Frente a Gemma 4 E4B-SFT, ganó las 15 reuniones de MeetingBank y AMI. En el host M5 Ultra, los resúmenes de calidad promediaron 26,3 s y el pulido multi-fragmento 23,2 s.

## Requisitos de hardware

- VRAM/RAM para inferencia: 6,21 GB residentes en Apple Silicon con contexto de 65.536 y caché KV en Q8_0; el archivo GGUF ocupa 4.482.403.168 bytes (4,5 GB).
- GPU recomendadas: Apple Silicon (medido en Apple M5 Ultra); ejecución vía llama.cpp sobre la GPU del Mac. Para GPU discretas no hay datos publicados.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 8 GB de memoria unificada; la verificación en un Mac de 16 GB durante una videollamada en vivo queda pendiente según el autor.
- Opciones de despliegue: llama.cpp (API C, vía la que lo ejecuta Meannit); el formato GGUF permite también su uso en herramientas compatibles con llama.cpp, aunque no se documentan integraciones con vLLM, TGI u Ollama.
- Latencia y throughput: en Apple M5 Ultra, 4.934 tok/s de prefill y 130,5 tok/s de decodificación; resúmenes de calidad de 26,3 s de media y pulido multi-fragmento de 23,2 s de media.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Meannit 4B | ~4,2 B | 65.536 | 19 victorias, 2 empates, 7 derrotas en resumen frente al base; 18-0-10 frente a Gemma 4 E4B-SFT | Meannit Model License 1.0 (atribución obligatoria) | GGUF Q8_0 en Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4,2 B | No disponible | Referencia base: 126 errores estructurales en 75 reuniones frente a 0 de Meannit | No disponible en la información | Hugging Face |
| Gemma 4 E4B-SFT | No disponible | No disponible | Pierde 18-0-10 en resumen y 7-3-2 en pulido frente a Meannit 4B | No disponible en la información | No disponible en la información |
| Opus 5.5 (nube) | No disponible | No disponible | Meannit ganó 1 de 28 resúmenes completos (3,6 %) y empató 2 de 12 transcripciones frente a Neon low | No disponible en la información | Servicio en la nube |

## Limitaciones y advertencias

- No es un sustituto de modelos frontera en la nube para audiencias largas y multipartitas: en juicio ciego dual frente a Opus 5.5 medium y Neon medium, ganó 1 de 28 resúmenes completos (3,6 %) y empató 2 de 12 transcripciones de pulido frente a Neon low (16,7 %).
- Aritmética relativa de días de la semana en calendario con el modo thinking desactivado: es una de las lagunas reconocidas por el autor.
- Separación de roles de hablante en transcripciones densas multipartitas: otra de las limitaciones declaradas.
- Riesgo de alucinación no cuantificado de forma independiente; el autor solo reporta métricas de estructura y fidelidad en su propio pipeline.
- Idiomas: el conjunto de entrenamiento es mayoritariamente inglés (544 de 658 ejemplos), por lo que el rendimiento fuera de inglés, malayo, indonesio y chino no está garantizado.
- Licencia: el uso personal y comercial es gratuito, pero usar el modelo en una aplicación, producto o servicio, o distribuir un modelo derivado, exige atribución clara a Meannit con enlaces a meannit.com y al repositorio; conviene revisar `LICENSE` y `NOTICE` antes de producción.
- Memoria medida en Apple M5 Ultra; la verificación en un Mac de 16 GB durante una videollamada en vivo está pendiente según el autor.
- Solo se publica una cuantización Q8_0; no hay variantes Q4, Q6 u otras que permitan reducir el consumo de memoria en equipos más ajustados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/umarrasydan/meannit-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Sitio de Meannit: https://meannit.com
- Licencia del modelo: https://huggingface.co/umarrasydan/meannit-4b/blob/main/LICENSE
- Aviso de atribución: https://huggingface.co/umarrasydan/meannit-4b/blob/main/NOTICE
