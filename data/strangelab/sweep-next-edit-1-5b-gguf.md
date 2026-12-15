# strangelab/Sweep-Next-Edit-1.5B-GGUF

## Resumen

Sweep-Next-Edit-1.5B-GGUF es la version cuantizada en formato GGUF del modelo sweepai/sweep-next-edit-1.5B, publicado por el usuario strangelab. Se trata de un modelo especializado en "next edit prediction": dado un contexto de codigo y una edicion reciente del desarrollador, predice cual sera el siguiente cambio que este realizara en el fichero. No es un modelo de chat generalista, sino un completador de ediciones orientado a integrarse en editores como Neovim mediante CursorTab, un plugin de autocompletado local.

El modelo base tiene 1.445.014.016 parametros (aproximadamente 1,5B) y la cuantizacion Q4_K_M ocupa 883.289.056 bytes (unos 883 MB), lo que permite ejecutarlo en portatiles y equipos de sobremesa sin GPU dedicada de gran tamano. La relevancia de esta ficha radica en que ofrece una alternativa local y ligera a los sistemas de autocompletado en la nube, con latencias medianas de 759 ms en Apple M4 para la variante Q4_K_M en la evaluacion CursorTab.

La licencia es Apache 2.0, lo que facilita su integracion en herramientas comerciales y flujos de desarrollo internos. El repositorio ocupa 0,9 GB y esta marcado como compatible con endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base sweepai/sweep-next-edit-1.5B) |
| Parametros totales | 1.445.014.016 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base sweepai/sweep-next-edit-1.5B en la informacion proporcionada. Los metadatos del Hub indican que se trata de un modelo de generacion de texto con 1.445.014.016 parametros, lo que sugiere una arquitectura transformer de tipo decoder-only de aproximadamente 1,5B, pero no se confirma en la documentacion disponible.

Tampoco se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La unica informacion sobre evaluacion es la incluida en el model-index, que describe pruebas con CursorTab sobre 25 ediciones y 25 controles, y sobre 20 extractos de commits publicos con 20 controles completados, ejecutadas en Apple M4 con decodificacion estandar.

## Capacidades

- Prediccion de la siguiente edicion en codigo (next edit prediction): dado un contexto de fichero y una edicion reciente, sugiere el siguiente cambio.
- Autocompletado orientado a editores: disenado para integrarse en CursorTab y Neovim.
- Generacion de texto en el pipeline text-generation.
- Soporte de cuantizacion Q4_K_M y Q8_0 para ejecucion local con llama.cpp.
- Compatible con endpoints de Hugging Face.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Autocompletado de ediciones en Neovim: el modelo se integra en el plugin CursorTab para sugerir el siguiente cambio tras una edicion del desarrollador, aprovechando su baja latencia (759 ms medianos en Q4_K_M sobre Apple M4) y su tamano reducido (883 MB) para ejecutarse localmente sin depender de la nube.
- Prediccion de cambios en refactorizaciones: al renombrar un simbolo en un fichero, el modelo puede predecir ediciones coherentes en lineas cercanas, reduciendo el trabajo manual en tareas repetitivas de refactor.
- Asistencia en revision de codigo local: integrado en un flujo de edicion, permite sugerir cambios incrementales sobre extractos de commits, como demuestran las pruebas con 20 extractos de commits publicos donde Q4_K_M logro 13 ediciones exactas de 20 y 0 sugerencias no deseadas.
- Edicion asistida en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp, el codigo no sale de la maquina, lo que resulta adecuado para repositorios propietarios o entornos regulados.
- Prototipado de herramientas de edicion: desarrolladores que quieran construir su propio plugin de next-edit pueden usar este GGUF como base ligera para experimentar con prompts y decodificacion.
- Formacion y demostraciones: su tamano de 883 MB en Q4_K_M permite distribuirlo en portatiles y equipos de gama media para talleres o demos de autocompletado local.
- Integracion en pipelines de CI para comprobaciones de estilo de edicion: aunque no es su proposito principal, el modelo puede usarse para generar ediciones candidatas que luego se validen con linters o tests.

## Benchmarks y rendimiento

Los datos siguientes provienen del model-index declarado por el autor (no verificados). Las pruebas se ejecutaron en Apple M4 con decodificacion estandar.

Evaluacion CursorTab (25 ediciones y 25 controles):

| Metrica | Q4_K_M | Q8_0 |
|---|---|---|
| Tamano del GGUF (bytes) | 883.289.056 | 1.537.269.856 |
| Latencia mediana (ms) | 759 | 1029 |
| Latencia p90 (ms) | 1159 | 1581 |
| CursorTab score | 0,33 | 0,33 |
| deltaChrF | 42,6 | 43,5 |
| Ediciones exactas (de 25) | 3 | 3 |
| Sugerencias no deseadas (de 25) | 3 | 3 |

Evaluacion con extractos de commits publicos (20 ediciones y 20 controles):

| Metrica | Q4_K_M | Q8_0 |
|---|---|---|
| Latencia mediana (ms) | 2435 | 3102 |
| Latencia p90 (ms) | 3434 | 4777 |
| CursorTab score | 0,6 | 0,61 |
| deltaChrF | 70,4 | 71,6 |
| Ediciones exactas (de 20) | 13 | 14 |
| Sugerencias no deseadas (de 20) | 0 | 0 |
| Cambios adicionales (de 20) | 2 | 1 |

Evaluacion CursorTab con ngram-cache y ngram-simple (25 ediciones y 25 controles):

| Metrica | Q4_K_M | Q8_0 |
|---|---|---|
| Latencia mediana (ms) | 669 | 937 |
| Latencia p90 (ms) | 1225 | 2577 |
| CursorTab score | 0,33 | 0,33 |
| deltaChrF | 42,6 | 43,5 |
| Ediciones exactas (de 25) | 3 | 3 |
| Sugerencias no deseadas (de 25) | 3 | 3 |

Evaluacion con extractos de commits publicos y ngram-cache/ngram-simple (20 ediciones y 20 controles):

| Metrica | Q4_K_M | Q8_0 |
|---|---|---|
| Latencia mediana (ms) | 2319 | 1715 |
| Latencia p90 (ms) | 3424 | 3994 |
| CursorTab score | 0,6 | no disponible |
| deltaChrF | 70,4 | no disponible |
| Ediciones exactas (de 20) | 13 | no disponible |
| Sugerencias no deseadas (de 20) | 0 | no disponible |
| Cambios adicionales (de 20) | 2 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para Q4_K_M (883 MB de pesos) y aproximadamente 1,6 GB para Q8_0 (1,54 GB de pesos), mas el overhead de contexto y el runtime de llama.cpp.
- GPU recomendadas: no se especifican en la informacion disponible; por el tamano, cualquier GPU consumer con al menos 2 GB de VRAM libre es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1650, RTX 3050, RTX 4060, RTX 4090, etc.).
- Cabe en CPU: si; las pruebas del autor se realizaron en Apple M4, lo que indica que es viable en CPU de portatiles y equipos de sobremesa.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), y en principio cualquier runtime compatible con GGUF (Ollama, llama-cpp-python, entre otros). No se documentan configuraciones especificas para vLLM o TGI.
- Latencia estimada: mediana de 759 ms y p90 de 1159 ms para Q4_K_M en la evaluacion CursorTab sobre Apple M4; 1029 ms y 1581 ms para Q8_0. En la evaluacion con extractos de commits, 2435 ms y 3434 ms (Q4_K_M) y 3102 ms y 4777 ms (Q8_0).
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base sweepai/sweep-next-edit-1.5B tiene 1.445.014.016 parametros y este GGUF lo cuantiza a Q4_K_M y Q8_0; no se han encontrado en la documentacion disponible alternativas de next-edit prediction con datos comparables.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| Sweep-Next-Edit-1.5B-GGUF | 1.445.014.016 | no disponible | Apache 2.0 | GGUF | Ver seccion de benchmarks |
| sweepai/sweep-next-edit-1.5B (base) | 1.445.014.016 | no disponible | Apache 2.0 | no disponible | no disponible |
| Alternativas de next-edit prediction | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: en las evaluaciones declaradas se observan 3 sugerencias no deseadas de 25 en la evaluacion CursorTab, lo que indica que el modelo puede proponer ediciones incorrectas en contextos ambiguos.
- Tasa de acierto exacto limitada: solo 3 de 25 ediciones exactas en la evaluacion CursorTab y 13 de 20 en la evaluacion con extractos de commits; el modelo no es fiable como sustituto de una revision humana.
- Limitaciones de contexto o idioma: no se dispone de datos sobre longitud de contexto ni idiomas soportados; el modelo esta orientado a codigo, no a texto general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base sweepai/sweep-next-edit-1.5B por si anade condiciones adicionales.
- Caveat para produccion: los resultados de benchmarks estan declarados por el autor y marcados como no verificados; las latencias se midieron en Apple M4 y pueden variar en otras plataformas.
- El modelo no esta disenado para chat generalista, tool calling ni agentes; su uso previsto es la prediccion de ediciones en editores de codigo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/Sweep-Next-Edit-1.5B-GGUF
- Modelo base: https://huggingface.co/sweepai/sweep-next-edit-1.5B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
