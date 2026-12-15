# WaveCut/Qwen3.8-27B-DSpine-b16-NInfer-v3

## Resumen

Qwen3.8-27B-DSpine-b16-NInfer-v3 es un artefacto de decodificacion especulativa (drafter) para el modelo Qwen3.8-27B de Tencent, empaquetado en formato NInfer v3 por el usuario WaveCut. No es un modelo generativo autonomo: es un modelo borrador que propone bloques de hasta 15 tokens por ronda, que luego son verificados por el Qwen3.8-27B principal, de modo que la salida final sigue siendo la del modelo grande. El drafter original lo desarrollo Tencent (DSpine, arXiv 2609.36173) y este repositorio es una conversion cuantizada del checkpoint oficial.

El artefacto ocupa 2,4 GB (2,27 GiB) y contiene 2.025.912.064 parametros, con proyecciones en int8 por grupos de 32 con escalas FP16 y el puente de codigos en BF16. La relevancia actual es que permite acelerar la inferencia de un modelo de 27B en GPUs de consumo (el autor reporta 279,5 tok/s en codigo y 168,5 tok/s en prosa sobre una RTX 5090 con siete borradores por ronda), a costa de una integracion muy especifica: solo funciona con el fork NInfer-all.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter especulativo DSpine: 5 capas Qwen3 con ventana deslizante de 8.192 tokens, inyeccion causal adyacente y puente de codigos (1.024-dim, rango 512) |
| Parametros totales | 2.025.912.064 (comparte embedding y cabeza de salida con el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana deslizante de 8.192 tokens en el drafter; el contexto efectivo lo fija el modelo base Qwen3.8-27B |
| Tipos de cuantizacion | Q8 en grupos de 32 con escalas FP16 para proyecciones; BF16 para el puente de codigos y sus tablas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (NInfer v3), 2.434.027.008 bytes |

## Arquitectura y entrenamiento

DSpine (Draft in Parallel, Condition Through Depth: Adjacent Causal Injection for Speculative Decoding) redacta un bloque de 16 posiciones en una sola pasada. Cinco capas Qwen3 leen los estados ocultos del modelo base en las capas 1, 16, 31, 46 y 61; tras cada capa, un puente de codigos escribe en cada posicion un mensaje procedente de la posicion anterior, y un refinamiento serial sobre los 16 mejores candidatos de la cabeza encadena los borradores. El drafter reutiliza el embedding de tokens y la cabeza de salida del modelo base.

El artefacto se obtiene convirtiendo el checkpoint oficial de Tencent en la revision `5f54174d301dbca65d9aa4448dc47e56732d9a12` con la receta `dspine_q8`. El autor indica que la receta `dspine_bf16` (4.056.043.008 bytes) mantiene los mismos tokens por ronda pero decodifica entre un 7,8 % y un 9,1 % mas lento en sus pruebas con RTX 5090, por lo que solo publica la variante Q8. NInfer rechaza el drafter si el modelo acompanante tiene otra anchura oculta, vocabulario o numero de capas. No hay informacion sobre el dataset de entrenamiento ni sobre el proceso de RLHF del drafter.

## Capacidades

- Generacion de borradores especulativos: propone hasta 15 tokens por ronda que el modelo Qwen3.8-27B verifica, manteniendo la distribucion de salida del modelo principal.
- Aceleracion de decodificacion autoregresiva en codigo y prosa, segun las mediciones del autor.
- Integracion con artefactos NInfer de Qwen3.8-27B: el oficial `groupwise-int` (neroued/Qwen3.8-27B-NInfer) y la variante GSQ-RCO IQ3_S de WaveCut.
- Compatibilidad declarada con fine-tunes del mismo tamano y vocabulario (abliterated, HauhauCS, MXFP8-CRACK), aunque la tasa de aceptacion en fine-tunes no esta medida.
- No es un modelo autonomo: no genera respuestas por si mismo, no soporta tool calling, agentes, vision ni audio.

## Casos de uso

- Servicio de inferencia de Qwen3.8-27B en produccion: desplegar el drafter junto al modelo principal con `--spec dspine --draft-model` para reducir la latencia por token en generacion de codigo, donde el autor mide 279,5 tok/s en una RTX 5090.
- Asistentes de programacion locales en GPU de consumo: el par modelo 27B cuantizado + drafter Q8 cabe en una unica GPU de gama alta (RTX 5090 en las mediciones), permitiendo un asistente de codigo sin infraestructura de servidor.
- Generacion de texto largo en prosa: el drafter mantiene 168,5 tok/s en prosa en el mismo entorno, util para resumenes y redaccion por lotes.
- Evaluacion de tecnicas de decodificacion especulativa: el repositorio sirve como referencia reproducible para comparar DSpine frente a otros drafters, con receta de conversion y sumas SHA256 documentadas.
- Pipelines de investigacion con NInfer-all: experimentar con distintas cuantizaciones del modelo base (groupwise-int, IQ3_S) manteniendo el mismo drafter, ya que NInfer lo carga junto a cualquier artefacto compatible de Qwen3.8-27B.
- Despliegue en contenedor: la imagen `ghcr.io/iamwavecut/ninfer-all` permite levantar el servidor `ninfer-serve` con el drafter sin compilar desde fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta mediciones de velocidad en una RTX 5090 con siete borradores por ronda:

| Metrica | Q8 (este repo) | BF16 (receta alternativa) |
|---|---|---|
| Tokens/s en codigo | 279,5 | 254,1 |
| Tokens/s en prosa | 168,5 | 155,3 |
| Tokens aceptados por ronda | no disponible | mismos que Q8 |

## Requisitos de hardware

- VRAM del drafter: aproximadamente 2,3 GiB para el archivo Q8 (2.434.027.008 bytes), mas el espacio del modelo base Qwen3.8-27B que corre en paralelo.
- GPU recomendadas: RTX 5090 (medicion del autor); no se han publicado pruebas en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, el drafter es pequeno, pero el modelo base de 27B cuantizado determina el requisito total de VRAM.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer, rama `master` con el PR #341) o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer upstream no lo soporta; llama.cpp, vLLM, Ollama y TGI no son compatibles con el formato `.ninfer`.
- Latencia y throughput: 279,5 tok/s en codigo y 168,5 tok/s en prosa sobre RTX 5090 con siete borradores por ronda (datos del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-DSpine-b16-NInfer-v3 (este) | 2,03B | 8.192 (ventana del drafter) | `.ninfer` v3 | Apache 2.0 | Solo NInfer-all; Q8 |
| tencent/Qwen3.8-27B-DSpine-b16 (original) | 2,03B | 8.192 | safetensors (inferido por el checkpoint) | no disponible | Requiere conversion con `tools.convert`; recetas `dspine_q8` y `dspine_bf16` |
| WaveCut/Qwen3.8-27B-GSQ-RCO-IQ3_S-NInfer-all | no disponible | no disponible | `.ninfer` | no disponible | Cuantizacion IQ3_S del modelo base, no un drafter; se usa junto a este |

No se dispone de datos de otros drafters comparables (EAGLE, Medusa) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el Qwen3.8-27B principal no produce respuestas; usarlo aislado no tiene sentido.
- Dependencia de un fork: solo funciona con NInfer-all; NInfer upstream no lee drafters DSpine y el resto de runtimes no soportan el formato `.ninfer`.
- Restriccion de compatibilidad estricta: NInfer lo rechaza si el modelo acompanante difiere en anchura oculta, vocabulario o numero de capas.
- Tasa de aceptacion no medida en fine-tunes (abliterated, HauhauCS, MXFP8-CRACK); Tencent construyo el drafter para el modelo base.
- Idiomas soportados no documentados en el repositorio.
- Licencia Apache 2.0 en el artefacto, pero la licencia del checkpoint original de Tencent no se detalla en la informacion disponible; conviene verificarla antes de uso comercial.
- El autor solicita patrocinio para costear las GPU de NInfer-all, lo que indica que el mantenimiento del fork depende de una sola persona.
- Riesgo de alucinacion y sesgos: no evaluables a partir de la informacion disponible, al ser un componente de decodificacion y no un modelo generativo independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-27B-DSpine-b16-NInfer-v3
- Modelo base (drafter original de Tencent): https://huggingface.co/tencent/Qwen3.8-27B-DSpine-b16
- Paper DSpine: https://arxiv.org/abs/2609.36173
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- PR #341 (soporte DSpine en NInfer-all): https://github.com/iamwavecut/ninfer-all/pull/341
- Artefacto oficial Qwen3.8-27B NInfer: https://huggingface.co/neroued/Qwen3.8-27B-NInfer
- Variante GSQ-RCO IQ3_S: https://huggingface.co/WaveCut/Qwen3.8-27B-GSQ-RCO-IQ3_S-NInfer-all
