# staticat/gemma-4-E4B-it-qat-4bit-table3

## Resumen

Gemma 4 E4B es un modelo de lenguaje de Google DeepMind publicado bajo licencia Apache 2.0. Esta ficha concreta, `staticat/gemma-4-E4B-it-qat-4bit-table3`, es una conversion no oficial al formato MLX realizada por el usuario Staticat para ejecutar el modelo en Macs con Apple silicon. Parte del checkpoint oficial `google/gemma-4-E4B-it-qat-q4_0-unquantized`, es decir, la version del modelo ya entrenada con quantisation-aware training (QAT) por Google, y la re-cuantiza a 4 bits con mlx-lm 0.32.2 en grupos de 64.

La modificacion principal respecto al original es que la tabla de embeddings por capa (`embed_tokens_per_layer`), que contiene unos 2.800 millones de pesos y solo se usa para lookups, se cuantiza a 3 bits en lugar de 4. Ademas, se eliminan las torres de vision y audio, por lo que el resultado es un modelo exclusivamente de texto. El resultado pesa 3,88 GB en disco y pico de memoria de aproximadamente 5,5 GB durante una ejecucion real sobre transcripciones de podcast, segun el autor.

El modelo esta pensado para inferencia local en Apple silicon dentro de Staticat Studio Pro, una herramienta para localizar momentos concretos en episodios de podcast. No es un checkpoint oficial de Google y no esta afiliado a la compania. Su interes practico es que demuestra una receta de cuantizacion mixta (4 bits en pesos densos, 3 bits en la tabla de embeddings) que reduce el peso del modelo sin degradar tanto como bajar todo a 3 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), pesos cuantizados en MLX; sin vision ni audio en esta build |
| Parametros totales | 7.463.013.418 (7,46 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en grupos de 64 (pesos densos); 3 bits en `embed_tokens_per_layer` (~2,8 mil millones de pesos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Google Gemma 4) |
| Formato de pesos | safetensors en formato MLX (`mlx` como `library_name`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de Gemma 4 E4B mas alla de que es un transformer de la familia Gemma 4 con un modulo de embeddings por capa (`embed_tokens_per_layer`) de aproximadamente 2.800 millones de pesos. El checkpoint base es la version QAT de Google (`gemma-4-E4B-it-qat-q4_0-unquantized`), lo que implica que el modelo fue entrenado con quantisation-aware training para tolerar la cuantizacion a 4 bits sin perder calidad de forma significativa.

Sobre esta base, Staticat aplica una cuantizacion post-entrenamiento con mlx-lm 0.32.2: los pesos densos quedan a 4 bits en grupos de 64 y la tabla de embeddings por capa a 3 bits. La decision de bajar solo la tabla a 3 bits se justifica porque esos pesos solo se consultan (lookup) y no participan en las multiplicaciones matriciales densas, por lo que su cuantizacion agresiva tiene menor impacto en la calidad. Ademas se eliminan las torres de vision y audio del checkpoint original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO aplicadas por Google.

## Capacidades

- Generacion de texto conversacional en ingles (la model card esta redactada en este idioma y el ejemplo de uso es en ingles).
- Razonamiento y respuesta a instrucciones, heredado del checkpoint `-it` de Google.
- Analisis de transcripciones largas: el autor lo probo sobre transcripciones de podcast para localizar momentos concretos.
- Ejecucion local en Apple silicon mediante MLX, sin necesidad de GPU dedicada.
- Capacidades de vision: eliminadas en esta build.
- Capacidades de audio: eliminadas en esta build.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Busqueda de momentos en podcasts: el modelo se uso para procesar transcripciones de episodios e identificar fragmentos relevantes; encaja porque el autor lo construyo especificamente para Staticat Studio Pro y el consumo de memoria (~5,5 GB) permite mantenerlo cargado mientras se recorre una transcripcion completa.
- Resumen de transcripciones largas en local: con 3,88 GB de descarga y ejecucion en Apple silicon, se puede resumir una entrevista o un episodio sin enviar el texto a un servicio en la nube, lo que reduce costes y riesgos de privacidad.
- Prototipado de aplicaciones de texto en Mac: desarrolladores que trabajan en macOS pueden integrar el modelo con `mlx-lm` para generar titulos, descripciones o etiquetas sin depender de una API externa.
- Generacion de metadatos editoriales: el ejemplo de la model card (escribir el titulo de un episodio sobre gatos) ilustra el uso para producir titulos, sumarios y descripciones cortas a partir de contenido ya existente.
- Asistente de escritura offline: al ejecutarse en local y sin torres multimodales, es adecuado para tareas de redaccion y reescritura en entornos sin conectividad o con requisitos de confidencialidad.
- Evaluacion de recetas de cuantizacion: investigadores que comparan variantes de cuantizacion (esta build de 3 bits frente a la de 2 bits del mismo autor) pueden usar el modelo como banco de pruebas para medir el impacto de cuantizar la tabla de embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la pagina oficial de Google del modelo base para consultar las evaluaciones, pero no reproduce cifras. El unico dato de rendimiento aportado es el consumo de memoria: pico de aproximadamente 5,5 GB al ejecutarlo sobre transcripciones de podcast en Apple silicon.

## Requisitos de hardware

- VRAM / memoria unificada: aproximadamente 5,5 GB de pico en ejecucion segun el autor; descarga de 3,88 GB.
- Hardware objetivo: Macs con Apple silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra). No se mencionan GPU NVIDIA ni AMD.
- GPU consumer: al estar en formato MLX, el requisito es memoria unificada de Apple silicon; con 8 GB o mas de memoria unificada deberia ser viable, aunque la model card no lo confirma explicitamente.
- Despliegue: `mlx-lm` (version 0.32.2 usada para la cuantizacion). El ejemplo oficial es `mlx_lm.generate --model staticat/gemma-4-E4B-it-qat-4bit-table3 --prompt "..." --max-tokens 2000`.
- vLLM, llama.cpp, Ollama o TGI: no disponible para este formato MLX concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staticat/gemma-4-E4B-it-qat-4bit-table3 | 7,46 mil millones | no disponible | 4 bits + tabla a 3 bits | Apache 2.0 | Hugging Face (MLX) |
| staticat/gemma-4-E4B-it-qat-4bit-table2 | no disponible | no disponible | 4 bits + tabla a 2 bits | Apache 2.0 | Hugging Face (MLX), 3,53 GB |
| google/gemma-4-E4B-it-qat-q4_0-unquantized | no disponible | no disponible | QAT 4 bits (checkpoint base) | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo porque la informacion proporcionada no incluye datos de benchmarks ni especificaciones de modelos alternativos de otros fabricantes. La diferencia medible entre las dos builds de Staticat es el tamano de descarga: 3,88 GB con tabla a 3 bits frente a 3,53 GB con tabla a 2 bits.

## Limitaciones y advertencias

- Modelo solo de texto: las torres de vision y audio se han eliminado, por lo que no puede procesar imagenes ni audio.
- Build no oficial: no esta publicada por Google y no cuenta con el respaldo de la compania; los resultados pueden diferir del checkpoint original.
- Idiomas: la informacion no especifica la cobertura linguistica; la model card y el ejemplo de uso estan en ingles.
- Longitud de contexto: no disponible, lo que impide garantizar el comportamiento en transcripciones muy largas sin truncar.
- Cuantizacion agresiva de la tabla de embeddings a 3 bits: puede introducir perdida de calidad frente al checkpoint QAT de 4 bits original, especialmente en el vocabulario menos frecuente.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones especificas para esta build.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero la model card remite a la licencia de Gemma 4 de Google (`ai.google.dev/gemma/docs/gemma_4_license`), que conviene revisar antes de desplegar en produccion.
- Dependencia de ecosistema: al estar en formato MLX, requiere macOS con Apple silicon y `mlx-lm`; no es portable directamente a otros runtimes sin conversion.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staticat/gemma-4-E4B-it-qat-4bit-table3
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Variante con tabla de embeddings a 2 bits: https://huggingface.co/staticat/gemma-4-E4B-it-qat-4bit-table2
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Staticat Studio Pro: https://staticat.fm
