# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r5

## Resumen

`gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r5` es un checkpoint de ajuste fino mediante LoRA (SFT con datos de preferencia, RFT-SFT) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti como parte de un estudio de "native preference tuning". Su objetivo concreto es mejorar el razonamiento aritmetico en banjar (bjn), una lengua de Indonesia con pocos recursos, evaluada sobre el conjunto GSM8K traducido a ese idioma.

El modelo no es una release generalista sino un artefacto de investigacion reproducible: la model card documenta la revision exacta del dataset (`sanggusti/gsm8k-bjn-rft`, 529 filas), los hiperparametros completos del entrenamiento (LoRA r=16, alpha=32, 3 epocas, learning rate 2e-4) y los resultados de evaluacion con intervalos de confianza de Wilson. Su relevancia radica en que cuantifica la ganancia de un ajuste de bajo rango sobre un modelo de 2B en un idioma de bajos recursos: +7,05 puntos de precision en banjar respecto al base, manteniendo practicamente intacto el rendimiento en ingles (+0,08 puntos).

El checkpoint se distribuye en formato safetensors dentro de un repositorio de 3,9 GB y esta etiquetado como adaptador LoRA sobre Qwen/Qwen3.5-2B. La licencia es MIT, lo que permite uso comercial y modificacion, aunque el modelo esta pensado para investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 text, segun tag `qwen3_5_text`); el checkpoint es un adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento del hub no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Banjar (`bjn`) como idioma de entrenamiento; ingles (`en`) como referencia de regresion |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de 2 mil millones de parametros, y aplica un ajuste LoRA de rango 16 con alpha 32 y dropout 0,05 sobre todos los modulos lineales (`all-linear`), incluyendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z` y `out_proj`. El entrenamiento se realizo con batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, 3 epocas y `train_on_inputs=True`.

Los datos provienen de una unica fuente: `sanggusti/gsm8k-bjn-rft` en la revision `790e44303f8a5037b866f7778e9dc1cc19cb59fa`, con 529 filas y una cobertura de 0,529. El metodo se etiqueta como RFT-SFT (SFT sobre datos generados por rejection fine-tuning) con semilla 55. La evaluacion usa el scorer `numeric_match_locale` con temperatura de decodificacion 0,0 y un maximo de 2048 tokens, con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generacion de texto en banjar y en ingles, heredada del modelo base Qwen/Qwen3.5-2B.
- Razonamiento aritmetico de varios pasos orientado a problemas de tipo GSM8K, con la mejora especifica documentada en el idioma de entrenamiento.
- Conversacion multi-turno (tag `conversational` en el hub).
- Capacidad multilingue limitada: el entrenamiento se restringe a `bjn`, y el ingles se usa solo como control de olvido catastrofico.
- No se documentan capacidades de tool calling, function calling, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Investigacion sobre ajuste de bajo rango en lenguas de bajos recursos: el checkpoint sirve como punto de referencia reproducible para comparar LoRA sobre un modelo de 2B frente a otros metodos, gracias a la documentacion completa de hiperparametros y revisiones de dataset.
- Evaluacion de olvido catastrofico multilingue: la metrica de regresion en ingles (+0,08 puntos) permite usar el modelo como caso de estudio de hasta que punto un ajuste en banjar preserva el rendimiento en el idioma original.
- Generacion de datos sinteticos en banjar: el modelo puede producir soluciones aritmeticas paso a paso en banjar para ampliar conjuntos de entrenamiento en ese idioma.
- Tutorizacion basica de matematicas en banjar: con un 41,55 % de precision en GSM8K-bjn, es adecuado para entornos experimentales o de prototipado, no para produccion sin validacion humana.
- Banco de pruebas de pipelines de evaluacion: el scorer `numeric_match_locale` y los intervalos de Wilson documentados permiten reproducir el protocolo de evaluacion en otros idiomas de la misma serie.
- Fine-tuning posterior: al ser un adaptador LoRA sobre Qwen3.5-2B con licencia MIT, puede fusionarse o combinarse con otros adaptadores en experimentos de investigacion.

## Benchmarks y rendimiento

| Evaluacion | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| bjn | nativo (idioma de entrenamiento y evaluacion coinciden) | 0,4155 [0,389; 0,442] | 1319 | 0,3450 | +7,05 |
| bjn (pro1) | nativo sobre la reinstanciacion pro1 | 0,3973 [0,371; 0,424] | 1319 | 0,3161 | +8,11 |
| en | regresion en ingles (control de olvido) | 0,7915 [0,769; 0,813] | 1319 | 0,7908 | +0,08 |

Los intervalos son de Wilson al 95 %. La decodificacion se realizo con temperatura 0,0 y un maximo de 2048 tokens. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros del hub no esta verificado y la model card no indica el tamano efectivo del adaptador; no se infiere a partir del tamano del repo (3,9 GB).
- GPU recomendadas: no disponible. Al tratarse de un adaptador LoRA sobre un modelo base de 2B, la inferencia requiere cargar el modelo base Qwen/Qwen3.5-2B ademas del adaptador.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada en el hub); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r5 | No disponible (adaptador LoRA sobre Qwen3.5-2B) | No disponible | 0,4155 en GSM8K-bjn nativo | MIT | Hugging Face, 67 descargas |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre del modelo) | No disponible | 0,3450 en GSM8K-bjn nativo | No disponible en la informacion proporcionada | Hugging Face |
| Otros checkpoints de la serie s01c | No disponible | No disponible | No disponible | MIT (segun este checkpoint) | No disponible en la informacion proporcionada |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: la model card indica que la deteccion de idioma (LID) esta por debajo del umbral de 0,90 y que la lengua se marco como `pool_exclude`.
- La precision en la tarea objetivo es del 41,55 %, insuficiente para uso en produccion sin supervision humana.
- Riesgo de alucinacion en razonamiento aritmetico: no se documentan mecanismos de verificacion ni calibracion de confianza.
- Cobertura de datos limitada: solo 529 filas de entrenamiento con cobertura 0,529, lo que restringe la generalizacion.
- El checkpoint es un adaptador LoRA, no un modelo autonomo: requiere el modelo base Qwen/Qwen3.5-2B para su uso.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- La licencia MIT permite uso comercial, pero el modelo esta etiquetado como `research` y no se ha validado en escenarios de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft
- Dataset de evaluacion (bjn): https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion (bjn pro1): https://huggingface.co/datasets/sanggusti/gsm8k-bjn-pro1
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
