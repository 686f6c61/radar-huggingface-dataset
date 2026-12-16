# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r1

## Resumen

Checkpoint de ajuste fino por preferencias (KTO) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti dentro de un estudio de ajuste por preferencias nativo denominado `s01c_language_medium`. El objetivo es mejorar el rendimiento en matematicas de nivel escolar (GSM8K) en sundanes (`su`), un idioma de bajos recursos, sin degradar el rendimiento en ingles. Se trata de un artefacto de investigacion, no de un modelo de proposito general.

El ajuste se realizo con LoRA (r=16, alpha=32, modulos all-linear) y KTO (Kahneman-Tversky Optimization) sobre 345 pares de preferencias del dataset `sanggusti/gsm8k-su-rft-pairs`, con 3 epocas y longitud maxima de 3072 tokens. El resultado principal es una mejora de +6,67 puntos de exactitud en GSM8K en sundanes (de 0,2441 a 0,3108) manteniendo practicamente intacto el rendimiento en ingles (+0,23 puntos, de 0,7908 a 0,7930).

Su relevancia radica en demostrar que el ajuste por preferencias con LoRA sobre un modelo de 2B puede mejorar tareas de razonamiento matematico en un idioma de bajos recursos con un dataset muy pequeno (345 filas), aunque el nivel absoluto de exactitud en sundanes sigue siendo bajo (31,08 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (texto), segun tag `qwen3_5_text`; detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sundanes (`su`), segun el campo `language`; ingles evaluado como regresion |
| Licencia | MIT (segun la model card; campo de licencia de Hugging Face no disponible) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de texto de 2B parametros de la familia Qwen3.5. Sobre el se aplico un adaptador LoRA con rango 16, alpha 32, dropout 0,05 y modulos entrenables all-linear, incluyendo proyecciones de atencion (q_proj, k_proj, v_proj, o_proj), MLP (gate_proj, up_proj, down_proj) y proyecciones especificas del bloque recurrente/lineal del modelo base (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), lo que sugiere una arquitectura hibrida con componentes de atencion lineal o SSM en el base.

El entrenamiento uso KTO (`loss_type: kto`, beta 0,1) sobre 345 filas del dataset `sanggusti/gsm8k-su-rft-pairs` (revision `3dd765e0`), con batch efectivo de 4 (batch 2 x acumulacion 2), learning rate 5e-6, scheduler coseno con warmup del 3 %, 3 epocas, `max_grad_norm` 1,0, `weight_decay` 0,0 y `train_on_inputs` activado. Semilla 11. No se indica el numero total de tokens de entrenamiento ni si hubo etapas previas de SFT/RLHF mas alla del dataset de pares RFT.

## Capacidades

- Generacion de texto y razonamiento aritmetico de nivel escolar (GSM8K), con mejora especifica en sundanes.
- Razonamiento en ingles mantenido tras el ajuste (exactitud 0,7930 en GSM8K-en).
- Capacidad multilingue limitada: sundanes como idioma objetivo e ingles como idioma de referencia; no hay datos de otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- El checkpoint es un artefacto de investigacion; no se declaran capacidades conversacionales generales.

## Casos de uso

- Investigacion en ajuste por preferencias para idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 11, hiperparametros documentados) para estudiar KTO y LoRA sobre Qwen3.5-2B en sundanes.
- Evaluacion de regresion multilingue: util para medir cuanto degrada el ajuste en un idioma de bajos recursos el rendimiento en ingles, con split y scorer documentados (`numeric_match_locale`, temperatura 0,0, 2048 tokens maximos).
- Experimentos de destilacion de datos RFT: el dataset de 345 pares y el checkpoint permiten analizar la relacion entre cobertura del dataset (0,345) y ganancia en exactitud.
- Linea base para modelos tutores en educacion matematica en sundanes: aunque la exactitud es baja (31,08 %), puede usarse como referencia inicial en estudios de tutoria automatica en ese idioma.
- Analisis de sensibilidad a hiperparametros: el ledger de experimentos (`docs/experiments.md`) y las configuraciones de serie permiten replicar y variar beta, rango LoRA o epocas.
- Prototipado de pipelines de evaluacion con Wilson 95 %: el checkpoint y sus exportaciones de evaluacion sirven para validar infraestructura de benchmarking multilingue antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,7930 [0,770; 0,814] | 1319 | 0,7908 | +0,23 | `sanggusti/gsm8k-en@7b1298ef` |
| su | KTO nativo | 0,3108 [0,286; 0,336] | 1319 | 0,2441 | +6,67 | `sanggusti/gsm8k-su@f1708e79` |

Scorer `numeric_match_locale`, decodificacion con temperatura 0,0 y maximo de 2048 tokens. Intervalos de confianza Wilson al 95 %. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamano del repo es de 3,9 GB (incluye adaptador y artefactos); el recuento de parametros no esta verificado y no se infiere VRAM a partir de el.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: libreria `transformers` (pipeline `text-generation`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K su | GSM8K en | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r1 | No disponible (base 2B) | No disponible (entrenamiento 3072) | 0,3108 | 0,7930 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 0,2441 | 0,7908 | No disponible | Hugging Face |
| Otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es frente al modelo base Qwen/Qwen3.5-2B en los mismos splits. No hay datos de modelos comparables de terceros en la informacion disponible.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para el alcance.
- Exactitud absoluta baja en sundanes (31,08 %), insuficiente para uso en produccion sin validacion adicional.
- Dataset de entrenamiento muy pequeno (345 filas, cobertura 0,345), lo que limita la generalizacion.
- Riesgo de sobreajuste a la distribucion de GSM8K en sundanes y de degradacion en otras tareas no evaluadas.
- Sesgos conocidos: no documentados; al ser un ajuste sobre Qwen3.5-2B hereda los sesgos del base, no analizados aqui.
- Restricciones de licencia: MIT segun la model card, pero el campo de licencia de Hugging Face figura como no disponible; conviene verificar la licencia del modelo base antes de uso comercial.
- Idiomas: solo se documenta sundanes e ingles; no hay garantias en otros idiomas.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento, por lo que no debe asumirse su funcionamiento.
- Los intervalos de confianza Wilson al 95 % son amplios en sundanes ([0,286; 0,336]), lo que indica incertidumbre considerable en la mejora medida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluacion en sundanes: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
