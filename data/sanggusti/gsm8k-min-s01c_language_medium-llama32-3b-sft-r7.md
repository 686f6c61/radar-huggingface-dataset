# sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r7

## Resumen

`gsm8k-min-s01c_language_medium-llama32-3b-sft-r7` es un checkpoint de ajuste fino mediante LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`, desarrollado por el usuario `sanggusti` como parte de un estudio de ajuste de preferencias nativo (serie `s01c_language_medium`). El objetivo es mejorar el razonamiento aritmetico en lengua min, una lengua regional de Indonesia con muy pocos recursos digitales, usando el conjunto `sanggusti/gsm8k-min-rft` (427 filas) con un metodo de RFT-SFT (rejection fine-tuning con supervisado) y semilla 77.

El modelo hereda la arquitectura de Llama 3.2 3B Instruct (transformer denso de 3.000 millones de parametros, ventana de contexto de 128.000 tokens y tokenizer multilingue de 128.256 entradas) y se distribuye como adaptador LoRA en formato safetensors con licencia MIT. Su relevancia radica en que documenta una receta reproducible de ajuste de bajo coste para una lengua de bajos recursos, con evaluacion numerica publicada (0,3889 de precision en el conjunto de desarrollo min, n=1319) y trazabilidad completa de hiperparametros y datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2 3B Instruct), decodificador autorregresivo con RoPE y GQA |
| Parametros totales | 3.000 millones (modelo base); adaptador LoRA con rango 16 sobre todas las capas lineales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible en la model card; el modelo base admite cuantizacion GGUF, AWQ, GPTQ y bitsandbytes (no verificada para este adaptador) |
| Idiomas soportados | min (lengua min) como idioma de entrenamiento; el modelo base soporta oficialmente ingles, aleman, frances, hindi, italiano, portugues, espanol y tailandes, con capacidad multilingue adicional no garantizada |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA); tamano del repositorio 6,5 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Dataset de entrenamiento | sanggusti/gsm8k-min-rft (revision 96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63, 427 filas) |
| Descargas | 163 |
| Fecha de creacion | 2026-12-10 |
| Ultima actualizacion | 2026-12-17 |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer denso de 3.000 millones de parametros con atencion de consultas agrupadas (GQA), RoPE y una ventana de contexto de 128.000 tokens. Sobre esa base se aplica un adaptador LoRA de rango 16 (`lora_r=16`), `lora_alpha=32`, `lora_dropout=0.05` y modulos objetivo `up_proj`, `down_proj`, `o_proj`, `v_proj`, `q_proj`, `gate_proj` y `k_proj` (todas las capas lineales). El entrenamiento se realiza con `train_on_inputs=True`, lo que significa que la perdida se calcula tambien sobre los tokens de entrada, no solo sobre la respuesta.

La receta de entrenamiento usa el metodo RFT-SFT (rejection fine-tuning seguido de ajuste supervisado) sobre el conjunto `sanggusti/gsm8k-min-rft`, que contiene 427 filas con cobertura 0,427. Los hiperparametros documentados son: `batch_size=4`, `learning_rate=0.0002`, `n_epochs=3`, planificador coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0` y `min_lr_ratio=0.0`. La evaluacion se realiza con el scorer `numeric_match_locale` (coincidencia numerica con formato local), decodificacion greedy (`temperature=0.0`) y un maximo de 2048 tokens generados.

## Capacidades

- Generacion de texto en lengua min y, por herencia del modelo base, en los ocho idiomas oficialmente soportados por Llama 3.2 (ingles, aleman, frances, hindi, italiano, portugues, espanol y tailandes).
- Razonamiento aritmetico y resolucion de problemas de matematicas de primaria del estilo GSM8K, con evaluacion cuantitativa publicada (0,3889 de precision en el conjunto de desarrollo min).
- Formato conversacional y de instrucciones heredado del modelo base, con soporte para turnos multi-turno.
- Generacion de codigo y comprension de lenguajes de programacion (capacidad heredada del modelo base, no evaluada especificamente en este checkpoint).
- Soporte de tool calling y function calling heredado de Llama 3.2 Instruct, no validado tras el ajuste LoRA.
- Capacidad multilingue limitada: el ajuste se ha realizado solo en lengua min, por lo que el rendimiento en otros idiomas puede degradarse respecto al modelo base.
- No dispone de vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Investigacion academica sobre ajuste de preferencias en lenguas de bajos recursos: el repositorio documenta hiperparametros, revisiones de dataset y exportaciones de evaluacion, lo que permite reproducir el experimento y compararlo con otras configuraciones de la serie `s01c_language_medium`.
- Evaluacion comparativa de metodos RFT-SFT frente a DPO u otros esquemas de alineamiento: el checkpoint sirve como punto de referencia con una metrica publicada (0,3889 de precision, n=1319) y un intervalo de Wilson al 95 % (0,363-0,416).
- Asistente de resolucion de problemas aritmeticos en lengua min: el modelo puede atender consultas de matematicas escolares en ese idioma, con un rendimiento aproximado del 39 % en el conjunto de evaluacion, adecuado para prototipos pero no para produccion sin validacion adicional.
- Generacion de datos sinteticos en lengua min: al estar ajustado sobre un dataset de RFT, puede usarse para ampliar corpus de entrenamiento de otros modelos en esa lengua, siempre que se filtre la calidad de las salidas.
- Base para experimentos de cuantizacion y despliegue en hardware modesto: al ser un adaptador LoRA sobre un modelo de 3.000 millones de parametros, puede fusionarse con el base y cuantizarse a 4 bits para ejecutarse en GPU de consumo.
- Docencia y formacion en ajuste fino: el checkpoint ilustra un flujo completo de LoRA con hiperparametros explicitos, util como ejemplo practico en cursos de fine-tuning.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Dataset de evaluacion |
|---|---|---|---|---|---|---|
| min | native, contrast base | 0,3889 [0,363, 0,416] (Wilson 95 %) | 1319 | no disponible | no disponible | sanggusti/gsm8k-min@d468efb6 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K en otros idiomas) en la informacion disponible. El scorer utilizado es `numeric_match_locale`, con decodificacion greedy y maximo de 2048 tokens. La model card indica que no hay referencia del modelo base disponible porque las evaluaciones de desarrollo quedan fuera de la matriz del estudio.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3.000 millones de parametros en precision fp16 requiere aproximadamente 6-7 GB de VRAM para los pesos, mas overhead de activaciones y cache KV; en cuantizacion 8 bits unos 3,5-4 GB y en 4 bits unos 2-2,5 GB. El adaptador LoRA anade una cantidad marginal de memoria.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegue de produccion con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) para desarrollo e inferencia con contexto extendido; RTX 4070 (12 GB) o RTX 4060 Ti (16 GB) para inferencia en fp16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion 4-8 bits, y en 12-16 GB en fp16 con contexto reducido.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y, tras fusionar el adaptador con el base, vLLM, llama.cpp, Ollama y TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en min | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-min-s01c_language_medium-llama32-3b-sft-r7 | 3.000 M (base) + LoRA r=16 | 128.000 tokens | 0,3889 (n=1319, numeric_match_locale) | MIT | Hugging Face, 163 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.000 M | 128.000 tokens | no disponible | Llama 3.2 Community License | Hugging Face, acceso restringido |
| meta-llama/Llama-3.2-1B-Instruct | 1.200 M | 128.000 tokens | no disponible | Llama 3.2 Community License | Hugging Face, acceso restringido |
| Qwen2.5-3B-Instruct | 3.000 M | 32.768 tokens | no disponible | Apache 2.0 | Hugging Face |

La comparativa con modelos de la misma categoria (3B ajustados para matematicas en lenguas de bajos recursos) no esta disponible en la informacion proporcionada, ya que no se han encontrado checkpoints equivalentes para lengua min en la busqueda realizada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como "research artifact" y remite a los informes del estudio para conocer su alcance; no esta pensado para uso en produccion sin validacion adicional.
- Precision limitada: 0,3889 de precision en el conjunto de desarrollo min implica que aproximadamente 6 de cada 10 respuestas son incorrectas en tareas aritmeticas de ese idioma.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Llama 3.2 3B Instruct, hereda los sesgos del modelo base, no evaluados en lengua min.
- Riesgo de alulcinacion: presente como en cualquier modelo de 3B; el ajuste sobre solo 427 filas puede incrementar el sobreajuste al dominio GSM8K y degradar la generalizacion fuera de el.
- Limitaciones de idioma: el ajuste se ha realizado unicamente en lengua min; el rendimiento en los ocho idiomas oficiales de Llama 3.2 puede haberse degradado respecto al modelo base.
- Restricciones de licencia: el adaptador se publica con licencia MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` esta sujeto a la Llama 3.2 Community License, que impone condiciones adicionales (incluida la licencia de uso aceptable y la atribucion) al uso combinado.
- Caveat de entrenamiento: `train_on_inputs=True` hace que la perdida incluya los tokens de entrada, lo que puede afectar la calidad de las respuestas generadas en comparacion con un ajuste estandar solo sobre la respuesta.
- Tamano del repositorio: 6,5 GB, lo que sugiere que el checkpoint puede incluir pesos fusionados o artefactos adicionales no detallados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r7
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-min
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
