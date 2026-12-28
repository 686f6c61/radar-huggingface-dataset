# NotCis07/thai_shop_assistant_lora

## Resumen

`NotCis07/thai_shop_assistant_lora` es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct en su variante cuantizada en 4 bits de Unsloth, publicado por el usuario NotCis07 en Hugging Face. Segun el nombre del repositorio, el ajuste esta orientado a un asistente de tienda tailandesa, aunque la model card no documenta el dataset, la tarea concreta ni los hiperparametros utilizados.

El modelo hereda la arquitectura Qwen2 de 3.000 millones de parametros y la licencia Apache 2.0 del modelo base. Se distribuye en formato safetensors (repo de 0,1 GB) y es compatible con transformers y text-generation-inference. El entrenamiento se realizo con Unsloth y TRL, segun las etiquetas del repositorio.

Es relevante como ejemplo de adaptacion ligera (LoRA/QLoRA) de un modelo de 3B para un dominio vertical concreto, ejecutable en GPU de consumo. No obstante, la documentacion publicada es minima y no permite verificar la calidad ni el alcance real del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, segun el modelo base) |
| Parametros totales | 3.000 millones (heredados de Qwen2.5-3B-Instruct; no disponible en la ficha del ajuste) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (Qwen2.5-3B-Instruct soporta hasta 32.768 tokens en el modelo base) |
| Tipos de cuantizacion | El modelo base de partida esta en bnb-4bit; el repo se publica en safetensors sin cuantizacion adicional documentada |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen2.5-3B-Instruct-unsloth-bnb-4bit`, una version del Qwen2.5-3B-Instruct cuantizada en 4 bits (bitsandbytes) y optimizada por Unsloth. La arquitectura subyacente es un transformer decoder-only denso de 3.000 millones de parametros con atencion por grupos (GQA) y RoPE, propio de la familia Qwen2.

El ajuste fino se realizo con Unsloth y TRL, segun las etiquetas del repositorio y la model card. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, el metodo (LoRA, QLoRA u otro), la tasa de aprendizaje ni si hubo etapas de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica adicional mas alla del propio proceso de entrenamiento acelerado de Unsloth.

## Capacidades

- Generacion de texto en ingles, heredada de Qwen2.5-3B-Instruct.
- Razonamiento basico, matematicas y generacion de codigo (capacidades del modelo base, no verificadas tras el ajuste).
- Soporte de tool calling y function calling heredado del modelo base, aunque no documentado en este ajuste.
- Capacidad de mantener conversaciones multi-turno (sin datos de contexto especificos del ajuste).
- Orientacion declarada (por nombre del repo) a asistencia en tiendas tailandesas, aunque la model card no describe la tarea ni el idioma tailandes.
- No se documentan capacidades de vision, audio ni modo de pensamiento.

## Casos de uso

- Prototipo de asistente de tienda en ingles: dado el nombre del repositorio, serviria para experimentar con respuestas a consultas de clientes en un contexto de comercio electronico, aunque no hay evaluacion publicada que lo respalde.
- Base para fine-tuning adicional: el repo puede utilizarse como punto de partida para nuevos ajustes LoRA con Unsloth en dominios concretos.
- Experimentacion educativa con QLoRA: util como ejemplo de pipeline Unsloth + TRL sobre un modelo 3B cuantizado en 4 bits.
- Despliegue en entornos con recursos limitados: al derivar de un modelo de 3B, puede ejecutarse en GPU de consumo para pruebas de inferencia.
- Generacion de respuestas en ingles en aplicaciones de chat de baja latencia: el tamano de 3B permite inferencia rapida en una sola GPU.
- Evaluacion comparativa de ajustes finos comunitarios: sirve para comparar el efecto de un ajuste ligero frente al Qwen2.5-3B-Instruct original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia del modelo base de 3B, una cuantizacion en 4 bits suele requerir del orden de 3-4 GB de VRAM, y en FP16 unos 6-7 GB, aunque estos valores no estan confirmados para este ajuste.
- GPU recomendadas: no disponibles. El modelo base es ejecutable en GPU de consumo como RTX 3060/4070/4090 si se cuantiza; no hay datos especificos del ajuste.
- Cabe en GPU de consumo: probablemente si, por el tamano de 3B del modelo base, pero no hay datos publicados.
- Opciones de despliegue: transformers, text-generation-inference (segun las etiquetas del repo). No se menciona compatibilidad con vLLM, llama.cpp u Ollama, aunque al ser Qwen2 probablemente sea convertible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NotCis07/thai_shop_assistant_lora | 3B (base) | No disponible (base: 32.768) | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct (base) | 3B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Llama 3.2 3B Instruct | 3B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |
| Phi-3.5-mini | 3.8B | 128.000 tokens | MIT | Hugging Face |

No hay benchmarks publicados para este ajuste que permitan comparar su rendimiento con los modelos anteriores.

## Limitaciones y advertencias

- Documentacion minima: la model card no describe el dataset, la tarea ni los hiperparametros, por lo que no es posible verificar la calidad ni el proposito real del ajuste.
- El nombre sugiere un asistente de tienda tailandesa, pero la etiqueta de idioma es unicamente `en`; no hay evidencia de soporte de tailandes.
- Riesgo de alucinacion inherente a los modelos de 3B, sin evaluacion especifica.
- Sesgos heredados del modelo base Qwen2.5-3B-Instruct y potencialmente reforzados por un dataset de ajuste desconocido.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de la cuantizacion original (Unsloth).
- Cero descargas y cero likes en el momento de la consulta: no hay senales de adopcion ni validacion por parte de la comunidad.
- El tamano del repo (0,1 GB) es coherente con pesos cuantizados o parciales; no se especifica si los pesos son completos o adaptadores LoRA.

## Enlaces

- Hugging Face: https://huggingface.co/NotCis07/thai_shop_assistant_lora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
