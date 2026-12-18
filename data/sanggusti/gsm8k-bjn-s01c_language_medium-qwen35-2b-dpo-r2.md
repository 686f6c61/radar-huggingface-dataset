# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r2

## Resumen

`sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r2` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoid) sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario `sanggusti` dentro de un estudio de ajuste fino por preferencias nativo. El objetivo del modelo es mejorar el rendimiento en tareas aritmeticas de tipo GSM8K en banjar (`bjn`), una lengua de Indonesia considerada de bajos recursos, sin degradar el rendimiento en ingles.

El ajuste se realizo mediante LoRA (rango 16, alpha 32) sobre todos los modulos lineales, con un conjunto de 422 pares de preferencia del dataset `sanggusti/gsm8k-bjn-rft-pairs`, durante 3 epocas y con una longitud maxima de 3072 tokens. Es un artefacto de investigacion orientado a validar metodologia de DPO en lenguas de bajos recursos, no un modelo de proposito general listo para produccion.

La relevancia actual radica en que documenta de forma reproducible (revisiones fijadas de dataset, hiperparametros completos y evaluacion con intervalos de Wilson) una mejora de +3,79 puntos de exactitud en banjar y +1,29 en ingles respecto al modelo base, un resultado modesto pero medido con rigor estadistico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B); el model card menciona modulos `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, compatibles con atencion hibrida/lineal, aunque no se detalla la arquitectura interna |
| Parametros totales | No disponible (el recuento de parametros del hub no esta verificado; el nombre indica un base de 2B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible como contexto nativo declarado; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican versiones GGUF ni cuantizaciones) |
| Idiomas soportados | Banjar (`bjn`) como idioma de entrenamiento; ingles (`en`) evaluado como control de regresion |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y aplica un adaptador LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos objetivo lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`). El ajuste por preferencias usa DPO con perdida sigmoid (`beta=0.1`), `learning_rate=5e-06`, `batch_size=4`, `gradient_accumulation_steps=4`, `per_device_batch_size=1`, 3 epocas, scheduler coseno con `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0`, `truncation_mode=keep_end` y `train_on_inputs=True`. La semilla es 22.

Los datos de entrenamiento son 422 filas del dataset `sanggusti/gsm8k-bjn-rft-pairs` (revision `ef600368cdfda4fadea303c982d21a5baa44e185`), con una cobertura declarada de 0.422. No se indica el numero total de tokens vistos ni la composicion completa del dataset mas alla del propio identificador. No se menciona RLHF adicional, destilacion ni decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en el formato del modelo base Qwen.
- Razonamiento aritmetico y resolucion de problemas de matematicas de nivel escolar (GSM8K) en banjar e ingles.
- Ajuste por preferencias orientado a mejorar la calidad de las respuestas en `bjn`.
- Soporte multilingue limitado al modelo base; el entrenamiento solo cubre `bjn` con control de regresion en `en`.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Investigacion academica en NLP de bajos recursos: sirve como punto de partida reproducible para estudiar el efecto del DPO sigmoid en lenguas con pocos datos, gracias a la trazabilidad de revisiones de dataset e hiperparametros.
- Evaluacion de regresion multilingue: permite medir cuanto se degrada o mejora el rendimiento en ingles al ajustar preferencias en banjar, con protocolo de evaluacion documentado (temperatura 0, max 2048 tokens, intervalos de Wilson).
- Experimentos de ablacion: al fijar semilla, configuracion de serie (`s01c_language_medium`) y dataset, se puede comparar con otros checkpoints de la misma serie cambiando solo un factor.
- Prototipos educativos de razonamiento matematico en banjar: util para generar y probar respuestas a problemas tipo GSM8K en contextos docentes locales.
- Base para ajuste adicional: al ser un adaptador LoRA sobre Qwen3.5-2B con licencia MIT, se puede continuar el ajuste o fusionar el adaptador para tareas concretas de bajo coste.
- Validacion de pipelines de evaluacion: el scorer `numeric_match_locale` y los splits fijados permiten usar el checkpoint como caso de prueba en infraestructura de evaluacion automatizada.

## Benchmarks y rendimiento

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| bjn | Checkpoint DPO-sigmoid nativo | 0.3829 [0.357, 0.409] | 1319 | 0.3450 | +3.79 | `sanggusti/gsm8k-bjn@87328ed9` |
| en | Regresion en ingles, checkpoint DPO | 0.8036 [0.781, 0.824] | 1319 | 0.7908 | +1.29 | `sanggusti/gsm8k-en@7b1298ef` |

Los intervalos son de Wilson al 95 %. El scorer es `numeric_match_locale` con temperatura 0.0 y 2048 tokens maximos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el aviso del hub indica que no se infiera tamano de pesos ni VRAM a partir del recuento de parametros. El repo ocupa 3.9 GB, lo que da una cota superior del espacio en disco necesario.
- GPU recomendadas: no disponibles en la informacion; por el nombre del base (2B) cabria esperar ejecucion en GPU consumer, pero no se confirma.
- Cabe en GPU consumer: no confirmado; no se publican cuantizaciones que permitan estimarlo con fiabilidad.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles segun los tags; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`gsm8k-bjn-...-qwen35-2b-dpo-r2`) | No disponible (base 2B) | No disponible (max_length 3072 en entrenamiento) | bjn 0.3829; en 0.8036 | MIT | Hugging Face (48 descargas) |
| `Qwen/Qwen3.5-2B` (base) | No disponible | No disponible | bjn 0.3450; en 0.7908 | No disponible en la informacion | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | MIT (segun este modelo) | Referenciados en el estudio, no detallados |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: el model card indica `pool_exclude` y una puntuacion LID por debajo del umbral de 0.90, por lo que la calidad de los datos en banjar no esta garantizada.
- El volumen de entrenamiento es muy reducido (422 filas), lo que limita la generalizacion.
- La exactitud en banjar es baja en terminos absolutos (0.3829), con un intervalo de confianza amplio.
- Riesgo de alucinacion propio de modelos de 2B ajustados con pocos datos; no se han publicado evaluaciones de fidelidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Uso comercial permitido por licencia MIT, pero el modelo es un artefacto de investigacion sin garantias de robustez en produccion.
- No hay cuantizaciones publicadas, lo que complica el despliegue en entornos con recursos limitados.
- El recuento de parametros del hub no esta verificado; no debe usarse para estimar VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluacion (bjn): https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
