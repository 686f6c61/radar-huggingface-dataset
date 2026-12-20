# sanggusti/dev-gsm8k-min-dpo-discopop-e3-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-dpo-discopop-e3-s01a-qwen35-2b-pref-r1` es un checkpoint de investigacion obtenido mediante ajuste fino con preferencias (DPO combinado con perdida SFT sobre la respuesta elegida, metodo denominado DiscOpop) sobre el modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario de Hugging Face `sanggusti` dentro de un estudio de ajuste fino nativo con preferencias (configuracion `s01a_language_medium`), orientado a idiomas de bajos recursos y, en concreto, al idioma `min` (minangkabau).

El proposito del checkpoint es servir como punto de evaluacion en tareas aritmeticas de tipo GSM8K, con datos de evaluacion en `min` y en ingles (`sanggusti/gsm8k-min` y `sanggusti/gsm8k-en`). No es un modelo de produccion: la propia model card lo describe como un checkpoint de desarrollo (pilot/smoke run) cuyos hiperparametros mas alla de la configuracion del adaptador no se registraron en el repositorio.

Por su naturaleza experimental y su tamano reducido (derivado de un modelo base de 2B), resulta relevante para investigadores que trabajan en alineacion con preferencias en lenguas de bajos recursos y en la transferencia de capacidades matematicas entre ingles y lenguas minoritarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura `qwen3_5_text` del modelo base; adaptador LoRA sobre `Qwen/Qwen3.5-2B`) |
| Parametros totales | No disponible (el recuento del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | `min` (minangkabau) como idioma de entrenamiento; evaluado tambien en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

Hiperparametros del adaptador LoRA registrados en la model card:

| Parametro | Valor |
|---|---|
| lora_r | 16 |
| lora_alpha | 32 |
| lora_dropout | 0.05 |
| target_modules | `o_proj`, `q_proj`, `down_proj`, `in_proj_qkv`, `in_proj_b`, `gate_proj`, `in_proj_a`, `k_proj`, `out_proj`, `in_proj_z`, `v_proj`, `up_proj` |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen 3.5 con arquitectura de transformer de texto identificada en los tags como `qwen3_5_text`. Sobre ese modelo base se aplica un adaptador LoRA con rango 16, alpha 32 y dropout 0.05, con modulos objetivo que incluyen proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y de las capas MLP (`gate_proj`, `up_proj`, `down_proj`), ademas de modulos internos (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`), lo que sugiere que el modelo base incorpora componentes adicionales de atencion o estado.

El metodo de ajuste es DiscOpop, descrito como DPO combinado con perdida SFT sobre la respuesta elegida. El entrenamiento se realizo en el idioma `min` dentro de la serie `s01a_language_medium`. La model card indica explicitamente que los datos de entrenamiento no quedaron registrados en el repositorio para esta ejecucion, por lo que no se dispone de informacion sobre numero de tokens, composicion del dataset ni uso de RLHF adicional.

## Capacidades

- Generacion de texto conversacional, segun los tags del repositorio (`conversational`, `text-generation`).
- Razonamiento aritmetico de tipo GSM8K, evaluado con el scorer `numeric_match_locale` en `min` y en `en`.
- Ajuste a preferencias mediante DPO, orientado a alinear respuestas con preferencias humanas en un idioma de bajos recursos.
- Capacidad multilingue limitada: entrenamiento en `min` y evaluacion en ingles; no se documentan otros idiomas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en alineacion con preferencias para lenguas de bajos recursos: el checkpoint sirve como referencia reproducible para comparar DPO con perdida SFT sobre la respuesta elegida (DiscOpop) frente a otros metodos en minangkabau, usando los datos de evaluacion publicados (`gsm8k-min`).
- Evaluacion de transferencia cross-lingue: permite medir cuanto de la capacidad aritmetica del modelo base en ingles se conserva tras el ajuste en `min`, comparando las precisiones en `min` (0.2798) y en `en` (0.7854) sobre el mismo conjunto de 1319 ejemplos.
- Punto de partida para experimentos de ajuste fino posteriores: al estar publicado como adaptador LoRA con licencia MIT, puede reutilizarse como inicializacion en estudios de ablacion de hiperparametros (rango, alpha, dropout) o de datos.
- Analisis de degradacion por ajuste fino: sirve para estudiar el olvido catastrofico en modelos de 2B cuando se ajustan en un idioma de bajos recursos, comparando la precision en `en` antes y despues del ajuste.
- Docencia y reproduccion de pipelines de DPO: el repositorio documenta la configuracion de serie, los pines de revision de datos y las exportaciones de evaluacion, lo que facilita reproducir el flujo completo en un entorno de investigacion.
- Validacion de pipelines de evaluacion numerica localizada: el scorer `numeric_match_locale` y los intervalos de Wilson al 95% publicados permiten validar herramientas de evaluacion para respuestas numericas en idiomas no ingleses.

## Benchmarks y rendimiento

Datos de evaluacion publicados en la model card (scorer `numeric_match_locale`, intervalos de Wilson al 95%, n = 1319 en ambos casos; no hay referencia del modelo base disponible):

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| min | dev eval (fuera de la matriz) | 0.2798 [0.256, 0.305] | 1319 | ? | ? | `sanggusti/gsm8k-min@d468efb6` |
| en | dev eval (fuera de la matriz) | 0.7854 [0.762, 0.807] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 3.9 GB, pero la model card advierte que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; al derivar de un modelo base de 2B, es plausible que quepa en GPU de consumo con cuantizacion, pero no hay datos confirmados en el repositorio.
- Opciones de despliegue: el repositorio declara compatibilidad con `transformers` y `endpoints_compatible`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card no incluye referencias al modelo base ni a otros checkpoints de la misma serie, y no se publican metricas de alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`dev-gsm8k-min-dpo-discopop-e3-s01a-qwen35-2b-pref-r1`) | No disponible | No disponible | GSM8K-min: 0.2798; GSM8K-en: 0.7854 | MIT | Hugging Face (63 descargas) |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): la model card advierte explicitamente que no es un modelo final y que los hiperparametros mas alla de la configuracion del adaptador no quedaron registrados.
- Datos de entrenamiento no registrados: no se puede auditar la composicion del dataset ni el numero de tokens utilizados.
- Sin referencia del modelo base: las metricas de evaluacion no incluyen la linea base (`Base: ?`, `Delta: ?`), por lo que no es posible cuantificar la mejora o el deterioro respecto a `Qwen/Qwen3.5-2B`.
- Precision baja en `min`: 0.2798 sobre 1319 ejemplos, muy inferior a la precision en ingles (0.7854), lo que indica una capacidad aritmetica limitada en el idioma de entrenamiento.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, aunque el modelo base `Qwen/Qwen3.5-2B` puede tener sus propias condiciones que deben verificarse por separado.
- Uso en produccion: no recomendado; el proposito declarado es la investigacion en ajuste fino con preferencias para lenguas de bajos recursos.
- Idiomas: solo se documenta `min` como idioma de entrenamiento y `en` en evaluacion; no hay garantias para otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-dpo-discopop-e3-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluacion en minangkabau: `sanggusti/gsm8k-min@d468efb6`
- Dataset de evaluacion en ingles: `sanggusti/gsm8k-en@7b1298ef`
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
