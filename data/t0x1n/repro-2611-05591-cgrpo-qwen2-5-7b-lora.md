# T0X1N/repro-2611.05591-cgrpo-qwen2.5-7b-lora

## Resumen

Este repositorio contiene dos adaptadores LoRA entrenados por el usuario T0X1N para reproducir el metodo C-GRPO (conformal rollout-budget GRPO) descrito en el articulo arXiv 2611.05591, aplicado sobre el modelo base Qwen/Qwen2.5-7B-Instruct. El objetivo no es publicar un modelo de proposito general, sino generar artefactos de investigacion que permitan verificar experimentalmente las afirmaciones del articulo sobre eficiencia en el presupuesto de rollouts durante el entrenamiento con GRPO en la tarea GSM8K.

Los adaptadores se dividen en dos carpetas: `cgrpo/`, que implementa el metodo propuesto con presupuesto de rollouts adaptativo basado en prediccion conforme, y `grpo-g32/`, que sirve como linea base estatica con 32 rollouts por prompt. Ambos se entrenaron durante 300 pasos con LoRA de rango 16 sobre el modelo base de 7.000 millones de parametros, y se evaluaron sobre el split de test de GSM8K (1.319 items).

La relevancia de este repositorio es metodologica: documenta de forma transparente un intento de reproduccion con veredicto INCONCLUSIVE, incluyendo semillas multiples, intervalos de confianza y tasas de truncamiento, lo que resulta util para investigadores interesados en la replicabilidad de tecnicas de RL para razonamiento matematico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptadores LoRA |
| Parametros totales | 7B en el modelo base; adaptadores LoRA con r=16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (adaptadores en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros. Sobre el se aplican adaptadores LoRA con rango 16, alpha 32 y dropout 0,05. El entrenamiento sigue el algoritmo GRPO (Group Relative Policy Optimization) en dos variantes: C-GRPO, que utiliza prediccion conforme para ajustar dinamicamente el numero de rollouts por prompt con epsilon 0,05, delta automatico y k_max 32; y GRPO estatico con G=32 rollouts por prompt como linea base.

Los hiperparametros registrados son: 300 pasos de entrenamiento, learning rate 2e-6, beta_kl 0,05, batch size 4, 2.000 prompts de entrenamiento y 200 de calibracion (solo para C-GRPO), muestreo con temperatura 0,7 y top_p 0,9 hasta 256 tokens nuevos, conjunto de recompensas {1, 0, -1} y semilla 0 para la ejecucion principal (existe tambien una semilla 1 en la carpeta `seed1/`). Los datos provienen de openai/gsm8k en su revision 740312add88f781978c0658806c59bc2815b9866. El codigo upstream es AryaFayyazi/CGRPO (licencia MIT), con parches para recompensa binaria y muestreo de evaluacion.

## Capacidades

- Generacion de texto y resolucion de problemas aritmeticos de primaria (GSM8K).
- Razonamiento paso a paso en el dominio de problemas verbales matematicos.
- No dispone de capacidades de vision, audio ni tool calling documentadas.
- No se ha verificado soporte multilingue; el entrenamiento se limita a GSM8K en ingles.
- No incluye modo de razonamiento extendido ni etiquetas think.
- Al ser adaptadores LoRA, las capacidades del modelo base Qwen2.5-7B-Instruct se conservan teoricamente, pero no se han evaluado fuera de GSM8K.

## Casos de uso

- Reproduccion academica de C-GRPO: investigadores pueden cargar los adaptadores y comparar curvas de aprendizaje frente a la linea base GRPO estatica para verificar los resultados del articulo arXiv 2611.05591.
- Estudio de eficiencia en presupuesto de rollouts: el adaptador `cgrpo/` permite medir el numero medio de rollouts por prompt (k-bar ~9,95) frente a los 32 fijos de la linea base, util para analisis de coste computacional en RL.
- Analisis de reproducibilidad y varianza entre semillas: la existencia de las carpetas seed0 y seed1 permite estudiar la sensibilidad del metodo a la semilla de entrenamiento, con veredictos divergentes documentados.
- Evaluacion de truncamiento en generacion: los logs publicados en el dataset de salidas permiten analizar la tasa de truncamiento a 256 tokens (43,8% en C-GRPO, 39,7% en G=32) como proxy de calidad de las cadenas de razonamiento.
- Punto de partida para fine-tuning posterior en dominios matematicos: los adaptadores pueden servir como inicializacion para experimentos adicionales sobre GSM8K u otros datasets aritmeticos.
- Docencia y formacion en RL para LLMs: el repositorio sirve como ejemplo practico de configuracion GRPO con LoRA, incluyendo hiperparametros y scripts de evaluacion.
- Auditoria de afirmaciones cientificas: el veredicto INCONCLUSIVE y las metricas detalladas permiten a revisores contrastar las cifras del articulo (pass@1 57,2% frente a 54,8% reportados) con las obtenidas en la reproduccion.

## Benchmarks y rendimiento

Evaluacion sobre GSM8K test (1.319 items), extraida de `paper_vs_ours.json` en el Space del autor:

| Brazo | pass@1 Ave@32, T=1 (%) [IC 95%] | Greedy T=0 (%) | Pasos | Truncado a 256 tokens (%) |
|---|---|---|---|---|
| Modelo base | 51,0 [49,2; 52,7] | 52,5 | ninguno | 69,1 |
| C-GRPO | 69,5 [67,8; 71,1] | 77,0 | 300 | 43,8 |
| GRPO estatico G=32 | 72,4 [70,8; 74,0] | 78,7 | 300 | 39,7 |

Veredicto frente a los umbrales de falsacion del articulo: INCONCLUSIVE. Rollouts por prompt (k-bar sobre pasos 251-300, C-GRPO): 9,95, frente a 10,4 reportados en el articulo. Con semilla 1, el resultado es FALSIFIED (D = -3,62 pp, IC [-4,11; -3,12]); al discrepar las semillas 0 y 1, la conclusion combinada es INCONCLUSIVE.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-7B-Instruct requiere aproximadamente 14-16 GB en fp16/bf16; los adaptadores LoRA anaden un consumo marginal (repo de 0,2 GB).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para inferencia en precision completa del base.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16, o en GPUs de 12-16 GB si se cuantiza el modelo base a 8 bits o 4 bits.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card), vLLM y TGI con soporte de adaptadores LoRA, llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (C-GRPO LoRA) | 7B base + LoRA r=16 | No disponible | 69,5 (Ave@32) / 77,0 (greedy) | Apache-2.0 | Hugging Face |
| Qwen2.5-7B-Instruct (base) | 7B | No disponible | 51,0 (Ave@32) / 52,5 (greedy) | Apache-2.0 | Hugging Face |
| GRPO estatico G=32 (mismo repo) | 7B base + LoRA r=16 | No disponible | 72,4 (Ave@32) / 78,7 (greedy) | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre problemas aritmeticos de estilo GSM8K; no hay garantia de rendimiento fuera de ese dominio.
- No ha sido sometido a ajuste de seguridad ni evaluado en tareas distintas de la precision en GSM8K.
- Los adaptadores reproducen una configuracion concreta de un articulo a escala reducida (300 pasos, una semilla por brazo en la ejecucion principal); no deben interpretarse como los checkpoints oficiales del articulo.
- Las semillas 0 y 1 arrojan veredictos divergentes (INCONCLUSIVE frente a FALSIFIED), lo que indica alta varianza y limita las conclusiones.
- La generacion se limita a 256 tokens nuevos, provocando truncamiento en el 39,7%-43,8% de las muestras, lo que puede infraestimar el rendimiento real.
- Los intervalos de confianza cubren varianza entre items, no entre semillas de entrenamiento.
- Riesgo de alucinacion no evaluado; sesgos no caracterizados.
- Uso comercial teoricamente permitido por la licencia Apache-2.0, pero el proposito es de investigacion y no se recomienda su despliegue en produccion sin validacion adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/T0X1N/repro-2611.05591-cgrpo-qwen2.5-7b-lora
- Space con resultados y veredicto: https://huggingface.co/spaces/T0X1N/repro-2611.05591-cgrpo
- Dataset de salidas y logs: https://huggingface.co/datasets/T0X1N/repro-2611.05591-cgrpo-outputs
- Codigo upstream CGRPO: https://github.com/AryaFayyazi/CGRPO
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Articulo de referencia: arXiv 2611.05591
