# sanggusti/dev-gsm8k-min-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1` es un checkpoint experimental de ajuste fino por preferencias derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de preference tuning nativo sobre lenguas de bajos recursos (en concreto el idioma `min`, minangkabau). El modelo aplica un adaptador LoRA entrenado con el método DiscOpop, que combina una pérdida DPO con una pérdida SFT sobre la respuesta elegida, sobre el modelo base Qwen3.5-2B.

Su relevancia es acotada y de carácter investigador: no es un modelo de producción, sino un checkpoint de desarrollo (pilot/smoke run) destinado a medir el efecto del ajuste por preferencias en tareas aritméticas GSM8K en un idioma de bajos recursos. El autor reporta una precisión de 0,2760 en la evaluación de desarrollo en `min` y de 0,7756 en inglés sobre el mismo conjunto de 1319 ejemplos, lo que ilustra la brecha de rendimiento entre el idioma objetivo y el inglés.

Al tratarse de un adaptador LoRA sobre un modelo de 2B, el repo ocupa 3,9 GB y la licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`); adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se debe inferir el tamano de los pesos a partir de el) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF ni similares) |
| Idiomas soportados | `min` (minangkabau) segun la model card; el modelo base Qwen3.5-2B tiene cobertura multilingue, pero no se detalla en la informacion disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA (rango `lora_r` = 16, `lora_alpha` = 32, `lora_dropout` = 0,05) aplicado sobre el modelo base `Qwen/Qwen3.5-2B`. Los modulos objetivo del adaptador son `gate_proj`, `down_proj`, `up_proj`, `q_proj`, `out_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, lo que indica que el adaptador cubre tanto las proyecciones de atención como las de las capas lineales recurrentes/SSM del modelo base.

El método de entrenamiento es DiscOpop, descrito por el autor como una combinación de DPO (Direct Preference Optimization) con una pérdida SFT adicional sobre la respuesta elegida. El checkpoint pertenece a la serie `s01a_language_medium` del estudio de preference tuning nativo, con idioma de entrenamiento `min`. Los datos de entrenamiento no estan registrados en el repo para esta ejecucion, y los hiperparametros mas alla de la configuracion del adaptador tampoco se documentan. El autor lo etiqueta explicitamente como checkpoint de desarrollo (pilot/smoke run).

## Capacidades

- Generacion de texto conversacional en el idioma `min` (minangkabau), segun la etiqueta de idioma de la model card.
- Razonamiento aritmetico orientado a problemas tipo GSM8K, evaluado con el scorer `numeric_match_locale`.
- Evaluacion comparativa en ingles sobre el mismo conjunto de desarrollo, con precision reportada de 0,7756.
- Ajuste por preferencias (DPO + SFT sobre la respuesta elegida) como tecnica aplicada, no como capacidad funcional del modelo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se documenta `min` y la evaluacion en ingles; no se detalla el resto.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en preference tuning para lenguas de bajos recursos: el checkpoint sirve como punto de comparacion dentro de la matriz de experimentos del estudio `s01a_language_medium`, permitiendo medir el efecto de DiscOpop frente a otras condiciones sobre GSM8K en minangkabau.
- Evaluacion de la brecha de rendimiento entre idiomas: con resultados de 0,2760 en `min` y 0,7756 en `en` sobre 1319 ejemplos, es util para cuantificar la degradacion de un modelo de 2B al trasladar tareas aritmeticas a un idioma de bajos recursos.
- Reproduccion de experimentos de adaptadores LoRA: la configuracion del adaptador (rango 16, alpha 32, dropout 0,05, lista completa de modulos objetivo) esta documentada, lo que facilita reproducir o variar el ajuste sobre el mismo modelo base.
- Analisis de metodos de alineacion: al combinar DPO con perdida SFT sobre la respuesta elegida, el checkpoint permite estudiar el comportamiento de DiscOpop frente a DPO puro en un dominio acotado como GSM8K.
- Punto de partida para ajustes posteriores en `min`: al ser un adaptador LoRA sobre Qwen3.5-2B con licencia MIT, puede reutilizarse como inicializacion para experimentos adicionales en el mismo idioma.
- Validacion de pipelines de evaluacion: el uso del scorer `numeric_match_locale` con intervalos de Wilson al 95% y conjuntos de datos versionados (`sanggusti/gsm8k-min@d468efb6`, `sanggusti/gsm8k-en@7b1298ef`) lo hace adecuado como caso de prueba para infraestructura de evaluacion.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| min | dev eval (fuera de la matriz) | 0,2760 [0,253; 0,301] | 1319 | ? | ? | `sanggusti/gsm8k-min@d468efb6` |
| en | dev eval (fuera de la matriz) | 0,7756 [0,752; 0,797] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

Los intervalos son Wilson al 95 %. El scorer primario es `numeric_match_locale`. No hay referencia del modelo base disponible (las evaluaciones de desarrollo quedan fuera de la matriz), por lo que no se reportan deltas. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros del repo no esta verificado y el autor advierte de que no se infiera el tamano de los pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; depende del modelo base `Qwen/Qwen3.5-2B` y de la cuantizacion empleada, dato no documentado.
- Opciones de despliegue: el repo usa la libreria `transformers` y esta marcado como `endpoints_compatible`. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (LoRA sobre Qwen3.5-2B) | No disponible (adaptador sobre base de 2B) | No disponible | GSM8K dev: 0,2760 en `min`, 0,7756 en `en` (n=1319) | MIT | Hugging Face, 81 descargas |
| Qwen/Qwen3.5-2B (modelo base) | 2B (segun el nombre del modelo) | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |
| Otros checkpoints de la serie `s01a_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla del modelo base.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): el propio autor lo declara como tal, por lo que no debe tratarse como un modelo listo para produccion.
- Los datos de entrenamiento no estan registrados en el repo para esta ejecucion, lo que impide auditar la composicion del dataset.
- Los hiperparametros mas alla de la configuracion del adaptador no estan documentados.
- No hay referencia del modelo base en las evaluaciones de desarrollo, por lo que no se puede atribuir la mejora o el deterioro al ajuste por preferencias.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; en tareas aritmeticas con precision de 0,2760 en `min`, la fiabilidad es baja.
- Cobertura idiomatica limitada: solo se documenta `min` como idioma de entrenamiento y la evaluacion en ingles; el resto de idiomas del modelo base no se detalla.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia, no disponible en la informacion proporcionada, que debe verificarse antes de cualquier uso.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos ni requisitos de VRAM.
- El intervalo de confianza en `min` (0,253 a 0,301) refleja una precision baja y una dispersion no despreciable.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de evaluacion en `min`: `sanggusti/gsm8k-min@d468efb6`
- Conjunto de evaluacion en `en`: `sanggusti/gsm8k-en@7b1298ef`
