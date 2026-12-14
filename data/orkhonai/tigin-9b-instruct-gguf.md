# OrkhonAI/Tigin-9B-Instruct-GGUF

## Resumen

Tigin-9B-Instruct-GGUF es la distribucion cuantizada en formato GGUF del modelo de chat Tigin-9B-Instruct, desarrollado por OrkhonAI sobre el modelo base Bilge-9B-base de TÜBİTAK BİLGEM. Se trata de un modelo de 9.031.693.312 parametros orientado a generacion de texto conversacional, con enfasis en turco como idioma principal y soporte de ingles. La ficha corresponde al repositorio de cuantizaciones para llama.cpp, con un tamano total de 75,7 GB repartidos entre las distintas variantes de cuantizacion.

La relevancia de esta publicacion radica en dos aspectos tecnicos concretos: por un lado, emplea un pre-tokenizador propio denominado `bilge` que no esta soportado por las versiones estables de llama.cpp anteriores al commit `5303dd9c7bf2ce61248dff810d091d7b5a5b9f89`, lo que provoca el error `unknown pre-tokenizer type: 'bilge'` en LM Studio; por otro, la model card documenta de forma exhaustiva el efecto del parametro de repeticion sobre la calidad de las respuestas, con mediciones comparativas entre penalizacion 1.0 y 1.1. El modelo se distribuye bajo la licencia `bilge-community-1.0`, una licencia comunitaria propia del ecosistema Bilge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card menciona que el modelo afirmo tener 2048 de contexto, pero como ejemplo de alucinacion, no como dato oficial) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (variantes publicadas en el repo) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (license: other) |
| Formato de pesos | GGUF (para llama.cpp); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de transformer, atencion, etc.). Si se especifica que Tigin-9B-Instruct deriva de Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM, y que OrkhonAI realizo un ajuste fino (fine-tuning) sobre los datos de instruccion existentes de Tonyukuk, tras excluir solapamientos con los conjuntos de evaluacion. El modelo es un modelo de chat que utiliza la plantilla ChatML con los tokens originales de inicio y fin, terminando el turno del asistente en `<|im_end|>` (ID 1).

Un elemento tecnico destacable es el uso del pre-tokenizador `bilge`, que requiere soporte especifico en llama.cpp (integrado en el commit `5303dd9c7bf2ce61248dff810d091d7b5a5b9f89`). La model card reporta que, con el tokenizador sin modificar, los IDs de token coincidieron con Hugging Face en los 20.580 IDs de un conjunto de prueba de 247 textos para los cuatro archivos GGUF publicos. Forzar el tokenizador por defecto de versiones anteriores incremento el numero de tokens de una muestra en turco un 7,75% y altero la continuacion greedy. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno en turco e ingles.
- Razonamiento basico y aritmetica (la model card documenta respuestas correctas a problemas de calculo sencillo, como el calculo de precio por kilo de manzanas, con penalizacion de repeticion 1.0).
- Traduccion entre turco e ingles (se menciona un caso de traduccion en las pruebas documentadas).
- Identidad y rechazo de suplantacion: el modelo niega correctamente ser otro modelo (se documenta que niega ser DeepSeek).
- Plantilla de chat ChatML con tokens de inicio y fin originales; el asistente termina en `<|im_end|>` (ID 1).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- **Atencion al cliente en turco**: el modelo puede gestionar conversaciones multi-turno en turco con la plantilla ChatML y decodificacion greedy, usando penalizacion de repeticion 1.0 para mantener la calidad de las respuestas, segun las mediciones de la model card.
- **Asistentes conversacionales bilingues turco-ingles**: adecuado para entornos donde se requiere alternar entre ambos idiomas, con la precaucion de fijar la penalizacion de repeticion en 1.0 para evitar respuestas incorrectas o comentarios en ingles no solicitados.
- **Generacion de texto en local con llama.cpp**: el formato GGUF permite desplegar el modelo en entornos sin GPU mediante llama.cpp, con el binario `llama-cli` de la imagen Docker `ghcr.io/ggml-org/llama.cpp:light-b13209` o superior.
- **Integracion en LM Studio**: una vez que el runtime incluya soporte para el pre-tokenizador `bilge`, el modelo puede cargarse en LM Studio mediante `lms runtime get llama.cpp` y `lms runtime select`; hasta entonces requiere compilacion propia o el contenedor Docker indicado.
- **Evaluacion y benchmarking de modelos turcos**: el modelo sirve como referencia para comparar cuantizaciones Q4_K_M frente a Q8_0 en tareas de generacion en turco, dado que la model card publica mediciones de tasa de finalizacion en EOS y aparicion de caracteres CJK.
- **Prototipado de chatbots con contexto corto**: para aplicaciones que no requieran ventanas de contexto extensas, el modelo puede ejecutarse en CPU con un limite de 512 tokens nuevos por respuesta, segun las recomendaciones de la model card.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). En su lugar, documenta mediciones internas sobre 128 prompts fijos en turco y 30 conversaciones de lanzamiento:

| Prueba | Configuracion | Resultado |
|---|---|---|
| 128 prompts turcos, plantilla P, BF16, penalty 1.0 | Transformers | 125/128 respuestas terminan en EOS antes del limite; 0 respuestas con caracteres CJK |
| 128 prompts turcos, plantilla D, BF16, penalty 1.1 | Transformers | 13/128 terminan en EOS; 7 respuestas con caracteres CJK |
| 128 prompts turcos, plantilla P, BF16, penalty 1.1 | Transformers | 15/128 terminan en EOS; 4 respuestas con caracteres CJK |
| 128 prompts turcos, Q4_K_M, penalty 1.1, repeat-last-n 64 | llama.cpp | 127/128 terminan en EOS; 0 respuestas CJK |
| 128 prompts turcos, Q8_0, penalty 1.1, repeat-last-n 64 | llama.cpp | 126/128 terminan en EOS; 0 respuestas CJK |
| 30 conversaciones de lanzamiento, Q4, penalty 1.0 | llama.cpp CPU, greedy, plantilla P, limite 320 tokens | 23/30 aprobadas en contenido; 30/30 terminan en EOS; 0/30 respuestas CJK |
| 30 conversaciones de lanzamiento, Q4, penalty 1.1 | llama.cpp CPU, greedy, plantilla P, limite 320 tokens | 12/30 aprobadas en contenido; 30/30 terminan en EOS; 0/30 respuestas CJK |

Ademas, se documenta una prueba cualitativa en Metal con Q4_K_M: con penalizacion 1.0 las seis respuestas fueron juzgadas correctas; con 1.1 se observaron errores aritmeticos, invencion de capacidades y comentarios extra en ingles tras una traduccion al turco.

## Requisitos de hardware

- **VRAM estimada**: no se proporciona una estimacion oficial. Como referencia orientativa para un modelo de 9.031 millones de parametros, las cuantizaciones Q4_K_M y Q8_0 requieren menos memoria que el modelo en BF16, pero el repositorio no publica cifras concretas de VRAM.
- **GPU recomendadas**: no disponible en la informacion proporcionada. La model card menciona pruebas en CPU (Linux x86-64) y en Metal (Apple Silicon), sin especificar modelos de GPU.
- **Cabe en GPU consumer**: no se indica de forma explicita; el modelo se ha probado en CPU y en Metal, lo que sugiere viabilidad en equipos sin GPU dedicada de gran VRAM, aunque no se confirma el modelo concreto de GPU consumer.
- **Opciones de despliegue**: llama.cpp (commit `5303dd9c` o superior), imagen Docker `ghcr.io/ggml-org/llama.cpp:light-b13209`, LM Studio (pendiente de soporte del pre-tokenizador `bilge`), Transformers (para BF16).
- **Latencia y throughput**: no disponible. La model card menciona ejecuciones con `-t 8` hilos en CPU y limite de 64 tokens nuevos en el ejemplo Docker, sin cifras de latencia o throughput.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de la misma categoria en la informacion proporcionada. El modelo base Bilge-9B-base de TÜBİTAK BİLGEM es el unico referente citado, pero no se ofrecen parametros, contexto ni rendimiento de modelos alternativos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tigin-9B-Instruct-GGUF | 9.031.693.312 | no disponible | bilge-community-1.0 | GGUF en Hugging Face |
| Bilge-9B-base | no disponible | no disponible | no disponible | citado como base en la model card |
| Alternativas de 9B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Pre-tokenizador `bilge` no soportado en versiones estables de llama.cpp**: LM Studio muestra el error `unknown pre-tokenizer type: 'bilge'` con Q4_K_M y Q8_0; es necesario compilar el commit `5303dd9c7bf2ce61248dff810d091d7b5a5b9f89` o superior, o usar la imagen Docker indicada.
- **Penalizacion de repeticion debe ser 1.0**: con 1.1 se documentan errores aritmeticos (por ejemplo, 75π en lugar de 60 km/h), invencion de capacidades (afirmar tener carga de archivos o contexto de 2048) y comentarios en ingles no solicitados tras traducciones; la tasa de aprobacion de contenido cae de 23/30 a 12/30.
- **Riesgo de alucinacion**: el modelo puede afirmar capacidades que no tiene, como se documenta en las pruebas con penalizacion 1.1.
- **Aparicion de caracteres CJK**: con plantillas y configuraciones incorrectas (plantilla D, penalty 1.1), se observaron respuestas con caracteres chinos, japoneses o coreanos.
- **Contexto no documentado**: no se especifica la longitud de contexto oficial; el valor de 2048 mencionado por el propio modelo en una prueba se cita como ejemplo de alucinacion, no como dato verificado.
- **Restricciones de licencia**: la licencia `bilge-community-1.0` es una licencia comunitaria propia; no se detallan en la informacion proporcionada las condiciones para uso comercial.
- **Idiomas limitados**: solo turco e ingles; no se garantiza el rendimiento en otros idiomas.
- **Limite de tokens nuevos**: la model card recomienda un maximo de 512 tokens nuevos por respuesta.
- **Plantilla de chat**: debe conservarse la plantilla embebida; el modelo es de chat y no debe usarse sin ella.

## Enlaces

- Hugging Face: https://huggingface.co/OrkhonAI/Tigin-9B-Instruct-GGUF
- Modelo base: OrkhonAI/Tigin-9B-Instruct (referenciado en los metadatos del Hub)
- Licencia Bilge: https://bilge.gov.tr/license
- Commit de llama.cpp con soporte Bilge: https://github.com/ggml-org/llama.cpp/commit/5303dd9c7bf2ce61248dff810d091d7b5a5b9f89
- Pull request de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/34408
- Documentacion Docker de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/b13209/docs/docker.md
- Documentacion de runtimes de LM Studio: https://lmstudio.ai/docs/cli/runtime/runtime
