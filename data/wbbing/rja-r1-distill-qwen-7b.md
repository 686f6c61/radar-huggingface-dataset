# wbbing/RJA-R1-Distill-Qwen-7B

## Resumen

RJA-R1-Distill-Qwen-7B es un ajuste fino (fine-tuning) del modelo de razonamiento DeepSeek-R1-Distill-Qwen-7B, publicado por el usuario wbbing (Junyi Shu y colaboradores). El modelo aplica la metodologia RJA ("Safety Is Discernment, Not Refusal") para ensenar a modelos de razonamiento a discernir antes de actuar, en lugar de rechazar peticiones de forma refleja. El problema que aborda es el "over-refusal" (rechazo excesivo) en modelos de seguridad: modelos que rechazan peticiones benignas por miedo a producir contenido danino.

La relevancia actual es doble: por un lado, propone un enfoque de seguridad basado en el juicio (discernimiento) y no en el rechazo sistematico; por otro, lo hace mediante aprendizaje por refuerzo (RL) sobre un modelo de razonamiento ya destilado, con conjuntos de datos emparejados de prompts daninos y benignos (1.000 daninos y 882 benignos emparejados). El modelo tiene 7.615.616.512 parametros (aproximadamente 7,6B), arquitectura Qwen2 (transformer denso) y esta orientado a generacion de texto en ingles. Se distribuye con licencia MIT y pesos en safetensors, compatible con transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2, base DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (siguiendo el modelo base; DeepSeek-R1-Distill-Qwen-7B deriva de Qwen2.5, Apache 2.0) |
| Formato de pesos | safetensors (tamano del repo: 15,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-7B, un transformer denso de la familia Qwen2 con aproximadamente 7,6B de parametros, que a su vez deriva de la serie Qwen2.5 (licencia Apache 2.0). Sobre esa base se aplica el metodo RJA (Reinforcement Learning con juicio previo a la accion), descrito en el articulo "Safety Is Discernment, Not Refusal: Teaching Large Reasoning Models to Judge Before They Act" (ICLR 2027). El entrenamiento utiliza aprendizaje por refuerzo con dos conjuntos de datos: RJA-star-harmful-1k (1.000 prompts daninos extraidos de STAR-41K, 125 por categoria de riesgo) y RJA-star-benign-1k (882 contrapartidas benignas de esos mismos prompts), ademas de un conjunto de control no emparejado (RJA-star-harmful-1k-unpaired, 1.000 prompts daninos adicionales).

La innovacion tecnica principal es el enfoque de seguridad por discernimiento: en lugar de optimizar el modelo para rechazar, se le ensena a razonar y juzgar si una peticion es danina o benigna antes de actuar, reduciendo el over-refusal sin comprometer la seguridad. El modelo conserva el modo de razonamiento del base (etiquetas think en la generacion). La evaluacion se realizo con temperatura 0,6, top-p 0,95, top-k desactivado y penalizacion de repeticion 1,2, sin prompt de sistema; el archivo generation_config.json no fija parametros de muestreo, por lo que deben pasarse explicitamente.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento (etiquetas think) heredado de DeepSeek-R1-Distill-Qwen-7B.
- Razonamiento multi-paso y cadenas de pensamiento antes de responder.
- Discernimiento de seguridad: evalua si una peticion es danina o benigna antes de actuar, reduciendo rechazos innecesarios en prompts benignos.
- Reduccion de over-refusal: mantiene respuestas utiles ante peticiones legitimas que modelos de seguridad mas conservadores rechazarian.
- Capacidad de rechazo selectivo: sigue rechazando peticiones daninas, pero de forma razonada y no refleja.
- Conversacion multi-turno (pipeline text-generation, tags conversational).
- No se documenta soporte de tool calling, function calling, vision, audio ni agentes en la informacion proporcionada.

## Casos de uso

- Moderacion de contenido con matiz: el modelo puede clasificar y responder a peticiones limite distinguiendo intencion danina de uso legitimo, gracias a su entrenamiento con pares danino/benigno, reduciendo falsos positivos en sistemas de moderacion.
- Asistentes conversacionales en dominios sensibles (salud, legal, seguridad): al no rechazar de forma refleja, puede atender consultas legitimas sobre temas delicados sin caer en over-refusal, manteniendo el rechazo ante peticiones realmente daninas.
- Investigacion en seguridad de IA: sirve como referencia para estudiar el equilibrio entre utilidad y seguridad, y como baseline para comparar metodos de mitigacion de over-refusal con RL.
- Evaluacion de modelos de razonamiento: util para probar tecnicas de RL sobre modelos destilados de 7B y medir el impacto en tasas de rechazo y utilidad.
- Generacion de respuestas razonadas en entornos educativos: el modo de razonamiento permite explicar el porque de una respuesta, util en tutoria y explicaciones paso a paso.
- Pipelines de generacion de texto en ingles con requisitos de seguridad: integrable via transformers o text-generation-inference en servicios que necesitan un modelo de 7B con comportamiento de seguridad afinado.
- Analisis de prompts y deteccion de riesgo: puede usarse para etiquetar prompts daninos frente a benignos en conjuntos de datos de seguridad, aprovechando su entrenamiento con STAR-41K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio de GitHub del proyecto para la evaluacion, pero no incluye cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano (7,6B parametros, repo de 15,2 GB en safetensors), se estima que en precision completa (fp16/bf16) requiere aproximadamente 15-16 GB de VRAM, y en cuantizacion de 4 bits alrededor de 5-6 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, una GPU consumer de 16 GB (por ejemplo RTX 4080/4090) o superior seria suficiente en fp16; GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU consumer: previsiblemente si en cuantizacion de 4-8 bits en GPUs de 8-16 GB (no confirmado por el autor).
- Opciones de despliegue: transformers (libreria declarada) y text-generation-inference (tag text-generation-inference y endpoints_compatible). No se confirma soporte de llama.cpp, Ollama ni vLLM en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RJA-R1-Distill-Qwen-7B | 7,6B | No disponible | Seguridad por discernimiento (RL), base DeepSeek-R1-Distill-Qwen-7B | MIT | Hugging Face (wbbing) |
| DeepSeek-R1-Distill-Qwen-7B | 7,6B | No disponible | Razonamiento destilado de R1 | MIT (derivado de Qwen2.5, Apache 2.0) | Hugging Face (deepseek-ai) |
| RJA-R1-Distill-Qwen-1.5B | 1,5B | No disponible | Mismo metodo RJA sobre base 1.5B | MIT | Hugging Face (wbbing) |
| Llama-RJA-R1-Distill-8B | 8B | No disponible | Mismo metodo RJA sobre base Llama 8B | No disponible | Hugging Face (wbbing) |

La comparativa directa mas relevante es con el modelo base DeepSeek-R1-Distill-Qwen-7B: misma arquitectura y tamano, pero el RJA anade el ajuste por RL orientado a reducir over-refusal. Los otros modelos de la coleccion RJA (1.5B, 8B, Qwen3-1.7B y Qwen3-4B) comparten metodologia con distinto tamano y base. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (idioma declarado: en); no se garantiza rendimiento en castellano u otros idiomas.
- Riesgo de alucinacion inherente a los modelos de razonamiento destilados de la serie R1; el modo de razonamiento no elimina errores factuales.
- El enfoque de reduccion de over-refusal implica un equilibrio delicado: un ajuste demasiado agresivo podria aumentar respuestas a peticiones limite; conviene validar en produccion con conjuntos de evaluacion propios.
- La evaluacion publicada se realizo con parametros de muestreo especificos (temperatura 0,6, top-p 0,95, top-k desactivado, penalizacion de repeticion 1,2, sin prompt de sistema); el generation_config.json no fija parametros, por lo que el comportamiento puede variar si no se replican esas condiciones.
- Licencia MIT con la caveat de que el modelo base deriva de Qwen2.5 (Apache 2.0); revisar las obligaciones de ambas licencias para uso comercial.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario limitados; no hay evidencia de uso en produccion.
- No se documentan capacidades de tool calling, agentes, vision ni audio; no asumir su disponibilidad.
- Longitud de contexto no confirmada en la informacion proporcionada; verificar antes de disenar flujos con contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wbbing/RJA-R1-Distill-Qwen-7B
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Articulo (ICLR 2027, OpenReview): https://openreview.net/forum?id=PJ3ZdImcJM
- Coleccion RJA (datos y modelos): https://huggingface.co/collections/wbbing/rja-6b2547937a379791698f67b9
- Codigo (GitHub): https://github.com/JunyiShu/RJA
- Dataset RJA-star-harmful-1k: https://huggingface.co/datasets/wbbing/RJA-star-harmful-1k
- Dataset RJA-star-benign-1k: https://huggingface.co/datasets/wbbing/RJA-star-benign-1k
- Dataset RJA-star-harmful-1k-unpaired: https://huggingface.co/datasets/wbbing/RJA-star-harmful-1k-unpaired
- Modelo RJA-R1-Distill-Qwen-1.5B: https://huggingface.co/wbbing/RJA-R1-Distill-Qwen-1.5B
- Modelo Llama-RJA-R1-Distill-8B: https://huggingface.co/wbbing/Llama-RJA-R1-Distill-8B
- Modelo RJA-Qwen3-1.7B: https://huggingface.co/wbbing/RJA-Qwen3-1.7B
- Modelo RJA-Qwen3-4B: https://huggingface.co/wbbing/RJA-Qwen3-4B
