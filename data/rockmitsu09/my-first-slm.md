# Rockmitsu09/my-first-slm

## Resumen

My-first-slm es un ajuste fino (fine-tuning) de Llama-3.2-3B-Instruct publicado por el usuario Rockmitsu09 en Hugging Face. Se trata de un modelo derivado del checkpoint ya cuantizado a 4 bits de Unsloth (unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit), que a su vez parte del Llama-3.2-3B-Instruct de Meta. El autor lo presenta como su primer modelo de lenguaje pequeno (SLM) y lo entrena con la libreria Unsloth, que acelera el entrenamiento aproximadamente 2x mediante kernels optimizados y tecnicas de ahorro de memoria.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 con 3.000 millones de parametros y una ventana de contexto de 128.000 tokens. Resuelve el caso de uso tipico de un SLM: inferencia economica en hardware modesto para generacion de texto en ingles, con la ventaja de que el ajuste fino puede haberse especializado en un dominio concreto, aunque la model card no documenta el dataset ni el objetivo del entrenamiento.

Su relevancia practica es limitada: se trata de un experimento personal con cero descargas y sin benchmarks publicados. Resulta util como ejemplo de pipeline de fine-tuning con Unsloth sobre Llama 3.2, pero no como modelo de produccion sin una evaluacion previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), basado en Llama-3.2-3B-Instruct |
| Parametros totales | 3.000 millones (heredados del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.2 3B) |
| Tipos de cuantizacion | El checkpoint base esta en 4 bits (bnb-4bit); el repo contiene safetensors, no disponible informacion sobre otras cuantizaciones publicadas |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B: un transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU, con un vocabulario de 128.256 tokens. El modelo parte de la version Instruct, por lo que ya incorpora un ajuste supervisado (SFT) y un proceso de alineacion con RLHF/DPO realizado por Meta sobre el modelo base.

El fine-tuning lo realiza el autor con Unsloth, una libreria que implementa kernels Triton personalizados para reducir el uso de memoria y acelerar el entrenamiento. La model card indica que el modelo se entreno "2x mas rapido" con Unsloth, pero no especifica el numero de tokens de entrenamiento, la composicion del dataset, la tecnica concreta (LoRA, QLoRA o full fine-tuning), la duracion ni si hubo etapas adicionales de RLHF o DPO. Tampoco se documentan innovaciones tecnicas propias mas alla del uso de la libreria.

## Capacidades

- Generacion de texto en ingles con calidad heredada de Llama-3.2-3B-Instruct.
- Razonamiento basico y respuesta a instrucciones, al partir de un modelo Instruct.
- Generacion de codigo y resolucion de problemas matematicos sencillos, capacidades propias del modelo base.
- Soporte de tool calling y function calling heredado del formato de Llama 3.2 Instruct (no verificado tras el fine-tuning).
- Capacidad de conversacion multi-turno gracias a la ventana de 128.000 tokens.
- Capacidades multilingues limitadas al ingles segun la model card, aunque el modelo base de Meta soporta oficialmente ocho idiomas (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes); no hay confirmacion de que el fine-tuning las conserve.
- No se documenta modo de razonamiento explicito, vision ni audio.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: el modelo puede desplegarse en una GPU de consumo y servir de base para experimentos antes de migrar a un modelo mayor.
- Generacion de texto en local con privacidad de datos: al caber en GPUs de 8-12 GB, permite ejecutar inferencia en una estacion de trabajo sin enviar datos a la nube.
- Educacion y ejemplos de fine-tuning: sirve como referencia practica de un pipeline Unsloth sobre Llama 3.2 3B para quien quiera replicar el proceso.
- Clasificacion y extraccion de informacion en ingles: con prompts adecuados puede etiquetar textos o extraer entidades en pipelines ligeros, aunque requiere validacion previa.
- Generacion de codigo asistida en entornos con recursos limitados: util para autocompletado o explicacion de fragmentos en ingles, siempre con revision humana.
- Base para ajustes finos especificos de dominio: al estar en formato safetensors y licencia Apache-2.0, puede reentrenarse con LoRA para tareas como resumen de documentos o respuestas de soporte tecnico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion del fine-tuning (MMLU, HumanEval, GSM8K ni otras), por lo que no es posible comparar su rendimiento con el modelo base ni con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB en cuantizacion 4 bits (heredado del checkpoint base), 6-7 GB en FP16 para los 3.000 millones de parametros.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 para FP16; A100 o H100 solo si se necesita throughput alto.
- Cabe en GPU de consumo: si, en la mayoria de GPUs con 8 GB o mas en 4 bits y en GPUs de 12-16 GB en FP16.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama previa conversion a GGUF; el tag endpoints_compatible sugiere compatibilidad con Inference Endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| My-first-slm (este modelo) | 3.000 M | 128.000 | Apache-2.0 | Hugging Face, 0 descargas | Fine-tuning personal sin benchmarks |
| Llama-3.2-3B-Instruct (Meta) | 3.000 M | 128.000 | Llama 3.2 Community License | Amplia, muy usado | Modelo base oficial, con benchmarks publicados |
| Qwen2.5-3B-Instruct | 3.000 M | 32.768 | Apache-2.0 | Amplia | Alternativa con licencia permisiva y buen rendimiento multilingue |
| Phi-3.5-mini-instruct | 3.800 M | 128.000 | MIT | Amplia | Buen rendimiento en razonamiento y codigo para su tamano |

## Limitaciones y advertencias

- No hay benchmarks publicados: se desconoce si el fine-tuning mejoro, mantuvo o degradio las capacidades del modelo base.
- La model card no documenta el dataset de entrenamiento, lo que impide evaluar sesgos introducidos ni posibles problemas de contaminacion.
- El modelo esta declarado solo para ingles; el rendimiento en castellano no esta verificado y podria ser deficiente.
- Riesgo de alucinacion inherente a los modelos de 3.000 millones de parametros, especialmente en tareas factuales o de razonamiento complejo.
- Cero descargas y un unico like: no existe evidencia de uso en produccion ni validacion por parte de la comunidad.
- Aunque la licencia es Apache-2.0, el modelo base Llama 3.2 de Meta tiene su propia licencia comunitaria; conviene revisar las condiciones de redistribucion y uso comercial derivadas del modelo original.
- El checkpoint base esta cuantizado a 4 bits, lo que puede afectar a la calidad respecto al modelo original en FP16.
- Fecha de creacion en el repositorio (2026-12-07) posterior a la fecha actual, lo que sugiere un posible error en los metadatos o una publicacion programada; conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rockmitsu09/my-first-slm
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Modelo original de Meta: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
