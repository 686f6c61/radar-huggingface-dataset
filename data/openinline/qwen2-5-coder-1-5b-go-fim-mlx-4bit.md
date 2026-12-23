# OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit

## Resumen

OpenInline Go FIM 1.5B MLX-4bit es un checkpoint cuantizado en 4 bits para Apple silicon (formato MLX) de un modelo especializado en autocompletado de codigo Go mediante la tarea fill-in-the-middle (FIM). Lo desarrolla OpenInline y deriva de su propio modelo base BF16 `OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16`, a su vez ajustado sobre Qwen2.5-Coder-1.5B con LoRA ya fusionado en los pesos. El modelo predice una insercion corta de codigo a partir del texto que rodea al cursor, usando los tokens especiales `|fim_prefix|`, `|fim_suffix|` y `|fim_middle|`.

Su relevancia practica esta en el despliegue local: ocupa 868,6 MB en un unico `model.safetensors`, lo que permite ejecutar autocompletado en editores como VS Code sin servicio en la nube ni suscripcion, con la inferencia en la maquina del usuario. La version documentada es v0.4.0 y la evaluacion publicada por el autor muestra mejoras marginales frente a v0.3.0 en inserciones exactas (206/507 frente a 199/507), a costa de un error de parseo adicional (7/245 frente a 6/244).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen2.5-Coder-1.5B (familia qwen2) |
| Parametros totales | 1.5B (segun el identificador del modelo; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX); el autor publica tambien BF16, MLX-8bit, GGUF y LoRA |
| Idiomas soportados | No disponible (el modelo esta especializado en codigo Go) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 868,6 MB en un unico archivo) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen2, concretamente una adaptacion de Qwen2.5-Coder-1.5B mediante LoRA, que en este checkpoint ya esta fusionado en los pesos. El ajuste se orienta a la tarea fill-in-the-middle: el prompt se construye con el prefijo y el sufijo del codigo alrededor del cursor, y el modelo genera el fragmento intermedio. Los conjuntos de datos declarados en la model card son `OpenInline/OpenInline-FIM` y `sumpterc/go-fix-sft`; no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La cuantizacion a 4 bits se realiza con las herramientas de MLX para Apple silicon, reduciendo el uso de memoria frente a la version BF16. El autor advierte de que a 4 bits hay que revisar con especial cuidado nombres cortos, condiciones y literales, y recomienda MLX-8bit para tareas sensibles a hechos si la memoria lo permite.

## Capacidades

- Generacion de codigo Go en modo fill-in-the-middle: predice una insercion corta a partir del prefijo y el sufijo del cursor.
- Autocompletado inline en editores: integracion con la extension OpenInline para VS Code mediante un servidor local con endpoint `/v1` y plantilla `qwen`.
- Tarea de correccion de codigo Go: el dataset `sumpterc/go-fix-sft` sugiere ajuste sobre arreglos de codigo, aunque la model card no detalla esta capacidad por separado.
- Generacion de texto conversacional segun el pipeline declarado (`text-generation`, `conversational`).
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado de codigo Go en VS Code: el modelo se conecta a un servidor local oMLX y sugiere inserciones en el cursor; al ejecutarse en local, las peticiones no salen de la maquina del desarrollador.
- Relleno de expresiones y sentencias incompletas: dado un prefijo como `return a +` y un sufijo `}`, genera el fragmento intermedio (` b`), util para completar lineas a medio escribir.
- Completado de identificadores en contextos familiares: la evaluacion del autor mide aciertos en identificadores (68/96 en v0.4.0), lo que lo hace adecuado como asistente de nombres en codigo repetitivo.
- Entornos con restricciones de conectividad o privacidad: al no requerir servicio en la nube, encaja en equipos con codigo propietario que no puede enviarse a APIs externas.
- Prototipado de herramientas de edicion asistida: el formato FIM con tokens especiales permite construir integraciones propias de autocompletado sobre `mlx-lm`.
- Evaluacion comparativa de cuantizaciones: el autor publica chequeos entre BF16, MLX-8bit, MLX-4bit y GGUF, lo que sirve para medir el impacto de la cuantizacion en tareas de codigo.

## Benchmarks y rendimiento

Resultados publicados por el autor para este build (MLX-4bit, v0.4.0), con 600 prompts por build, decodificacion greedy y limite de 128 tokens:

| Check | v0.3.0 | v0.4.0 | Cambio |
|---|---:|---:|---:|
| Inserciones exactas | 199 / 507 | 206 / 507 | +7 |
| Identificadores | 65 / 96 | 68 / 96 | +3 |
| Hechos soportados | 13 / 144 | 14 / 144 | +1 |
| Errores de parseo (menor es mejor) | 6 / 244 | 7 / 245 | — |

Comparaciones adicionales del autor:

| Modelo | Resultado |
|---|---|
| Base MLX-4bit sin adaptar | 167 / 507 inserciones exactas; 45 errores de parseo en 245 chequeos |
| MLX-4bit v0.4.0 (hechos soportados) | 14 / 144 |
| MLX-8bit v0.4.0 (hechos soportados) | 26 / 144 |

Puntuacion OQS (comparacion en 1.5B MLX 8-bit, 2.096 casos Go puntuados):

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 42.9 | 42.7 |
| Go v0.3.0 | 45.3 | 45.3 |
| Go v0.4.0 | 47.5 | 47.5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 868,6 MB en 4 bits; el repo completo mide 3,5 GB, pero la inferencia solo necesita el archivo `model.safetensors` mas la sobrecarga de MLX.
- Hardware objetivo: Apple silicon (la libreria declarada es `mlx`); no hay soporte documentado para GPU NVIDIA en este checkpoint concreto.
- Cabe en equipos consumer Apple silicon con memoria unificada modesta; el autor no publica requisitos minimos de chip.
- Despliegue: `mlx-lm` con `stream_generate`, servidor oMLX con endpoint `/v1` y plantilla `qwen`, y extension OpenInline para VS Code. Existen variantes GGUF para otros entornos.
- Latencia: el autor define OQS-250 como la puntuacion que exige completar la decision en menos de 250 ms; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Go FIM 1.5B MLX-4bit | 1.5B | No disponible | OQS 47.5 (8-bit); 206/507 exactas (4-bit) | Apache 2.0 | Hugging Face, MLX |
| OpenInline Go FIM 1.5B MLX-8bit | 1.5B | No disponible | 26/144 hechos soportados frente a 14/144 del 4-bit | Apache 2.0 | Hugging Face, MLX |
| OpenInline Go FIM 1.5B BF16 | 1.5B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder Base | 1.5B | No disponible | OQS 42.9 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Alucinacion en huecos sin informacion suficiente: el autor indica que el modelo MLX 8-bit ofrecio texto en los 432 casos en que faltaba informacion requerida; el 4-bit puede comportarse de forma similar.
- Puede repetir expresiones o insertar codigo en sentencias ya correctas; hay que verificar nombres y condiciones contra el codigo circundante.
- La cuantizacion a 4 bits degrada tareas sensibles a hechos: 14/144 frente a 26/144 en 8-bit, con errores como unidades incorrectas o alternativas innecesarias.
- Los errores de parseo aumentaron de 6 a 7 respecto a v0.3.0; un parseo correcto no garantiza correccion semantica.
- Especializacion estrecha: el modelo esta ajustado para Go y FIM; no hay datos de rendimiento en otros lenguajes ni en generacion libre.
- No se documentan sesgos conocidos ni limitaciones de idioma.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit/blob/main/SHA256SUMS
- Documentacion: https://docs.openinline.dev/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Metodologia OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Dataset OpenInline-FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Dataset go-fix-sft: https://huggingface.co/datasets/sumpterc/go-fix-sft
