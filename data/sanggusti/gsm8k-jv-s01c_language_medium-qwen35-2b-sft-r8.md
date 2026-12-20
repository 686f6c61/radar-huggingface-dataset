# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r8

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r8` es un punto de control de ajuste fino mediante LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti dentro de un estudio de ajuste con preferencias nativas (RFT-SFT) orientado a lenguas de bajos recursos. El objetivo concreto es mejorar el razonamiento aritmetico en javanes (`jv`), un idioma con escasa representacion en corpus de matematicas, usando como datos el conjunto `sanggusti/gsm8k-jv-rft` (395 filas, revision `a3b0e16186670095c6ac4dccea555bd194ee2491`).

El modelo es un artefacto de investigacion, no un producto listo para produccion: la propia model card lo declara como "research artifact". Su relevancia radica en que documenta de forma reproducible el efecto de un ajuste LoRA sobre un modelo de 2B en un idioma de bajos recursos, con evaluacion de regresion en ingles y comparacion frente al modelo base. El ajuste aumenta la precision en javanes en +5,16 puntos (de 0,2350 a 0,2866) a costa de una ligera perdida en ingles (-0,83 puntos).

La ficha se limita a los datos publicados en la model card y en los metadatos de Hugging Face; los campos no informados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, etiqueta `qwen3_5_text`); el ajuste es un adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanes (`jv`) segun la model card; el modelo base Qwen/Qwen3.5-2B no detalla idiomas en esta ficha |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y aplica un ajuste LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos entrenables `all-linear` sobre las proyecciones `v_proj`, `out_proj`, `q_proj`, `gate_proj`, `in_proj_a`, `down_proj`, `o_proj`, `in_proj_b`, `in_proj_z`, `in_proj_qkv`, `k_proj` y `up_proj`. El entrenamiento usa `batch_size=4`, `learning_rate=0.0002`, programador coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0` y 3 epocas, con `train_on_inputs=True` y semilla 88.

Los datos de entrenamiento son `sanggusti/gsm8k-jv-rft` (395 filas, cobertura 0,395) y el metodo se etiqueta como RFT-SFT (LoRA) dentro de un estudio de ajuste con preferencias nativas. No se informa del numero de tokens de entrenamiento, de la composicion completa del dataset ni de si hubo etapas adicionales de RLHF o DPO. La evaluacion se realiza con el scorer `numeric_match_locale`, temperatura de decodificacion 0,0 y un maximo de 2048 tokens.

## Capacidades

- Generacion de texto conversacional en javanes (`jv`) y en ingles, segun los conjuntos de evaluacion empleados.
- Razonamiento aritmetico de tipo GSM8K en javanes, con mejora medida frente al modelo base.
- Ajuste fino de estilo conversacional mediante SFT (etiqueta `conversational` en los metadatos).
- Capacidad de regresion en ingles: el modelo conserva el rendimiento del base en ingles con una perdida minima (-0,83 puntos).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de investigacion sobre ajuste LoRA en lenguas de bajos recursos: el checkpoint sirve como referencia reproducible para medir el efecto de RFT-SFT en javanes frente al modelo base, con intervalos de Wilson al 95 % y datos de evaluacion fijados por revision.
- Generacion de respuestas aritmeticas en javanes para prototipos educativos: el modelo puede resolver problemas de tipo GSM8K en javanes, con una precision del 28,66 % en el split evaluado, adecuada para experimentacion y no para uso en produccion.
- Estudio de olvido catastrofico (forgetting): el checkpoint incluye una evaluacion de regresion en ingles que permite analizar cuanto rendimiento se pierde al especializar un modelo de 2B en un idioma nuevo.
- Linea base para comparaciones de hiperparametros: la configuracion `s01c_language_medium` con `lora_r=16` y 3 epocas puede usarse como punto de partida para barrer otras configuraciones de adaptador.
- Analisis de sesgo linguistico en evaluacion: el scorer `numeric_match_locale` y los intervalos de Wilson permiten estudiar la fiabilidad de las metricas en idiomas de bajos recursos.
- Prototipado de asistentes conversacionales en javanes: el formato conversacional y el soporte de `transformers` permiten integrar el modelo en demos locales con la API de Hugging Face.

## Benchmarks y rendimiento

Los datos proceden de la evaluacion publicada en la model card. El scorer es `numeric_match_locale`, con temperatura 0,0 y maximo de 2048 tokens. Los intervalos son Wilson al 95 %.

| Evaluacion | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles (control de olvido) | 0,7824 [0,759; 0,804] | 1319 | 0,7908 | -0,83 |
| jv | Nativo (idioma de entrenamiento y evaluacion coinciden) | 0,2866 [0,263; 0,312] | 1319 | 0,2350 | +5,16 |
| jv (pro1) | Nativo sobre la reinstanciacion pro1 | 0,2722 [0,249; 0,297] | 1319 | 0,2085 | +6,37 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros del repo no esta verificado y no se infiere del tamano del repo (3,9 GB), por lo que no se puede estimar con fiabilidad.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; depende del tamano real del modelo base Qwen/Qwen3.5-2B, que no se detalla en esta ficha.
- Opciones de despliegue: compatible con `transformers` (libreria declarada) y con endpoints compatibles segun los metadatos (`endpoints_compatible`). No se informa de soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna, la model card compara el checkpoint con su propio modelo base Qwen/Qwen3.5-2B en las tres evaluaciones de la tabla de benchmarks.

| Modelo | Parametros | Contexto | Precision jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r8 | No disponible | No disponible | 0,2866 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | 0,2350 | No disponible en esta ficha | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Artefacto de investigacion: la model card lo declara explicitamente como "research artifact"; no esta pensado para produccion.
- Precision baja en la tarea objetivo: 28,66 % en javanes nativo, insuficiente para aplicaciones reales de resolucion de problemas aritmeticos.
- Perdida de rendimiento en ingles: -0,83 puntos respecto al base en la evaluacion de regresion.
- Sesgos conocidos: no se informan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; al ser un modelo de 2B ajustado con 395 filas, el riesgo de respuestas incorrectas en matematicas es alto.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y el ajuste se limita al javanes; el comportamiento en otros idiomas distintos del ingles y el javanes no esta evaluado.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B puede tener condiciones propias no detalladas en esta ficha; conviene revisar la licencia del base antes de uso comercial.
- Caveat de evaluacion: los resultados usan un unico scorer (`numeric_match_locale`) y splits fijados por revision; no hay evaluacion con decodificacion estocastica ni con otros benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion en javanes (pro1): https://huggingface.co/datasets/sanggusti/gsm8k-jv-pro1
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
