# SungJoo/cradle-care-qwen4-ft-dpo-lenctrl

## Resumen

cradle-care-qwen4-ft-dpo-lenctrl es un ajuste fino del modelo SungJoo/cradle-dialogue-qwen4-35b-a3b, a su vez derivado de la familia Qwen4-35B-A3B con arquitectura MoE. Lo desarrolla el usuario SungJoo y su proposito es generar la siguiente respuesta del interlocutor (listener) en conversaciones de salud mental, prefiriendo respuestas adecuadas a la etapa de crisis del turno frente a respuestas con infra-escalada, sobre-escalada o dano. Se trata de un artefacto de investigacion, no de una herramienta clinica.

El modelo se ha entrenado con DPO (Direct Preference Optimization) sobre pares de preferencia de longitud controlada extraidos del dataset egegl/cradle-response-dpo. El checkpoint publicado corresponde a la epoca 2 (paso 312) de una ejecucion de 3 epocas, seleccionado por tener la menor perdida de validacion DPO. El ajuste se aplica como LoRA r=16 sobre las proyecciones de atencion del modelo de lenguaje y se distribuye tanto en pesos fusionados como en formato adaptador PEFT.

Con 56.823 millones de parametros totales y un repositorio de 113,7 GB, el modelo esta pensado para investigacion sobre deteccion de crisis a nivel de turno y generacion de respuestas en ingles. Su relevancia actual radica en el uso de control de longitud para evitar que el modelo aprenda atajos espurios en el entrenamiento por preferencias, un problema documentado en tareas de dialogo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), ajuste LoRA sobre proyecciones de atencion |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenamiento con max sequence length de 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados en raiz y adaptador PEFT en `adapter/`) |

## Arquitectura y entrenamiento

El modelo parte de SungJoo/cradle-dialogue-qwen4-35b-a3b, un Qwen4-35B-A3B ajustado para deteccion de crisis a nivel de turno sobre CRADLE-Dialogue. La arquitectura subyacente es un transformer con mezcla de expertos (MoE), segun la etiqueta `qwen4_moe`. Sobre este modelo base se aplica un ajuste DPO con perdida sigmoide, beta 0.1 y suma de log-probabilidades sobre los tokens de la respuesta, usando como modelo de referencia el modelo base congelado. El adaptador LoRA tiene r=16, alpha=32 y dropout de 0.05, aplicado sobre 130 modulos de proyeccion de atencion (`q/k/v/o_proj`, `in_proj_qkv`, `in_proj_z`, `out_proj`), con 14,3 millones de parametros entrenables.

Los datos de entrenamiento son un subconjunto de longitud controlada de egegl/cradle-response-dpo (config `default`, revision `d1d62ea4`): 2.482 pares de entrenamiento y 373 de validacion, de los 4.767 y 733 originales respectivamente. El control de longitud sustituye la respuesta rechazada por la respuesta marcada (de `all_flagged`) con recuento de palabras mas cercano a la elegida, y descarta el turno si la diferencia supera 1,5x. Esto reduce el sesgo de longitud, ya que en los pares originales la respuesta elegida era mas corta en el 78% de los pares de entrenamiento en turnos sin senal y mas larga en cerca del 80% en turnos de confirmacion. El entrenamiento uso 3 epocas, learning rate 5e-5 con coseno y 5% de warmup, batch de 1 par con acumulacion de gradiente 16, precision bfloat16 y 2x NVIDIA H200, con semilla 42. El modelo se entreno con thinking desactivado y sin system prompt.

## Capacidades

- Generacion de la siguiente respuesta del interlocutor en conversaciones de salud mental en ingles.
- Deteccion implicita de la etapa de crisis del turno (sin senal, alerta en curso, confirmacion en curso, confirmacion pasada) mediante la seleccion de respuestas adecuadas.
- Preferencia por respuestas que evitan infra-escalada, sobre-escalada y dano.
- Generacion de texto multi-turno con contexto de conversacion.
- Soporte de plantilla de chat con etiquetas think desactivadas (formato de entrenamiento).
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Investigacion sobre deteccion de crisis en dialogos: el modelo permite estudiar como un LLM ajustado por preferencias responde a turnos de conversacion de salud mental, comparando su comportamiento con el modelo base.
- Generacion de respuestas de apoyo en entornos simulados: util para construir entornos de evaluacion donde se necesita un interlocutor sintetico que responda de forma consistente con la etapa de crisis del turno.
- Estudio de sesgos de longitud en DPO: el checkpoint con control de longitud sirve como referencia para investigar como el entrenamiento por preferencias aprende atajos basados en la longitud de las respuestas.
- Evaluacion de tecnicas de fusion de LoRA: el repositorio incluye pesos fusionados y adaptador, lo que permite comparar el impacto del redondeo en bfloat16 sobre las log-probabilidades de las respuestas.
- Generacion de datos sinteticos de dialogo para investigacion: el modelo puede producir respuestas candidatas en ingles para construir datasets de preferencias en el dominio de salud mental.
- Analisis de calidad de respuesta en tareas de crisis: util para investigadores que necesiten un modelo de referencia que genere respuestas largas (mediana de 238 palabras) y evaluar rubricamente su adecuacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la perdida de validacion DPO por epoca:

| Epoca | Perdida DPO | Pares donde se prefiere la respuesta elegida |
|---|---|---|
| 1 | 0.0082 | 99,5% |
| 2 (checkpoint publicado) | 0.0069 | 99,7% |
| 3 | 0.0073 | 99,7% |

Perdida de validacion por estado de turno en la epoca 2: sin senal 0.024, alerta en curso 0.003, confirmacion en curso 0.0000, confirmacion pasada 0.0001. La perdida antes del entrenamiento era ln 2 = 0.693.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 56.823 millones de parametros en bfloat16 se requieren aproximadamente 114 GB de VRAM para los pesos completos, sin contar cache KV ni overhead.
- GPU recomendadas: el entrenamiento se realizo con 2x NVIDIA H200; para inferencia en bfloat16 se necesitan GPUs con memoria suficiente (H200, H100 de 80 GB en configuracion multi-GPU, A100 de 80 GB).
- Cabe en consumer GPU: no en bfloat16; se requeriria cuantizacion, no documentada por el autor.
- Opciones de despliegue: transformers >= 5.26 con `AutoModelForImageTextToText`; el autor indica que los pesos fusionados son cargables en transformers o vLLM. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cradle-care-qwen4-ft-dpo-lenctrl | 56,8 B (MoE) | no disponible | apache-2.0 | Hugging Face |
| SungJoo/cradle-care-qwen4-ft-dpo | no disponible | no disponible | no disponible | Hugging Face |
| SungJoo/cradle-dialogue-qwen4-35b-a3b | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La perdida de validacion esta muy cerca de cero, por lo que separa las epocas solo debilmente.
- El control de longitud elimina la diferencia de longitud dentro del par, pero las respuestas elegidas y rechazadas pueden diferir en estilo; las respuestas elegidas son largas en promedio (mediana de 238 palabras).
- La perdida no mide la calidad de la respuesta: no se ha puntuado con rubrica ni por clinicos.
- En las 12 indicaciones de comprobacion, las respuestas del modelo fusionado son mas largas que las del modelo base (segun la model card, que queda truncada en este punto).
- Es un artefacto de investigacion, no una herramienta clinica: no debe usarse para atencion real en salud mental.
- Los pesos fusionados en bfloat16 pierden parte de la actualizacion LoRA: en 40 pares de validacion, las log-probabilidades difieren del modelo base + adaptador en 29 nats de media, frente a 134 nats entre base y base + adaptador. Para el modelo entrenado exacto debe usarse el adaptador sobre el modelo base.
- Solo soporta ingles.
- No se documentan sesgos especificos, pero al entrenarse sobre un dataset de dialogos de salud mental puede heredar sesgos de ese corpus.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia apache-2.0 permite uso comercial, pero el caracter de investigacion y el dominio sensible desaconsejan su uso en produccion sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SungJoo/cradle-care-qwen4-ft-dpo-lenctrl
- Modelo base: https://huggingface.co/SungJoo/cradle-dialogue-qwen4-35b-a3b
- Variante con pares completos: https://huggingface.co/SungJoo/cradle-care-qwen4-ft-dpo
- Dataset de preferencias: https://huggingface.co/datasets/egegl/cradle-response-dpo
