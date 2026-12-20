# sanggusti/gsm8k-su-s01b_language_medium-qwen35-2b-sft-r3

## Resumen

`gsm8k-su-s01b_language_medium-qwen35-2b-sft-r3` es un checkpoint experimental de ajuste fino (SFT con LoRA) publicado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de "native-preference-tuning" (serie `s01b_language_medium`, semilla 33) orientado a mejorar el razonamiento aritmetico en lengua sundanera (`su`), un idioma de bajos recursos, usando el conjunto de datos `sanggusti/gsm8k-su-rft` (390 filas).

El modelo resuelve un problema concreto: la degradacion del rendimiento en tareas de matematicas (GSM8K) cuando se evalua en un idioma de bajos recursos distinto del ingles. El ajuste consigue una mejora de +4,62 puntos porcentuales en la evaluacion nativa en sundanera (de 0,2441 a 0,2904) y de +6,90 puntos en la re-instanciacion `pro1`, a costa de una ligera perdida de 1,21 puntos en la comprobacion de regresion en ingles (de 0,7908 a 0,7786).

Es relevante ahora porque documenta de forma reproducible (revisiones fijadas de datasets, hiperparametros completos y evaluacion con intervalos de Wilson) el compromiso entre adaptacion a un idioma de bajos recursos y olvido catastrofico en el idioma original, un patron de interes para investigadores que trabajan en equidad linguistica y en modelos pequenos ajustados con LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-2B (tag `qwen3_5_text`); el detalle de capas y mecanismos de atencion no esta disponible en la informacion proporcionada |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible (no consta que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el repo contiene pesos en safetensors (3,9 GB) |
| Idiomas soportados | `su` (sundanera) como idioma de entrenamiento; el modelo base Qwen/Qwen3.5-2B es multilingue, pero la model card solo declara `su` |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint es un ajuste fino por LoRA sobre Qwen/Qwen3.5-2B. La model card no describe la arquitectura interna del modelo base (numero de capas, dimensiones, tipo de atencion ni ventana de contexto), por lo que esos datos quedan como no disponibles. El ajuste emplea LoRA con rango 16, alpha 32, dropout 0,05 y modulos lineales completos (`all-linear`), con los modulos objetivo `up_proj`, `in_proj_z`, `o_proj`, `gate_proj`, `out_proj`, `in_proj_qkv`, `in_proj_b`, `down_proj`, `k_proj`, `q_proj`, `in_proj_a` y `v_proj`.

El entrenamiento se realizo durante 3 epocas con batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0,0 y max grad norm 1,0, sobre el dataset `sanggusti/gsm8k-su-rft` en su revision `aea949aa550a4a515552406caf98c40807848b02` (390 filas, cobertura 0,390). El metodo se etiqueta como RFT-SFT (LoRA), es decir, ajuste supervisado sobre datos generados o filtrados mediante rejection fine-tuning. La model card no indica el numero total de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en sundanera (`su`), con soporte heredado del modelo base para otros idiomas.
- Razonamiento aritmetico de tipo GSM8K (problemas verbales de matematicas de primaria), con evaluacion mediante `numeric_match_locale` a temperatura 0,0 y max tokens 2048.
- Resolucion de problemas en formato de cadena de razonamiento (el scorer y el max tokens de 2048 sugieren respuestas con pasos intermedios).
- Capacidad multilingue heredada del modelo base Qwen/Qwen3.5-2B (no cuantificada en la model card).
- Soporte de tool calling, function calling y uso en agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode), vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion academica de equidad linguistica: el checkpoint sirve como punto de medida reproducible para comparar el rendimiento en GSM8K en sundanera frente a ingles, gracias a las revisiones fijadas de los datasets y a los intervalos de Wilson publicados.
- Investigacion sobre olvido catastrofico en ajustes LoRA: permite estudiar cuanto rendimiento en ingles (regresion de -1,21 puntos) se sacrifica al ganar +4,62 puntos en sundanera, con la misma particion de evaluacion (1319 ejemplos).
- Linea base para estudios de preference tuning nativo: al pertenecer a la serie `s01b_language_medium` con semilla 33, sirve como referencia frente a otros checkpoints de la misma serie (por ejemplo, la re-instanciacion `pro1`).
- Validacion de pipelines de evaluacion numerica: el scorer `numeric_match_locale` con decodificacion determinista (temperatura 0,0) permite reproducir exactamente las metricas en entornos de CI de investigacion.
- Prototipado de tutores de matematicas en sundanera: aunque la precision es baja (0,2904), el modelo puede usarse en demos de investigacion para medir la brecha respecto a ingles antes de invertir en datos adicionales.
- Analisis de sensibilidad a la re-instanciacion de datos: la diferencia entre `su` (+4,62) y `su (pro1)` (+6,90) permite estudiar la varianza introducida por la reconstruccion del conjunto de evaluacion.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos de Wilson al 95 %, n = 1319 en todos los casos. La referencia base es Qwen/Qwen3.5-2B evaluado en la misma particion; delta en puntos de precision.

| Evaluacion | Condicion | Precision | n | Base | Delta | Dataset de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles (comprobacion de olvido) | 0,7786 [0,755; 0,800] | 1319 | 0,7908 | -1,21 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Nativa (idioma de entrenamiento y evaluacion coinciden) | 0,2904 [0,267; 0,315] | 1319 | 0,2441 | +4,62 | `sanggusti/gsm8k-su@f1708e79` |
| su (pro1) | Nativa sobre la re-instanciacion pro1 | 0,2790 [0,255; 0,304] | 1319 | 0,2100 | +6,90 | `sanggusti/gsm8k-su-pro1@3dfc5940` |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repo ocupa 3,9 GB en safetensors; el recuento de parametros no esta verificado y no se infiere el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; depende del tamano real del modelo base Qwen/Qwen3.5-2B y de la cuantizacion elegida, datos no confirmados aqui.
- Opciones de despliegue: el modelo se distribuye para la libreria `transformers` y lleva el tag `endpoints_compatible`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de terceros en la informacion proporcionada para construir una comparativa con numeros verificados. La unica comparacion documentada es contra el propio modelo base Qwen/Qwen3.5-2B en la misma particion de evaluacion:

| Modelo | Parametros | Contexto | GSM8K en | GSM8K su | GSM8K su (pro1) | Licencia |
|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | 0,7908 | 0,2441 | 0,2100 | No disponible |
| Este checkpoint (LoRA SFT) | No disponible | No disponible | 0,7786 | 0,2904 | 0,2790 | MIT |

Alternativas de la misma categoria (modelos pequenos ajustados para idiomas de bajos recursos): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para el alcance; no esta pensado como modelo de produccion.
- Precision absoluta baja en sundanera: 0,2904 en `su` y 0,2790 en `su (pro1)`, muy por debajo del 0,7786 en ingles; no es adecuado para tareas de matematicas con requisitos de fiabilidad.
- Olvido en ingles: la regresion en ingles es de -1,21 puntos (0,7908 a 0,7786), con intervalos de Wilson que se solapan parcialmente con la linea base, por lo que la magnitud del olvido debe interpretarse con cautela.
- Tamano de datos muy reducido: 390 filas de entrenamiento con cobertura 0,390; el ajuste puede no generalizar fuera de la distribucion de GSM8K.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de un ajuste sobre un dataset pequeno en un idioma de bajos recursos, no hay analisis de sesgo publicado.
- Riesgo de alucinacion: no cuantificado en la model card; en tareas aritmeticas con cadena de razonamiento y max tokens 2048 el riesgo de pasos erroneos es relevante.
- Restricciones de licencia: licencia MIT, que permite uso comercial; no obstante, la licencia del modelo base Qwen/Qwen3.5-2B no se detalla en la informacion proporcionada y debe verificarse antes de un uso comercial.
- Idiomas: solo se declara `su`; el soporte multilingue heredado del base no esta evaluado en la model card.
- Contexto: la longitud de contexto no esta documentada, lo que impide planificar cargas con conversaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01b_language_medium-qwen35-2b-sft-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluacion en sundanera: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion pro1: https://huggingface.co/datasets/sanggusti/gsm8k-su-pro1
- Papers, blogs, repositorios y demos adicionales: no disponibles en la informacion proporcionada.
