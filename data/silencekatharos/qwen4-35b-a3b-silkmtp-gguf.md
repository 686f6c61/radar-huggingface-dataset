# SilenceKatharos/Qwen4-35B-A3B-SilkMTP-GGUF

## Resumen

SilkMTP es un asistente de decodificacion especulativa (draft model MTP) para el modelo Qwen4-35B-A3B, desarrollado por SilenceKatharos y publicado como dos ficheros GGUF independientes. No es un modelo generativo completo: el repositorio no contiene los pesos del modelo grande, solo el cabezal auxiliar que propone los siguientes tokens y que el modelo principal verifica en bloque. Su proposito es acelerar la inferencia sin cambiar la calidad del texto producido.

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B. SilkMTP reentrena ese asistente MTP para mejorar la tasa de aceptacion de las propuestas, e incorpora en una de sus variantes un modulo denominado SilkHead que reduce el espacio de vocabulario de 248.320 tokens a unos 2.000 candidatos antes de elegir, junto con una tabla de parada que decide cuando dejar de especular.

La relevancia practica es directa: en las mediciones del autor sobre una maquina AMD Strix Halo con Vulkan, la velocidad pasa de 58,3 tokens/s sin MTP a 78,0 tokens/s con el MTP original y a 109,4 tokens/s con SilkMTP, un incremento del 87,7 % respecto a la linea base. El proyecto es relevante porque la decodificacion especulativa es una de las pocas tecnicas que mejora el throughput en inferencia local sin degradar la distribucion de salida del modelo grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Asistente MTP (multi-token prediction) para transformer MoE; el modelo base Qwen4-35B-A3B es MoE |
| Parametros totales | 1.875.743.488 (1,88 mil millones) para el asistente; el modelo base tiene 35.000 millones |
| Parametros activos | No disponible para el asistente; aproximadamente 3.000 millones en el modelo base (nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; el asistente se distribuye en un unico fichero (1,36 GB y 1,32 GB). El modelo base se usa en UD-IQ4_XS, UD-Q4_K_XL y potencialmente Q5, Q6, Q8_0 |
| Idiomas soportados | Ingles y frances (segun metadatos del Hub); el modelo base puede soportar mas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

SilkMTP es un cabezal de prediccion multi-token entrenado como finetune del MTP original de Qwen4-35B-A3B. En decodificacion especulativa, el asistente propone varios tokens candidatos consecutivos y el modelo grande los verifica en una sola pasada, aceptando el prefijo correcto. El asistente de este repositorio se ha reentrenado para aumentar la tasa de aceptacion manteniendo la fidelidad de la distribucion de salida.

La variante principal incorpora SilkHead, una red ligera que filtra el vocabulario de 248.320 tokens a unos 2.000 candidatos antes de la seleccion final, y una tabla de parada (metadatos `draft_stop.*`) que indica cuando conviene dejar de proponer tokens. Estos componentes anaden tensores (`output_coarse*`) y metadatos que el llama.cpp oficial no reconoce, por lo que requieren una rama especifica del proyecto. La segunda variante, `head-plain`, elimina esos tensores y metadatos y es byte a byte identica en los 32 tensores restantes, siendo compatible con llama.cpp oficial en el commit `de66854b3`.

El autor reporta que, con los ajustes activados, la verosimilitud de 20.160 tokens de texto humano cambia en -0,0011 nat por token (intervalo de confianza del 95 %: -0,0033 a +0,0012), con un limite preestablecido de 0,01; en frances el cambio es de +0,0062 (+0,0025 a +0,0101), una perdida pequena cuyo extremo superior roza el limite. Con los ajustes desactivados, 20 de 20 textos fueron identicos al llama.cpp oficial.

## Capacidades

- Generacion de texto asistida: el asistente acelera la generacion del modelo base Qwen4-35B-A3B sin alterar la verificacion de cada token propuesto.
- Decodificacion especulativa con prediccion multi-token (MTP): propone hasta N tokens (configurable, por defecto 3 en las pruebas del autor) que el modelo grande valida en bloque.
- Reduccion de vocabulario mediante SilkHead: filtra de 248.320 a aproximadamente 2.000 candidatos antes de la seleccion final (solo en el fichero `head`).
- Parada adaptativa de la especulacion mediante la tabla `draft_stop.*` (solo en el fichero `head`).
- Compatibilidad con llama.cpp oficial en la variante `head-plain`.
- Soporte de inferencia en ingles y frances; el modelo base puede cubrir mas idiomas.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento propios: esas capacidades dependen del modelo base Qwen4-35B-A3B.
- No es un modelo conversacional autonomo: no genera texto por si mismo, solo propone tokens para el modelo grande.

## Casos de uso

- Inferencia local acelerada en hardware AMD Strix Halo: el caso medido por el autor, con llama.cpp compilado con Vulkan y la rama `silk`, pasa de 58,3 a 109,4 tokens/s en un solo flujo. Es el escenario principal y el unico con datos publicados.
- Servidores de chat de baja concurrencia: para un unico usuario o pocas peticiones simultaneas, la decodificacion especulativa reduce la latencia percibida de forma directa, ya que el cuello de botella es la generacion secuencial.
- Despliegue con llama.cpp oficial sin modificar el binario: usando `head-plain` y `--spec-type draft-mtp`, se obtiene un 52,7 % de mejora sobre la linea base sin MTP y un 14,2 % sobre el MTP original, segun la tabla del autor.
- Entornos con GPU de gama alta y cuantizaciones mayores: el autor verifico con UD-Q4_K_XL (36 GB) 106,2 tokens/s frente a 53,8 sin MTP en 12 preguntas, lo que sugiere utilidad en despliegues con mas memoria.
- Evaluacion de tecnicas de decodificacion especulativa: el repositorio incluye checksums SHA-256, comparativas con intervalos de confianza y un control de fidelidad, lo que lo hace util como referencia reproducible en investigacion sobre MTP.
- Generacion de texto en frances e ingles con requisitos de throughput: el asistente mantiene la distribucion de salida con una variacion de verosimilitud inferior al limite preestablecido en ingles, y ligeramente superior en frances.
- Integracion en pipelines de generacion por lotes de un solo flujo: cualquier carga donde el modelo grande sea el cuello de botella y no haya saturacion de batch puede beneficiarse del incremento de tokens/s.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Mediciones realizadas con una peticion a la vez, 52 prompts publicos a temperaturas 0 y 1 (208 respuestas por linea), en una maquina AMD Strix Halo con Vulkan, en una sesion del 23 de diciembre de 2026. Velocidades en tokens por segundo.

| Configuracion | tokens/s | Respecto a sin MTP | Respecto al MTP original |
|---|---|---|---|
| llama.cpp oficial (`de66854b3`), sin MTP | 58,3 | referencia | - |
| llama.cpp oficial, MTP original (Q4_K, 3 palabras) | 78,0 | +33,8 % [+26,6; +42,4] | referencia |
| SilkMTP, fichero 1, rama `silk` (`--silk`) | 109,4 | +87,7 % [+77,8; +100,1] | +40,3 % [+37,2; +43,5] |
| Fichero 2, llama.cpp oficial (otra sesion) | 89,0 | +52,7 % [+45,2; +61,8] | +14,2 % [+11,9; +16,2] |

Los corchetes indican intervalos de confianza del 95 %. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el asistente: aproximadamente 1,3-1,4 GB en el formato GGUF distribuido (ficheros de 1,36 GB y 1,32 GB). El modelo base Qwen4-35B-A3B en UD-IQ4_XS ocupa 32 GB en dos partes (20,5 GB + 11,5 GB) y en UD-Q4_K_XL 36 GB.
- GPU recomendadas: el autor solo ha medido en AMD Strix Halo con Vulkan. No hay mediciones en NVIDIA ni Apple.
- Cabe en GPU de consumo: el asistente si; el modelo base en IQ4_XS (32 GB) requiere al menos 32 GB de memoria, lo que excluye la mayoria de GPU consumer y apunta a placas con memoria unificada grande o GPUs de datacenter.
- Opciones de despliegue: llama.cpp oficial (commit `de66854b3`) con la variante `head-plain` y `--spec-type draft-mtp`; rama `silk` del proyecto (commit `5abeffe13`, compilada con `-DGGML_VULKAN=ON`) con `--silk` para la variante completa. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 58,3 tokens/s sin MTP, 78,0 con MTP original y 109,4 con SilkMTP en Strix Halo; 106,2 tokens/s frente a 53,8 sin MTP con UD-Q4_K_XL en 12 preguntas.
- Nota de compatibilidad: SilkHead (fichero 1) esta escrito para Vulkan; con CUDA o Metal se desactiva automaticamente, por lo que en esas plataformas la opcion recomendada es el fichero 2 con llama.cpp oficial.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Throughput medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SilkMTP (fichero 1) | Asistente MTP + SilkHead | 1,88 mil millones | No disponible | 109,4 tokens/s (Strix Halo) | Apache 2.0 | GGUF, rama `silk` |
| SilkMTP (fichero 2, plain) | Asistente MTP | 1,88 mil millones | No disponible | 89,0 tokens/s (Strix Halo) | Apache 2.0 | GGUF, llama.cpp oficial |
| MTP original de Qwen4-35B-A3B | Asistente MTP | No disponible | No disponible | 78,0 tokens/s (Strix Halo) | Apache 2.0 (segun modelo base) | Incluido con el modelo base |
| Sin MTP (linea base) | Modelo base | 35.000 millones (3.000 activos) | No disponible | 58,3 tokens/s (Strix Halo) | Apache 2.0 | GGUF en Unsloth |

La comparativa se limita a variantes del mismo modelo base, ya que no se han publicado datos frente a asistentes de otros modelos. No disponible informacion sobre alternativas de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene el modelo grande: es imprescindible descargar Qwen4-35B-A3B por separado (por ejemplo, la version UD-IQ4_XS de Unsloth).
- Las mediciones se realizaron en una unica maquina (AMD Strix Halo, Vulkan), con una peticion a la vez. No hay datos en NVIDIA, Apple ni en escenarios de alta concurrencia.
- SilkHead (fichero 1) solo funciona en Vulkan; con CUDA o Metal se desactiva automaticamente.
- El fichero 1 no es compatible con llama.cpp oficial: falla con `wrong number of tensors` por los tensores `output_coarse*` y los metadatos `draft_stop.*`.
- La fidelidad de la distribucion de salida se mantiene dentro del limite preestablecido en ingles, pero en frances el intervalo de confianza superior (+0,0101) roza el limite de 0,01, lo que indica una perdida pequena pero no descartable.
- El control de relectura a temperatura 0 no fue concluyente: el motor oficial ya difiere de si mismo en un 3,9 % de los tokens (3,4 % con MTP original, 3,3 % con SilkMTP).
- No se han publicado benchmarks de calidad (razonamiento, codigo, matematicas) para el asistente; su impacto en calidad depende del modelo base.
- No se ha probado con cuantizaciones Q5, Q6 ni Q8_0; el autor espera que funcionen pero requieren mas memoria y son mas lentas de leer.
- El asistente solo soporta ingles y frances segun los metadatos; el comportamiento en otros idiomas no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse tambien la licencia del modelo base Qwen4-35B-A3B.
- Riesgo de alucinacion: no aplica de forma directa al asistente, pero el modelo grande verifica cada propuesta, por lo que la calidad final es la del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SilenceKatharos/Qwen4-35B-A3B-SilkMTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion UD-IQ4_XS de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/UD-IQ4_XS
- Rama `silk` de llama.cpp: https://github.com/SilenceKatharos/llama.cpp/tree/silk
- Pagina de instalacion del proyecto: https://github.com/SilenceKatharos/SilkMTP/blob/main/docs/install.md
- Repositorio del proyecto SilkMTP: https://github.com/SilenceKatharos/SilkMTP
