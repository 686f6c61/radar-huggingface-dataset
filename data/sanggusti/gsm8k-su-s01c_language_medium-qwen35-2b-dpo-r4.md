# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r4

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r4` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario `sanggusti` dentro de un estudio de preference tuning nativo para lenguas de bajos recursos. El adaptador se entrena especificamente sobre el idioma `su` (sunda, indonesio) con el objetivo de mejorar el rendimiento en razonamiento aritmetico de tipo GSM8K en ese idioma sin degradar el rendimiento en ingles.

El modelo se distribuye como adaptador LoRA (r=16, alpha=32, modulos lineales) entrenado con 345 filas del dataset `sanggusti/gsm8k-su-rft-pairs`, durante 3 epocas y con una longitud maxima de 3072 tokens. Su relevancia radica en que documenta de forma reproducible el impacto de DPO en un idioma de bajos recursos: segun la evaluacion del autor, mejora la precision en `su` en +4,47 puntos (de 0,2441 a 0,2889) y en ingles en +2,50 puntos (de 0,7908 a 0,8158), con intervalos de confianza Wilson del 95 %.

Se trata de un artefacto de investigacion, no de un modelo orientado a produccion, con licencia MIT y pesos en formato safetensors compatibles con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del modelo base `Qwen/Qwen3.5-2B`, tipo `qwen3_5_text`) con adaptador LoRA |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se debe inferir el tamano de los pesos a partir de el) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF, AWQ, GPTQ ni cuantizaciones del adaptador) |
| Idiomas soportados | `su` (sunda) segun la model card; evaluacion adicional en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA sobre el modelo base) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 de tipo `qwen3_5_text`, y aplica un adaptador LoRA con rango 16, alpha 32 y dropout 0,05 sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y los modulos de proyeccion de entrada `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`). El ajuste se realiza mediante DPO con perdida sigmoide (`beta` = 0,1), learning rate de 5e-06, scheduler coseno con 0,5 ciclos, warmup ratio de 0,03, `max_grad_norm` de 1,0, `weight_decay` de 0,0 y 3 epocas con batch efectivo de 16 (batch 4 x acumulacion de gradientes 4).

Los datos de entrenamiento proceden de `sanggusti/gsm8k-su-rft-pairs` (revision `3dd765e0105497c49c4352713cac1dffc24f576e`), con 345 filas y una cobertura de 0,345. El truncamiento se realiza con `keep_end` y se entrena sobre las entradas (`train_on_inputs: True`), con `max_length` de 3072. El entrenamiento se enmarca en el estudio `s01c_language_medium` con semilla 44. No se documentan en la informacion disponible innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; las capacidades de arquitectura concretas del base no se detallan en la model card.

## Capacidades

- Generacion de texto conversacional en el idioma `su`, orientada a problemas aritmeticos de tipo GSM8K.
- Razonamiento aritmetico de varios pasos (resolucion de problemas de palabras de GSM8K).
- Capacidad multilingue limitada: entrenado en `su`, con evaluacion de regresion en ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso generico: no disponible en la informacion proporcionada (solo se documenta razonamiento aritmetico).
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Investigacion sobre preference tuning en lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 44, configuracion `s01c_language_medium`) para medir el efecto de DPO sigmoide sobre el rendimiento en `su`.
- Evaluacion de regresion multilingue: permite comprobar que el ajuste en `su` no degrada el rendimiento en ingles, con datos de evaluacion publicados (0,8158 en `en` frente a 0,7908 del base).
- Generacion de datos sinteticos de entrenamiento para `su`: el modelo puede producir resoluciones aritmeticas en sundanes que sirvan como candidatos para filtrado y ampliacion de datasets de bajo recurso.
- Estudio de tecnicas de ajuste eficiente (LoRA + DPO): la configuracion detallada de hiperparametros y modulos objetivo permite replicar o variar el experimento en entornos con recursos limitados.
- Analisis de brecha de rendimiento entre idiomas: util para cuantificar la diferencia de precision entre `en` (0,8158) y `su` (0,2889) en una misma tarea y modelo.
- Prototipado educativo de razonamiento aritmetico en sundanes: como demo de investigacion para ilustrar el estado actual del razonamiento en lenguas de bajos recursos, sin garantias de precision.

## Benchmarks y rendimiento

Evaluacion del autor con scorer `numeric_match_locale` (metrica primaria), temperatura de decodificacion 0,0 y maximo de 2048 tokens. Intervalos de confianza Wilson al 95 %. La referencia base es el modelo base evaluado en el mismo split; delta en puntos de precision.

| Evaluacion | Condicion | Precision | n | Base | Delta | Datos |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8158 [0,794, 0,836] | 1319 | 0,7908 | +2,50 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Checkpoint DPO-sigmoide nativo | 0,2889 [0,265, 0,314] | 1319 | 0,2441 | +4,47 | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros del repo no esta verificado y no se debe inferir el tamano de los pesos ni la VRAM a partir de el. El modelo base declarado es `Qwen/Qwen3.5-2B`, pero no se documentan requisitos de memoria.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible (no se especifica).
- Opciones de despliegue: `transformers` (libreria declarada, con `endpoints_compatible` en los tags). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa detallada con alternativas de la misma categoria. La model card solo proporciona la referencia del modelo base `Qwen/Qwen3.5-2B` en los mismos splits:

| Modelo | Parametros | Contexto | Precision en `su` | Precision en `en` | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r4` | No disponible (adaptador LoRA sobre base de 2B) | No disponible (entrenamiento con max_length 3072) | 0,2889 | 0,8158 | MIT | Hugging Face (184 descargas) |
| `Qwen/Qwen3.5-2B` (base) | No disponible | No disponible | 0,2441 | 0,7908 | No disponible en la informacion proporcionada | Hugging Face |

No se identifican en la informacion proporcionada otros modelos comparables de la misma categoria (ajuste DPO para GSM8K en `su`).

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope". No esta pensado para uso en produccion.
- Precision baja en `su`: 0,2889 (IC 95 %: 0,265-0,314), lo que implica que aproximadamente 7 de cada 10 problemas no se resuelven correctamente en ese idioma.
- Brecha idiomatica pronunciada: la diferencia entre `en` (0,8158) y `su` (0,2889) es de mas de 50 puntos, por lo que el modelo no es fiable para tareas aritmeticas en sundanes sin verificacion humana.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; al ser un modelo de 2B ajustado con 345 filas, el riesgo en dominios fuera de GSM8K no esta caracterizado.
- Cobertura de datos limitada: solo 345 filas de entrenamiento (cobertura 0,345) y un unico dataset; el ajuste puede sobreajustar al estilo de ese dataset.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia que no se detalla en la informacion proporcionada y debe verificarse antes de cualquier uso.
- Idiomas: solo se documenta `su` como idioma de entrenamiento y `en` como evaluacion de regresion; no hay garantias para otros idiomas.
- Requisitos de hardware y cuantizaciones no documentados: no se puede planificar el despliegue en produccion sin verificar el tamano real del adaptador y del base.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluacion en `su`: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion en `en`: https://huggingface.co/datasets/sanggusti/gsm8k-en
