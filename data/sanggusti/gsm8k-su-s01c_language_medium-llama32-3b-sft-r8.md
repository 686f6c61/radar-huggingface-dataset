# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r8

## Resumen

El modelo `sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r8` es un ajuste fino supervisado (SFT) del modelo base Llama 3.2 de 3.000 millones de parametros, publicado por el usuario sanggusti en Hugging Face. El identificador sugiere que se ha entrenado sobre el conjunto de datos GSM8K (problemas matematicos de aritmetica elemental) y que forma parte de una serie de experimentos denominada "su-s01c_language_medium" con configuracion de rango LoRA 8 ("r8"). Se trata, por tanto, de un modelo derivado orientado a la resolucion de problemas matematicos verbales mas que a un uso generalista.

La relevancia de esta ficha es limitada en terminos practicos: la model card es la plantilla autogenerada por Hugging Face y no aporta informacion sobre datos de entrenamiento, hiperparametros, licencia ni evaluacion. El repositorio no registra descargas ni "likes" en el momento de la consulta, lo que apunta a un artefacto de investigacion personal o a un experimento academico sin validacion publica. El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B, con 3.212.749.824 parametros reales confirmados via safetensors, y un tamano de repositorio de 6,5 GB compatible con pesos en precision bf16/fp16.

Aunque el nombre indica "llama32-3b", conviene tratar con cautela cualquier afirmacion sobre capacidades: al no existir evaluacion publicada ni documentacion del proceso de ajuste, el modelo debe considerarse un checkpoint experimental. Su interes principal, si lo tiene, es como ejemplo de pipeline SFT con TRL sobre Llama 3.2 3B aplicado a GSM8K, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino SFT |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 3.2 3B soporta 128k tokens, pero no se confirma en este ajuste) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion posterior a 4/8 bits via herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,5 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Etiquetas | trl, sft, conversational, text-generation-inference, endpoints_compatible |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B: un transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU, tal como corresponde a la familia Llama 3.2. El ajuste se ha realizado con la libreria TRL en modalidad SFT (supervised fine-tuning), segun las etiquetas del repositorio. El sufijo "r8" del identificador es consistente con un rango LoRA de 8, aunque no se especifica si el entrenamiento fue LoRA, QLoRA o full fine-tuning; el tamano de 6,5 GB para 3.212 millones de parametros es compatible con pesos completos en bf16, lo que sugiere que se publicaron los pesos fusionados (merged) o un fine-tuning completo.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset (mas alla de la referencia a GSM8K en el nombre), la existencia de RLHF/DPO posterior, ni hiperparametros como learning rate, batch size o numero de epocas. La model card no documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.). La referencia `arxiv:1910.09700` en las etiquetas corresponde al paper de Lacoste et al. sobre estimacion de emisiones de carbono, citado en la plantilla de la model card, no a un paper del modelo.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Llama 3.2 3B.
- Resolucion de problemas matematicos verbales (GSM8K), presumiblemente el objetivo del ajuste, aunque sin evaluacion publicada que lo confirme.
- Razonamiento multi-paso basico, limitado por el tamano de 3B parametros.
- Soporte de tool calling: no confirmado para este ajuste concreto; el modelo base Llama 3.2 lo soporta, pero el fine-tuning puede haber degradado esta capacidad.
- Capacidades multilingues: no disponibles; el modelo base soporta 8 idiomas oficiales (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes), pero no se confirma su preservacion tras el ajuste.
- Modo "thinking" o razonamiento extendido: no disponible.
- Vision: no disponible (Llama 3.2 3B es solo texto; la variante 11B es la multimodal).

## Casos de uso

- Experimentacion academica con SFT sobre GSM8K: el modelo sirve como referencia para reproducir pipelines de ajuste fino con TRL sobre Llama 3.2 3B, comparando configuraciones de rango LoRA y datasets.
- Generacion de soluciones paso a paso a problemas aritmeticos de primaria: adecuado por el dominio de entrenamiento declarado, aunque sin garantia de precision al no haber benchmarks.
- Base para posteriores ajustes (continued fine-tuning): al ser un checkpoint SFT, puede servir como punto de partida para DPO o RLHF en tareas matematicas.
- Prototipado de tutores educativos de matematicas: con validacion humana obligatoria, el modelo podria generar explicaciones de problemas tipo GSM8K en entornos de bajo riesgo.
- Evaluacion de tecnicas de cuantizacion: su tamano de 3B permite probar cuantizaciones a 4 y 8 bits en GPUs de consumo y medir la degradacion en tareas aritmeticas.
- Estudio de olvido catastrofico (catastrophic forgetting): util para analizar como un SFT especifico en matematicas afecta a capacidades generales del modelo base.
- Docencia sobre ciclo de vida de modelos: ejemplo de repositorio con model card autogenerada que ilustra la importancia de documentar licencia, datos y evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion cumplimentada y el repositorio no registra metricas de MMLU, GSM8K, HumanEval ni similares para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 8-10 GB para contextos moderados.
- VRAM estimada en cuantizacion 8 bits: en torno a 3,5-4 GB.
- VRAM estimada en cuantizacion 4 bits: en torno a 2-2,5 GB.
- GPU recomendadas: NVIDIA A100 40GB, H100 80GB o L40S para despliegue en produccion con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para desarrollo.
- Cabe en GPUs de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB y superiores, especialmente con cuantizacion a 4 u 8 bits.
- Opciones de despliegue: transformers, vLLM, TGI (text-generation-inference), llama.cpp (previa conversion a GGUF), Ollama (previa conversion). El tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r8 | 3,21B | no disponible | SFT en GSM8K | no disponible | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128k tokens | Instruccion general | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-Math-1.5B-Instruct | 1,54B | 32k tokens | Matematicas | Apache 2.0 | Hugging Face |
| microsoft/Phi-3-mini-4k-instruct | 3,82B | 4k tokens | Instruccion general | MIT | Hugging Face |

La comparativa es orientativa: no existen datos de rendimiento publicados para el modelo de sanggusti, por lo que la comparacion se limita a parametros, contexto y licencia. Frente a Llama 3.2 3B Instruct, el modelo ajustado pierde trazabilidad de licencia y evaluacion; frente a Qwen2.5-Math, carece de validacion publica en tareas matematicas; frente a Phi-3-mini, su contexto declarado es incierto.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card es la plantilla autogenerada y no especifica datos, hiperparametros, licencia ni evaluacion.
- Licencia desconocida: no se puede garantizar el uso comercial; ademas, al derivar de Llama 3.2, hereda las restricciones de la Llama 3.2 Community License, que exige atribucion y limita ciertos usos.
- Riesgo de alucinacion elevado en tareas fuera del dominio GSM8K, especialmente por el ajuste especifico y el tamano reducido (3B).
- Posible olvido catastrofico de capacidades generales (tool calling, multilingue, conversacion abierta) tras el SFT en matematicas.
- Sin validacion de calidad: 0 descargas y 0 "likes" indican que el checkpoint no ha sido revisado por la comunidad.
- Contexto no confirmado: aunque el modelo base soporta 128k tokens, el ajuste puede haber reducido la ventana efectiva o no haber sido entrenado con secuencias largas.
- Sesgos: no documentados; se heredan los del modelo base Llama 3.2, que Meta describe en su model card oficial.
- No apto para produccion sin evaluacion previa: no hay evidencia de que supere al modelo base en GSM8K ni de que mantenga capacidades generales.
- Fecha de creacion inusual (2026-12-10): conviene verificar la integridad del repositorio antes de su uso.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r8
- Modelo base Llama 3.2 3B: https://huggingface.co/meta-llama/Llama-3.2-3B
- Modelo base Llama 3.2 3B Instruct: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Libreria TRL (SFT): https://github.com/huggingface/trl
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Paper de emisiones de carbono citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
