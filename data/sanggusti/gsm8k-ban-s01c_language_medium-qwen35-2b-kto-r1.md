# sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-kto-r1

## Resumen
Checkpoint experimental de ajuste fino por preferencias (KTO) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti dentro de un estudio de preference tuning nativo para lenguas de bajos recursos. El entrenamiento se centra en el idioma `ban` (balines) y utiliza el conjunto de datos `sanggusti/gsm8k-ban-rft-pairs` (364 filas), orientado a tareas aritmeticas del estilo GSM8K traducidas o adaptadas a ese idioma.

Se trata de un adaptador LoRA (rango 16, alpha 32, todos los modulos lineales) entrenado con el algoritmo KTO durante 3 epocas y con una longitud maxima de 3072 tokens. Su relevancia es fundamentalmente metodologica: forma parte de una serie de experimentos que evalua como el ajuste fino por preferencias afecta al rendimiento en el idioma objetivo y cuanto degrada el rendimiento en ingles (regresion).

El modelo no esta pensado como un producto listo para produccion, sino como un artefacto de investigacion reproducible con linaje documentado (configuracion de serie, pines de revisiones de datos y registro de experimentos). La licencia es MIT y el repositorio ocupa 3,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el modelo base es Qwen/Qwen3.5-2B; el recuento de parametros del adaptador no se detalla) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible de forma explicita; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | `ban` (balines) como idioma objetivo; el modelo base tiene cobertura multilingue, pero no se detalla |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento
El checkpoint se construye sobre Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5, mediante un adaptador LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y `train_on_inputs=True`. Los modulos objetivo incluyen proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`) y proyecciones especificas de la arquitectura (`in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`), lo que sugiere componentes de atencion hibrida o lineal en el modelo base.

El ajuste se realiza con KTO (`loss_type=kto`, `beta=0.1`) sobre el dataset `sanggusti/gsm8k-ban-rft-pairs` (364 filas, revision fijada `c8727510...`), con `batch_size=4`, `gradient_accumulation_steps=2`, `per_device_batch_size=2`, `learning_rate=5e-06`, `lr_scheduler_type=cosine` con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0` y 3 epocas. La semilla es 11. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de su tamano en filas.

## Capacidades
- Generacion de texto conversacional en el idioma `ban` (balines) y, por herencia del modelo base, en otros idiomas.
- Resolucion de problemas aritmeticos de estilo GSM8K, con evaluacion especifica mediante el scorer `numeric_match_locale`.
- Razonamiento de un solo paso orientado a respuestas numericas; no se documenta modo de razonamiento extendido ni etiquetas think.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta vision, audio ni otras modalidades.
- Capacidad multilingue limitada al comportamiento heredado del modelo base; el entrenamiento se centra en `ban`.

## Casos de uso
- Investigacion en preference tuning para lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 11, configuracion `s01c_language_medium`) para medir el efecto de KTO frente a otros metodos en el idioma `ban`.
- Evaluacion de regresion multilingue: permite cuantificar cuanto degrada el ajuste en `ban` el rendimiento en ingles (se observa una caida de -3,41 puntos en GSM8K ingles), util para disenar estrategias de mitigacion del olvido catastrofico.
- Experimentos de aritmetica elemental en balines: util para estudiar la capacidad de modelos pequenos de resolver problemas numericos en idiomas con pocos datos.
- Baseline para estudios de adaptadores LoRA: la configuracion de hiperparametros y modulos objetivo esta completamente documentada, lo que facilita replicar o variar el experimento.
- Analisis de linaje y reproducibilidad: el repositorio incluye referencias a configuraciones de serie, pines de revisiones de datos y registro de experimentos, adecuado para auditorias metodologicas.
- Prototipado academico de evaluacion con scorer `numeric_match_locale`: util para validar pipelines de evaluacion con intervalos de Wilson al 95 % en conjuntos de 1319 ejemplos.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| ban | Checkpoint KTO nativo | 0,2183 [0,197; 0,241] | 1319 | 0,1827 | +3,56 | `sanggusti/gsm8k-ban@cfd6043c` |
| en | Regresion en ingles, checkpoint KTO | 0,7566 [0,733; 0,779] | 1319 | 0,7908 | -3,41 | `sanggusti/gsm8k-en@675872dd` |

Scorer `numeric_match_locale`, temperatura de decodificacion 0,0, maximo de 2048 tokens. Intervalos de confianza de Wilson al 95 %. El delta se expresa en puntos de precision respecto al modelo base evaluado en el mismo split.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base es de 2B parametros y el repositorio ocupa 3,9 GB, lo que sugiere que la inferencia en precision completa requiere del orden de 4-6 GB de VRAM; en cuantizacion de 4 bits podria caber en GPUs de consumo con 8 GB o menos, aunque no se documenta soporte de cuantizacion.
- GPU recomendadas: no disponible. Por el tamano del modelo base, GPUs de consumo como RTX 3060/4060/4090 serian suficientes para inferencia; para entrenamiento del adaptador se recomienda al menos una GPU con >= 16 GB.
- Cabe en GPU de consumo: probablemente si, en funcion de la cuantizacion y del contexto utilizado (hasta 3072 tokens), aunque no hay datos confirmados.
- Opciones de despliegue: `transformers` (libreria declarada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-kto-r1 | Base 2B + LoRA | 3072 (entrenamiento) | ban: 0,2183; en: 0,7566 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | ban: 0,1827; en: 0,7908 | No disponible en la informacion | Hugging Face |
| Otros checkpoints de la serie s01c_language_medium | Base 2B + LoRA | 3072 (entrenamiento) | No disponible | MIT (segun la serie) | No disponible |

La comparativa se limita al modelo base y a otros checkpoints de la misma serie de estudio; no se dispone de datos de modelos comparables externos en la informacion proporcionada.

## Limitaciones y advertencias
- Artefacto de investigacion: la propia model card advierte que es un "research artifact" y remite a los informes del estudio para conocer su alcance.
- Precision baja en el idioma objetivo: 21,83 % en GSM8K balines, insuficiente para uso en produccion sin validacion adicional.
- Regresion en ingles: el ajuste degrada el rendimiento en GSM8K ingles en 3,41 puntos, lo que indica olvido catastrofico parcial.
- Sesgos conocidos: no documentados, pero el modelo hereda los sesgos del modelo base y del dataset de preferencias.
- Riesgo de alucinacion: no evaluado; al ser un modelo pequeno (2B) con ajuste por preferencias sobre un dataset reducido (364 filas), el riesgo es relevante.
- Limitaciones de contexto e idioma: el entrenamiento usa `max_length=3072`; no se documenta la ventana de contexto efectiva del modelo base. La cobertura linguistica se limita a `ban` en el entrenamiento.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe respetarse.
- Caveat para produccion: el checkpoint es un adaptador LoRA; para desplegarlo es necesario cargarlo junto con el modelo base, lo que anade complejidad operativa.
- No se documenta soporte de tool calling, agentes ni multimodalidad, lo que limita su uso en pipelines modernos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-kto-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-ban-rft-pairs
- Dataset de evaluacion (ban): https://huggingface.co/datasets/sanggusti/gsm8k-ban
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
