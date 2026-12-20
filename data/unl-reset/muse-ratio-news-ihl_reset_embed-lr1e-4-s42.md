# unl-reset/muse-ratio-news-ihl_reset_embed-lr1e-4-s42

## Resumen

`unl-reset/muse-ratio-news-ihl_reset_embed-lr1e-4-s42` es un checkpoint experimental de tipo Llama publicado por el usuario `unl-reset` en el marco del benchmark MUSE (Machine Unlearning Six-way Evaluation) de `muse-bench`, orientado a la tarea de desaprendizaje (*unlearning*) sobre el dominio de noticias (`MUSE-News`). Se trata de un ajuste fino del modelo base `muse-bench/MUSE-news_target` con una tasa de aprendizaje de 1e-4, en la epoca 17, y con la variante de configuracion `ihl_reset_embed` (reinicio de embeddings dentro de un esquema de *influence-based / iterative hidden-layer* unlearning, segun la nomenclatura del autor).

El modelo tiene 6.738.415.616 parametros (aproximadamente 6,7 mil millones) en pesos safetensors, con un tamano de repositorio de 13,5 GB, lo que corresponde a pesos en precision de 16 bits. La licencia declarada es `llama2`, heredada del modelo base. No se proporcionan datos sobre longitud de contexto, idiomas soportados ni cuantizaciones publicadas.

Su relevancia es metodologica mas que de producto: sirve como evidencia reproducible de un experimento de desaprendizaje evaluado con el benchmark MUSE-News, y el propio autor advierte de que no garantiza la eliminacion de ningun dato concreto y de que la seleccion se hizo retrospectivamente sobre el benchmark, sin split de validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (familia `llama` en transformers) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repositorio) |
| Idiomas soportados | no disponible |
| Licencia | llama2 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Llama, segun el campo `architectures`/tag `llama` del Hub y la libreria `transformers`. El checkpoint es un *merged checkpoint* independiente derivado de `muse-bench/MUSE-news_target`, es decir, un modelo base ya ajustado al dominio de noticias del benchmark MUSE y posteriormente sometido a un procedimiento de desaprendizaje identificado como `ihl_reset_embed`, con reinicio de la capa de embeddings y tasa de aprendizaje 0,0001 durante 17 epocas.

El entrenamiento se realizo sobre el dataset `muse-bench/MUSE-News`. La model card indica que se cumple el umbral de retencion (*retain threshold satisfied: True*) y que la seleccion del checkpoint se hizo retrospectivamente sobre el benchmark, sin split de validacion independiente. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en el dominio de noticias, heredada del modelo base `MUSE-news_target`.
- Ajuste especifico para experimentos de desaprendizaje: el checkpoint incorpora el efecto del procedimiento `ihl_reset_embed` sobre los embeddings.
- Evaluacion dentro del benchmark MUSE-News, que mide retencion de conocimiento, olvido de datos objetivo y utilidad general.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el campo de idiomas del Hub esta vacio.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en desaprendizaje de modelos: el checkpoint sirve como punto de partida reproducible para comparar tecnicas de *machine unlearning* sobre el benchmark MUSE-News, ya que fija un procedimiento concreto (`ihl_reset_embed`, lr 1e-4, epoca 17) y una metrica de retencion declarada.
- Reproduccion de experimentos academicos: al ser un *merged checkpoint* independiente con licencia y base documentadas, permite verificar resultados de un pipeline de unlearning sin necesidad de reentrenar desde el modelo base.
- Analisis de degradacion por olvido: util para estudiar el compromiso entre olvido de datos objetivo y retencion de conocimiento general en un modelo de 6,7B de parametros.
- Evaluacion de robustez de benchmarks: permite auditar criticas metodologicas al benchmark MUSE, como la seleccion retrospectiva sobre el propio conjunto de evaluacion sin validacion independiente.
- Estudio de reinicio de embeddings: sirve para analizar el impacto de reiniciar la capa de embeddings en modelos Llama de ~6,7B y su efecto sobre la perplejidad y la retencion.
- Base para experimentos de comparacion con otros metodos de unlearning: al estar disponible en formato safetensors y libreria transformers, se puede cargar directamente con `AutoModelForCausalLM` y comparar frente a checkpoints alternativos del mismo benchmark.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente declara que se cumple el umbral de retencion (`Retain threshold satisfied: True`), sin cifras numericas asociadas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 13,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16-20 GB de VRAM para contexto corto.
- Cuantizacion en 8 bits: aproximadamente 7 GB de pesos, viable en GPUs consumer de 12-16 GB.
- Cuantizacion en 4 bits: aproximadamente 3,5-4 GB de pesos, viable en GPUs consumer de 8 GB o superiores.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16; RTX 3090/4080 (16 GB) o inferiores con cuantizacion.
- Cabe en GPU consumer: si, con cuantizacion en 8 o 4 bits; en fp16 requiere GPUs de 24 GB o mas.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp, Ollama o vLLM no estan documentados en la informacion disponible, aunque al ser formato safetensors de arquitectura Llama son convertibles a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `unl-reset/muse-ratio-news-ihl_reset_embed-lr1e-4-s42` | 6,74B | no disponible | Unlearning sobre MUSE-News | llama2 | Hugging Face (0 descargas, 0 likes) |
| `muse-bench/MUSE-news_target` | no disponible en la informacion | no disponible | Modelo base ajustado a noticias del benchmark MUSE | no disponible en la informacion | Hugging Face (modelo base declarado) |
| Otros checkpoints del benchmark MUSE-News | no disponible | no disponible | Variantes de unlearning | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento numerico con alternativas concretas.

## Limitaciones y advertencias

- El propio autor advierte de que este modelo experimental no garantiza la eliminacion de ningun dato especifico.
- La seleccion del checkpoint se realizo retrospectivamente sobre el benchmark, sin split de validacion independiente, lo que introduce riesgo de sobreajuste al conjunto de evaluacion y limita la validez de las conclusiones.
- La licencia `llama2` impone restricciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta; conviene revisar los terminos antes de cualquier despliegue en produccion.
- No se documentan idiomas soportados, longitud de contexto ni cuantizaciones oficiales, lo que dificulta planificar su integracion.
- Al ser un modelo derivado de un ajuste sobre noticias, es previsible un sesgo hacia el dominio periodistico y una menor calidad en tareas generales; no hay datos publicados que cuantifiquen esta degradacion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el procedimiento de reinicio de embeddings puede afectar a la coherencia del modelo.
- El repositorio presenta 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- No se han publicado resultados de benchmarks que permitan verificar las afirmaciones de retencion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unl-reset/muse-ratio-news-ihl_reset_embed-lr1e-4-s42
- Modelo base: https://huggingface.co/muse-bench/MUSE-news_target
- Dataset: https://huggingface.co/datasets/muse-bench/MUSE-News
- Organizacion del benchmark: https://huggingface.co/muse-bench
