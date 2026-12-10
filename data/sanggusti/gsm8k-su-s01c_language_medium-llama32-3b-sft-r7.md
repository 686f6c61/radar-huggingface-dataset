# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r7

## Resumen
El modelo `sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r7` es un ajuste fino supervisado (SFT) del modelo base Llama 3.2 de 3B parametros, publicado por el usuario sanggusti en Hugging Face. Por la nomenclatura del identificador, el entrenamiento parece orientado a tareas de razonamiento matematico sobre el conjunto de datos GSM8K, con una variante de configuracion denominada "language_medium" y una ejecucion concreta etiquetada como "s01c" y "r7". El repositorio contiene pesos en formato safetensors compatibles con la libreria transformers y esta etiquetado como conversacional y de generacion de texto.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B, con 3.212.749.824 parametros totales segun los metadatos de safetensors, y un tamano de repositorio de 6,5 GB, lo que corresponde a pesos en precision bf16 o fp16. La model card publicada es la plantilla automatica de Hugging Face sin completar, por lo que no aporta informacion sobre datos de entrenamiento, hiperparametros, licencia ni evaluacion.

Su relevancia es limitada y de caracter experimental: se trata de un artefacto de investigacion o de un experimento personal de ajuste fino, sin documentacion tecnica ni resultados publicados. Resulta util como ejemplo de pipeline SFT con TRL sobre Llama 3.2 3B, pero no es un modelo listo para produccion sin una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B, segun el identificador y la etiqueta `llama`) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Llama 3.2 3B, 128.000 tokens segun la familia, no confirmada en este repo) |
| Tipos de cuantizacion | no disponible en el repo; al ser Llama 3.2 3B es compatible con GGUF, AWQ, GPTQ y bitsandbytes mediante herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,5 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Tags | transformers, safetensors, llama, text-generation, trl, sft, conversational, text-generation-inference, endpoints_compatible |

## Arquitectura y entrenamiento
El modelo parte de Llama 3.2 3B, un transformer decoder-only con atencion por cabezas agrupadas (GQA) y normalizacion RMSNorm, preentrenado por Meta. Sobre esa base se ha aplicado un ajuste fino supervisado (SFT) usando la libreria TRL, segun las etiquetas del repositorio (`trl`, `sft`). El identificador sugiere que el conjunto de datos de entrenamiento esta relacionado con GSM8K, un benchmark de problemas matematicos de primaria en varios pasos, y que el ajuste se realizo en una configuracion concreta ("s01c", "r7", "language_medium").

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, el uso de RLHF o DPO, la precision mixta empleada ni las innovaciones tecnicas del ajuste. La model card no documenta hiperparametros, hardware ni procedimiento. Cualquier afirmacion adicional sobre el entrenamiento seria especulativa.

## Capacidades
- Generacion de texto conversacional en formato chat, segun la etiqueta `conversational`.
- Razonamiento matematico de varios pasos, presumiblemente reforzado por el ajuste sobre GSM8K (no verificado).
- Generacion de codigo basica heredada del modelo base Llama 3.2 3B.
- Soporte de tool calling y function calling heredado del base, no confirmado tras el ajuste.
- Capacidades multilingues heredadas del base (oficialmente ocho idiomas en Llama 3.2), no verificadas en este checkpoint.
- Compatibilidad con text-generation-inference y endpoints compatibles, segun los tags.
- No se ha confirmado soporte de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso
- Experimentacion academica con SFT: el modelo sirve como referencia para reproducir pipelines de ajuste fino con TRL sobre Llama 3.2 3B y comparar variantes de configuracion.
- Evaluacion de razonamiento matematico: util para medir la mejora (o el olvido catastrofico) en GSM8K tras un ajuste especifico, siempre con un conjunto de validacion propio.
- Prototipado rapido en local: con 3B parametros cabe en GPUs de consumo y permite iterar en cuadernos sin coste de API.
- Generacion de explicaciones paso a paso: para tareas educativas donde se quiere un modelo pequeno que desglose razonamientos aritmeticos.
- Base para posteriores ajustes: punto de partida para DPO, RLHF o destilacion en experimentos de investigacion.
- Pruebas de integracion con TGI: al estar etiquetado como compatible con text-generation-inference, sirve para validar despliegues de endpoints.
- No se recomienda su uso en atencion al cliente, produccion critica ni aplicaciones comerciales sin una evaluacion exhaustiva y sin conocer la licencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en bf16/fp16: en torno a 6,5 GB solo para pesos, mas overhead de activaciones y cache KV; reservar 8-10 GB.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 3,5-4 GB.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4): aproximadamente 2-2,5 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegues concurrentes; RTX 4090, RTX 3090 y RTX 4080 para inferencia individual en precision completa.
- Cabe en GPUs de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; en 4 bits cabe incluso en GPUs de 6-8 GB.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama (previa conversion a GGUF).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r7 | 3,21B | no disponible | no disponible | Hugging Face, sin descargas ni likes |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Phi-3.5-mini-instruct | 3,82B | 128.000 tokens | MIT | Hugging Face, ampliamente usado |

La comparativa se basa en la familia de modelos; no hay datos de rendimiento de este checkpoint frente a las alternativas.

## Limitaciones y advertencias
- Model card automatica sin completar: no hay informacion sobre datos, sesgos, evaluacion ni uso previsto.
- Licencia no especificada: no se puede garantizar el uso comercial; hay que contactar con el autor o asumir la licencia del modelo base Llama 3.2.
- Riesgo de alucinacion alto: el ajuste sobre GSM8K puede provocar sobreajuste y degradar el rendimiento en tareas generales (olvido catastrofico).
- Sin resultados de benchmarks: no hay evidencia de mejora frente al modelo base.
- Idiomas soportados no documentados: el ajuste puede haber reducido las capacidades multilingues del base.
- Cero descargas y cero likes: modelo sin validacion por parte de la comunidad.
- Contexto no confirmado: aunque el base soporta 128.000 tokens, el ajuste podria haberlo reducido.
- No usar en produccion sin evaluacion propia y sin verificar la procedencia de los datos de entrenamiento.

## Enlaces
- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r7
- Paper de TRL citado en los tags: https://arxiv.org/abs/1910.09700 (corresponde al articulo sobre emisiones de carbono de Lacoste et al., no al paper de TRL)
- Modelo base Llama 3.2 3B: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Libreria TRL: https://github.com/huggingface/trl
