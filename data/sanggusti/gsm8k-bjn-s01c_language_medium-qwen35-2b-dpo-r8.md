# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r8

## Resumen

Checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoid) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti dentro de un estudio de ajuste fino con preferencias nativas (serie `s01c_language_medium`). El objetivo concreto es mejorar el rendimiento en tareas aritmeticas de tipo GSM8K en banjar (`bjn`), una lengua de Indonesia con pocos recursos, partiendo de pares de respuestas generados por el conjunto de datos `sanggusti/gsm8k-bjn-rft-pairs`.

El modelo se distribuye como adaptador LoRA (r=16, alpha=32, modulos lineales) sobre el base, con licencia MIT y formato safetensors para la libreria transformers. Su relevancia es metodologica: documenta un experimento reproducible de preferencia sobre una lengua de bajos recursos con evaluacion en la lengua objetivo y control de regresion en ingles, mostrando una mejora de +3,71 puntos en `bjn` y +0,91 en `en` respecto al base fijado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen3.5-2B (tipo `qwen3_5_text`); arquitectura interna del base no disponible en la informacion proporcionada |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado y no se infiere del tamano de pesos) |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible como spec del modelo; `max_length` de entrenamiento = 3072 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors del adaptador) |
| Idiomas soportados | `bjn` (banjar) como lengua de entrenamiento; evaluado tambien en `en` |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA, libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre todos los modulos lineales del base, con dropout 0,05. Los modulos objetivo incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y los proyectores internos `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, lo que sugiere un bloque con proyecciones internas de tipo SSM o hibrido, aunque la arquitectura exacta del base no se detalla en la informacion disponible.

El entrenamiento usa DPO con perdida sigmoid (`beta` = 0,1), learning rate 5e-6, scheduler coseno con `min_lr_ratio` 0,0 y 0,5 ciclos, warmup ratio 0,03, weight decay 0,0, `max_grad_norm` 1,0, batch efectivo de 16 (batch_size 4 x gradient_accumulation_steps 4, per_device_batch_size 1), 3 epocas, `max_length` 3072, truncamiento `keep_end` y `train_on_inputs` activado. Los datos provienen de `sanggusti/gsm8k-bjn-rft-pairs` (revision `ef600368cdfda4fadea303c982d21a5baa44e185`), con 422 filas y cobertura 0,422. La semilla es 88.

## Capacidades

- Generacion de texto conversacional en banjar (`bjn`) y en ingles, con registro de chat (`conversational`).
- Resolucion de problemas aritmeticos de estilo GSM8K, evaluada con el scorer `numeric_match_locale` (temperatura 0,0, max tokens 2048).
- Ajuste por preferencias orientado a mejorar la calidad de la respuesta en la lengua de bajos recursos objetivo.
- Capacidad multilingue limitada: el base Qwen3.5-2B tiene cobertura amplia, pero el adaptador solo se entrena en `bjn` y se controla la regresion en `en`.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Investigacion en ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible (configuracion, semilla, revisiones de dataset y evaluacion) para comparar metodos DPO en banjar frente a otros metodos de la serie `s01c_language_medium`.
- Evaluacion comparativa de adaptadores: permite medir el delta de precision frente al base Qwen/Qwen3.5-2B en el split `sanggusti/gsm8k-bjn@87328ed9` con intervalos de Wilson al 95 %, util para validar tecnicas de preferencia antes de escalar a lenguas con mas datos.
- Prototipado de tutores aritmeticos en banjar: con 0,3821 de precision en el split de evaluacion, puede usarse como componente de un sistema de generacion de pasos de resolucion en un entorno de investigacion, siempre con verificacion posterior.
- Control de regresion multilingue: al mantener 0,7998 de precision en GSM8K en ingles, el adaptador es adecuado para experimentos que requieren no degradar el rendimiento del base en ingles mientras se adapta a una lengua nueva.
- Base para destilacion o mezcla de adaptadores: el LoRA de rango 16 puede combinarse con otros adaptadores de la misma serie para estudiar el compromiso entre rendimiento en `bjn` y en `en`.
- Docencia y reproduccion de experimentos: la ficha de hiperparametros y la linea de linaje (`configs/series`, `data/dataset_revisions.json`, `logs/<series>/...`) permiten reproducir el entrenamiento en entornos academicos con GPU de gama media.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos de Wilson al 95 %. La referencia base es el modelo base fijado evaluado en el mismo split; delta en puntos de precision.

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| bjn | checkpoint DPO sigmoid | 0,3821 [0,356; 0,409] | 1319 | 0,3450 | +3,71 | `sanggusti/gsm8k-bjn@87328ed9` |
| en | regresion en ingles, checkpoint DPO | 0,7998 [0,777; 0,821] | 1319 | 0,7908 | +0,91 | `sanggusti/gsm8k-en@675872dd` |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra verificada; el repo ocupa 3,9 GB y contiene el adaptador LoRA, no los pesos completos del base.
- GPU recomendadas: no disponible en la informacion proporcionada. Al ser un adaptador sobre un modelo de 2B, el despliegue depende de la VRAM del base, que no se especifica.
- Cabe en GPU de consumo: no disponible; no se puede confirmar sin conocer el tamano de pesos del base.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles (`endpoints_compatible` en los tags). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de la misma serie ni mediciones de alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r8 | No disponible (adaptador LoRA sobre base 2B) | No disponible (max_length de entrenamiento 3072) | bjn 0,3821; en 0,7998 | MIT | Hugging Face, 84 descargas |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La lengua de entrenamiento `bjn` es provisional: el autor indica que queda por debajo del umbral de 0,90 de identificacion de idioma (`pool_exclude`), por lo que la calidad de los pares de preferencia puede ser irregular.
- Precision absoluta baja en banjar (0,3821), con un intervalo de Wilson de [0,356; 0,409]; no es adecuado para uso en produccion sin verificacion humana o un verificador simbolico.
- Riesgo de alucinacion en pasos intermedios de razonamiento aritmetico, especialmente fuera del dominio GSM8K.
- Cobertura de datos limitada: 422 filas con cobertura 0,422 en el dataset de entrenamiento.
- El adaptador solo se entrena en `bjn`; el comportamiento en otras lenguas distintas de `en` no esta evaluado.
- Licencia MIT: permite uso comercial, pero no se documentan clausulas adicionales del base Qwen/Qwen3.5-2B en la informacion disponible; conviene revisar la licencia del modelo base antes de desplegar.
- No se documentan capacidades de tool calling ni de agentes; no debe asumirse su disponibilidad.
- El recuento de parametros del repo no esta verificado y no debe usarse para estimar VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r8
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluacion en banjar: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
