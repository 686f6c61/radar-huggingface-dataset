# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r8

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-sft-r8` es un adaptador LoRA de ajuste fino supervisado (SFT) con entrenamiento por refuerzo (RFT-SFT) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino de preferencias con configuracion de serie `s01c_language_medium` y semilla 88, orientado al idioma `su` (sunda) en un contexto de idiomas con pocos recursos.

El modelo resuelve un problema muy acotado: mejorar el rendimiento en aritmetica de nivel escolar (benchmark GSM8K) en sunda respecto al modelo base, aceptando un pequeno retroceso en ingles. El adaptador se entrena sobre 390 filas del conjunto `sanggusti/gsm8k-su-rft`, con LoRA de rango 16 y modulos lineales completos. Los resultados publicados muestran una mejora de +2,65 puntos de exactitud en sunda y de +5,38 puntos en la reinstanciacion `pro1`, frente a una perdida de -1,44 puntos en ingles.

Es relevante porque ejemplifica el ajuste fino economico (LoRA sobre un modelo de 2B) para locales de bajos recursos, con evaluacion reproducible, intervalos de confianza de Wilson y control explicito de olvido catastrofico mediante pruebas de regresion en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en `qwen3_5_text` (modelo base Qwen3.5-2B) con adaptador LoRA |
| Parametros totales | No disponible (el alcance del recuento no esta verificado; no se infiere a partir de la etiqueta del modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (artefacto de investigacion en safetensors; no consta soporte cuantizado) |
| Idiomas soportados | `su` (sunda) como idioma de entrenamiento; se evalua tambien en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adictivo a transformers) |

Hiperparametros de entrenamiento declarados: LoRA con `r=16`, `alpha=32`, `dropout=0.05`, modulos lineales completos, `learning_rate=0.0002`, `batch_size=4`, 3 epocas, scheduler coseno con 0.5 ciclos, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0` y `train_on_inputs=True`.

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA de ajuste fino supervisado seguido de refinamiento (RFT-SFT) aplicado sobre `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen 3.5. El adaptador se entrena con `target_modules` completos (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), lo que sugiere mecanismos de atencion hibrida o proyectores adicionales en el modelo base.

Los datos de entrenamiento consisten en 390 filas de `sanggusti/gsm8k-su-rft` (revision `aea949aa550a4a515552406caf98c40807848b02`), con una cobertura de 0.390 segun la model card. La evaluacion usa el scorer `numeric_match_locale` con temperatura 0.0 y un maximo de 2048 tokens. No se indica el numero de tokens totales de entrenamiento ni la composicion completa del dataset mas alla del recuento de filas. La configuracion de la serie (`s01c_language_medium`) sugiere una variable experimental centrada en el idioma con tamano de datos medio.

## Capacidades

- Generacion de texto autoregresiva de tipo conversacional, heredadas del modelo base Qwen3.5-2B.
- Resolucion de problemas aritmeticos de nivel escolar (GSM8K) en sunda, con mejora medida de +2,65 puntos sobre el base.
- Razonamiento numerico en ingles: el modelo mantiene 0,7763 de exactitud en GSM8K ingles pese al ajuste en sunda.
- Formato conversacional (`conversational`) y soporte de prompts chat si el base lo aporta.
- No hay informacion en la model card sobre tool calling, vision, audio, agentes, thinking mode ni soporte multilingue general; no disponible.

## Casos de uso

- Investigacion en ajuste fino con bajos recursos: sirve como ejemplo reproducible de LoRA SFT+RFT sobre un modelo de 2B para un idioma local, con splits, semilla y ledger de experimentos documentados.
- Evaluacion de olvido catastrofico: util para medir cuanto se degrada el ingles (-1,44 puntos en GSM8K) al adaptar a sunda, y calibrar estrategias de regularizacion o mezcla de datos.
- Prototipo de tutoria matematica en sunda: el modelo puede usarse localmente para generar respuestas paso a paso a problemas aritmeticos en un idioma con poca cobertura, con la cautela de que la exactitud es solo del 27,07 %.
- Reproduccion de lineas base para benchmarks locales: el checkpoint actua como referencia de comparacion (`pro1` y sunda nativa) para otros experimentos de la misma serie `s01c_language_medium`.
- Generacion de datos sinteticos de evaluacion: util para construir conjuntos de entrenamiento o de test en sunda a partir de las salidas del adaptador, con verificacion posterior.
- Aplicacion en despliegues ligeros sobre GPU de consumo: el base de 2B y un adaptador LoRA permiten ejecutar el modelo en portatiles o estaciones con GPU modesta, no disponible en cifras exactas.
- Estudio de preferencias y SFT para idiomas locales: el adaptador se puede combinar con otros LoRA de la misma serie para analizar efectos de datos y rango.

## Benchmarks y rendimiento

Evaluacion publicada en la model card, con scorer `numeric_match_locale`, temperatura 0.0, maximo 2048 tokens e intervalos de Wilson al 95 %.

| Evaluacion | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles (control de olvido) | 0.7763 [0.753, 0.798] | 1319 | 0.7908 | -1.44 |
| su | Nativo (idioma de entrenamiento y eval coinciden) | 0.2707 [0.247, 0.295] | 1319 | 0.2441 | +2.65 |
| su (pro1) | Nativo sobre la reinstanciacion `pro1` | 0.2638 [0.241, 0.288] | 1319 | 0.2100 | +5.38 |

Los deltas estan expresados en puntos de exactitud respecto a la linea base evaluada en el mismo split. Las mejoras en sunda son modestas en terminos absolutos (exactitudes por debajo del 30 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base es Qwen3.5-2B, pero no se publica un calculo especifico de VRAM para el adaptador.
- GPU recomendadas: no disponible; con un base de 2B se espera compatibilidad con GPU de consumo, pero no hay datos confirmados en la ficha.
- Cabe en GPU de consumo: no disponible con cifras; el tamano del repo es de 3,9 GB, aunque corresponde al paquete completo del checkpoint, no a una estimacion verificada de memoria.
- Opciones de despliegue: compatible con el pipeline `transformers` (`text-generation`, tag `endpoints_compatible`). No hay informacion sobre vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K (su) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r8` | No disponible (base Qwen3.5-2B + LoRA) | No disponible | 0.2707 (delta +2.65) | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | No disponible aqui (2B por nombre) | No disponible | 0.2441 | No disponible en esta ficha | Hugging Face |
| `sanggusti/gsm8k-su-pro1` | No disponible | No disponible | 0.2100 (referencia de reinstanciacion) | No disponible | Hugging Face |

No se dispone de datos de comparativas con modelos externos de la misma categoria y tamano en la informacion proporcionada; la comparacion relevante es con el propio modelo base y con la reinstanciacion `pro1`.

## Limitaciones y advertencias

- Es un artefacto de investigacion; el autor lo declara como tal y remite a los informes del estudio para el alcance completo.
- La exactitud en sunda es baja en terminos absolutos (27,07 %), lo que limita su uso directo en produccion.
- El ajuste produce una perdida de 1,44 puntos en ingles (0,7763 frente a 0,7908), es decir, olvido parcial del dominio previo.
- No hay informacion sobre sesgos, toxicidad, alucinacion ni seguridad, no disponible.
- El dataset de entrenamiento es pequeno (390 filas), lo que reduce la cobertura de contextos y tipos de problema.
- Solo se evalua el idioma sunda y la regresion en ingles; no hay garantias sobre otros idiomas.
- Licencia MIT declarada en la model card; se debe verificar la compatibilidad con la licencia del modelo base antes de uso comercial.
- No se publican requisitos de hardware, latencia ni soporte de cuantizacion, lo que complica planificar despliegues.
- Los parametros del adaptador y la verificacion del recuento no estan confirmados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r8
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft (revision `aea949aa550a4a515552406caf98c40807848b02`)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjuntos de evaluacion citados: `sanggusti/gsm8k-en@675872dd`, `sanggusti/gsm8k-su@f1708e79`, `sanggusti/gsm8k-su-pro1@3dfc5940`
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
