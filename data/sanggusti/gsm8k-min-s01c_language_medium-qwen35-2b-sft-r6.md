# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r6

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r6` es un checkpoint de ajuste fino mediante LoRA (RFT-SFT) sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de ajuste de preferencias nativo (configuracion `s01c_language_medium`, semilla 66). El objetivo del ajuste es mejorar el rendimiento en razonamiento aritmetico de nivel escolar (GSM8K) en idioma minangkabau (`min`), una lengua de bajos recursos de Indonesia.

El modelo se entrena sobre el dataset `sanggusti/gsm8k-min-rft` (427 filas, revision fijada) y se evalua con el scorer `numeric_match_locale` a temperatura 0.0 y un maximo de 2048 tokens. Los resultados muestran una mejora de +6,37 puntos porcentuales en la evaluacion nativa en `min` (0,3412 frente a 0,2775 del base) y de +8,49 puntos en la re-instanciacion `pro1`, a costa de una regresion de -3,56 puntos en ingles (0,7551 frente a 0,7908).

Es relevante como artefacto de investigacion reproducible sobre adaptacion de modelos pequenos (2B) a lenguas de bajos recursos mediante LoRA y ajuste supervisado con datos de recompensa (RFT), con evaluacion de olvido en el idioma original. No es un modelo de proposito general ni un lanzamiento de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; el nombre indica base de 2B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `min` (minangkabau) segun la model card; el base soporta otros idiomas no detallados |
| Licencia | MIT (segun la model card) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y aplica un ajuste fino con LoRA de rango 16 (`lora_r=16`), `lora_alpha=32`, `lora_dropout=0.05` y modulos entrenables `all-linear`, que incluyen proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`), MLP (`gate_proj`, `up_proj`, `down_proj`) y proyecciones especificas de atencion lineal/SSM (`in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `out_proj`). Esto sugiere que el base combina mecanismos de atencion con componentes de estado lineal, aunque la model card no detalla la arquitectura interna.

El entrenamiento usa 3 epocas, `batch_size=4`, tasa de aprendizaje 2e-4 con scheduler coseno, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0` y `train_on_inputs=True`. El dataset de entrenamiento es `sanggusti/gsm8k-min-rft` (427 filas, cobertura 0.427). El metodo se etiqueta como RFT-SFT (Rejection Fine-Tuning + Supervised Fine-Tuning) sobre LoRA. No se indica el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto y razonamiento aritmetico de nivel escolar (GSM8K) en minangkabau.
- Ajuste especifico para problemas de matematicas de primaria con respuesta numerica verificable.
- Capacidad multilingue limitada: el base Qwen3.5-2B soporta varios idiomas, pero el ajuste se centra en `min` y degrada el rendimiento en ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se documenta soporte de etiquetas think ni decodificacion especulativa.

## Casos de uso

- Investigacion en adaptacion de lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar como el ajuste LoRA sobre un modelo de 2B mejora GSM8K en minangkabau sin reentrenar el base completo.
- Evaluacion de olvido catastrofico: la comparativa ingles/min del propio autor permite medir el coste de adaptar a `min` sobre el rendimiento en ingles (-3,56 puntos), util para disenar estrategias de mitigacion.
- Generacion de tutores de matematicas basicas en minangkabau: el modelo puede resolver problemas aritmeticos de primaria en ese idioma, aunque con precision limitada (34,12 % en la evaluacion nativa).
- Benchmarking de metodos RFT-SFT: el checkpoint y sus hiperparametros documentados permiten replicar experimentos y comparar con otras semillas o configuraciones de la serie `s01c_language_medium`.
- Analisis de cuantizacion y despliegue en hardware modesto: al partir de un base de 2B, es candidato para pruebas de cuantizacion (aunque no se publican pesos GGUF) y despliegue en GPU de consumo.
- Estudio de sesgos y calidad en lenguas minoritarias: util para auditar como un modelo pequeno ajustado con 427 filas se comporta en un idioma de bajos recursos y detectar errores sistematicos.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0.0, max tokens 2048, intervalos Wilson al 95 %, n=1319 por condicion.

| Eval | Condicion | Precision | Base | Delta (pp) |
|---|---|---|---|---|
| en | Regresion en ingles (control de olvido) | 0,7551 [0,731; 0,778] | 0,7908 | -3,56 |
| min | Nativa (idioma de entrenamiento y evaluacion coincide) | 0,3412 [0,316; 0,367] | 0,2775 | +6,37 |
| min (pro1) | Nativa en re-instanciacion pro1 | 0,3268 [0,302; 0,353] | 0,2418 | +8,49 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros no esta confirmado y no se deben inferir tamanos de pesos ni VRAM a partir de el; el tamano del repo es de 3,9 GB.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el base nominal es de 2B, lo que en principio seria viable en GPU de consumo, pero no hay datos verificados.
- Opciones de despliegue: `transformers` (libreria declarada); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + LoRA RFT-SFT) | Base nominal 2B (no verificado) | No disponible | 0,3412 en `min`; 0,7551 en `en` | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre) | No disponible | 0,2775 en `min`; 0,7908 en `en` | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | Base nominal 2B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables de la misma categoria (ajuste LoRA de 2B a lenguas de bajos recursos) en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope". No esta pensado para produccion.
- Precision baja en la tarea objetivo: 34,12 % en `min`, insuficiente para uso fiable en atencion al usuario o sistemas automaticos de calificacion.
- Olvido en ingles: regresion de -3,56 puntos porcentuales en la evaluacion en ingles respecto al base.
- Datos de entrenamiento muy reducidos (427 filas), lo que limita la generalizacion y aumenta el riesgo de sobreajuste.
- Riesgo de alucinacion en razonamiento aritmetico: al ser un modelo de 2B ajustado con pocos datos, los pasos intermedios pueden ser incorrectos aunque la respuesta final coincida o no.
- Licencia MIT declarada en la model card, pero la licencia del modelo base `Qwen/Qwen3.5-2B` no se detalla en la informacion disponible; verificar antes de uso comercial.
- Idiomas: solo se documenta `min`; el comportamiento en otros idiomas no esta evaluado.
- Sin datos de contexto maximo, cuantizacion ni despliegue en produccion.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r6
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluacion en `min`: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion en `en`: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion `min-pro1`: https://huggingface.co/datasets/sanggusti/gsm8k-min-pro1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
