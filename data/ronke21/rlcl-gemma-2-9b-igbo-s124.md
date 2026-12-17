# ronke21/rlcl-gemma-2-9b-igbo-s124

## Resumen

`ronke21/rlcl-gemma-2-9b-igbo-s124` es un ajuste fino (fine-tune) del modelo base `google/gemma-2-9b` de Google DeepMind, publicado por el usuario `ronke21` en Hugging Face. El identificador sugiere un experimento de aprendizaje continuo con regularizacion por repeticion (RLCL, *Replay-based Learning with Continual Learning*) orientado a la lengua igbo, con la etiqueta `forgetting` indicando que el trabajo estudia el olvido catastrofico al adaptar el modelo a un idioma de bajos recursos. Los pesos publicados son el resultado de fusionar un adaptador LoRA (`lora-merged`) sobre el modelo base.

El modelo conserva la arquitectura y el tamano del Gemma 2 9B original: 9.241.705.984 parametros, ventana de contexto de 8.192 tokens y licencia Gemma Terms of Use heredada del modelo base. Su relevancia es principalmente de investigacion: sirve como punto de comparacion para estudiar cuanto conocimiento multilingue y de razonamiento se degrada al especializar un LLM en una lengua africana de bajos recursos mediante tecnicas de continual learning.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, el acceso esta restringido (gated) y no se ha publicado informacion sobre el dataset de entrenamiento, hiperparametros ni evaluacion. Se trata, por tanto, de un artefacto experimental de investigacion mas que de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2, con atencion alterna local/global y soft-capping) |
| Parametros totales | 9.241.705.984 (aproximadamente 9,2 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (heredada de Gemma 2 9B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; compatible con cuantizacion estandar de Gemma 2 (INT8, INT4 via bitsandbytes/GGUF) |
| Idiomas soportados | No disponibles (el identificador indica igbo; el modelo base soporta mas de 140 idiomas) |
| Licencia | No disponible en el Hub; el modelo base `google/gemma-2-9b` se distribuye bajo Gemma Terms of Use |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repo | 18,5 GB |
| Modelo base | google/gemma-2-9b |
| Metodo de ajuste | LoRA fusionado (lora-merged) |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 2 9B: un transformer decoder-only con 42 capas, atencion por ventanas alterna (local de 4.096 tokens y global de 8.192 tokens), atencion multi-consulta agrupada (GQA) y *logit soft-capping* para estabilizar el entrenamiento. El modelo base fue entrenado por Google con 8 billones de tokens de datos mayoritariamente en ingles, seguido de ajuste con RLHF y datos de preferencias.

Sobre ese modelo se aplico un ajuste fino con LoRA orientado al igbo, segun se deduce de las etiquetas `rlcl`, `igbo`, `forgetting` y `lora-merged`. El sufijo `s124` sugiere un paso o semilla concreta dentro de una secuencia de experimentos de aprendizaje continuo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la tasa de aprendizaje ni si se empleo RLHF o DPO en esta fase. El interes tecnico del experimento radica en medir el olvido catastrofico: cuanto se degrada el rendimiento en tareas generales (razonamiento, codigo, ingles) al especializar el modelo en una lengua de bajos recursos.

## Capacidades

- Generacion de texto conversacional en el formato de chat de Gemma 2 (`conversational` en las etiquetas).
- Razonamiento y comprension multilingue heredados del modelo base, con especializacion declarada en igbo.
- Generacion de codigo y matematicas, en la medida en que el ajuste LoRA no haya degradado estas capacidades (no hay evaluacion publicada).
- Soporte de tool calling y function calling: no confirmado para este fine-tune; el modelo base Gemma 2 no incluye un formato nativo de tool calling, aunque puede emularse mediante prompting.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este modelo.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; Gemma 2 9B es unicamente texto.
- Compatible con `text-generation-inference` y `endpoints_compatible` segun las etiquetas del Hub.

## Casos de uso

- Investigacion sobre olvido catastrofico: el modelo sirve como checkpoint intermedio en una secuencia de experimentos RLCL para medir la retencion de capacidades generales tras adaptarse al igbo, comparando con el Gemma 2 9B original en benchmarks como MMLU o GSM8K.
- Evaluacion de tecnicas de continual learning: util para replicar experimentos de replay de datos y comparar curvas de olvido frente a otros metodos (EWC, LoRA aislado, full fine-tuning) sobre el mismo modelo base.
- Generacion de texto en igbo para tareas de baja exigencia: traduccion asistida, redaccion de borradores o resumenes en igbo en contextos de investigacion linguistica, siempre que se valide la calidad con hablantes nativos.
- Punto de partida para nuevos fine-tunes: al estar fusionado el LoRA, puede usarse como base para aplicar un segundo adaptador especifico de dominio (por ejemplo, educacion o salud en igbo) sin tener que recomponer el adaptador original.
- Estudio de degradacion multilingue: analisis de como un ajuste en un idioma de bajos recursos afecta al rendimiento en ingles y en otros idiomas de la familia niger-congo, mediante evaluaciones comparativas.
- Docencia y divulgacion: ejemplo practico de pipeline completo de LoRA mas fusion de pesos sobre un modelo de 9B, reproducible con `transformers` y hardware de consumo cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye model card con evaluaciones, y no hay datos de MMLU, GSM8K, HumanEval ni de tareas en igbo (por ejemplo, IrokoBench o AfriMMLU) para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 18,5 GB de pesos mas overhead de activaciones y cache KV, en torno a 20-22 GB en total.
- VRAM estimada en cuantizacion INT8: aproximadamente 9-10 GB.
- VRAM estimada en cuantizacion INT4 (GPTQ/AWQ/GGUF Q4): aproximadamente 5-6 GB.
- GPU recomendadas para BF16: NVIDIA A100 40GB, H100, L40S, RTX A6000 (48 GB) o dos RTX 4090 en tensor parallel.
- GPU de consumo: cabe en una RTX 4090 (24 GB) en BF16 con margen ajustado; en INT4 cabe en RTX 3090, RTX 4080, RTX 4070 Ti o incluso GPUs de 8 GB con cuantizacion agresiva.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (etiqueta `text-generation-inference`), vLLM, llama.cpp/Ollama mediante conversion a GGUF, y Hugging Face Inference Endpoints (etiqueta `endpoints_compatible`).
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.
- Nota: el acceso al repositorio es restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ronke21/rlcl-gemma-2-9b-igbo-s124 | 9,2B | 8.192 | Igbo / continual learning | No disponible (base: Gemma Terms of Use) | Gated en HF |
| google/gemma-2-9b | 9,2B | 8.192 | Generalista multilingue | Gemma Terms of Use | Publico en HF |
| google/gemma-2-9b-it | 9,2B | 8.192 | Generalista con instrucciones | Gemma Terms of Use | Publico en HF |
| Meta-Llama-3.1-8B | 8,0B | 131.072 | Generalista multilingue | Llama 3.1 Community License | Gated en HF |

El checkpoint de `ronke21` no aporta mejoras documentadas frente al Gemma 2 9B original; su valor es experimental. Frente a Llama 3.1 8B, el contexto de Gemma 2 (8.192 tokens) es mucho menor, aunque la licencia Gemma es mas permisiva para uso comercial que la de Llama 3.1 en algunos supuestos.

## Limitaciones y advertencias

- No hay model card ni evaluacion publicada: se desconoce el impacto real del ajuste en el rendimiento general y en la calidad del igbo generado.
- Riesgo de olvido catastrofico: la propia etiqueta `forgetting` indica que el ajuste puede degradar capacidades de razonamiento, codigo y conocimiento general del modelo base.
- Riesgo de alucinacion: al ser un fine-tune sobre un modelo de 9B sin datos de evaluacion, la fiabilidad factual en igbo no esta verificada.
- Idiomas soportados no documentados: aunque el identificador apunta al igbo, no se especifica si el ajuste cubre variantes dialectales ni que nivel de competencia mantiene en ingles.
- Licencia no disponible en el Hub: el uso comercial queda sujeto a los terminos del modelo base Gemma 2, que exigen cumplir la politica de uso prohibido de Google.
- Acceso restringido (gated): no es posible descargar el modelo sin aceptar condiciones, lo que complica la reproduccion automatica en pipelines de CI.
- Repositorio con 0 descargas y 0 likes: sin senales de uso comunitario ni mantenimiento; el checkpoint podria ser retirado o no actualizarse.
- Formato conversacional: las etiquetas indican `conversational`, pero no se detalla la plantilla de chat exacta; es necesario consultar el tokenizer del repositorio antes de integrarlo.
- No apto para produccion sin validacion previa: se recomienda evaluar en tareas concretas y comparar con el Gemma 2 9B original antes de desplegarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ronke21/rlcl-gemma-2-9b-igbo-s124
- Modelo base: https://huggingface.co/google/gemma-2-9b
- Gemma 2 (blog de Google DeepMind): https://blog.google/technology/developers/google-gemma-2/
- Gemma 2 (paper tecnico): https://arxiv.org/abs/2408.00118
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Documentacion de transformers sobre Gemma 2: https://huggingface.co/docs/transformers/model_doc/gemma2
