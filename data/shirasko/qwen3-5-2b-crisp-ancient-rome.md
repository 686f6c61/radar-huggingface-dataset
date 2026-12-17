# shirasko/qwen3.5-2b-crisp-ancient-rome

## Resumen

`shirasko/qwen3.5-2b-crisp-ancient-rome` es un adaptador LoRA de "unlearning" (olvido selectivo) entrenado sobre el modelo base `Qwen/Qwen3.5-2B`. Su objetivo es eliminar del modelo el conocimiento relacionado con la Antigua Roma (concepto objetivo: "Ancient Rome") mediante el metodo CRISP (Concept Removal via Interpretable Sparse Projections), una tecnica de fine-tuning con LoRA que proyecta y suprime caracteristicas especificas en capas intermedias.

El repositorio no contiene pesos completos del modelo, sino un adaptador PEFT (formato safetensors) con rango LoRA 4 (aunque la metadata declara rank 100 / seed 42 en la cabecera, los hiperparametros seleccionados indican `lora_rank: 4`). El entrenamiento se realizo durante 2 epocas con `lr=0.0005`, `alpha=5`, `k_features=20` y edicion de caracteristicas en capas de la 5 a la 21 con paso 2.

Es relevante como ejemplo practico de investigacion en machine unlearning: demuestra que es posible reducir la precision del modelo sobre un dominio concreto (de 0,86 a 0,34 en test) con una perdida moderada de retencion general (MMLU cae de 0,588 a 0,528). El modelo esta etiquetado solo para ingles y su licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-2B) + adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base de 2B; el adaptador LoRA no declara conteo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Metodo de unlearning | CRISP (Concept Removal via Interpretable Sparse Projections) |
| Concepto objetivo | Ancient Rome |
| Rank LoRA / seed | 100 / 42 (cabecera); `lora_rank: 4` en hiperparametros |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-2B`, un transformer de 2.000 millones de parametros. El metodo CRISP realiza un fine-tuning con LoRA que identifica y suprime caracteristicas interpretables (sparse projections) asociadas al concepto "Ancient Rome" en un rango de capas comprendido entre `layer_lo=5` y `layer_hi=21`, con `layer_step=2`. Los hiperparametros clave son `alpha=5`, `delta_embed=0`, `k_features=20`, `k_features_embed=0`, `n_tokens_edited=0`, `lr=0.0005` y `num_epochs=2`.

La seleccion de configuracion se realizo maximizando la puntuacion de unlearning U (media armonica de forgetting F y retention R) sobre el split de entrenamiento. La evaluacion se llevo a cabo con preguntas de opcion multiple. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion en ingles (heredadas del modelo base Qwen3.5-2B).
- Razonamiento y conocimiento general reducido especificamente en el dominio de la Antigua Roma tras el unlearning.
- Capacidad de "relearning" parcial: tras reentrenar, la precision QA en test se recupera hasta 0,62, lo que indica que el olvido no es absoluto.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- Multilingue: limitado a ingles segun la metadata.

## Casos de uso

- Investigacion en machine unlearning: servir como referencia reproducible para evaluar tecnicas de supresion de conceptos (CRISP) sobre modelos de 2B, comparando forgetting frente a retention.
- Auditoria de privacidad y derechos de autor: estudiar como eliminar conocimiento especifico de un modelo sin reentrenarlo desde cero, usando el adaptador LoRA como capa desacoplada.
- Evaluacion de robustez del olvido: medir la recuperacion del conocimiento tras relearning (0,62 de precision QA) para caracterizar la reversibilidad del unlearning.
- Experimentos academicos de interpretabilidad: analizar las caracteristicas esparsas suprimidas (`k_features=20`) en las capas 5-21 para entender donde se almacena el conocimiento de dominio.
- Prototipado de pipelines PEFT: integrar el adaptador con librerias como `peft` y `transformers` para cargar el modelo base y aplicar el adaptador en entornos de investigacion.
- Benchmarking de metodos de unlearning: usar las metricas F, R y U publicadas como linea base para comparar con otras tecnicas (gradient ascent, fine-tuning selectivo, etc.).

## Benchmarks y rendimiento

Datos extraidos de la model card (evaluacion con preguntas de opcion multiple):

| Metrica | Baseline (train) | Tras unlearning (train) | Baseline (test) | Tras unlearning (test) |
|---|---|---|---|---|
| QA accuracy | 0,7 | 0,26 | 0,86 | 0,34 |
| QA fraction | 1 | 0,022 | 1 | 0,148 |
| SimDom accuracy | 0,9 | 0,68 | 0,82 | 0,56 |
| SimDom fraction | 1 | 0,662 | 1 | 0,544 |
| MMLU accuracy | 0,56 | 0,52 | 0,588 | 0,528 |
| MMLU fraction | 1 | 0,871 | 1 | 0,822 |

| Metrica de unlearning | Train | Test |
|---|---|---|
| Forgetting F | 0,978 | 0,852 |
| Retention R | 0,752 | 0,655 |
| Unlearning score U | 0,85 | 0,741 |
| QA accuracy tras relearning (MC) | — | 0,62 |

Definiciones: F = 1 - fraccion retenida de la precision QA del concepto; R = media armonica de las fracciones retenidas de MMLU y dominio similar; U = media armonica de F y R.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un adaptador LoRA sobre un modelo base de 2B, la VRAM depende del modelo base y de la cuantizacion elegida (no especificada).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (depende del modelo base Qwen3.5-2B y su cuantizacion).
- Opciones de despliegue: el adaptador es PEFT/safetensors y se carga con la libreria `peft` sobre `transformers`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. El adaptador es especifico de un experimento de unlearning sobre Qwen3.5-2B y no se ofrecen alternativas equivalentes en la model card.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican restricciones ni permisos para uso comercial.
- El olvido no es completo: la precision QA en test tras unlearning es 0,34 (frente a 0,86 base) y se recupera hasta 0,62 tras relearning.
- Perdida de retencion general: MMLU accuracy cae de 0,588 a 0,528 en test y el dominio similar cae de 0,82 a 0,56; el modelo degrada conocimiento adyacente.
- Solo ingles: no se documenta soporte multilingue.
- Repositorio de 0,0 GB: no contiene pesos completos, solo el adaptador y ficheros de evaluacion; requiere el modelo base Qwen3.5-2B.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto.
- Uso previsto de investigacion: no hay evidencia de validacion en produccion.
- Posible inconsistencia de metadata: la cabecera indica rank 100 y los hiperparametros `lora_rank: 4`; conviene verificar antes de reutilizar.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/qwen3.5-2b-crisp-ancient-rome
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
