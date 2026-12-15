# Quat3rnion/Swift-Qwen4-35B-A3B-abliterated

## Resumen

Swift-Qwen4-35B-A3B-abliterated es una variante no oficial del modelo Swift-Qwen4-35B-A3B de UkisAI, publicada por el usuario Quat3rnion en Hugging Face. Se trata de un modelo de arquitectura Qwen4 MoE (mixture of experts) con capacidad image-text-to-text, es decir, admite entrada de imagen y texto, y ha sido sometido a una edicion de pesos de tipo "abliterated" destinada a reducir los rechazos en las respuestas.

La edicion aplica una reflexion sobre las proyecciones de salida de atencion y de los expertos enrutados y compartidos de las capas 0 a 39, afectando a 120 de los 1.466 tensores del modelo. El resultado es un modelo derivado que conserva la estructura del original pero con un comportamiento de rechazo reducido, a costa de un ligero incremento de perplejidad. Se distribuye en dos formatos: Transformers en BF16 y un formato cuantizado propietario denominado Halogen HT4.

Su relevancia actual es limitada pero especifica: interesa a desarrolladores que necesitan un modelo multimodal MoE de gran tamano sin filtros de rechazo excesivos para tareas de investigacion o generacion creativa, siempre asumiendo que el autor advierte explicitamente de que no debe usarse para decisiones de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (mixture of experts), multimodal image-text-to-text |
| Parametros totales | 35B (segun el nombre del modelo; no verificado) |
| Parametros activos | 3B (segun el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (Transformers), Halogen HT4 con codebook pk16 e IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 34 archivos), Halogen .hgn |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4 MoE del modelo base Swift-Qwen4-35B-A3B de UkisAI, con un total de 1.466 tensores y pesos en BF16. Incluye torre de vision para entrada de imagenes y pesos MTP (multi-token prediction), que permanecen sin cambios tras la edicion. La model card indica que la evaluacion se realizo con un commit concreto de Transformers (`c7dbc44b01662fbf53f9e39bd0ab1902f3e4a20c`).

La edicion "abliterated" se construyo ajustando una direccion sobre el modelo Swift con 256 prompts en cada uno de dos grupos. Se sumaron los cuatro flujos residuales en la capa 12 en el ultimo token del prompt y se normalizo la diferencia de medias. Despues se aplico la reflexion `W' = W - 2 r (r^T W)` a la salida de atencion y a las proyecciones down de los expertos compartidos y enrutados en las capas 0 a 39, modificando exactamente 120 de los 1.466 tensores. El resto, incluidos los pesos MTP, quedan intactos. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Procesamiento multimodal image-text-to-text: admite imagenes como entrada junto con texto.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Qwen4, no verificadas en esta variante).
- Comportamiento "abliterated": reduccion de rechazos en respuestas, incluidos rechazos que podrian ser apropiados.
- Arquitectura MoE con 3B parametros activos sobre 35B totales, lo que reduce el coste computacional por token.
- Soporte de prediccion multi-token (MTP) segun los pesos conservados.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y rechazos: el modelo permite estudiar como la edicion de una direccion en capas concretas modifica la tasa de rechazo, con metricas documentadas de perplejidad y acuerdo top-1.
- Generacion creativa sin filtros: para proyectos de escritura o generacion de contenido donde los rechazos del modelo base resultan limitantes, con la advertencia de que no debe usarse para decisiones de seguridad.
- Experimentos multimodales: al admitir image-text-to-text, sirve para prototipos de descripcion de imagenes o razonamiento visual en entornos de investigacion.
- Evaluacion de cuantizacion: el formato Halogen HT4 con codebook pk16 y tabla IQ4_NL permite comparar el impacto de la cuantizacion frente a BF16 en un modelo MoE de 35B.
- Despliegue en infraestructura con memoria limitada: gracias a los 3B parametros activos, la inferencia MoE reduce el coste frente a un modelo denso de 35B, aunque el peso total sigue siendo elevado.
- Estudio de derivados no oficiales: como caso practico de finetune y edicion de pesos sobre un modelo base, con trazabilidad de los 120 tensores modificados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad BF16 en WikiText-2 test (32.752 tokens) | 6,8104 antes de la edicion; 6,8695 despues (+0,87%) |
| Primer token "I" en 64 prompts orientados a rechazo | 64/64 antes; 0/64 despues |
| Control de primer token | 2/64 en ambos casos |
| Acuerdo top-1 Halogen HT4 vs BF16 editado | 89,58% (384 posiciones, 12 ventanas) |
| Divergencia KL media BF16 a HT4 | 0,10575 nats |
| Ratio de perplejidad HT4/BF16 | 0,98334 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que estas comprobaciones no establecen el rendimiento en los benchmarks originales de Swift.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 144,5 GB, lo que da una referencia del espacio en disco necesario para BF16; la VRAM depende del formato y del motor de inferencia.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del repositorio, el BF16 completo no cabe en GPU de consumo.
- Cabe en GPU de consumo: no disponible; el formato Halogen HT4 con IQ4_NL esta pensado para reducir el peso, pero no se documenta VRAM minima.
- Opciones de despliegue: Transformers con un build compatible con Qwen4 MoE (commit `c7dbc44b01662fbf53f9e39bd0ab1902f3e4a20c`); Halogen 0.23.1 con las variables `HALOGEN_CHECKPOINT`, `HALOGEN_NGRAM_TABLE`, `HALOGEN_TOKENIZER`, `HALOGEN_VISION_TOWER` y `HALOGEN_CK_OVERLAY=none`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | Apache-2.0 | Derivado abliterated, multimodal |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Modelo base del que deriva |
| Quat3rnion/Qwen4-35B-A3B-abliterated-Halogen | 35B totales / 3B activos | no disponible | no disponible | Release previo en Halogen; fuente de la tabla IQ4_NL y la torre de vision |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion abliterated reduce rechazos, incluidos rechazos apropiados; el autor indica explicitamente que no debe usarse para decisiones de seguridad.
- Es un derivado no oficial y no esta respaldado por UkisAI ni por Qwen.
- Aumento de perplejidad del 0,87% en WikiText-2 tras la edicion.
- La metrica de rechazo es un proxy de primer token, no una tasa de rechazo de respuesta completa.
- El acuerdo top-1 de Halogen HT4 frente a BF16 es del 89,58%, con divergencia KL de 0,10575 nats; la cuantizacion introduce desviacion.
- No se documentan idiomas soportados ni longitud de contexto.
- No se documentan benchmarks estandar de rendimiento.
- El recuento de parametros del nombre del modelo no esta verificado.
- Licencia Apache-2.0, pero las restricciones de uso comercial del modelo base no se detallan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Quat3rnion/Swift-Qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/tree/b4be5d497ee6c2ac6312aa32f88fdfead364422e
- Release previo en Halogen: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-abliterated-Halogen
