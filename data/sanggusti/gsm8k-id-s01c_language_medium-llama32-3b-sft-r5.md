# sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r5

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r5` es un ajuste fino supervisado (SFT) del modelo Llama 3.2 de 3.000 millones de parametros, publicado por el usuario sanggusti en Hugging Face. El nombre del repositorio sugiere que el entrenamiento se ha orientado a tareas de razonamiento matematico sobre el conjunto de datos GSM8K, presumiblemente en una variante en indonesio ("id") y con una configuracion experimental denominada "s01c_language_medium" y "r5" (probablemente una ejecucion o semilla). Se trata, por tanto, de un modelo derivado de caracter experimental y alcance limitado.

El modelo se distribuye en formato safetensors con pesos en precision completa o media (el repositorio ocupa 6,5 GB para 3.212.749.824 parametros, lo que es coherente con pesos en bf16/fp16). La model card es la plantilla autogenerada por Hugging Face y no contiene informacion sustantiva: no se documentan datos de entrenamiento, hiperparametros, licencia, idiomas ni resultados de evaluacion.

Su relevancia es limitada fuera del contexto de investigacion del autor: no tiene descargas ni interacciones, carece de licencia declarada y no aporta documentacion tecnica verificable. Resulta util unicamente como artefacto de referencia para quien quiera reproducir o inspeccionar un SFT de Llama 3.2 3B sobre GSM8K, y no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el modelo base Llama 3.2 3B soporta 131.072 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible (el nombre del repositorio sugiere indonesio para la tarea de ajuste) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a Llama 3.2 3B, un transformer decoder-only denso con atencion por grupos (GQA) y normalizacion RMSNorm, tal como se distribuye en la familia Llama 3.2 de Meta. El repositorio incluye la etiqueta `trl` y `sft`, lo que indica que el ajuste se realizo con la libreria TRL de Hugging Face mediante entrenamiento supervisado sobre pares instruccion-respuesta. El nombre del modelo apunta a un dataset derivado de GSM8K (problemas aritmeticos de varios pasos) en indonesio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo etapas de RLHF o DPO, ni sobre hiperparametros como tasa de aprendizaje, epochs o precision mixta. La model card no documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, modos de razonamiento, etc.). Cualquier afirmacion sobre el procedimiento de entrenamiento mas alla de lo indicado seria especulativa.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Llama 3.2 3B y presumiblemente orientada por el SFT a respuestas de tipo instructivo.
- Razonamiento aritmetico de varios pasos, segun el dominio del dataset GSM8K empleado en el ajuste.
- Capacidad multilingue limitada al modelo base; el ajuste parece centrado en indonesio, aunque no se confirma.
- Soporte de tool calling: no disponible de forma verificada en esta ficha; el modelo base Llama 3.2 3B lo soporta, pero el SFT puede haber degradado esta capacidad.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades de vision o audio: no disponibles (el modelo base 3B es solo texto).
- Modo de razonamiento explicito (etiquetas think): no documentado.

## Casos de uso

- Investigacion sobre ajuste fino de modelos pequenos: el modelo sirve como punto de partida para estudiar como un SFT sobre GSM8K afecta al rendimiento aritmetico de Llama 3.2 3B, comparando con el modelo base.
- Reproduccion de experimentos de razonamiento matematico: util para validar pipelines de TRL con datasets tipo GSM8K en entornos con recursos limitados.
- Evaluacion de olvido catastrofico: permite medir cuanto pierde el modelo base en tareas generales tras un SFT estrecho sobre matematicas.
- Prototipado de tutores de matematicas en indonesio: si el ajuste es correcto, podria emplearse en demos de resolucion paso a paso de problemas aritmeticos escolares.
- Benchmark de referencia para modelos de 3B: sirve como baseline en comparaciones de tecnicas de SFT (LoRA, full fine-tuning, distintas semillas).
- Docencia y formacion: ejemplo practico de como se publica un modelo derivado en Hugging Face con la plantilla de model card autogenerada, util para ilustrar buenas y malas practicas de documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 8-10 GB para contextos cortos.
- VRAM estimada en cuantizacion 8 bits: en torno a 3,5-4 GB de pesos.
- VRAM estimada en cuantizacion 4 bits (si se generan pesos GGUF o AWQ, no publicados por el autor): en torno a 2-2,5 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4080, RTX 4090) para inferencia en bf16 con contexto moderado; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas, especialmente con cuantizacion.
- Opciones de despliegue: transformers (libreria nativa del repositorio), text-generation-inference (etiqueta `text-generation-inference` presente), endpoints compatibles (etiqueta `endpoints_compatible`); llama.cpp y Ollama requeririan convertir los pesos a GGUF, conversion no publicada por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r5 | 3,21 B | no disponible | no disponible | Hugging Face, 0 descargas | SFT experimental sobre GSM8K, sin documentacion |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 131.072 tokens | Llama 3.2 Community License | Hugging Face, ampliamente usado | Modelo base instructivo oficial, documentado y evaluado |
| Qwen/Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face, ampliamente usado | Alternativa abierta con buen rendimiento en matematicas y codigo |
| google/gemma-2-2b-it | 2,61 B | 8.192 tokens | Gemma Terms of Use | Hugging Face, ampliamente usado | Modelo pequeno con buen equilibrio calidad/tamano |

La comparativa con el modelo base Llama 3.2 3B Instruct es la mas relevante: el ajuste de sanggusti no documenta mejoras medibles ni conserva garantias de las capacidades originales (tool calling, contexto largo, multilingue). Frente a Qwen2.5-3B-Instruct o Gemma-2-2b-it, el modelo de sanggusti carece de licencia clara y de evaluacion publica, por lo que no es una opcion recomendable para produccion.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card es la plantilla autogenerada y no describe datos, hiperparametros ni evaluacion.
- Licencia no declarada: no se puede asumir uso comercial permitido; ademas, al derivar de Llama 3.2, hereda las obligaciones de la Llama 3.2 Community License, que no se mencionan en el repositorio.
- Riesgo de olvido catastrofico: un SFT estrecho sobre GSM8K puede degradar capacidades generales del modelo base (conversacion abierta, codigo, tool calling, multilingue).
- Riesgo de alucinacion: sin evaluacion, no hay garantia de fidelidad en razonamiento aritmetico fuera del dominio de entrenamiento.
- Idiomas: el ajuste parece orientado a indonesio; el rendimiento en castellano no esta verificado y probablemente sea inferior al del modelo base.
- Contexto: no se confirma que se conserve la ventana de 131.072 tokens del modelo base tras el ajuste.
- Sesgos: no documentados; se heredan los del modelo base Llama 3.2, sin analisis adicional.
- Idoneidad para produccion: nula sin evaluacion, licencia ni soporte; tratar como artefacto de investigacion.
- Repositorio sin descargas ni interacciones: no hay evidencia de uso ni de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r5
- Modelo base Llama 3.2 3B Instruct: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Libreria TRL (usada para el SFT): https://github.com/huggingface/trl
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
