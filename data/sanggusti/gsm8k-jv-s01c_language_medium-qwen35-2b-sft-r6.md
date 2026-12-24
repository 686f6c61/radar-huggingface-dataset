# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r6

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r6` es un checkpoint de ajuste fino mediante LoRA sobre `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` dentro de un estudio de preferencia nativa (serie `s01c_language_medium`). El objetivo es mejorar el rendimiento en razonamiento aritmetico de tipo GSM8K en javanes (`jv`), un idioma de bajos recursos, partiendo de un modelo base afinado en datos ingleses y sin ver ejemplos en javanes durante su entrenamiento original.

El checkpoint se obtiene con la tecnica RFT-SFT (rejection fine-tuning con SFT mediante LoRA) sobre 395 filas del dataset `sanggusti/gsm8k-jv-rft`, con semilla 66. Su valor principal es experimental: cuantifica en cuanto sube la precision en javanes al adaptar un modelo de 2B de parametros y cuanto se degrada en ingles, con intervalos de Wilson del 95 % y evaluacion reproducible.

La relevancia actual radica en que sirve como evidencia empírica de que un ajuste LoRA de bajo coste (r=16, alfa=32) puede aportar aproximadamente +5,9 puntos de precision en el idioma objetivo mientras apenas erosiona el rendimiento en ingles (-0,68 puntos). Es un artefacto de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-2B, tipo `qwen3_5_text`) |
| Parametros totales | no disponible (el recuento de parametros del hub figura sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | javanes (`jv`) como idioma objetivo de entrenamiento; multilingue segun el modelo base (lista exacta no disponible) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA ajustado sobre el modelo base `Qwen/Qwen3.5-2B`, una arquitectura de la familia Qwen3.5 cableada para text-generation. Los modulos entrenables cubren todas las capas lineales: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, asi como `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z` y `out_proj`, lo que indica que el modelo base incorpora modulos de state-space o hibridos ademas de atencion estandar.

El entrenamiento usó RFT-SFT (SFT sobre respuestas seleccionadas por rejection fine-tuning) con los siguientes hiperparametros: LoRA de rango 16, `lora_alpha` 32, dropout 0,05, tasa de aprendizaje 2e-4 con scheduler coseno, `warmup_ratio` 0,03, `max_grad_norm` 1,0, tres epocas, `batch_size` 4 y `train_on_inputs` activado. Los datos provienen del dataset `sanggusti/gsm8k-jv-rft` (revision `a3b0e16186670095c6ac4dccea555bd194ee2491`), con 395 filas y cobertura 0,395 segun la model card.

La evaluacion se realiza con el scorer `numeric_match_locale` en modo determinista (temperatura 0,0, 2048 tokens maximos). Las particiones de evaluacion estan ancladas en `sanggusti/gsm8k-en@675872dd`, `sanggusti/gsm8k-jv@2b92d78b` y `sanggusti/gsm8k-jv-pro1@7c93d442`.

## Capacidades

- Generacion de texto conversacional en javanes y en el resto de idiomas cubiertos por el modelo base.
- Resolucion de problemas aritmeticos de formato GSM8K (razonamiento multi-paso con respuesta numerica final).
- Capacidad de seguir instrucciones conversacionales tras el ajuste SFT.
- Capacidad multilingue heredada del modelo base Qwen3.5-2B, con regresion medida en ingles.
- Evaluacion determinista reproducible con scorer numerico por locale.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Investigacion en adaptacion de modelos para idiomas de bajos recursos: el checkpoint permite reproducir el experimento de RFT-SFT+LoRA sobre Qwen3.5-2B y comparar deltas de precision frente al modelo base.
- Benchmarking de olvido catastrofico: se puede evaluar la degradacion del rendimiento en ingles (-0,68 puntos segun la model card) para calibrar tecnicas de regularizacion en ajustes LoRA.
- Generacion de corpus sinteticos en javanes para razonamiento matematico: el modelo puede usarse para producir soluciones candidatas que luego se filtran por exactitud numerica.
- Prototipado de tutores de matematicas basicas en javanes con evaluacion reproducible mediante `numeric_match_locale`.
- Linea base de comparacion en estudios de preferencia nativa (RFT frente a DPO y otras variantes) dentro de la serie `s01c_language_medium`.
- Validacion de pipelines de evaluacion multilingue con intervalos de Wilson del 95 % y particiones ancladas.
- Experimentacion docente sobre transmision cero desde un idioma fuente (ingles) a un idioma objetivo (javanes) con un presupuesto de computo reducido.

## Benchmarks y rendimiento

| Evaluacion | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles (olvido) | 0,7839 [0,761; 0,805] | 1319 | 0,7908 | -0,68 |
| jv | Nativo (idioma de entrenamiento = idioma de evaluacion) | 0,2942 [0,270; 0,319] | 1319 | 0,2350 | +5,91 |
| jv (pro1) | Nativo en la reinstanciacion pro1 | 0,2654 [0,242; 0,290] | 1319 | 0,2085 | +5,69 |

Los intervalos indicados son intervalos de Wilson al 95 %. La evaluacion se ejecuto con el scorer `numeric_match_locale` a temperatura 0,0 y un maximo de 2048 tokens. Se trata de resultados frente al modelo base en las mismas particiones, no de comparaciones con modelos de terceros.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El tamano del repositorio (3,9 GB) no debe interpretarse como tamano de pesos del modelo.
- GPU recomendadas: no disponibles, al no figurar tamaños de pesos ni requisitos de memoria en la model card.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers (libreria declarada); los tags incluyen `endpoints_compatible`, lo que indica compatibilidad con inferencia gestionada del hub. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento GSM8K (jv) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r6` (este modelo) | no disponible | no disponible | 0,2942 (n=1319) | MIT | Hugging Face, 115 descargas |
| `Qwen/Qwen3.5-2B` (base de referencia) | no disponible | no disponible | 0,2350 (n=1319) | no disponible | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de la comparacion directa frente al modelo base en la model card; no hay datos suficientes para comparar con alternativas de terceros.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo etiqueta como `Research artifact; see the study reports for scope`, por lo que no debe usarse directamente en produccion.
- Precision absoluta baja en javanes (0,2654 a 0,2942), lo que se traduce en un riesgo alto de errores en razonamiento aritmetico fuera del conjunto de evaluacion.
- Riesgo de alucinacion propio de un modelo de 2B de parametros y de un ajuste SFT limitado a 395 filas.
- Regresion medible en ingles (-0,68 puntos), aunque pequena; puede ampliarse con otros datos o semillas.
- Contexto e idiomas exactos no documentados en la model card; no asumir soporte multilingue completo.
- Licencia MIT sin restricciones comerciales declaradas, pero el uso comercial no se recomienda dado el caracter experimental del checkpoint.
- No hay comparaciones con modelos de la misma categoria ni evaluaciones en otras tareas (codigo, tool calling, agentes).

## Enlaces

- Model card y pesos: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluacion (ingles): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion (javanes): https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion (javanes pro1): https://huggingface.co/datasets/sanggusti/gsm8k-jv-pro1
- Referencias a papers, blogs o repos adicionales: no disponibles en la informacion proporcionada.
