# sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r8

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r8` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`, desarrollado por el usuario `sanggusti` como parte de un estudio de ajuste de preferencias nativo (serie `s01c_language_medium`). El objetivo del experimento es evaluar el rendimiento en tareas aritmeticas de tipo GSM8K en el idioma min (minangkabau, una lengua regional de Indonesia), un recurso de bajos recursos.

El modelo se entrena con la tecnica RFT-SFT (Rejection Fine-Tuning con Supervised Fine-Tuning) sobre el dataset `sanggusti/gsm8k-min-rft` (427 filas), con semilla 88. Se trata de un artefacto de investigacion orientado a medir la eficacia del ajuste LoRA en lenguas de bajos recursos, no de un modelo de proposito general.

Con 190 descargas y sin likes, su relevancia es acotada: sirve como referencia reproducible para investigadores que trabajan en adaptacion de modelos a lenguas minoritarias y en evaluacion de tecnicas de preferencia sobre modelos pequenos (3B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.2, derivado de `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base, no especificada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | min (minangkabau); el tag de idioma de la model card indica `min` |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y se ajusta con LoRA (r=16, alpha=32, dropout=0.05) sobre todos los modulos lineales (`up_proj`, `gate_proj`, `q_proj`, `o_proj`, `v_proj`, `k_proj`, `down_proj`). El entrenamiento usa RFT-SFT con 3 epocas, batch size 4, learning rate 2e-4, scheduler coseno con 0.5 ciclos, warmup ratio 0.03, weight decay 0.0, max grad norm 1.0 y `train_on_inputs=True`. La semilla es 88.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-min-rft` (revision `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`), con 427 filas y cobertura 0.427. El metodo RFT-SFT combina generacion de respuestas filtradas por recompensa (rejection sampling) con ajuste supervisado, una variante de preference tuning sin RL explicito. No se detalla la composicion del dataset ni si hubo etapas adicionales de DPO o RLHF.

## Capacidades

- Generacion de texto conversacional en min (minangkabau) y, por herencia del modelo base, en otros idiomas.
- Razonamiento aritmetico de tipo GSM8K (problemas de matematicas de primaria), evaluado con el scorer `numeric_match_locale`.
- Ajuste fino especifico para tareas de preferencia y respuestas de estilo conversacional.
- Capacidades multilingues heredadas del modelo base Llama 3.2 3B Instruct (no verificadas en la model card).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion proporcionada.

## Casos de uso

- Investigacion en adaptacion a lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar como el ajuste LoRA afecta el rendimiento aritmetico en minangkabau, comparando con el modelo base.
- Evaluacion de tecnicas de preference tuning: permite reproducir el experimento RFT-SFT con la configuracion documentada (r=16, alpha=32, 3 epocas) y comparar contra otras variantes de la serie `s01c_language_medium`.
- Generacion de respuestas aritmeticas en min: para tareas educativas o de evaluacion donde se necesite resolver problemas de matematicas elementales en minangkabau.
- Baseline para fine-tuning posterior: al estar en formato transformers/safetensors y con licencia MIT, puede reutilizarse como checkpoint intermedio en pipelines de ajuste adicional.
- Estudio de sesgos y degradacion multilingue: util para medir cuanto rendimiento general se pierde al especializar un modelo 3B en una lengua de bajos recursos.
- Prototipado de asistentes conversacionales en min: aunque limitado, permite experimentar con respuestas conversacionales en ese idioma antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| min | native, contrast base | 0.3882 [0.362, 0.415] (Wilson 95%) | 1319 | ? | ? | `sanggusti/gsm8k-min@d468efb6` |

Scorer `numeric_match_locale`, decoding temperature 0.0, max tokens 2048. No hay referencia del modelo base disponible (las evaluaciones dev quedan fuera de la matriz del estudio), por lo que no se puede calcular el delta frente al base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al derivar de un modelo de 3B, cabria esperar requisitos moderados, pero no se confirma el tamano efectivo de pesos.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no confirmado; no se especifica.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se documentan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r8` | No disponible (base 3B) | No disponible | 0.3882 en GSM8K-min (n=1319) | MIT | Hugging Face |
| `meta-llama/Llama-3.2-3B-Instruct` (modelo base) | 3B | No disponible en esta ficha | No disponible (sin referencia en el estudio) | Llama 3.2 Community License | Hugging Face |
| Otras variantes de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | MIT (segun este checkpoint) | No disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal ("Research artifact; see the study reports for scope"), por lo que no esta pensado para produccion sin validacion adicional.
- Precision aritmetica limitada: 0.3882 en GSM8K-min, con intervalo de confianza amplio [0.362, 0.415]; no es un modelo fiable para matematicas en produccion.
- Sin referencia del modelo base: no se puede cuantificar la mejora o degradacion respecto a `meta-llama/Llama-3.2-3B-Instruct`.
- Cobertura de datos baja: el dataset de entrenamiento tiene 427 filas y cobertura 0.427, lo que limita la generalizacion.
- Idiomas: solo se declara `min`; el rendimiento en otros idiomas no esta verificado y podria estar degradado tras el ajuste.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Sesgos conocidos: no documentados.
- Licencia MIT en el checkpoint, pero el modelo base tiene su propia licencia (Llama 3.2 Community License), que puede imponer restricciones adicionales para uso comercial; debe revisarse antes de desplegar.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r8
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
