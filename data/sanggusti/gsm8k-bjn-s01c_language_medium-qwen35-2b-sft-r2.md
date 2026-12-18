# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r2

## Resumen

`sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r2` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario `sanggusti` en el marco de un estudio de preference tuning nativo. El objetivo concreto es mejorar el razonamiento aritmetico en banjar (codigo de idioma `bjn`), un idioma de Indonesia con pocos recursos, evaluado sobre el conjunto GSM8K traducido a ese idioma. La variante corresponde a la configuracion `s01c_language_medium`, metodo RFT-SFT (LoRA) y semilla 22.

El modelo resuelve el problema de la degradacion del rendimiento matematico en idiomas de bajos recursos: el base obtiene un 0,3450 de exactitud en banjar, mientras que este checkpoint alcanza un 0,4412, una mejora de 9,63 puntos porcentuales, a costa de una perdida de 2,58 puntos en ingles (de 0,7908 a 0,7650). Es relevante porque documenta de forma reproducible el compromiso entre especializacion linguistica y olvido catastrofico, y porque publica todos los hiperparametros, revisiones de dataset y evaluaciones con intervalos de confianza de Wilson.

Se trata de un adaptador LoRA fusionado o empaquetado en formato `safetensors` con la libreria `transformers`, con licencia MIT y un tamano de repositorio de 3,9 GB. El contexto, la arquitectura detallada y el numero de parametros del base no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `Qwen/Qwen3.5-2B`, tipo `qwen3_5_text`) |
| Parametros totales | no disponible (el recuento de parametros esta sin verificar; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `safetensors`; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | banjar (`bjn`) como idioma de entrenamiento; el base se evalua tambien en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA sobre `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen 3.5 de tipo texto (`qwen3_5_text`). No se especifica en la informacion disponible si el base emplea atencion estandar, atencion lineal u otra variante, ni el numero de capas o dimensiones. El adaptador se aplica sobre modulos lineales de proyeccion y compuertas: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y los modulos de entrada `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`, lo que sugiere que el base incorpora bloques con proyecciones de entrada adicionales (posiblemente mecanismos de estado o atencion hibrida), aunque no se confirma.

El entrenamiento se realizo con el metodo RFT-SFT (LoRA) sobre el dataset `sanggusti/gsm8k-bjn-rft` (revision `790e44303f8a5037b866f7778e9dc1cc19cb59fa`), con 529 filas y cobertura 0,529. Hiperparametros: `lora_r=16`, `lora_alpha=32`, `lora_dropout=0,05`, `lr=0,0002`, `batch_size=4`, 3 epocas, scheduler coseno con `scheduler_num_cycles=0,5`, `warmup_ratio=0,03`, `weight_decay=0,0`, `max_grad_norm=1,0` y `train_on_inputs=True`. No se indica el numero total de tokens de entrenamiento ni si hubo fases adicionales de RLHF o DPO mas alla del esquema RFT-SFT declarado.

## Capacidades

- Generacion de texto conversacional en banjar y en ingles, con soporte de formato conversacional (`conversational`).
- Razonamiento aritmetico de varios pasos orientado a problemas de tipo GSM8K, con evaluacion a temperatura 0,0 y hasta 2048 tokens de generacion.
- Resolucion de problemas matematicos en un idioma de bajos recursos, con una exactitud numerica de 0,4412 en banjar segun el scorer `numeric_match_locale`.
- Capacidad de ajuste mediante LoRA sobre modulos lineales, lo que permite reentrenar o fusionar el adaptador con el base.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Investigacion sobre olvido catastrofico: el checkpoint sirve como punto de comparacion controlado para medir cuanto rendimiento en ingles se pierde (2,58 puntos) al especializar un modelo de 2B en banjar, con intervalos de Wilson publicados.
- Evaluacion de tecnicas de preference tuning en idiomas de bajos recursos: permite reproducir el estudio `s01c_language_medium` con la misma semilla (22) y las mismas revisiones de dataset fijadas.
- Educacion matematica en banjar: el modelo puede resolver problemas aritmeticos de nivel escolar en ese idioma, aunque con una exactitud del 44 % que exige revision humana.
- Generacion de datos sinteticos en banjar: puede producir soluciones paso a paso que luego se filtran con el scorer `numeric_match_locale` para ampliar corpus de entrenamiento.
- Linea base para comparativas de adaptadores: al estar el adaptador LoRA y los hiperparametros documentados, es util como referencia en experimentos de ajuste de rango, alpha o modulos objetivo.
- Analisis de regresion multilingue: el par de evaluaciones en banjar e ingles permite estudiar el equilibrio entre especializacion y retencion en modelos pequenos.
- Prototipado docente o de demostracion: con 3,9 GB de repositorio y un base de 2B, es viable ejecutarlo en entornos de laboratorio con una sola GPU consumer para experimentos de investigacion.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos de Wilson al 95 %. La referencia base es el modelo fijado evaluado en el mismo split; delta en puntos de exactitud.

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| bjn | nativo (idioma de entrenamiento y evaluacion coinciden) | 0,4412 [0,415; 0,468] | 1319 | 0,3450 | +9,63 | `sanggusti/gsm8k-bjn@87328ed9` |
| bjn (pro1) | nativo sobre la reinstanciacion pro1 | 0,4132 [0,387; 0,440] | 1319 | 0,3161 | +9,70 | `sanggusti/gsm8k-bjn-pro1@7133d325` |
| en | regresion en ingles (comprobacion de olvido) | 0,7650 [0,741; 0,787] | 1319 | 0,7908 | -2,58 | `sanggusti/gsm8k-en@7b1298ef` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano de repositorio es de 3,9 GB, pero el recuento de parametros esta sin verificar y no se infiere de ese dato.
- GPU recomendadas: no disponible. Al tratarse de un base de 2B con adaptador LoRA, es razonable esperar viabilidad en GPU consumer, pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles (`endpoints_compatible` en los tags). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`sanggusti/gsm8k-bjn-...-qwen35-2b-sft-r2`) | no disponible (base 2B) | no disponible | 0,4412 en GSM8K-bjn; 0,7650 en GSM8K-en | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | 2B (segun nombre del base) | no disponible | 0,3450 en GSM8K-bjn; 0,7908 en GSM8K-en | no disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros adaptadores o modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al base frente al checkpoint ajustado.

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: la model card indica que esta en `pool_exclude` y que la deteccion de idioma (LID) queda por debajo del umbral de 0,90, lo que cuestiona la calidad de las etiquetas linguisticas del dataset.
- Exactitud matematica moderada: 0,4412 en banjar implica que mas de la mitad de los problemas se responden incorrectamente; no es apto para uso autonomo sin verificacion.
- Olvido en ingles: la regresion de -2,58 puntos en GSM8K-en muestra perdida de capacidad en el idioma original del base.
- Riesgo de alucinacion en cadenas de razonamiento matematico, especialmente al generar hasta 2048 tokens a temperatura 0,0.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia que no se detalla en la informacion disponible y debe verificarse antes de produccion.
- El dataset de entrenamiento tiene solo 529 filas, lo que limita la generalizacion y aumenta el riesgo de sobreajuste al split de evaluacion.
- No se documentan longitudes de contexto, cuantizaciones ni rendimiento en otros idiomas distintos de `bjn` e `en`.
- El recuento de parametros y el tamano real del modelo estan sin verificar; no deben inferirse del tamano del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft
- Dataset de evaluacion (bjn): https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion (bjn pro1): https://huggingface.co/datasets/sanggusti/gsm8k-bjn-pro1
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
