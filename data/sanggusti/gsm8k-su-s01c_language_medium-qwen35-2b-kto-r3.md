# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r3

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-kto-r3` es un checkpoint de ajuste fino por preferencias (KTO) derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti dentro de un estudio de "native preference tuning" (configuracion `s01c_language_medium`). El objetivo no es tanto crear un asistente generalista como medir el efecto de tecnicas de alineacion por preferencias sobre el razonamiento aritmetico en *su*, una lengua indonesia de bajos recursos, usando el conjunto `sanggusti/gsm8k-su-rft-pairs` (345 filas, cobertura 0.345).

El entrenamiento aplica LoRA (r=16, alpha=32, todas las capas lineales) con perdida KTO sobre el modelo base de 2B parametros, con semilla 33 y limpieza de formato "safetensors" compatible con `transformers`. El resultado reportado por el autor es una subida de +7,66 puntos de exactitud numerica en `su` (0,2441 base a 0,3207) y de +2,12 en ingles (0,7908 a 0,8120), medidos con el scorer `numeric_match_locale` y decodificacion greedy.

Es relevante porque documenta de forma reproducible un experimento de alineacion multilingue de bajos recursos, con hiperparametros, revision fijada del dataset y demos de evaluacion expuestos. Su interes es de investigacion: es un artefacto de estudio, no un modelo listo para produccion, y su fiabilidad en `su` sigue siendo baja (32 % de acierto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only `qwen3_5_text` (herencia de `Qwen/Qwen3.5-2B`), ajuste fino con LoRA |
| Parametros totales | No disponible con verificación; el modelo base es de 2B parametros |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | `su` (lenguaje declarado en la model card); evaluado ademas en ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`), tamano de repo 3,9 GB |
| Modelo base | `Qwen/Qwen3.5-2B` |
| Metodo de ajuste | KTO (preferencia), LoRA r=16, alpha=32, dropout=0,05, modulos all-linear |
| Dataset de entrenamiento | `sanggusti/gsm8k-su-rft-pairs` (345 filas, cobertura 0,345) |
| Semilla | 33 |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer causal de tipo `qwen3_5_text` de 2B parametros, y se adapta mediante LoRA con `r=16`, `lora_alpha=32`, `lora_dropout=0,05` y modulos objetivos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y `out_proj` mas `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, que corresponden a proyecciones de atencion lineal o de estado espacial. Se usa `train_on_inputs=True`, lo que implica que las perdidas tambien cubren tokens de entrada.

El ajuste emplea la perdida KTO con `beta=0,1`, `learning_rate=5e-06`, `n_epochs=3`, warmup del 3 %, planificador coseno con 0,5 ciclos, `max_length=3072`, `batch_size=4` efectivo (batch 2 por dispositivo, 2 pasos de acumulacion) y `max_grad_norm=1.0`. Los datos provienen de pares de preferencia generados sobre GSM8K en `su` (345 filas con revision de dataset fijada por hash). No se documenta un numero de tokens de entrenamiento ni la composicion del dataset fuente original, mas alla de las filas de pares de preferencia.

## Capacidades

- Razonamiento aritmetico de tipo problemas de palabra (GSM8K) en `su` y, con mejor rendimiento, en ingles.
- Generacion de texto conversacional y de formato cadena prompt-respuesta propio de GSM8K.
- Respuestas con cadena de razonamiento previa al resultado numerico, evaluadas con el scorer `numeric_match_locale`.
- Uso de etiquetas think del modelo base (la model card no las detalla, pero hereda del Qwen3.5-2B).
- Capacidad potencial de tool calling u otros modos del modelo base: no documentada en la model card.
- Capacidades de vision o audio: no disponibles; el modelo es de tipo texto.

## Casos de uso

- Investigacion sobre alineacion multilingue: reutilizar el checkpoint y sus hiperparametros (KTO, LoRA r=16, lr 5e-06) para reproducir o comparar contra el base en la misma particion de `gsm8k-su`.
- Estudio de "lenguaje nativo" vs. regresion en ingles: usar el par de metricas `su` (0,3207) e ingles (0,8120) para analizar si el ajuste por preferencias en una lengua de bajos recursos degrada capacidades en el idioma dominante.
- Base para experimentos de decodificacion: probar temperaturas, longitudes maximas o prompts con etiquetas think para entender por que el acierto en `su` es bajo (32 %) pese a la mejora de +7,66 puntos.
- Benchmark de pipelines de evaluacion: servir el modelo con vLLM o `transformers` y ejecutar el scorer `numeric_match_locale` para validar arneses de evaluacion antes de reutilizarlos en modelos mayores.
- Conjunto de datos de calibracion: los pares de preferencia de `gsm8k-su-rft-pairs` (345 filas) sirven como referencia para generar nuevos pares en otras lenguas de bajos recursos.
- Analisis de sesgos y errores numericos: extraer el conjunto de respuestas erroneas en `su` para estudiar donde falla el modelo base y el ajustado.

## Benchmarks y rendimiento

Evaluacion publicada por el autor, con scorer `numeric_match_locale`, decodificacion greedy (temperatura 0,0), `max_tokens=2048`, intervalos de confianza Wilson al 95 %:

| Eval | Condicion | Accuracy | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,8120 (IC 0,790–0,832) | 1319 | 0,7908 | +2,12 |
| su | Checkpoint KTO nativo | 0,3207 (IC 0,296–0,346) | 1319 | 0,2441 | +7,66 |

Datos de evaluacion: `sanggusti/gsm8k-en@675872dd` y `sanggusti/gsm8k-su@f1708e79`. No hay mas benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en el rango de unos 5-6 GB en fp16 para un modelo de 2B parametros, mas el espacio de KV para hasta 3072 tokens; no verificada por el autor.
- Con cuantizacion 4 bits (si se convierte a GGUF, no publicado): podria situarse en el rango de 1,5-2,5 GB, condicionado a la compatibilidad de la arquitectura `qwen3_5_text` con llama.cpp.
- GPU recomendadas: A100, H100 para evaluacion por lotes, o una RTX 3090/4090; tambien cabe en GPU de consumo con 8 GB o 12 GB, como RTX 3060 12 GB o RTX 4070, siempre en precision media y contextos moderados.
- Opciones de despliegue: `transformers` (libreria declarada), vLLM o TGI si la arquitectura esta soportada; llama.cpp/Ollama solo si existe conversion a GGUF compatible, no documentada en esta ficha.
- Latencia y throughput: no disponibles. El unico dato es el `max_tokens=2048` usado en la evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (KTO sobre Qwen3.5-2B) | 2B (base) | no disponible | GSM8K `su` 0,3207; `en` 0,8120 | MIT | Hugging Face, 142 descargas |
| `Qwen/Qwen3.5-2B` (base, referencia) | 2B | no disponible | GSM8K `su` 0,2441; `en` 0,7908 | La del base (no confirmada aqui) | Hugging Face |
| Otros checkpoint KTO de la serie `s01c_language_medium` (seed 33 y otras semillas) | 2B | no disponible | no disponible en esta ficha | MIT | Hugging Face |

No se dispone de modelos comparables equivalentes en `su` fuera del propio estudio. La unica comparacion documentada es contra el modelo base, evaluado en la misma particion.

## Limitaciones y advertencias

- Es un artefacto de investigacion ("Research artifact"); no se recomienda uso en produccion sin evaluacion adicional.
- El acierto en `su` es bajo (0,3207, IC 0,296-0,346); la mejora respecto al base es real pero insuficiente para tareas criticas.
- Posible sesgo de dataset: entrenamiento con solo 345 filas y cobertura 0,345, lo que puede inclinar al modelo hacia patrones concretos del conjunto.
- `train_on_inputs=True` puede amplificar la memorizacion de plantillas de prompt.
- No se documentan sesgos por genero, etnia o dialecto, ni evaluaciones de seguridad.
- La model card no aporta informacion sobre cuantizacion ni sobre formatos GGUF; no hay garantia de despliegue en llama.cpp u Ollama.
- El modelo hereda la licencia y las limitaciones de `Qwen/Qwen3.5-2B`; el ajuste se publica bajo MIT, pero la redistribucion comercial esta condicionada por la licencia del base.
- No hay datos de contexto efectivo ni de comportamiento fuera de la ventana de 3072 tokens.
- Las capacidades de tool calling o agentes no estan verificadas en este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluacion en `su`: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
