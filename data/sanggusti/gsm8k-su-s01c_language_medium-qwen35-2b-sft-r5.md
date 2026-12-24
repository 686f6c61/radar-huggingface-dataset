# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r5

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r5` es un ajuste fino LoRA del modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario sanggusti como artefacto de investigacion dentro de un estudio de ajuste por preferencias nativo (configuracion `s01c_language_medium`). El objetivo concreto es mejorar el rendimiento en aritmetica de nivel escolar (GSM8K) en lengua sundanera (`su`), un idioma de bajos recursos, mediante SFT con LoRA sobre un conjunto de 390 filas del dataset `sanggusti/gsm8k-su-rft`.

El modelo parte de una arquitectura `qwen3_5_text` de 2B de parametros (segun el identificador del modelo base), con ventana de contexto no disponible en la informacion proporcionada. Su relevancia radica en que documenta un experimento reproducible de ajuste en un idioma de bajos recursos con evaluacion controlada de olvido (regresion en ingles) y ganancia en el idioma objetivo: +3,87 puntos de exactitud en `su` frente al base, a costa de -4,02 puntos en ingles.

Se trata de un checkpoint de investigacion con licencia MIT, publicado en formato safetensors para la libreria transformers, y no de un modelo orientado a produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer, segun tag de transformers; detalles internos no disponibles) |
| Parametros totales | no disponible (modelo base identificado como Qwen/Qwen3.5-2B; el recuento de parametros del checkpoint no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | su (sundanero) como idioma de entrenamiento; la model card declara `language: [su]` |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,9 GB |
| Metodo de ajuste | LoRA (r=16, alpha=32, dropout=0,05, modulos lineales) sobre Qwen/Qwen3.5-2B |
| Dataset de entrenamiento | sanggusti/gsm8k-su-rft (revision aea949aa550a4a515552406caf98c40807848b02), 390 filas |
| Semilla | 55 |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA ajustado sobre `Qwen/Qwen3.5-2B`. Los modulos objetivo del adaptador son `in_proj_qkv`, `out_proj`, `in_proj_b`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj`, `gate_proj`, `in_proj_z`, `k_proj` e `in_proj_a`, lo que indica atencion y capas MLP estandar de un transformer con proyecciones de atencion y feed-forward. La presencia de `in_proj_qkv`, `in_proj_z`, `in_proj_b` e `in_proj_a` sugiere componentes de atencion hibrida o lineal, aunque la model card no detalla la arquitectura interna.

El entrenamiento emplea SFT con LoRA (r=16, alpha=32, dropout=0,05, todos los modulos lineales), batch size 4, learning rate 2e-4, scheduler coseno con warmup del 3 %, 3 epocas, weight decay 0,0, `max_grad_norm` 1,0 y `train_on_inputs=True`. El conjunto de datos tiene 390 filas del dataset `sanggusti/gsm8k-su-rft` con cobertura declarada de 0,390. No se indica el numero total de tokens de entrenamiento ni si hubo fases adicionales de DPO o RLHF mas alla del RFT-SFT descrito.

## Capacidades

- Generacion de texto conversacional en sundanero (`su`), con especializacion en problemas aritmeticos de tipo GSM8K.
- Razonamiento matematico de nivel escolar en el idioma de entrenamiento, evaluado con el scorer `numeric_match_locale`.
- Capacidad multilingue limitada: el modelo base Qwen3.5-2B es multilingue, pero el ajuste solo refuerza `su` y degrada parcialmente el ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el estudio evalua respuestas de un solo turno con temperatura 0,0 y max tokens 2048.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Evaluacion de investigacion en idiomas de bajos recursos: el checkpoint sirve como referencia reproducible para medir el efecto de SFT con LoRA sobre GSM8K en sundanero, con intervalos de confianza Wilson 95 % y comparacion frente al base.
- Experimentos de olvido catastrofico: permite cuantificar el compromiso entre mejora en `su` (+3,87 puntos) y regresion en ingles (-4,02 puntos) en un mismo checkpoint.
- Generacion de respuestas aritmeticas en sundanero para conjuntos de evaluacion: util para construir lineas base en benchmarks de razonamiento matematico en lenguas minoritarias.
- Estudio de re-instantiation de datos: el checkpoint se evalua tambien sobre la variante `gsm8k-su-pro1`, lo que permite analizar la robustez del ajuste frente a reformulaciones del dataset.
- Base para ajustes posteriores en sundanero: al ser un adaptador LoRA sobre Qwen3.5-2B, puede combinarse o extenderse con otros adaptadores del mismo estudio.
- Analisis de hiperparametros de LoRA: la configuracion documentada (r=16, alpha=32, 3 epocas, lr 2e-4) sirve como punto de partida para replicar el experimento con otras semillas o tamanos de datos.
- Docencia y formacion en ajuste fino: ejemplo completo de pipeline SFT con LoRA, evaluacion con intervalos de confianza y control de regresion en otro idioma.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura de decodificacion 0,0, max tokens 2048, intervalos Wilson 95 %. La referencia base es el modelo base fijado evaluado en el mismo split; el delta es la diferencia en puntos de exactitud.

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles (control de olvido) | 0,7506 [0,727; 0,773] | 1319 | 0,7908 | -4,02 | sanggusti/gsm8k-en@675872dd |
| su | Nativo (idioma de entrenamiento y evaluacion coinciden) | 0,2828 [0,259; 0,308] | 1319 | 0,2441 | +3,87 | sanggusti/gsm8k-su@f1708e79 |
| su (pro1) | Nativo sobre la re-instantiation pro1 | 0,2547 [0,232; 0,279] | 1319 | 0,2100 | +4,47 | sanggusti/gsm8k-su-pro1@3dfc5940 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio es de 3,9 GB, pero no se especifica el tamano de los pesos ni las cuantizaciones disponibles; no debe inferirse VRAM a partir del recuento de parametros no verificado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se publica para la libreria `transformers` con pesos en `safetensors` y tag `endpoints_compatible`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El unico punto de comparacion documentado es el propio modelo base `Qwen/Qwen3.5-2B`, frente al que se reportan los deltas de la tabla de benchmarks.

| Modelo | Parametros | Contexto | Exactitud su | Exactitud en | Licencia |
|---|---|---|---|---|---|
| gsm8k-su-s01c_language_medium-qwen35-2b-sft-r5 | no disponible (base 2B) | no disponible | 0,2828 | 0,7506 | MIT |
| Qwen/Qwen3.5-2B (base) | 2B (segun identificador) | no disponible | 0,2441 | 0,7908 | no disponible en esta ficha |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para el alcance; no esta pensado para uso en produccion.
- Exactitud absoluta baja en sundanero: 0,2828 sobre 1319 ejemplos, lejos de un uso fiable para tareas aritmeticas reales.
- Olvido medido en ingles: la exactitud en ingles cae de 0,7908 a 0,7506 (-4,02 puntos), lo que indica degradacion de capacidades fuera del idioma de ajuste.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; en tareas aritmeticas con exactitud del 28 % el riesgo de respuesta incorrecta es alto.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el ajuste se limita a sundanero y el conjunto de entrenamiento tiene solo 390 filas.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; no obstante, el caracter de investigacion del checkpoint y la ausencia de garantias de calidad desaconsejan su uso directo en produccion.
- Caveat de evaluacion: los resultados se obtienen con temperatura 0,0 y max tokens 2048, por lo que no reflejan el comportamiento en decodificacion estocastica ni en conversaciones multi-turno.
- El recuento de parametros del checkpoint no esta verificado y no debe usarse para estimar requisitos de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluacion en sundanero: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion pro1: https://huggingface.co/datasets/sanggusti/gsm8k-su-pro1
