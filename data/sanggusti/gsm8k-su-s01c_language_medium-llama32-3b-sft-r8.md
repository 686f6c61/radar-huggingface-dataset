# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r8

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r8` es un checkpoint de ajuste fino (LoRA) derivado de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de preference tuning nativo orientado a lenguas de bajos recursos. El modelo emplea la lengua `su` (sundanes) como idioma de entrenamiento y ha sido entrenado mediante RFT-SFT (rejection fine-tuning seguido de supervisión) sobre el conjunto de datos `sanggusti/gsm8k-su-rft`, una adaptación al sundanes del benchmark GSM8K de razonamiento matemático.

El checkpoint se construye sobre la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con adaptadores LoRA de rango 16 aplicados a todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento cubre 390 filas del dataset durante 3 épocas, con learning rate 2e-4, batch size 4 y scheduler coseno. La relevancia de este artefacto es fundamentalmente investigadora: documenta un punto concreto (semilla 88) de una serie experimental reproducible sobre razonamiento matemático en una lengua de bajos recursos.

El modelo reporta una precisión de 0,2949 (intervalo de Wilson del 95 %: [0,271, 0,320]) sobre 1319 ejemplos del split de evaluación `sanggusti/gsm8k-su`, con decodificación greedy (temperatura 0,0) y un máximo de 2048 tokens generados. No se proporcionan métricas de la línea base ni deltas en la model card, por lo que no es posible cuantificar la mejora atribuible al ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) con adaptadores LoRA |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del modelo base, no confirmada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `su` (sundanes) como idioma de entrenamiento; el modelo base soporta multilingue, pero no se documenta el alcance resultante |
| Licencia | MIT (segun el frontmatter de la model card) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,5 GB |
| Libreria | transformers |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Metodo de ajuste | RFT-SFT (LoRA) |
| Dataset de entrenamiento | sanggusti/gsm8k-su-rft (revision aea949aa550a4a515552406caf98c40807848b02), 390 filas |
| Semilla | 88 |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2 con 3 mil millones de parametros y ajuste por instrucciones. Sobre esa base se aplica un ajuste LoRA con rango 16, alpha 32, dropout 0,05 y modulos objetivo `o_proj`, `up_proj`, `q_proj`, `v_proj`, `down_proj`, `gate_proj` y `k_proj` (todos los lineales). El entrenamiento se realiza en 3 epocas con batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0,0, max grad norm 1,0 y `train_on_inputs=True`.

El metodo se denomina RFT-SFT: rejection fine-tuning (generacion de candidatos y filtrado por correccion) seguido de ajuste supervisado sobre las respuestas aceptadas. El dataset `sanggusti/gsm8k-su-rft` contiene 390 filas, una adaptacion al sundanes de GSM8K orientada a problemas aritmeticos de varios pasos. La model card no documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset, y tampoco indica si se aplicaron etapas adicionales de RLHF o DPO. No se describen innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) mas alla del propio pipeline de ajuste LoRA.

## Capacidades

- Generacion de texto en sundanes (`su`) y, por herencia del modelo base, en otros idiomas, aunque el alcance multilingue resultante no esta documentado.
- Razonamiento matematico de varios pasos orientado a problemas tipo GSM8K, evaluado con el scorer `numeric_match_locale`.
- Resolucion de problemas aritmeticos con respuesta numerica final, en el formato del benchmark GSM8K.
- Capacidad de seguir instrucciones heredada de Llama 3.2 3B Instruct.
- No se documenta soporte de tool calling / function calling en la model card.
- No se documenta soporte de agentes ni razonamiento multi-paso fuera del dominio matematico.
- No se documenta vision, audio, modo thinking ni etiquetas think.

## Casos de uso

- Investigacion sobre razonamiento matematico en lenguas de bajos recursos: el modelo sirve como punto experimental reproducible (semilla 88) dentro de la serie `s01c_language_medium`, permitiendo comparar variantes de ajuste sobre el mismo split de evaluacion.
- Evaluacion de tecnicas de preference tuning: al estar acompanado de hiperparametros completos y pines de dataset, es util para reproducir y auditar pipelines RFT-SFT con LoRA.
- Generacion de respuestas aritmeticas en sundanes: puede emplearse para producir soluciones paso a paso a problemas de primaria en ese idioma, con la precision reportada de 0,2949.
- Banco de pruebas para cuantizacion y despliegue: al ser un modelo de 3B con pesos safetensors, sirve para medir el impacto de la cuantizacion en tareas de razonamiento en lenguas de bajos recursos.
- Fine-tuning adicional: los adaptadores LoRA y la configuracion documentada permiten continuar el ajuste sobre dominios relacionados (otros benchmarks traducidos al sundanes).
- Analisis de sesgos y cobertura linguistica: util para estudiar como un modelo predominantemente angloparlante se comporta tras un ajuste ligero en una lengua de bajos recursos.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| su | native, contrast base | 0,2949 [0,271, 0,320] (Wilson 95 %) | 1319 | no disponible | no disponible | sanggusti/gsm8k-su@f1708e79 |

El scorer empleado es `numeric_match_locale` (primario), con temperatura de decodificacion 0,0 y max tokens 2048. La model card indica que la referencia base es el modelo base fijado evaluado sobre el mismo split, pero los campos de precision base y delta figuran como no disponibles en la informacion proporcionada, por lo que no se puede cuantificar la mejora del ajuste. No se publican resultados de MMLU, HumanEval, GSM8K en ingles ni otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 3B parametros y el repositorio ocupa 6,5 GB, pero no se confirma el tamano efectivo de pesos ni el formato de cuantizacion.
- GPU recomendadas: no disponible en la model card. Por el tamano del modelo base (3B), cabria esperar ejecucion en GPU consumer de gama alta, pero no se documenta ni se confirma.
- Cabe en GPU consumer: no confirmado en la informacion proporcionada.
- Opciones de despliegue: la model card declara `library_name: transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r8 | No disponible (base 3B) | No disponible | 0,2949 en gsm8k-su (n=1319) | MIT | Hugging Face, 125 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3B | No disponible en esta ficha | No disponible | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie s01c_language_medium | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria (ajustes de Llama 3.2 3B para lenguas de bajos recursos o para GSM8K traducido). La unica referencia solida es el modelo base, cuyo rendimiento en `gsm8k-su` no se reporta en la informacion disponible.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo etiqueta como "Research artifact" y remite a los informes del estudio para conocer su alcance; no esta pensado como modelo de produccion.
- Precision limitada: 0,2949 sobre `gsm8k-su` implica que aproximadamente 7 de cada 10 problemas evaluados no se resuelven correctamente.
- Sin datos de la linea base: no se reporta la precision del modelo base ni el delta, por lo que no se puede verificar que el ajuste aporte mejora.
- Cobertura de datos reducida: el entrenamiento usa 390 filas, lo que limita la generalizacion fuera del dominio GSM8K en sundanes.
- Riesgo de alucinacion: no se documenta ninguna mitigacion especifica; el modelo base Llama 3.2 3B es propenso a errores en razonamiento aritmetico.
- Sesgos conocidos: no se documentan en la model card; los sesgos del modelo base no se han caracterizado tras el ajuste.
- Alcance linguistico: el ajuste se realiza solo en `su`; el comportamiento en castellano u otros idiomas no esta evaluado.
- Licencia: la model card declara MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia (Llama 3.2 Community License) cuyos terminos pueden aplicar al uso derivado; conviene verificar la compatibilidad antes de uso comercial.
- Contexto: no se documenta la longitud de contexto efectiva tras el ajuste.
- Sin soporte documentado de tool calling ni agentes: no apto para pipelines que requieran function calling sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r8
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
