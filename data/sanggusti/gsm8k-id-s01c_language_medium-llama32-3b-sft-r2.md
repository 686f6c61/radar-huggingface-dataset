# sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r2

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r2` es un checkpoint de ajuste fino (SFT con LoRA) derivado de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de ajuste por preferencias nativo (identificado en la model card como "native-preference-tuning study", configuracion `s01c_language_medium`). El objetivo declarado es el ajuste en indonesio (`id`) sobre el conjunto de datos `sanggusti/gsm8k-id-rft`, una version en indonesio de GSM8K orientada a razonamiento matematico de nivel escolar.

El modelo se presenta explicitamente como un artefacto de investigacion (`Research artifact`), con una evaluacion unica sobre la particion `sanggusti/gsm8k-id@4123fdb5`: una exactitud de 0,6566 (intervalo de Wilson al 95 %: 0,631-0,682) sobre 1319 ejemplos, con decodificacion greedy (temperatura 0,0) y un maximo de 2048 tokens generados. No se proporcionan datos del modelo base en esa misma particion (aparecen como `?`), por lo que no es posible cuantificar la mejora atribuible al ajuste.

Su relevancia es acotada: se trata de un experimento reproducible de ajuste en un idioma de bajos recursos con un modelo pequeno (3B), util como referencia metodologica para estudios de SFT/RFT en indonesio, pero sin garantias de calidad para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, base `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el modelo base es de 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican versiones GGUF ni cuantizaciones) |
| Idiomas soportados | Indonesio (`id`) como idioma de ajuste; el modelo base soporta multilingue, pero no se detalla en la informacion disponible |
| Licencia | MIT (segun la model card); el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia de Llama 3.2 Community License |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con atencion causal estandar. Sobre esa base se aplica un ajuste fino supervisado (SFT) con LoRA, segun la model card, con los siguientes hiperparametros: `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, modulos objetivo `['down_proj', 'v_proj', 'up_proj', 'o_proj', 'q_proj', 'k_proj', 'gate_proj']` (todas las capas lineales), `batch_size=4`, `learning_rate=0.0002`, `n_epochs=3`, scheduler coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0` y `train_on_inputs=True`. La semilla empleada es 22.

El conjunto de entrenamiento es `sanggusti/gsm8k-id-rft` en la revision `d5054faddb3ab733e15efc48a6542b4ed86cec1a`, con 807 filas y una cobertura de 0,807. El metodo se etiqueta como RFT-SFT (Rejection Fine-Tuning seguido de SFT), aunque la model card no detalla el procedimiento de generacion de candidatos ni el criterio de filtrado. No se menciona RLHF, DPO ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto en indonesio, orientada a la resolucion de problemas matematicos de nivel escolar (GSM8K).
- Razonamiento aritmetico paso a paso, evaluado con el scorer `numeric_match_locale` (comparacion numerica sensible a la configuracion regional).
- Hereda del modelo base Llama 3.2 3B Instruct las capacidades generales de instruccion, aunque el ajuste se ha centrado en el dominio matematico en indonesio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (el modelo base lo soporta, pero no se documenta para este checkpoint).
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente; el ajuste RFT-SFT sugiere entrenamiento en cadenas de razonamiento, pero no se detalla.
- Capacidades multilingues: limitadas al indonesio como idioma de ajuste; no se documentan otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Evaluacion metodologica de SFT/RFT en idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 22, hiperparametros documentados) para estudios que midan el efecto de LoRA sobre Llama 3.2 3B en indonesio.
- Investigacion sobre razonamiento matematico en indonesio: util para analizar como un modelo de 3B ajustado con 807 ejemplos de GSM8K-id se comporta en problemas aritmeticos de varios pasos, con una linea base de exactitud de 0,6566.
- Generacion de datos sinteticos de entrenamiento: el modelo puede producir soluciones paso a paso en indonesio que, tras filtrado, alimenten iteraciones posteriores de RFT.
- Prototipado de tutoria matematica en indonesio: para demos academicas de resolucion de problemas escolares, siempre que se acepte la tasa de error del ~34 %.
- Benchmarking de pipelines de evaluacion: el scorer `numeric_match_locale` y la particion `sanggusti/gsm8k-id@4123fdb5` permiten validar herramientas de evaluacion multilingue.
- Estudio de transferencia linguistica: comparar el rendimiento en indonesio frente al modelo base sin ajustar para medir la ganancia del SFT en un idioma concreto.

## Benchmarks y rendimiento

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| id | native, contrast base | 0,6566 [0,631, 0,682] (Wilson 95 %) | 1319 | no disponible | no disponible | `sanggusti/gsm8k-id@4123fdb5` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible. La evaluacion se realizo con temperatura 0,0 y un maximo de 2048 tokens generados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo de 3B en safetensors (fp16/bf16), se situaria en torno a 6-7 GB de VRAM, pero este dato no esta confirmado en la ficha del autor.
- GPU recomendadas: no disponibles. El modelo base Llama 3.2 3B es ejecutable en GPUs consumer de gama media-alta (por ejemplo, RTX 3060 12 GB o superiores), pero no se documenta en esta ficha.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 3B, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: la libreria declarada es `transformers`; no se publican pesos GGUF ni configuraciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r2` | 3B (base) | no disponible | MIT (model card) / Llama 3.2 Community License (base) | Hugging Face, 76 descargas | 0,6566 en GSM8K-id (n=1319) |
| `meta-llama/Llama-3.2-3B-Instruct` | 3B | 128k (segun documentacion del base) | Llama 3.2 Community License | Hugging Face | no disponible en esta ficha |
| `sanggusti/gsm8k-id-rft` (dataset, no modelo) | no aplica | no aplica | no disponible | Hugging Face | no aplica |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como `Research artifact` y remite a los informes del estudio para conocer su alcance; no esta pensado para produccion.
- Riesgo de alucinacion: como todo modelo de 3B ajustado con solo 807 ejemplos, puede generar razonamientos plausibles pero incorrectos; la exactitud medida es del 65,66 %, lo que implica un ~34 % de fallos en GSM8K-id.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto e idioma: el ajuste se limita al indonesio; no se documentan capacidades en otros idiomas ni la longitud de contexto efectiva tras el ajuste.
- Restricciones de licencia: la model card declara MIT, pero al derivar de `meta-llama/Llama-3.2-3B-Instruct` pueden aplicar las condiciones de la Llama 3.2 Community License; conviene verificar la compatibilidad antes de un uso comercial.
- Ausencia de linea base: la evaluacion no incluye el rendimiento del modelo base en la misma particion (aparece como `?`), por lo que no se puede atribuir la exactitud observada al ajuste.
- Despliegue: no se publican cuantizaciones ni pesos GGUF, lo que limita el uso en entornos con recursos reducidos sin conversion previa.
- Datos incompletos: no se especifican parametros totales verificados, contexto, idiomas soportados ni requisitos de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-id
