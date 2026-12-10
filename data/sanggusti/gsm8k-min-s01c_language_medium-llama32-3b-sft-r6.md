# sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r6

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r6` es un ajuste fino supervisado (SFT) del modelo Llama 3.2 de 3.000 millones de parametros, publicado por el usuario sanggusti en Hugging Face. El nombre del repositorio sugiere que el entrenamiento se ha realizado sobre el conjunto de datos GSM8K (problemas matematicos de nivel escolar) en una configuracion experimental identificada como "min-s01c", con un nivel de idioma "medium" y la sexta repeticion ("r6") de un barrido de hiperparametros o de semillas.

El modelo se distribuye en formato safetensors con un total de 3.212.749.824 parametros y un tamano de repositorio de 6,5 GB, lo que corresponde a pesos en precision de 16 bits. La model card es la plantilla automatica de Hugging Face y no aporta informacion sobre datos de entrenamiento, hiperparametros, licencia ni evaluacion, por lo que la mayor parte de las especificaciones tecnicas deben considerarse no disponibles.

Su relevancia es limitada y de caracter experimental: se trata de un checkpoint de investigacion sin descargas ni interacciones en el momento de la consulta, sin licencia declarada y sin documentacion tecnica. Resulta util unicamente como referencia para quienes reproduzcan experimentos de SFT sobre Llama 3.2 3B orientados a razonamiento matematico, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), segun tags del repositorio |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.2 3B, un transformer decoder-only con atencion por grupos (GQA) y tokenizador BPE de la familia Llama 3. Sobre esa base se ha aplicado un ajuste fino supervisado (SFT) utilizando la libreria TRL, tal como indican los tags `trl` y `sft` del repositorio. El nombre del checkpoint apunta a un entrenamiento sobre GSM8K, el conjunto de problemas aritmeticos de nivel escolar ampliamente usado para evaluar razonamiento matematico, aunque no se especifica si se ha usado el conjunto completo, una version filtrada o una variante "min" reducida.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, la presencia de RLHF o DPO, la precision usada durante el entrenamiento ni los hiperparametros (learning rate, epochs, rango de LoRA si se trata de un adaptador fusionado). El sufijo `r6` sugiere una repeticion dentro de un barrido experimental, pero no se documenta su significado. Tampoco se describe ninguna innovacion tecnica adicional: el modelo es un SFT convencional sobre una base ya existente.

## Capacidades

- Generacion de texto conversacional, heredada de la base Llama 3.2 3B y reforzada por el formato `conversational` del repositorio.
- Razonamiento aritmetico basico orientado a problemas tipo GSM8K, presumiblemente el objetivo del ajuste fino.
- Generacion de codigo y texto general, en la medida en que la base Llama 3.2 3B conserva esas capacidades tras el SFT.
- Soporte de tool calling y function calling: no disponible de forma documentada; la base Llama 3.2 lo soporta, pero no se confirma que el ajuste lo preserve.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma documentada.
- Capacidades multilingues: no disponibles; la base Llama 3.2 es multilingue, pero el ajuste puede haber reducido el rendimiento en idiomas distintos del ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Experimentacion academica con SFT sobre GSM8K: el checkpoint sirve como punto de partida o de comparacion en estudios sobre ajuste fino de modelos pequenos para razonamiento matematico, ya que su nombre identifica la configuracion exacta del experimento.
- Reproduccion de barridos de hiperparametros: el sufijo `r6` permite a un investigador replicar la sexta repeticion de un experimento y contrastar resultados con las demas semillas.
- Evaluacion de olvido catastrofico: al ser un SFT sobre un dataset estrecho, es util para medir cuanto se degradan las capacidades generales de Llama 3.2 3B tras el ajuste.
- Prototipado de tutores de matematicas escolares: con cuantizacion adecuada puede desplegarse en local para generar explicaciones paso a paso de problemas aritmeticos, siempre con validacion humana.
- Base para posteriores ajustes: al estar en safetensors y ser compatible con transformers, puede servir como punto de partida para DPO o RLHF en pipelines de investigacion.
- Pruebas de integracion con TGI y endpoints compatibles: los tags incluyen `text-generation-inference` y `endpoints_compatible`, lo que permite validar despliegues en infraestructura de inferencia estandar.
- Generacion de datos sinteticos de problemas matematicos: util para aumentar datasets de entrenamiento en dominios educativos, con filtrado posterior de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion cumplimentada y no hay datos de MMLU, GSM8K, HumanEval ni de ninguna otra prueba.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: en torno a 3,5-4 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4_K_M): en torno a 2-2,5 GB de pesos, lo que permite ejecucion en GPUs consumer de gama media.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con throughput alto; RTX 4090, RTX 3090, RTX 4080 o RTX 4070 Ti para inferencia en bf16; GPUs con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti) para cuantizaciones de 4-8 bits.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas usando cuantizacion, y en bf16 en tarjetas con 12 GB o mas.
- Opciones de despliegue: transformers (libreria nativa), vLLM, TGI (el tag `text-generation-inference` lo sugiere), llama.cpp y Ollama tras convertir los pesos a GGUF.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r6 | 3,21 B | no disponible | no disponible | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128 K tokens | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,09 B | 32 K tokens (128 K en variantes extendidas) | Apache 2.0 | Hugging Face, ampliamente usado |
| Phi-3.5-mini-instruct | 3,82 B | 128 K tokens | MIT | Hugging Face, ampliamente usado |

La comparacion se limita a parametros y licencia porque no hay datos de rendimiento publicados para el checkpoint de sanggusti. Frente a las alternativas, la diferencia principal es la ausencia de licencia declarada y de documentacion, lo que lo descarta para uso comercial sin aclaracion previa del autor.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Llama 3.2 3B, hereda los sesgos de la base, pero el SFT sobre GSM8K puede haberlos alterado de forma no medida.
- Riesgo de alucinacion: elevado en dominios fuera de la aritmetica escolar, ya que el ajuste se ha centrado en un unico tipo de tarea y no se ha evaluado la degradacion en otras.
- Limitaciones de contexto e idioma: no documentadas; se desconoce si el ajuste ha modificado la ventana de contexto o el soporte multilingue de la base.
- Restricciones de licencia: la licencia no esta declarada, lo que impide asumir derechos de uso comercial. Ademas, al derivar de Llama 3.2, esta sujeto a la Llama 3.2 Community License de Meta, que impone restricciones adicionales (por ejemplo, en empresas con mas de 700 millones de usuarios mensuales).
- Caveat para produccion: la model card es una plantilla sin cumplimentar, no hay evaluacion, no hay descargas y el checkpoint parece un artefacto de investigacion. No se recomienda su uso en produccion sin una evaluacion propia y sin aclarar la licencia con el autor.
- Trazabilidad: se desconoce el dataset exacto, los hiperparametros y el procedimiento de entrenamiento, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r6
- Paper de Llama 3.2 (Meta): https://ai.meta.com/blog/llama-3-2-connect-2024-vision-edge-mobile-devices/
- Repositorio de TRL: https://github.com/huggingface/trl
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019): https://arxiv.org/abs/1910.09700
