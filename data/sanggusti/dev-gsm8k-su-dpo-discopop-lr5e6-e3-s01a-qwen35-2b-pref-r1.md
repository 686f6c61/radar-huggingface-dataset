# sanggusti/dev-gsm8k-su-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-su-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1` es un checkpoint experimental de ajuste fino por preferencias derivado de `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como parte de un estudio de preference tuning nativo (serie `s01a_language_medium`) orientado a idiomas de bajos recursos, en concreto el idioma `su` (sundanes). El metodo empleado es DiscOpop, que combina DPO con una perdida SFT sobre la respuesta elegida, aplicado mediante LoRA sobre el modelo base.

El checkpoint se distribuye en formato safetensors con la libreria `transformers` y bajo licencia MIT. El repositorio ocupa 3.9 GB y registra 75 descargas y 0 likes en el momento de la consulta. Se trata de un checkpoint de desarrollo (pilot/smoke run), no de un modelo final, por lo que su valor es fundamentalmente de investigacion reproducible y de trazabilidad del estudio, no de uso en produccion.

Su relevancia actual reside en la escasez de modelos ajustados por preferencias para lenguas de bajos recursos como el sundanes, y en la documentacion abierta del pipeline (configuraciones de serie, pines de revision de datos y exportaciones de evaluacion) que permite auditar el experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (familia Qwen3.5, modelo de texto; detalles internos no disponibles en la informacion) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de los pesos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | `su` (sundanes) como idioma de entrenamiento; `en` evaluado; no disponible la lista completa de idiomas del modelo base |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

Metodo de ajuste: LoRA con `lora_r = 16`, `lora_alpha = 32`, `lora_dropout = 0.05`, aplicado sobre los modulos `o_proj`, `out_proj`, `in_proj_qkv`, `in_proj_b`, `gate_proj`, `k_proj`, `up_proj`, `v_proj`, `down_proj`, `in_proj_a`, `in_proj_z` y `q_proj`.

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un modelo de texto de la familia Qwen3.5 con arquitectura `qwen3_5_text` segun la etiqueta de `transformers`. Sobre ese base se aplica un adaptador LoRA (rango 16, alpha 32, dropout 0.05) entrenado con el metodo DiscOpop, que combina una perdida de optimizacion de preferencias (DPO) con una perdida de ajuste supervisado (SFT) sobre la respuesta elegida. El idioma de entrenamiento declarado es `su`.

No se registran en el repositorio los datos de entrenamiento de esta ejecucion ("Training data not recorded in the repo for this run"), ni el numero de tokens, ni la composicion del dataset, ni si hubo fases adicionales de RLHF o DPO mas alla del propio DiscOpop. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Los hiperparametros mas alla de la configuracion del adaptador no estan registrados, lo que limita la reproducibilidad exacta del run.

## Capacidades

- Generacion de texto en sundanes (`su`) y, segun la evaluacion, tambien en ingles (`en`).
- Razonamiento aritmetico y resolucion de problemas matematicos de tipo GSM8K, evaluado con el scorer `numeric_match_locale`.
- Ajuste por preferencias orientado a conversacion, segun la etiqueta `conversational`.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas a lo documentado (`su` y `en`); no disponible el resto.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion.

## Casos de uso

- Investigacion en preference tuning para lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para comparar DPO con SFT sobre elegido (DiscOpop) frente a otras variantes en sundanes, usando las exportaciones de evaluacion documentadas en `logs/<series>/<benchmark>/<lang>/<condition>/`.
- Evaluacion comparativa de adaptadores LoRA: al estar documentada la configuracion exacta del adaptador (rango, alpha, dropout y modulos objetivo), se puede replicar el ajuste sobre `Qwen/Qwen3.5-2B` y medir deltas frente a checkpoints hermanos de la misma serie.
- Generacion de respuestas en sundanes para tareas de aritmetica elemental: el modelo se evalua con `numeric_match_locale` sobre `gsm8k-su`, por lo que es adecuado para prototipos de tutoria matematica en ese idioma, siempre que se acepte su precision actual (0.2343 en dev).
- Punto de partida para ajuste posterior con datos propios: al ser un adaptador LoRA sobre un base de 2B, se puede continuar el entrenamiento con datos adicionales de sundanes sin partir de cero.
- Auditoria de pipelines de evaluacion multilingue: el repo incluye pines de revision de datos (`data/dataset_revisions.json`) y referencias al ledger de experimentos (`docs/experiments.md`), lo que permite reproducir las condiciones de evaluacion en `su` y `en`.
- Docencia y divulgacion sobre alineacion de modelos: el checkpoint ilustra de forma concreta como se aplica DPO combinado con SFT sobre elegido mediante LoRA en un modelo de 2B, con hiperparametros publicados.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale` (primario). Intervalos de confianza de Wilson al 95%. No hay referencia del modelo base disponible ("No base reference available (dev evals outside the matrix)").

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| su | dev eval (fuera de la matriz) | 0.2343 [0.212, 0.258] | 1319 | ? | ? | `sanggusti/gsm8k-su@f1708e79` |
| en | dev eval (fuera de la matriz) | 0.7900 [0.767, 0.811] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible. La decodificacion empleada en la evaluacion no esta registrada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros del repo no esta verificado y la informacion indica explicitamente que no se infiera el tamano de pesos ni la VRAM a partir de el. El tamano del repositorio es de 3.9 GB, dato que no debe interpretarse como requisito de memoria.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se publica para `transformers` con pesos safetensors y etiqueta `endpoints_compatible`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales conocidas.

| Modelo | Base | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Este checkpoint (`dev-gsm8k-su-dpo-discopop-...-qwen35-2b-pref-r1`) | `Qwen/Qwen3.5-2B` | no disponible | no disponible | MIT | LoRA + DiscOpop sobre `su`; checkpoint de desarrollo |
| `Qwen/Qwen3.5-2B` | — | no disponible | no disponible | no disponible en la informacion | Modelo base sin ajuste de preferencias |
| Otros checkpoints de la serie `s01a_language_medium` | `Qwen/Qwen3.5-2B` | no disponible | no disponible | MIT (segun este repo) | Variantes del mismo estudio; no disponibles en la informacion |

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): no esta pensado para produccion y su rendimiento en `su` es bajo (0.2343 de precision en dev, con intervalo de Wilson [0.212, 0.258]).
- Los datos de entrenamiento de esta ejecucion no estan registrados en el repositorio, lo que impide auditar la composicion del dataset y reproducir el entrenamiento con exactitud.
- Los hiperparametros mas alla de la configuracion del adaptador LoRA no estan registrados.
- No hay referencia del modelo base en la evaluacion, por lo que no se puede cuantificar el delta atribuible al ajuste.
- La decodificacion usada en la evaluacion no esta registrada, lo que afecta a la comparabilidad de los resultados.
- Sesgos conocidos: no disponible en la informacion.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de 2B ajustado con LoRA, el riesgo es relevante en tareas abiertas.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el idioma de entrenamiento es `su` y la evaluacion cubre `su` y `en`, sin datos del resto de idiomas del base.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` puede tener sus propias condiciones que deben verificarse antes de uso comercial.
- El recuento de parametros del repositorio no esta verificado; no deben extraerse conclusiones de memoria a partir del tamano de 3.9 GB.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-su-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluacion en sundanes: `sanggusti/gsm8k-su@f1708e79` (referenciado en la model card)
- Dataset de evaluacion en ingles: `sanggusti/gsm8k-en@7b1298ef` (referenciado en la model card)
- Referencias internas del estudio citadas en la model card (no se proporcionan URL): `configs/series/s01a_language_medium.yaml`, `data/dataset_revisions.json`, `logs/<series>/<benchmark>/<lang>/<condition>/`, `docs/experiments.md` seccion 3
