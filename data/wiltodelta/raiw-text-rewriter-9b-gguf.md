# wiltodelta/raiw-text-rewriter-9b-GGUF

## Resumen

RAIW Text Rewriter 9B (GGUF) es la version cuantizada en formato GGUF del modelo `wiltodelta/raiw-text-rewriter-9b`, un reescritor de texto basado en `Qwen/Qwen3.5-9B` (licencia Apache-2.0) afinado para transformar prosa generada por IA en texto con cadencia humana. Lo publica el usuario de Hugging Face wiltodelta y esta disenado para reescribir contenido en una sola pasada en 9 idiomas (EN, RU, DE, FR, ES, PT, ZH, JA, KO) y 35 dominios cotidianos, empresariales, legales, tecnicos y de formato largo, preservando la fidelidad numerica y factual.

El modelo resuelve un problema concreto: la deteccion automatica de texto generado por IA (marcas de agua estadisticas de detectores como GPTZero) y la rigidez estilistica de la prosa sintetica. Segun los datos declarados por el autor, logra un 98,3 % de fidelidad numerica exacta, un 93,9 % de tasa de aprobacion en un juez factual estricto y un 95,5 % de tasa humana en GPTZero 5.0b en vivo sobre textos en ingles.

Es relevante ahora porque ofrece una alternativa desplegable localmente (Ollama, llama.cpp, LM Studio) con cuantizaciones de 4 y 8 bits de apenas 5,3 GiB y 8,9 GiB, lo que permite ejecutarlo en GPU de consumo. No obstante, la propia model card advierte de que el autor lo ha marcado como sustituido por una version mas reciente basada en Gemma-4-12B (etiqueta `v11`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-9B (etiqueta qwen35-9b-v9-dpo); detalles de capas y atencion no disponibles |
| Parametros totales | No verificado (identificador 9B; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Hasta 4096 tokens (segun la model card) |
| Tipos de cuantizacion | Q4_K_M (4 bits, 5,3 GiB) y Q8_0 (8 bits, 8,9 GiB) en GGUF; existen versiones bf16 y MLX 4-bit en otros repos |
| Idiomas soportados | Ingles, ruso, aleman, frances, espanol, portugues, chino, japones, coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para Ollama, llama.cpp y LM Studio); bf16 y MLX 4-bit en repos separados |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B`, un transformer de la familia Qwen 3.5 con licencia Apache-2.0, y se afina mediante un proceso que la etiqueta interna identifica como `qwen35-9b-v9-dpo`, lo que sugiere una etapa de optimizacion de preferencias (DPO) tras el ajuste supervisado. La tarea objetivo es style transfer factual: reescritura de prosa preservando datos, numeros y significado mientras se modifica la cadencia y la estructura sintactica para alejarla de los patrones tipicos de texto generado por IA.

No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF adicional. La model card indica que el entrenamiento y la evaluacion cubren 35 dominios y 9 idiomas, y que la inferencia recomendada usa una plantilla ChatML con el modo thinking desactivado (`enable_thinking=false`), `temperature=1.0`, `top_p=0.95` y contexto de hasta 4096 tokens.

## Capacidades

- Reescritura de texto generado por IA hacia estilo humano en una sola pasada ("1 shot").
- Preservacion de fidelidad numerica y factual durante la reescritura (98,3 % de numeros exactos y 93,9 % de aprobacion en juez factual estricto, segun el autor).
- Soporte multilingue en 9 idiomas: ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano.
- Cobertura de 35 dominios: texto cotidiano, empresarial, legal, tecnico y de formato largo.
- Parafraseo y transferencia de estilo (style transfer factual).
- Eliminacion de marcas de agua estadisticas detectadas por clasificadores tipo GPTZero (95,5 % de tasa humana en GPTZero 5.0b en pruebas en ingles, segun el autor).
- Generacion de texto conversacional con plantilla ChatML.
- Modo de razonamiento ("thinking") configurable, recomendado desactivado para esta tarea.
- Compatibilidad con endpoints y despliegue local mediante llama.cpp, Ollama y LM Studio.

## Casos de uso

- Atencion al cliente automatizada: reescritura de respuestas generadas por plantillas o modelos para que suenen naturales antes de enviarlas al cliente, manteniendo intactos importes, plazos y referencias de pedido gracias a la alta fidelidad numerica declarada.
- Generacion de documentacion tecnica: humanizacion de manuales, guias y notas de version generadas por IA para que sean legibles sin perder especificaciones ni cifras.
- Redaccion de contenido editorial y marketing: adaptacion de borradores sinteticos a un estilo mas natural en espanol, ingles o frances, con 4096 tokens de contexto para articulos y descripciones de producto.
- Traduccion con reescritura de estilo: reescritura de textos traducidos automaticamente en 9 idiomas para eliminar calcos y cadencia robotica en el idioma destino.
- Redaccion legal y administrativa: reescritura de contratos, comunicaciones internas o informes para mejorar legibilidad manteniendo importes y fechas exactos, ambito donde la fidelidad numerica es critica.
- Procesamiento de soporte multilingue: normalizacion de transcripciones o respuestas en chino, japones, coreano o ruso dentro de un pipeline de atencion al cliente con despliegue local.
- Ejecucion en equipos con GPU de consumo: reescritura por lotes de correos, resenas o descripciones en un portatil con 8-12 GB de VRAM usando la cuantizacion Q4_K_M o Q8_0.
- Preprocesado de datasets para investigacion: humanizacion de texto sintetico en conjuntos de entrenamiento o evaluacion para reducir el sesgo de detectores automaticos en estudios de deteccion.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Metrica | Dataset | Valor |
|---|---|---|
| Strict LLM Fact Judge Pass Rate (9 idiomas, N=115) | Held-Out 35-Domain 9-Language Benchmark (v6) | 93,9 % |
| Exact Numeric Fidelity (9 idiomas, N=115) | Held-Out 35-Domain 9-Language Benchmark (v6) | 98,3 % |
| Live GPTZero 5.0b Human Rate (12 dominios EN, N=22) | Evaluacion en vivo GPTZero 5.0b | 95,5 % (21/22) |

La model card adicionalmente reporta una probabilidad mediana de IA de 0,0001 en GPTZero 5.0b. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparativas numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: 8 GB o mas con Q4_K_M (5,3 GiB de pesos); 12 GB o mas con Q8_0 (8,9 GiB de pesos). Requisitos de RAM/VRAM recomendados por el autor.
- GPU recomendadas: cualquier GPU con 8 GB para Q4_K_M o 12 GB para Q8_0; segun el autor no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, con cuantizacion Q4_K_M en tarjetas de 8 GB o superiores y Q8_0 en tarjetas de 12 GB o superiores; existe tambien una version MLX 4-bit de 4,69 GiB para Apple Silicon y un GGUF 4B de 2,6 GiB.
- Opciones de despliegue: Ollama (`ollama run wiltodelta/ai-text-humanizer` o `ollama run hf.co/wiltodelta/raiw-text-rewriter-9b-GGUF:Q4_K_M`), llama.cpp, LM Studio y MLX (version 4-bit para Apple Silicon).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Contexto de ejecucion recomendado por el autor: hasta 4096 tokens, plantilla ChatML, thinking desactivado, `temperature=1.0`, `top_p=0.95`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RAIW Text Rewriter 9B (GGUF) | No verificado (identificador 9B) | 4096 tokens | Apache-2.0 | HF: wiltodelta/raiw-text-rewriter-9b-GGUF | Version cuantizada; humanizacion en 9 idiomas y 35 dominios |
| RAIW Text Rewriter 4B (GGUF) | No verificado (identificador 4B) | No disponible | Apache-2.0 (segun repositorio del autor) | HF: wiltodelta/raiw-text-rewriter-4b-GGUF | Version compacta de 2,6 GiB |
| RAIW Text Humanizer Gemma-4-12B (`v11`) | No verificado (identificador 12B) | No disponible | No disponible en la informacion | HF: wiltodelta/ai-text-humanizer; demo ZeroGPU | Version marcada por el autor como sustituta de este modelo |
| Qwen3.5-9B base | 9B (identificador) | No disponible | Apache-2.0 | HF: Qwen/Qwen3.5-9B | Modelo base sin afinado especifico de reescritura |

No se dispone de datos comparativos de rendimiento (benchmarks) entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado como sustituido por el autor: la model card indica que la version basada en Gemma-4-12B (etiqueta `v11`) lo reemplaza, por lo que conviene evaluar la version mas reciente antes de adoptarlo en produccion.
- Todos los resultados de benchmarks son declarados por el autor y figuran como no verificados; las evaluaciones en GPTZero se basan en una muestra pequena (N=22 en 12 dominios en ingles) y pueden no generalizar.
- Los detectores de IA evolucionan: la eficacia frente a GPTZero 5.0b u otros clasificadores puede degradarse con actualizaciones de esos sistemas.
- Riesgo de alucinacion y de alteracion de matices: aunque se reporta alta fidelidad numerica, la reescritura de estilo puede introducir cambios semanticos menores, especialmente en textos tecnicos o legales; se recomienda revision humana en dominios sensibles.
- Uso etico y normativo: la propia naturaleza de la herramienta (eliminar marcas de agua de IA) puede entrar en conflicto con politicas de plataformas, normativa de transparencia sobre contenido generado o requisitos academicos y editoriales; el usuario debe verificar el marco legal aplicable.
- Contexto limitado a 4096 tokens: no es adecuado para documentos largos sin troceado previo.
- Cobertura idiomatica desigual: los datos de evaluacion en GPTZero en vivo son solo en ingles; el rendimiento real en los otros 8 idiomas no esta verificado de forma independiente.
- La cuantizacion Q4_K_M puede reducir ligeramente la fidelidad factual frente a los pesos bf16; el autor recomienda Q8_0 para mayor calidad si la memoria lo permite.
- No se proporcionan datos de sesgos, latencia, throughput ni curvas de calidad por cuantizacion en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b-GGUF
- Modelo base completo (bf16 y benchmarks): https://huggingface.co/wiltodelta/raiw-text-rewriter-9b
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Version MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b-mlx-4bit
- Version GGUF 4B: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-GGUF
- Version sustituta Gemma-4-12B: https://huggingface.co/wiltodelta/ai-text-humanizer
- Demo ZeroGPU: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer
- Repositorio GitHub (CLI y ejemplos): https://github.com/wiltodelta/ai-text-humanizer
- Sitio web del proyecto: https://raiw.cc
