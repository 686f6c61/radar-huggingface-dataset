# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r8

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r8` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste nativo por preferencias denominado `s01c_language_medium`, orientado a mejorar el razonamiento aritmetico en sundanes (`su`), un idioma de bajos recursos hablado en Indonesia occidental.

El modelo se distribuye como adaptador LoRA fusionado o checkpoint de transformers en formato safetensors, con un tamano de repositorio de 3,9 GB. El entrenamiento emplea 345 pares de preferencia del dataset `sanggusti/gsm8k-su-rft-pairs` y configura un LoRA de rango 16 sobre todos los modulos lineales, con `max_length` de 3072 tokens.

Su relevancia radica en que documenta una mejora medible en exactitud aritmetica en sundanes (+5,08 puntos sobre la base) sin degradar el rendimiento en ingles (+1,74 puntos), lo que lo convierte en un artefacto de investigacion util para estudiar el ajuste por preferencias en idiomas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`) con adaptador LoRA fusionado |
| Parametros totales | No disponible (el recuento del Hub no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 3072 tokens (`max_length` de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sundanes (`su`); evaluado tambien en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de ajuste | DPO con perdida sigmoide (`dpo_sigmoid`), LoRA r=16, alpha=32 |
| Tamano del repositorio | 3,9 GB |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5. Sobre el se aplica un adaptador LoRA de rango 16 (`lora_alpha` 32, dropout 0,05) que cubre todos los modulos lineales: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y los modulos de proyeccion de estado `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`. La presencia de estos ultimos sugiere componentes de atencion lineal o hibrida en el bloque base, aunque la model card no detalla la arquitectura interna.

El entrenamiento usa DPO con funcion de perdida sigmoide, `beta` de 0,1, learning rate de 5e-6, scheduler coseno con 0,5 ciclos, warmup del 3 %, 3 epocas, `batch_size` efectivo de 16 (batch 4 con 4 pasos de acumulacion), `max_grad_norm` de 1,0, `weight_decay` 0,0 y `truncation_mode` `keep_end`. El dataset de preferencias contiene 345 filas con cobertura 0,345 sobre `sanggusti/gsm8k-su-rft-pairs` (revision `3dd765e0`). La semilla es 88. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto conversacional en sundanes, con soporte de turnos multi-turno.
- Razonamiento aritmetico y resolucion de problemas de matematicas de nivel escolar (tipo GSM8K).
- Evaluado tambien en ingles, con rendimiento estable tras el ajuste.
- Capacidad de seguir instrucciones en formato conversacional (`conversational`).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- No se documenta modo de razonamiento explicito ni etiquetas think en la model card.

## Casos de uso

- Evaluacion de tecnicas de DPO en idiomas de bajos recursos: el checkpoint sirve como referencia reproducible (semilla, hiperparametros y revisiones de dataset fijadas) para comparar metodos de ajuste por preferencias en sundanes.
- Investigacion academica sobre alineacion multilingue: permite medir el intercambio entre rendimiento en la lengua objetivo (`su`) y regresion en ingles (`en`), con intervalos de Wilson al 95 % publicados.
- Generacion de respuestas aritmeticas en sundanes para aplicaciones educativas: el modelo puede resolver problemas de matematicas escolares en sundanes, aunque con exactitud limitada (29,49 %), por lo que se recomienda como componente de un sistema con verificacion.
- Prototipado de asistentes conversacionales en sundanes: la ventana de 3072 tokens permite mantener contexto de varias interacciones en tareas de dialogo sencillas.
- Banco de pruebas para pipelines de evaluacion: el scorer `numeric_match_locale` y los splits publicados (`gsm8k-su@f1708e79`, `gsm8k-en@7b1298ef`) permiten reproducir la evaluacion en CI.
- Estudio de adaptadores LoRA sobre modelos Qwen: la configuracion de modulos objetivo (incluidos modulos de proyeccion de estado) es un caso practico para analizar que capas conviene ajustar en arquitecturas hibridas.
- Generacion de datos sinteticos en sundanes: el modelo puede producir pares de respuesta para aumentar datasets de preferencia en idiomas de bajos recursos, con revision humana posterior.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura de decodificacion 0,0, max tokens 2048, intervalos de Wilson al 95 %. La referencia base es el modelo base evaluado en el mismo split; delta es la diferencia en puntos de exactitud.

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8082 [0,786, 0,829] | 1319 | 0,7908 | +1,74 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Checkpoint DPO-sigmoide nativo | 0,2949 [0,271, 0,320] | 1319 | 0,2441 | +5,08 | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 3,9 GB en safetensors; el recuento de parametros del Hub no esta verificado y no se infiere de ese tamano.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende del tamano real de pesos del modelo base Qwen3.5-2B, no verificado en esta ficha.
- Opciones de despliegue: transformers (libreria declarada), con `endpoints_compatible` en el Hub. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna, el propio checkpoint se compara contra su base `Qwen/Qwen3.5-2B` en la tabla de benchmarks: +5,08 puntos en sundanes y +1,74 en ingles.

| Modelo | Parametros | Contexto | Exactitud su | Exactitud en | Licencia |
|---|---|---|---|---|---|
| Este checkpoint (DPO r8) | No disponible | 3072 | 0,2949 | 0,8082 | MIT |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | 0,2441 | 0,7908 | No disponible en esta ficha |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Artefacto de investigacion: la model card lo declara explicitamente como `research artifact` y remite a los informes del estudio para conocer su alcance.
- Exactitud baja en sundanes: 29,49 % en GSM8K-su, insuficiente para uso autonomo en produccion sin verificacion.
- Dataset de entrenamiento muy pequeno: 345 filas de preferencia con cobertura 0,345; riesgo de sobreajuste y de generalizacion limitada.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; en tareas aritmeticas el scorer `numeric_match_locale` sugiere que las respuestas pueden ser incorrectas con frecuencia en sundanes.
- Limitacion de contexto: ventana de 3072 tokens, corta para tareas de contexto largo.
- Restricciones de licencia: MIT, permite uso comercial, pero al derivar de Qwen/Qwen3.5-2B conviene revisar la licencia del modelo base, no incluida en esta ficha.
- Idiomas: solo se documenta sundanes (`su`) e ingles (`en`); no hay datos de otros idiomas.
- Sin garantias de soporte de tool calling ni de capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluacion en sundanes: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
