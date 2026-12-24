# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r6

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r6` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) derivado del modelo base Qwen/Qwen3.5-2B. Lo publica el autor independiente `sanggusti` dentro de un estudio de ajuste fino por preferencias nativo sobre datos en lengua min (una lengua regional de Indonesia de bajos recursos) centrado en la tarea de aritmetica escolar de GSM8K. El objetivo es mejorar la precision en esa tarea en una lengua de bajos recursos sin degradar el rendimiento en ingles.

Tecnicamente se trata de un adaptador LoRA (rango 16, alpha 32, modulos lineales) entrenado sobre un conjunto de 329 pares de preferencia del dataset `sanggusti/gsm8k-min-rft-pairs` durante 3 epocas, con longitud maxima de 3072 tokens y tasa de aprendizaje 5e-6. El resultado reportado es una mejora de +4,25 puntos porcentuales en exactitud sobre el modelo base en el split en min (0,3199 frente a 0,2775) y de +1,67 puntos en el split de regresion en ingles (0,8074 frente a 0,7908), evaluado con el scorer `numeric_match_locale` a temperatura 0,0.

Es relevante porque documenta de forma reproducible una metodologia de ajuste por preferencias aplicada a una lengua con muy pocos datos (menos de 400 filas) y porque publica tanto el delta respecto al base como los intervalos de confianza de Wilson, algo poco habitual en adaptadores de investigacion. El propio autor lo declara como artefacto de investigacion, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | basada en el modelo base Qwen/Qwen3.5-2B (tipo `qwen3_5_text`); ajuste mediante adaptador LoRA sobre capas lineales (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj, in_proj_a, in_proj_b, in_proj_qkv, in_proj_z, out_proj) |
| Parametros totales | no disponible (el recuento del Hub no esta verificado y no se desprende el tamano de peso) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la ficha (longitud maxima de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | min (lengua min de Indonesia) declarado como idioma principal; el estudio evalua tambien regresion en ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B y lo modifica mediante un adaptador LoRA de rango 16 y alpha 32 con dropout 0,05 aplicado a modulos lineales (todas las proyecciones de atencion y MLP, incluidas las proyecciones `in_proj_*` y `out_proj` de la parte de mezcla). El ajuste es de tipo DPO con funcion de perdida sigmoide (`beta` 0,1), batch efectivo de 4 (batch 1 con 4 pasos de acumulacion), 3 epocas, learning rate 5e-6 con scheduler coseno, `warmup_ratio` 0,03, recorte de gradiente 1,0, `weight_decay` 0,0 y truncado con `keep_end`. Se entrenó con `train_on_inputs=True` sobre entradas de hasta 3072 tokens.

Los datos de entrenamiento son 329 filas del dataset `sanggusti/gsm8k-min-rft-pairs` (revision `1294e188...`), con una cobertura declarada de 0,329. Es decir, el conjunto de preferencia cubre aproximadamente un tercio del benchmark objetivo. La evaluacion se realiza con el scorer `numeric_match_locale`, decodificacion greedy (temperatura 0,0) y un maximo de 2048 tokens generados, comparando contra el modelo base fijado en el mismo split con intervalos de Wilson al 95 %. La metodologia del estudio incluye un ledger de experimentos (`docs/experiments.md`, seccion 3) y configuracion de serie (`configs/series/s01c_language_medium.yaml`).

## Capacidades

- Generacion de texto conversacional (tag `conversational`) en el idioma min y en ingles.
- Resolucion de problemas aritmeticos de tipo GSM8K: el objetivo del ajuste es producir la respuesta numerica final correcta, verificada con coincidencia numerica dependiente de configuracion regional (`numeric_match_locale`).
- Razonamiento de varios pasos implicito en los problemas de PAL (aritmetica escolar), con cadenas de hasta 2048 tokens de generacion.
- Ajuste por preferencias con DPO sigmoide, orientado a alinear las respuestas del base hacia las soluciones preferidas en la tarea.
- Capacidad multilingue limitada al par min/ingles en la evaluacion publicada; no se declaran otras lenguas.
- Compatible con los endpoints de inferencia del Hub (`endpoints_compatible`) y con la libreria `transformers`.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre alineamiento en lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar cuanto mejora un DPO de bajo coste (329 pares) sobre un base de 2B en una lengua min. Su valor principal es metodologico, no de aplicacion final.
- Evaluacion comparativa de tecnicas de preferencia: permite contrastar DPO sigmoide con otras variantes del estudio sobre el mismo split en min y medir el coste en regresion de ingles (+1,67 frente a +4,25), util para decidir el trade-off antes de entrenar a mayor escala.
- Prototipos de tutoria aritmetica para hablantes de min: el modelo puede resolver problemas de aritmetica escolar en min con una exactitud aproximada del 32 %, suficiente para demos internas y para recoger errores que guien el siguiente ciclo de datos.
- Generacion de pares de preferencia y destilacion de datos: las respuestas del checkpoint en min pueden filtrarse y revisarse para ampliar conjuntos de entrenamiento en ese idioma, dado que el estudio parte de un conjunto de cobertura 0,329.
- Banco de pruebas de regresion multilingue: integrarlo en un pipeline de evaluacion que ejecute el scorer `numeric_match_locale` sobre `sanggusti/gsm8k-min@d468efb6` y `sanggusti/gsm8k-en@675872dd` para detectar degradacion antes de publicar nuevos checkpoints.
- Base para ajustes adicionales: al estar en formato `transformers` con disponibilidad del modelo base en el Hub, puede usarse para continuar el ajuste con mas datos en min o para servir como adaptador de referencia en experimentos de merging de LoRA.
- Demostraciones academicas de reproducibilidad: el detalle de hiperparametros, revisiones de dataset y parametros de semilla (seed 66) permite replicar el experimento en entornos docentes o de revision por pares.

## Benchmarks y rendimiento

Datos publicados por el autor, con scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos de Wilson al 95 % y n = 1319 ejemplos por split.

| Evaluacion | Condicion | Exactitud | n | Base | Delta (pp) | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8074 [0,785; 0,828] | 1319 | 0,7908 | +1,67 | `sanggusti/gsm8k-en@675872dd` |
| min | Checkpoint DPO sigmoide nativo | 0,3199 [0,295; 0,346] | 1319 | 0,2775 | +4,25 | `sanggusti/gsm8k-min@d468efb6` |

No hay otros benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El recuento de parametros del Hub no esta verificado y el autor no publica que el tamano de pesos permita inferir requisitos. El repositorio ocupa 3,9 GB.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el Hub marca compatibilidad con `endpoints_compatible` y la libreria declarada es `transformers`; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y no se listan pesos en GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + LoRA DPO) | no disponible | no disponible (entrenado con max 3072) | 0,3199 en min; 0,8074 en en (scorer `numeric_match_locale`) | MIT | Hub, formato `transformers` |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | 0,2775 en min; 0,7908 en en (mismo split) | no disponible en esta ficha | Hub |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es contra el propio modelo base; el autor no incluye otros adaptadores de la serie `s01c_language_medium` ni modelos externos en la informacion disponible.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo etiqueta como `research` y remite a los informes del estudio para delimitar su alcance; no esta validado para produccion.
- Precision baja en el idioma objetivo: 0,3199 de exactitud en min frente a 0,8074 en ingles, una brecha de practicamente 49 puntos porcentuales.
- Cobertura parcial de datos: el conjunto de preferencia tiene 329 filas y una cobertura de 0,329 sobre el benchmark, por lo que el ajuste solo ve aproximadamente un tercio del dominio objetivo.
- Intervalos de confianza amplios: los del split en min (0,295 a 0,346) dejan margen para variacion en el efecto real; conviene no extrapolar el delta de +4,25 pp fuera de ese split.
- Riesgo de alucinacion: al ser un modelo de 2B ajustado con pocos datos y evaluado con coincidencia numerica, las cadenas de razonamiento pueden ser plausibles pero incorrectas; la evaluacion no cubre la fidelidad del razonamiento intermedio.
- Sesgos: no se documentan analisis de sesgo; en lenguas de bajos recursos los datos suelen estar sesgados por la escasa disponibilidad de corpus.
- Idioma: solo se declara `min` como idioma y solo se ha medido regresion en ingles; el comportamiento en otras lenguas no esta evaluado.
- Licencia: MIT, permite uso comercial y modificacion, pero la model card no documenta obligaciones adicionales ni garantias; el modelo base conserva su propia licencia, que no se detalla aqui.
- Produccion: no hay datos de latencia, throughput, cuantizaciones soportadas ni despliegue en motores de inferencia distintos de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de preferencias: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion en min: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Otros enlaces (paper, blog, repositorio de codigo, demos): no disponibles en la informacion proporcionada.
