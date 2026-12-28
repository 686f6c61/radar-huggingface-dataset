# wiltodelta/raiw-text-rewriter-4b-GGUF

## Resumen

`wiltodelta/raiw-text-rewriter-4b-GGUF` es un conjunto de cuantizaciones GGUF del modelo de reescritura de texto `wiltodelta/raiw-text-rewriter-4b`, un derivado ajustado de `google/gemma-4-E4B-it` publicado por el usuario wiltodelta bajo licencia Apache-2.0. Su tarea principal es reescribir textos generados por IA para eliminar marcas de agua estilisticas y producir redaccion mas humana, sin alterar los hechos, cifras ni el significado del original.

El modelo se distribuye en dos ficheros GGUF (Q4_K_M de 4,94 GiB y Q8_0 de 7,43 GiB) y esta preparado para ejecutarse en Ollama, llama.cpp y LM Studio. Soporta nueve idiomas (ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano) y dispone de una version MLX de 4 bits para Apple Silicon.

Es relevante ahora porque responde a la creciente demanda de herramientas de reescritura locales y privadas para eliminar patrones reconocibles de texto sintetico, con la ventaja de que no requiere conexion a servicios en la nube ni enviar contenido sensible a terceros. El checkpoint citado en la model card es `gemma4-e4b-v11-2-dpo`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | basada en `google/gemma-4-E4B-it` (nombre interno `gemma4`); detalles finos de arquitectura no disponibles |
| Parametros totales | 7.463.013.674 segun metadatos del Hub; no disponible la cifra efectiva del modelo base ni el desglose de parametros activos (el tag `gemma4` y la nomenclatura E4B sugieren arquitectura MoE/efectiva, pero no se confirma en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits) y Q8_0 (8 bits); tambien MLX 4-bit en el repo hermano para Apple Silicon |
| Idiomas soportados | ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp/Ollama/LM Studio); safetensors en el repo base `wiltodelta/raiw-text-rewriter-4b` |

## Arquitectura y entrenamiento

La model card indica que el modelo parte de `google/gemma-4-E4B-it` y que el checkpoint empleado es `gemma4-e4b-v11-2-dpo`, es decir, un afinado con optimizacion de preferencias (DPO). No se proporcionan en la informacion disponible detalles sobre la composicion del dataset de entrenamiento, el numero de tokens ni el procedimiento de RLHF adicional.

El pipeline de distribucion es el de cuantizacion oficial desde `wiltodelta/raiw-text-rewriter-4b` hacia GGUF para Ollama, llama.cpp y LM Studio, acompanado de un `Modelfile` basado en Q4_K_M. Existe tambien una variante MLX 4-bit para Apple Silicon y una variante mayor de 12B GGUF (`wiltodelta/ai-text-humanizer`). El proyecto incluye el dataset `wiltodelta/ai-text-humanizer-bench` para la evaluacion de la tarea de humanizacion.

## Capacidades

- Reescritura de texto generado por IA para producir prosa con estilo mas humano.
- Eliminacion de marcas de agua estilisticas de IA (tags `humanizer`, `ai-text-humanizer`, `remove-ai-watermarks`).
- Preservacion de entidades, cifras y significados: el ejemplo de la model card insiste en conservar nombres, fechas y porcentajes al reescribir.
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Soporte multilingue en nueve idiomas: en, ru, de, fr, es, pt, zh, ja, ko.
- Compatibilidad con endpoints y despliegue mediante llama.cpp, Ollama y LM Studio.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes, razonamiento multi-paso o modo thinking: no disponibles en la informacion proporcionada.
- Vision, audio o capacidades multimodales: no disponibles en la informacion proporcionada.

## Casos de uso

- Humanizacion de articulos y notas de prensa: reescribir borradores generados por modelos generativos para que el estilo deje de ser reconocible como sintetico antes de publicarlos.
- Reescritura de contenidos SEO y fichas de producto: suavizar frases repetitivas o estereotipadas generadas automaticamente sin perder las cifras y especificaciones tecnicas del original.
- Edicion de traducciones asistidas por IA con soporte de espanol, frances, aleman, portugues, ruso, chino, japones y coreano.
- Preprocesado de textos en pipelines de OCR o scraping que contengan marcas de agua de IA.
- Ejecucion local en entornos sin conexion o con datos sensibles, gracias a la distribucion GGUF y a la cuantizacion Q4_K_M que cabe en 8 GB de memoria.
- Prototipado en Ollama con una sola linea (`ollama run wiltodelta/ai-text-humanizer:4b`), util para evaluaciones rapidas por parte de desarrolladores.
- Generacion de variantes de un mismo texto en editores o asistentes de escritura, manteniendo el contenido semantico.
- Comparacion de salidas mediante el leaderboard y el demo publicos del proyecto para elegir entre la variante 4B y la 12B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card menciona el dataset `wiltodelta/ai-text-humanizer-bench` y un leaderboard/demo interactivo, pero no se han incluido cifras concretas aqui.

## Requisitos de hardware

- VRAM/RAM recomendada para Q4_K_M (4,94 GiB): 8 GB+ segun la model card.
- VRAM/RAM recomendada para Q8_0 (7,43 GiB): 12 GB+.
- Apple Silicon: variante MLX 4-bit de 3,94 GiB, apta para un Mac de 8 GB (la model card recomienda empezar por 4-bit MLX con borradores cortos).
- Tamano total del repositorio GGUF: 20,5 GB.
- Opciones de despliegue: Ollama, llama.cpp, LM Studio; version MLX para Apple Silicon.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni de otros modelos de humanizacion en la informacion disponible como para construir una comparativa cuantitativa fiable. Si se puede comparar con otros artefactos del mismo proyecto:

| Modelo | Parametros / formato | Variable principal | Licencia | Notas |
|---|---|---|---|---|
| `wiltodelta/raiw-text-rewriter-4b-GGUF` | GGUF Q4_K_M / Q8_0 | Memoria reducida (4,94 / 7,43 GiB) | Apache-2.0 | Variante 4B; la model card la recomienda cuando la memoria es escasa |
| `wiltodelta/ai-text-humanizer` (12B GGUF) | GGUF 12B | Calidad maxima segun el proyecto | no disponible en la informacion proporcionada | Descrita como "flagship 12B GGUF" |
| `wiltodelta/raiw-text-rewriter-4b-mlx-4bit` | MLX 4-bit, 3,94 GiB | Apple Silicon | no disponible en la informacion proporcionada | Recomendada para Mac de 8 GB |

Otras alternativas externas de humanizacion de texto: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion y de distorsion semantica: la propia model card advierte de que reescribir una frase puede cambiar el significado aunque se conserven cifras y nombres (por ejemplo, convertir un "necesita revision" en un "ya revisado").
- Idiomas: soporte declarado en nueve idiomas, aunque no se detallan evaluaciones por idioma ni su calidad relativa.
- Sesgos: no disponible en la informacion proporcionada.
- Uso comercial permitido por Apache-2.0, pero conviene revisar las condiciones de la licencia del modelo base `google/gemma-4-E4B-it` si se redistribuye o modifica el modelo.
- Etiquetas y formato: la model card no detalla prompt template ni si se requieren etiquetas think; conviene verificar el `Modelfile` incluido antes de integrarlo en produccion.
- Verificacion recomendada: antes de desplegar en produccion conviene probar con textos propios y validar manualmente que la reescritura conserva hechos, cifras y relaciones temporales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-GGUF
- Modelo base: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- Variante MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-mlx-4bit
- Variante 12B GGUF: https://huggingface.co/wiltodelta/ai-text-humanizer
- Ollama Registry: https://ollama.com/wiltodelta/ai-text-humanizer:4b
- Leaderboard: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer-leaderboard
- Demo: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer
- GitHub del proyecto: https://github.com/wiltodelta/ai-text-humanizer
- GitHub de humanizacion: https://github.com/wiltodelta/remove-ai-watermarks
- Pagina del proyecto: https://wiltodelta.com/projects/ai-text-humanizer/
- Versiones alojadas: https://raiw.cc
- Dataset de evaluacion: https://huggingface.co/datasets/wiltodelta/ai-text-humanizer-bench
