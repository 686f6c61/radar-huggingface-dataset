# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r4

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r4` es un adaptador LoRA de preferencias entrenado con KTO (Kahneman-Tversky Optimization) sobre el modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como parte de un estudio de preference tuning nativo enfocado en idiomas de bajos recursos, en concreto el javanés (`jv`). El checkpoint corresponde a la configuracion `s01c_language_medium`, semilla 44, y se apoya en el dataset `sanggusti/gsm8k-jv-rft-pairs` (325 filas, revision fijada `0aacaf1a`).

El objetivo del modelo es mejorar la precision en aritmetica de nivel escolar (formato GSM8K) en javanés sin degradar el rendimiento en inglés, un equilibrio habitual cuando se hace fine-tuning en idiomas de bajos recursos. Segun la evaluacion del autor, el checkpoint sube la exactitud en javanés de 0,2350 a 0,2707 (+3,56 puntos) mientras mantiene la precision en inglés practicamente intacta (0,7908 a 0,7915, +0,08 puntos).

Es relevante ahora por dos motivos: por un lado, documenta de forma reproducible una receta de KTO con LoRA de rango 16 sobre un modelo de 2B, con todos los hiperparametros y revisiones de datos fijadas; por otro, sirve como referencia metodologica para quien quiera replicar preference tuning en lenguas minoritarias con recursos limitados. Se trata de un artefacto de investigacion, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) con adaptador LoRA |
| Parametros totales | No disponible (el recuento del repo no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | Javanés (`jv`) como idioma objetivo; evaluado tambien en inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA, libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5 con soporte de texto. El adaptador se aplica sobre todos los modulos lineales (`all-linear`), con una lista explicita que incluye `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`. El rango es `lora_r=16`, `lora_alpha=32` y `lora_dropout=0.05`.

El entrenamiento usa KTO (`loss_type=kto`) con `beta=0.1`, 3 epocas, `learning_rate=5e-6`, `lr_scheduler_type=cosine` con `warmup_ratio=0.03` y `scheduler_num_cycles=0.5`, `weight_decay=0.0`, `max_grad_norm=1.0` y `max_length=3072`. El batch efectivo es de 4 (`batch_size=4`, `per_device_batch_size=2`, `gradient_accumulation_steps=2`). Se entrena sobre las entradas (`train_on_inputs=True`). Los datos provienen del dataset `sanggusti/gsm8k-jv-rft-pairs`, con 325 filas y cobertura declarada de 0,325, en la revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`.

## Capacidades

- Generacion de texto conversacional en javanés e inglés, heredada del modelo base Qwen3.5-2B.
- Razonamiento aritmetico de nivel escolar (GSM8K) en javanés, objetivo principal del ajuste.
- Resolucion de problemas matematicos en formato de cadena de razonamiento, con evaluacion a temperatura 0,0 y hasta 2048 tokens de generacion.
- Mantenimiento del rendimiento en ingles tras el ajuste de preferencias (regresion medida de +0,08 puntos).
- Fine-tuning de preferencias con KTO, orientado a alinear respuestas sin pares de comparacion explicitos.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion en preference tuning multilingue: el checkpoint sirve como punto de comparacion reproducible para estudiar el efecto de KTO con LoRA en idiomas de bajos recursos, gracias a hiperparametros y revisiones de datos completamente fijadas.
- Evaluacion de regresion cross-lingue: util para medir cuanto degrada el ajuste en javanés el rendimiento en ingles de un modelo de 2B, con un protocolo de evaluacion (`numeric_match_locale`, Wilson 95%) ya definido.
- Generacion de respuestas matematicas en javanés para entornos educativos: el modelo puede resolver problemas aritmeticos de primaria en javanés, aunque con una exactitud del 27% que lo limita a prototipos y no a despliegue real.
- Base para experimentos de destilacion o RFT: al estar entrenado sobre pares RFT de GSM8K en javanés, puede usarse como generador de candidatos para filtrar y construir nuevos datasets de preferencias.
- Estudio de tecnicas de adaptacion eficiente: el adaptador LoRA de rango 16 sobre todos los modulos lineales es un ejemplo concreto para comparar configuraciones de LoRA (rango, alpha, dropout) en modelos pequenos.
- Benchmark interno de pipelines de evaluacion: el formato de exportacion de evaluaciones (`logs/<series>/<benchmark>/<lang>/<condition>/`) y el scorer `numeric_match_locale` pueden reutilizarse para validar infraestructura de evaluacion antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Evaluacion del autor con scorer `numeric_match_locale` (primario), temperatura de decodificacion 0,0, maximo 2048 tokens e intervalos de Wilson al 95%. La referencia base es el modelo base fijado evaluado en el mismo split; delta es la diferencia en puntos de exactitud.

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de eval |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,7915 [0,769, 0,813] | 1319 | 0,7908 | +0,08 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | Checkpoint KTO nativo | 0,2707 [0,247, 0,295] | 1319 | 0,2350 | +3,56 | `sanggusti/gsm8k-jv@2b92d78b` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repo es de 3,9 GB, pero el recuento de parametros no esta verificado y no se infiere VRAM a partir de el.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers (libreria declarada en la model card) y endpoints compatibles (`endpoints_compatible` en los tags). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni resultados de terceros con los que contrastar este checkpoint.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para el alcance; no esta pensado para produccion.
- Exactitud baja en javanés: 0,2707 sobre 1319 ejemplos, con intervalo de confianza [0,247, 0,295]. Aproximadamente tres de cada cuatro problemas se responden mal.
- Dataset pequeno: 325 filas con cobertura 0,325, lo que limita la generalizacion y aumenta el riesgo de sobreajuste al split de evaluacion.
- Riesgo de alucinacion: inherente a un modelo de 2B ajustado con preferencias sobre un dataset reducido; no hay evaluacion de fidelidad factual.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, aunque el caracter de artefacto de investigacion desaconseja su uso directo en produccion.
- Idiomas: el ajuste se centra en javanés; el rendimiento en otras lenguas distintas del ingles no esta medido.
- No se documentan capacidades de tool calling, agentes ni multimodalidad, por lo que no deben asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluacion en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
