# WaveCut/Qwen3.8-27B-DSpine-b16-NInfer-all

## Resumen

WaveCut/Qwen3.8-27B-DSpine-b16-NInfer-all es un artefacto de decodificacion especulativa publicado por WaveCut para su fork NInfer-all del motor de inferencia NInfer. No es un modelo autonomo: empaqueta en formato `.ninfer` (version v3) el drafter DSpine de bloques de 16 posiciones que Tencent desarrollo para su modelo Qwen3.8-27B, y que se cargar junto a una instancia de Qwen3.8-27B para acelerar la generacion sin alterar las respuestas del modelo base.

El artefacto ocupa 2,4 GB en el repositorio y contiene un unico fichero de 2.434.027.008 bytes (2,27 GiB). El drafter tiene 2.025.912.064 parametros activos y reutiliza el embedding de tokens y la cabeza de salida de Qwen3.8-27B, de modo que solo aporta las capas de borrador. Su interes practico es inmediato para quien ya sirve Qwen3.8-27B con NInfer: el autor reporta entre 254 y 279 tok/s en una RTX 5090 segun el tipo de salida, y el artefacto se restringe a NInfer-all, que es el unico build que soporta drafter DSpine.

La ficha se publica bajo Apache-2.0 con 1.581 descargas y 2 likes en la fecha de consulta (actualizado el 24 de diciembre de 2026). La relevancia actual radica en que la decodificacion especulativa con borradores ligeros es la via mas consolidada para reducir la latencia por token en modelos de 27B desplegados en una sola GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter DSpine de 5 capas Qwen3 con ventana deslizante de 8.192 tokens y causalidad dentro del bloque de 16 posiciones |
| Parametros totales | 2.025.912.064 (el resto de parametros se comparte con Qwen3.8-27B: embedding de tokens y cabeza de salida) |
| Parametros activos | 2.025.912.064 (no es MoE) |
| Longitud de contexto | No disponible para el drafter; el modelo base Qwen3.8-27B no expone contexto en la informacion proporcionada |
| Tipos de cuantizacion | Q8 groupwise (grupos de 32 con escalas FP16) en proyecciones de capa y de caracteristicas; BF16 en el puente de codigos y sus tablas. Existe receta `dspine_bf16` completa en BF16 (4.056.043.008 bytes) pero el repo solo distribuye el fichero Q8 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` (NInfer v3), 2.434.027.008 bytes (2,27 GiB); conversion desde concretas de `tencent/Qwen3.8-27B-DSpine-b16` en la revision 5f54174d301dbca65d9aa4448dc47e56732d9a12 |

## Arquitectura y entrenamiento

DSpine (Zhang et al., "Draft in Parallel, Condition Through Depth: Adjacent Causal Injection for Speculative Decoding", arXiv 2609.36173) es un drafter que propone un bloque de 16 posiciones en una sola pasada. Su bloque consta de cinco capas Qwen3 con ventana deslizante de 8.192 tokens y causalidad limitada al interior del bloque, que consumen los estados ocultos del modelo base en las capas 1, 16, 31, 46 y 61. Tras cada capa, un puente de codigos de 1.024 dimensiones y rango 512 inyecta en cada posicion un mensaje proveniente de la posicion anterior, de modo que las posiciones del bloque se condicionan entre si sin dejar de generarse en paralelo. Una refinacion serial sobre los 16 mejores candidatos de la cabeza encadena los borradores propuestos. El drafter reutiliza el embedding y la cabeza de salida de Qwen3.8-27B, por lo que solo aporta 2.025.912.064 parametros propios.

La informacion disponible no detalla el dataset de entrenamiento, el numero de tokens, ni si Tencent aplico RLHF o DPO al drafter; para el modelo base Qwen3.8-27B tampoco se especifica el regimen de entrenamiento. La innovacion tecnica destaca frente a los drafters autoregresivos clasicos: al proponer bloques enteros en una pasada, el numero de ejecuciones del drafter se reduce a una por ronda de verificacion, y la verificacion quedan en manos del modelo base, por lo que la distribucion de salida es la del propio Qwen3.8-27B. El autor reporta que, con la receta BF16 y siete borradores en una RTX 5090, se mantenia el mismo numero de tokens aceptados por ronda pero la decodificacion fue un 9,1 % y un 7,8 % mas lenta en respuestas de codigo y prosa (254,1 y 155,3 tok/s frente a 279,5 y 168,5 tok/s con Q8), motivo por el que el repo distribuye solo Q8.

## Capacidades

- Generacion de borradores para decodificacion especulativa: propone hasta 15 tokens por ronda (bloque de 16 posiciones) que el modelo base Qwen3.8-27B verifica.
- No es un modelo autonomo: no genera respuestas finales ni puede usarse sin un modelo verificado de igual anchura oculta, vocabulario y numero de capas, porque NInfer rechaza combinaciones incompatibles.
- Depende de los estados ocultos del modelo base en las capas 1, 16, 31, 46 y 61, por lo que requiere una arquitectura compatible con Qwen3.8-27B.
- Compatibilidad declarada con el artefacto oficial `neroued/Qwen3.8-27B-NInfer` y con `WaveCut/Qwen3.8-27B-GSQ-RCO-IQ3_S-NInfer-all`; con fine-tunes del mismo tamano y vocabulario (abliterated, HauhauCS, MXFP8-CRACK) la carga esta permitida, pero la aceptacion de borradores no se ha medido.
- Sin soporte documentado de tool calling, agentes, vision, audio ni modo de pensamiento; esas capacidades pertenecen al modelo base.
- No esta documentada informacion multilingue, ni se han publicado benchmarks de calidad propios del drafter.

## Casos de uso

- Servicio de generacion de codigo con latencia baja: emparejar el drafter con Qwen3.8-27B en NInfer-all mediante `--spec dspine --draft-model` permite rondas de verificacion de hasta 16 tokens; el autor reporta 279,5 tok/s en una RTX 5090 para respuestas de codigo.
- Asistente de escritura y prosa en produccion: con la misma configuracion se reportan 168,5 tok/s en respuestas de prosa, util para interfaces conversacionales que penalizan el tiempo hasta el primer token y la fluidez.
- Evaluacion comparativa de motores de inferencia: el artefacto sirve como caso reproducible para medir el impacto de la decodificacion especulativa frente a decodificacion autoregresiva sobre un mismo modelo base y una misma GPU.
- Investigacion en decodificacion especulativa: util para estudiar la tasa de aceptacion de borradores bloque de 16 posiciones con puentes de codigos de rango 512 sobre Qwen3.8-27B y reproducir los resultados del articulo arXiv 2609.36173.
- Despliegue por cuantizacion: combinarlo con el artefacto `WaveCut/Qwen3.8-27B-GSQ-RCO-IQ3_S-NInfer-all` reduce la huella de VRAM del modelo verificado y mantiene la aceleracion del drafter en Q8.
- Entornos de desarrollo con Docker y GPU: la imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta) permite levantar el servidor con el drafter sin compilar el motor.
- Integracion en pipelines de CI/CD que requieran inferencia local rapida: usar NInfer-all en modo servidor y medir tokens aceptados por ronda por cada version de prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son los del autor en una RTX 5090 con siete borradores, comparando recetas de cuantizacion del drafter:

| Escenario | Q8 (repo) | BF16 | Diferencia |
|---|---|---|---|
| Respuestas de codigo | 279,5 tok/s | 254,1 tok/s | +9,1 % a favor de Q8 |
| Respuestas de prosa | 168,5 tok/s | 155,3 tok/s | +7,8 % a favor de Q8 |

En ambos casos el numero de tokens aceptados por ronda fue el mismo.

## Requisitos de hardware

- Huella del drafter: 2,27 GiB en disco y en memoria para el fichero Q8; la receta BF16 completa ocupa 4.056.043.008 bytes (aproximadamente 3,8 GiB).
- La VRAM total de inferencia depende del artefacto NInfer de Qwen3.8-27B que acompañe al drafter; no se ha publicado la cifra exacta. El modelo base tiene 27.000 millones de parametros y su cuantizacion determina el requisito.
- Existe un artefacto LLM cuantizado en IQ3_S (`WaveCut/Qwen3.8-27B-GSQ-RCO-IQ3_S-NInfer-all`) que reduce la huella del modelo verificado, orientado a GPUs consumer.
- Unica GPU con latencia y throughput publicados: RTX 5090 (279,5 tok/s en codigo y 168,5 tok/s en prosa con siete borradores). No hay datos publicados para A100, H100, RTX 4090 ni otras tarjetas.
- El drafter solo se ejecuta en NInfer-all (fork `iamwavecut/ninfer-all`, build desde `master`, soporte DSpine desde el PR #341). El NInfer original no lo soporta.
- Opciones de despliegue: binarios de GitHub Releases de NInfer-all o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (cuda12.9 para Pascal y Volta). La carga exige `--spec dspine --draft-model`. No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- La conversion desde el checkpoint de Tencent se realiza con `python -m tools.convert --model Qwen3.8-27B-DSpine-b16 --recipe dspine_q8 --device cpu --out Qwen3.8-27B-DSpine-b16-ninfer-v3.ninfer` desde un checkout de NInfer-all.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Ventana | Rendimiento en una RTX 5090 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| WaveCut/Qwen3.8-27B-DSpine-b16-NInfer-all (Q8) | Drafter DSpine, bloque de 16 | 2.025.912.064 | No disponible | 279,5 tok/s codigo; 168,5 tok/s prosa | Apache-2.0 | NInfer-all |
| Tencent DSpine-b16 (BF16, receta `dspine_bf16`) | Drafter DSpine | 2.025.912.064 | No disponible | 254,1 tok/s codigo; 155,3 tok/s prosa | No disponible en la informacion | Formato NInfer v3 via conversion |
| tencent/Qwen3.8-27B-DSpine-b16 | Checkpoint original | 2.025.912.064 en el drafter | No disponible | No disponible | No disponible | Hugging Face (revision 5f54174d301dbca65d9aa4448dc47e56732d9a12) |

No se dispone de informacion sobre otros drafters de bloques comparables ni sobre resultados del articulo arXiv 2609.36173 frente a drafters autoregresivos.

## Limitaciones y advertencias

- Dependencia total del fork: el artefacto no funciona en NInfer original ni en builds estables de NInfer-all sin DSpine. Requiere compilar desde `master` o usar las imagenes Docker del autor.
- Solo sirve con modelos de igual anchura oculta, vocabulario y numero de capas que Qwen3.8-27B; NInfer rechaza combinaciones incompatibles.
- Con fine-tunes de la misma talla y vocabulario (abliterated, HauhauCS, MXFP8-CRACK) la carga esta permitida, pero la tasa de aceptacion de borradores no se ha medido, por lo que la aceleracion puede degradarse.
- El artefacto no modifica la distribucion de salida: la calidad final corresponde al modelo base, no al drafter. Los sesgos o alucinaciones del modelo base no se corrigen por usar el drafter.
- El autor declara que el drafter no ha sido entrenado para fine-tunes: Tencent lo construyo para el modelo base.
- La licencia Apache-2.0 del artefacto no cubre necesariamente el modelo base ni el checkpoint original de Tencent, cuya licencia no figura en la informacion proporcionada.
- La informacion de idiomas no esta disponible para el drafter.
- Sin soporte documentado de tool calling, agentes, vision ni audio en el drafter.
- La receta BF16 mantiene la tasa de aceptacion pero ralentiza la decodificacion frente a Q8 en la RTX 5090 medida; solo se distribuye Q8.
- Los numeros de rendimiento provienen de una unica GPU (RTX 5090) y de sesiones del autor; no hay datos independientes publicados.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-27B-DSpine-b16-NInfer-all
- Modelo base: https://huggingface.co/tencent/Qwen3.8-27B-DSpine-b16
- Articulo DSpine: https://arxiv.org/abs/2609.36173
- Fork NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Pull request de soporte DSpine: https://github.com/iamwavecut/ninfer-all/pull/341
- NInfer original: https://github.com/Neroued/ninfer
- Artefacto oficial NInfer de Qwen3.8-27B: https://huggingface.co/neroued/Qwen3.8-27B-NInfer
- Artefacto IQ3_S: https://huggingface.co/WaveCut/Qwen3.8-27B-GSQ-RCO-IQ3_S-NInfer-all
- Contacto del autor para patrocinio: https://selit.ski/#contact
