# Spell-chest/gemma4-31b-hld-delta-sft-v2

## Resumen

Gemma 4 31B HLD Delta Checkpoint (Stage 2 Off-Policy SFT) es un checkpoint delta publicado por el usuario Spell-chest sobre el modelo base `google/gemma-4-31B`. No se trata de un modelo completo, sino de un conjunto de 142 tensores (10,25 GB) que implementan el modulo Adaptive Hierarchical Continuous Latent Stream (HLD) acoplado a un backbone Gemma 4 31B congelado al 100 %. La rama HLD se inserta tras la capa 18 y se fusiona antes de la capa 42 mediante un residuo `merge_alpha` inicializado a cero, una RMSNorm previa a la fusion y un `AdaptiveLatentRouter` con `R_max=3`.

El checkpoint corresponde a la etapa 2 de un ajuste supervisado off-policy sobre datos de codigo (config `fable_code` del dataset Fable 5.1, decontaminado), con evaluacion en `val_code_clean` y en `FineWeb-Edu` (`val_general_clean`). El entrenamiento se realizo sobre TPU con JAX/Flax, usando AdamW puro y manteniendo estrictamente congelado el tronco base de 30,7B parametros.

Su relevancia es fundamentalmente experimental: publica un mecanismo de decodificacion latente jerarquica aplicado a un modelo de 31B con licencia Apache 2.0, con trazabilidad completa de los runs de entrenamiento. Es un artefacto de investigacion (0 descargas, 0 likes en el momento de la consulta) y no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4) con modulo HLD: 10 bloques Gemma 4 clonados (6 globales + 4 sliding de rango medio) ramificando tras la capa 18 y fusionando antes de la capa 42 |
| Parametros totales | Tronco base de 30,7B congelado; checkpoint delta de 142 tensores (10,25 GB) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato Flax) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Flax (JAX/Flax NNX); repo de 10,3 GB |

## Arquitectura y entrenamiento

Sobre el backbone `google/gemma-4-31B` completamente congelado se acopla una rama HLD (Adaptive Hierarchical Continuous Latent Stream) formada por 10 bloques clonados de Gemma 4: 6 de atencion global y 4 de atencion sliding de rango medio. La rama se bifurca despues de la capa 18 del backbone y se reinyecta antes de la capa 42 mediante una suma residual con `merge_alpha` inicializado a cero, una RMSNorm premfusion y un enrutador `AdaptiveLatentRouter` con `R_max=3`. Que `merge_alpha` arranque en cero implica que en la inicializacion el modelo se comporta como el backbone puro y la contribucion de la rama HLD se aprende de forma incremental.

El entrenamiento corresponde a la etapa 2 de SFT off-policy con AdamW puro (beta1=0,9, beta2=0,95, weight decay=0,01) y el tronco de 30,7B estrictamente congelado. Los datos provienen de Fable 5.1 (`saidutta69/fable-5.1-premium-v2`, configuracion `fable_code`), decontaminado y tokenizado con el tokenizador de Gemma 4 31B; la validacion se realizo sobre `val_code_clean` y sobre `FineWeb-Edu` (`val_general_clean`). La ejecucion se llevo a cabo en TPU con el stack JAX/Flax NNX y se documenta en dos runs de W&B (pasos 1 a 450 y 450 a 700).

## Capacidades

- Generacion de texto y codigo en el dominio de datos de entrenamiento (Fable 5.1, configuracion de codigo).
- Decodificacion latente jerarquica adaptativa mediante el modulo HLD (enrutador con hasta `R_max=3`).
- Razonamiento multi-paso heredado del backbone Gemma 4 31B (no verificado en este checkpoint concreto).
- Capacidades multilingues: no disponibles / no documentadas para este checkpoint.
- Tool calling, function calling y agentes: no documentadas para este checkpoint.
- Vision, audio o modos de pensamiento: no disponibles en la informacion.

## Casos de uso

- Investigacion en decodificacion latente: reproducir y extender el mecanismo HLD sobre un backbone congelado para estudiar el efecto de la rama adaptativa frente a la linea base de Gemma 4 31B.
- Experimentos de ajuste parametrizable eficiente: usar el checkpoint delta (10,25 GB, 142 tensores) como punto de partida para nuevas rondas de SFT sin reentrenar el tronco de 30,7B.
- Evaluacion comparativa de arquitecturas: medir en `val_code_clean` y en `FineWeb-Edu` la ganancia de la rama HLD frente al backbone sin modular.
- Generacion asistida de codigo en entorno de laboratorio: el entrenamiento se ha realizado sobre la configuracion `fable_code`, por lo que es el dominio natural de evaluacion, siempre con validacion propia.
- Estudio de enrutado adaptativo: analizar el comportamiento de `AdaptiveLatentRouter` con `R_max=3` en funcion de la tarea y de la capa de fusion.
- Base para destilacion o fusion: integrar los bloques HLD entrenados en variantes propias del backbone dentro de investigacion con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo referencia conjuntos de validacion (`val_code_clean` y `val_general_clean` de `FineWeb-Edu`) y enlaces a runs de W&B, sin cifras de MMLU, HumanEval u otras metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion. El checkpoint delta ocupa 10,3 GB, pero debe cargarse junto al backbone `google/gemma-4-31B` de 30,7B parametros, dominando este ultimo el consumo.
- GPU recomendadas: no disponibles; el entrenamiento se documenta en TPU con JAX/Flax.
- Cabe en GPU consumer: no disponible; el tamano del backbone de 31B implicaria cuantizacion agresiva o offload, no documentada.
- Opciones de despliegue: JAX/Flax NNX (formato nativo del repo). vLLM, llama.cpp, Ollama o TGI no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma4-31b-hld-delta-sft-v2 (este) | Backbone 30,7B congelado + delta de 142 tensores (10,25 GB) | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| google/gemma-4-31B | 30,7B | no disponible | no disponible | no disponible en esta ficha | Hugging Face (modelo base) |
| Otras alternativas de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un checkpoint delta, no un modelo autonomo: sin el backbone `google/gemma-4-31B` no es utilizable.
- No hay resultados de benchmark publicados; no es posible afirmar mejora frente al modelo base.
- El entrenamiento se limita a un unico dataset (Fable 5.1, config `fable_code`), por lo que el dominio fuera de codigo no esta validado.
- No se documentan idiomas soportados, longitud de contexto ni cuantizaciones compatibles.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 30B: no cuantificado en esta ficha.
- Sesgos: no documentados por el autor; deben asumirse los del backbone Gemma 4 y los del dataset de ajuste.
- Uso comercial: la licencia declarada en el repo es apache-2.0, pero conviene verificar las condiciones del modelo base `google/gemma-4-31B`, que pueden ser mas restrictivas.
- Artefacto de investigacion sin adopcion (0 descargas, 0 likes) y sin pipeline declarado; no recomendado para produccion sin evaluacion propia.
- Formato Flax/JAX: requerira conversion si se quiere usar con runtimes de inferencia habituales (vLLM, llama.cpp, TGI).

## Enlaces

- Hugging Face: https://huggingface.co/Spell-chest/gemma4-31b-hld-delta-sft-v2
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Dataset de entrenamiento: `saidutta69/fable-5.1-premium-v2` (config `fable_code`)
- W&B run 1 (pasos 1-450): https://forge.coreweave.com/wandb/sp4ss-self/gemma4-31b-hld/runs/f089unle
- W&B run 2 (pasos 450-700): https://forge.coreweave.com/wandb/sp4ss-self/gemma4-31b-hld/runs/xbc26a3z
