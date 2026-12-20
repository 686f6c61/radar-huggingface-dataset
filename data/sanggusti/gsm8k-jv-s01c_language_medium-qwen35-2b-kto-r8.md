# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r8

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r8` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) con LoRA sobre el modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario sanggusti como artefacto de investigacion dentro de un estudio de preferencia nativa denominado `s01c_language_medium`, orientado a mejorar el rendimiento en matematicas de nivel escolar (GSM8K) en javanes (`jv`), un idioma de bajos recursos.

El modelo se entrena sobre el dataset `sanggusti/gsm8k-jv-rft-pairs` (325 filas, cobertura 0.325) y se evalua con el scorer `numeric_match_locale` sobre GSM8K en ingles y javanes. La relevancia actual radica en que explora si el ajuste por preferencias con datos escasos puede mejorar el razonamiento aritmetico en idiomas de bajos recursos sin degradar significativamente el rendimiento en ingles.

Se trata de un adaptador LoRA de investigacion con licencia MIT, no de un modelo listo para produccion. El repositorio ocupa 3.9 GB y la model card lo etiqueta explicitamente como "research artifact".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, arquitectura hibrida segun el identificador `qwen3_5_text`; detalles completos no disponibles) |
| Parametros totales | No disponible (modelo base Qwen3.5-2B; el recuento del adaptador no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | Javanes (`jv`) como idioma objetivo; evaluado tambien en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador LoRA sobre Qwen/Qwen3.5-2B) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA (r=16, alpha=32, dropout=0.05, `all-linear`) aplicado sobre `Qwen/Qwen3.5-2B`. Los modulos objetivo incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y los modulos de proyeccion `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`, lo que sugiere una arquitectura base con componentes hibridos (posiblemente atencion lineal o SSM) ademas de atencion estandar.

El entrenamiento emplea KTO (Kahneman-Tversky Optimization) con `beta=0.1`, `learning_rate=5e-6`, 3 epocas, batch efectivo de 4 (batch 2 x acumulacion 2), `max_length=3072`, scheduler coseno con `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0` y `train_on_inputs=True`. La semilla es 88. Los datos provienen de `sanggusti/gsm8k-jv-rft-pairs` (revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`), con 325 filas y cobertura 0.325.

## Capacidades

- Generacion de texto conversacional en javanes (`jv`) e ingles (`en`).
- Razonamiento aritmetico de nivel escolar (GSM8K), con evaluacion especifica en ambos idiomas.
- Ajuste por preferencias mediante KTO, orientado a alinear respuestas con pares de preferencia.
- Capacidad multilingue limitada: el estudio evalua regresion en ingles y mejora en javanes.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).
- No se documenta soporte de system prompts ni plantillas de chat especificas mas alla de la del modelo base.

## Casos de uso

- Investigacion academica sobre ajuste por preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible dentro del estudio `s01c_language_medium`, con semilla y revisiones fijadas.
- Evaluacion de tecnicas KTO con datos escasos: con 325 filas y LoRA r=16, es un caso de estudio de como escalar preferencias en idiomas con pocos datos.
- Experimentos de regresion multilingue: permite medir cuanto se degrada el rendimiento en ingles (delta +0.76 puntos) al optimizar para javanes.
- Generacion de respuestas aritmeticas en javanes para validacion de pipelines de evaluacion con `numeric_match_locale`.
- Base para estudios de ablacion sobre hiperparametros de KTO (beta, learning rate, epocas) en modelos de 2B.
- Reproduccion de resultados: los pines de datos, configuracion de serie y ledger de experimentos permiten replicar el entrenamiento y la evaluacion.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0.7983 [0.776, 0.819] | 1319 | 0.7908 | +0.76 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | KTO nativo | 0.2805 [0.257, 0.305] | 1319 | 0.2350 | +4.55 | `sanggusti/gsm8k-jv@2b92d78b` |

Intervalos de confianza Wilson al 95%. Scorer `numeric_match_locale`, temperatura 0.0, max_tokens 2048. El delta se expresa en puntos de precision (checkpoint menos base).

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El modelo base es Qwen3.5-2B y el adaptador LoRA es ligero, pero el repositorio ocupa 3.9 GB, lo que sugiere pesos en precision alta del modelo base o artefactos adicionales.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano del base (2B), cabria esperar ejecucion en GPUs consumer de gama media-alta, pero no hay datos confirmados.
- Cabe en GPU consumer: no confirmado; depende de la cuantizacion del base, no documentada.
- Opciones de despliegue: `transformers` (libreria declarada) y `endpoints_compatible` segun tags. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (LoRA KTO sobre Qwen3.5-2B) | No disponible (base 2B) | No disponible (entreno 3072) | jv 0.2805, en 0.7983 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre) | No disponible | jv 0.2350, en 0.7908 | No disponible | Hugging Face |
| Otros checkpoints del mismo estudio (`s01c_language_medium`) | No disponible | No disponible | No disponible | MIT (presumible) | No disponible en la informacion |

No se dispone de datos de modelos comparables externos en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion ("research artifact"): no esta pensado para produccion.
- Precision baja en javanes (0.2805): incluso tras la mejora, el rendimiento absoluto es limitado.
- Dataset de entrenamiento muy pequeno (325 filas, cobertura 0.325): riesgo de sobreajuste y de generalizacion pobre.
- Riesgo de alucinacion en razonamiento aritmetico, especialmente fuera del dominio GSM8K.
- Capacidades multilingues no documentadas mas alla de javanes e ingles.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No se documentan cuantizaciones, plantillas de chat ni requisitos de despliegue.
- El recuento de parametros no esta verificado; no deben inferirse tamanos de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluacion (ingles): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion (javanes): https://huggingface.co/datasets/sanggusti/gsm8k-jv
