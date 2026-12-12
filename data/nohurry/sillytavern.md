# nohurry/sillytavern

## Resumen

`nohurry/sillytavern` no es un modelo de lenguaje, sino un repositorio de presets, lorebooks y personajes para SillyTavern, la interfaz de rol conversacional mas extendida en el ecosistema de IA local. Lo mantiene el usuario nohurry y su contenido principal son ficheros JSON de configuracion de prompts (presets) que se cargan en SillyTavern para condicionar el comportamiento de un LLM subyacente durante sesiones de roleplay. El repositorio no contiene pesos, tokenizadores ni codigo de inferencia: el tamano del repo es de 0.0 GB y la model card solo documenta la coleccion de presets.

El valor del repositorio esta en la familia de presets Voyage (versiones 2.0 a 6.0.2) y en el preset experimental Nightfall v1.0.1. Voyage se presenta como un preset "universal" compatible con modelos posteriores a 2024 (Mistral Small 3.2, Magistral Small, la familia Gemma 4, DeepSeek v3.2/v4, GLM 4.5 a 5.3, entre otros), y el autor lo valida de forma extensiva sobre Gemma 4 31B IT en cuantizacion QAT Q4_K_XL con contexto de 32K en BF16 y decodificacion especulativa (MTP). Nightfall explora la eliminacion del comportamiento "asistente" del modelo, con un resultado que el propio autor califica de hostil e inutilizable en produccion.

Es relevante ahora porque documenta tecnicas de ingenieria de prompts para rol de larga duracion: sistemas de noticias, scene tracker, simulacion online-offline, tiradas PbtA, control de agencia del usuario y mitigacion de bucles y errores gramaticales. No debe confundirse con un modelo: cualquier evaluacion de capacidades, benchmarks o hardware debe referirse al LLM que se use junto al preset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene presets JSON, no un modelo) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible como propiedad del repo; los presets se validan con 32K en los modelos de prueba |
| Tipos de cuantizacion | no disponible (no aplica al repo); los modelos de prueba usan QAT Q4_K_XL |
| Idiomas soportados | en (segun metadatos del repo) |
| Licencia | MIT |
| Formato de pesos | no disponible (no hay pesos); el contenido son ficheros JSON de presets |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento: el repositorio es una coleccion de artefactos de configuracion para SillyTavern. Cada preset es un JSON con bloques de system prompt, instrucciones de formato, mecanicas de tiradas (PbtA), definiciones de escenario y reglas de generacion por etiquetas. La "innovacion tecnica" es, por tanto, de ingenieria de prompts: Voyage v2.0 introduce causalidad explicita y ata el rol de game master al turno del asistente para evitar que el modelo hable por el usuario; v3.0 reescribe desde cero el skill check y las interacciones entre NPC; v5.x migra a prompts en positivo y reduce consumo de tokens; v6.0.2 anade sistema de noticias, scene tracker y simulacion online-offline.

El autor valida los presets sobre Gemma 4 31B IT en GGUF QAT Q4_K_XL de Unsloth, con MTP (multi-token prediction, decodificacion especulativa) activado y contexto de 32K en BF16. No se documentan conjuntos de datos, numero de tokens de entrenamiento ni tecnicas de RLHF/DPO porque no aplican: el ajuste se produce en tiempo de inferencia via prompt.

## Capacidades

- Configuracion de sesiones de roleplay multi-turno en SillyTavern con control de perspectiva y agencia del usuario.
- Mecanicas de tiradas de dados estilo PbtA integradas en el prompt (v5.1 y anteriores; retiradas temporalmente en v6.0.2).
- Sistema de noticias, scene tracker y simulacion de estados online-offline (Voyage v6.0.2).
- Generacion consolidada de NPC, localizacion y escenario (Voyage v2.0 en adelante).
- Reduccion de "slop" estilistico: sobreuso de staccato, construcciones "not x but y", bucles y errores gramaticales (v5.1).
- Compatibilidad declarada con modelos de 2024 en adelante: Mistral Small 3.2, Magistral Small (2057/2509), Gemma 4 (E2B, E4B, 12B, 26B-A4B, 31B), DeepSeek v3.2/v4/v4.1, GLM 4.5/4.6/4.7/5.0/5.2/5.3 y Gemini 4 Argon.
- Preset Eval v1.0 como banco de pruebas de reglas para desarrollo, no para uso normal.
- No incluye tool calling, vision, audio ni modo thinking propio: esas capacidades dependen exclusivamente del LLM subyacente.

## Casos de uso

- Roleplay narrativo de larga duracion: cargar Voyage v6.0.2 en SillyTavern sobre un modelo de 31B con 32K de contexto permite sesiones con seguimiento de escena y estado del mundo sin que el modelo rompa la cuarta pared.
- Desarrollo y depuracion de presets: usar Eval v1.0 como campo de pruebas para aislar reglas (tiradas, formato, control de agencia) antes de incorporarlas a un preset estable.
- Comparativa de modelos para rol: el conjunto de presets sirve como harness informal para evaluar como responde cada LLM (Gemma 4, Mistral Small, GLM) a las mismas instrucciones de narracion.
- Simulacion de mundos persistentes: el scene tracker y el sistema de noticias de v6.0.2 permiten mantener coherencia temporal y eventos de fondo en partidas de varias horas.
- Investigacion sobre control de agencia: el binding del game master al rol de asistente en v2.0 es un caso documentado de mitigacion del habla por el usuario, reutilizable en otros dominios conversacionales.
- Docencia sobre ingenieria de prompts: la evolucion version a version (positivo vs negativo, reduccion de tokens, eliminacion de bucles) es material didactico concreto sobre iteracion de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta validacion cualitativa ("tested extensively") sobre Gemma 4 31B IT QAT Q4_K_XL con MTP y 32K de contexto, sin metricas numericas.

## Requisitos de hardware

- El repositorio en si no requiere hardware: son ficheros JSON de pocos kilobytes.
- Los requisitos dependen del LLM subyacente. El modelo de referencia del autor, Gemma 4 31B IT en Q4_K_XL, requiere aproximadamente 18-20 GB de VRAM para pesos mas overhead de contexto a 32K, por lo que encaja en una RTX 4090 (24 GB) o en A100/H100 para mayor contexto o batch.
- Las variantes menores citadas (Gemma 4 12B, E4B, E2B) caben en GPUs consumer de 8-16 GB segun cuantizacion.
- Despliegue del LLM: llama.cpp, Ollama, vLLM o TGI; SillyTavern se conecta por API compatible con OpenAI. MTP/decodificacion especulativa requiere backend que lo soporte (llama.cpp con modelos draft o configuracion equivalente).
- Latencia y throughput: no disponibles; dependen integramente del modelo y del backend elegidos.

## Comparativa con modelos similares

No disponible. No existen modelos comparables en sentido estricto porque este repositorio no es un modelo. Como referencia de categoria (artefactos de prompting para rol), podrian citarse otros repositorios de presets de la comunidad SillyTavern, pero no se dispone de datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no genera texto por si mismo; sin un LLM cargado en SillyTavern no hace nada.
- Nightfall v1.0.1 se describe como hostil e inutilizable en uso normal; no debe desplegarse en produccion.
- La compatibilidad con modelos distintos de Gemma 4 es declarada pero no validada de forma extensiva ("might work with other non-Gemma4 models" en varias versiones).
- Los presets estan en ingles; el rendimiento en castellano no esta documentado y puede degradarse.
- Riesgo de alucinacion y perdida de coherencia en sesiones muy largas segun el modelo subyacente y la ventana efectiva.
- Las mecanicas PbtA se retiraron en v6.0.2 ("will return later"), por lo que quien dependa de tiradas debe quedarse en v5.1.
- Licencia MIT: permite uso comercial y modificacion, pero no se ofrece garantia alguna sobre el contenido.
- El repositorio tiene 0 descargas registradas y 77 likes; el mantenimiento depende de un unico autor y las versiones cambian con frecuencia, lo que puede romper configuraciones existentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nohurry/sillytavern
- Preset Nightfall v1.0.1: https://huggingface.co/nohurry/sillytavern/blob/main/Presets/Nightfall-v1.0.1.json
- Anuncio Nightfall: https://www.reddit.com/r/SillyTavernAI/comments/1xx9nr0/experimental_preset_nightfall_v1
- Preset Voyage Universal v6.0.2: https://huggingface.co/nohurry/sillytavern/blob/main/Presets/Voyage-Universal-v6.0.2.json
- Anuncio Voyage v6: https://www.reddit.com/r/SillyTavernAI/comments/1xgcxcc/universal_preset_voyage_v6
- Preset Voyage Universal v5.1: https://huggingface.co/nohurry/sillytavern/blob/main/Presets/Voyage-Universal-v5.1.json
- Anuncio Voyage v5.1: https://www.reddit.com/r/SillyTavernAI/comments/1x5h8xt/universal_preset_voyage_v51
- Preset Voyage Universal v5: https://huggingface.co/nohurry/sillytavern/blob/main/Presets/Voyage-Universal-v5.json
- Anuncio Voyage v5: https://www.reddit.com/r/SillyTavernAI/comments/1x2m4oj/universal_preset_voyage_v5
- Preset Voyage Gemma 4 v4 exp1: https://huggingface.co/nohurry/sillytavern/blob/main/Presets/Voyage-Gemma4-v4-exp1.json
- Preset Voyage Gemma 4 v4 exp2: https://huggingface.co/nohurry/sillytavern/blob/main/Presets/Voyage-Gemma4-v4-exp2.json
- Preset Voyage Gemma 4 v4 exp3: https://huggingface.co/nohurry/sillytavern/blob/main/Presets/Voyage-Gemma4-v4-exp3.json
- Anuncio Voyage v4-exp: https://www.reddit.com/r/SillyTavernAI/comments/1wnana0/gemma_4_preset_voyage_v4exp
- Preset Eval Generic v1.0: https://huggingface.co/nohurry/sillytavern/blob/main/Presets/Eval-Generic-v1.0.json
- Anuncio Eval v1.0: https://www.reddit.com/r/SillyTavernAI/comments/1vpv8nk/generic_preset_eval_v1
- Preset Voyage Gemma 4 v3.0: https://huggingface.co/nohurry/sillytavern/blob/main/Presets/Voyage-Gemma4-v3.0.json
- Anuncio Voyage v3: https://www.reddit.com/r/SillyTavernAI/comments/1uvp500/gemma_4_preset_voyage_v3
- Preset Voyage Gemma 4 v2.0: https://huggingface.co/nohurry/sillytavern/blob/main/Presets/Voyage-Gemma4-v2.0.json
- Anuncio Voyage v2: https://www.reddit.com/r/SillyTavernAI/comments/1upgraz/gemma_4_preset_voyage_v2
- Modelo de referencia Gemma 4 31B IT QAT GGUF: https://huggingface.co/unsloth/gemma-4-31B-it-qat-GGUF
- Modelo de referencia Gemma 4 26B-A4B IT QAT GGUF: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-qat-GGUF
- Modelo de referencia Gemma 4 12B IT QAT GGUF: https://huggingface.co/unsloth/gemma-4-12B-it-qat-GGUF
- Modelo de referencia Gemma 4 E4B IT QAT GGUF: https://huggingface.co/unsloth/gemma-4-e4b-it-qat-GGUF
- Modelo de referencia Gemma 4 E2B IT QAT GGUF: https://huggingface.co/unsloth/gemma-4-e2b-it-qat-GGUF
