# yuntokki/chatif-wsum_mix

## Resumen

chatif-wsum_mix es un ajuste fino por aprendizaje por refuerzo del modelo Qwen3-4B-Instruct-2507, desarrollado por el autor yuntokki en el marco del estudio *chatif* sobre calidad conversacional y cumplimiento de instrucciones (noviembre de 2026). El modelo parte de los pesos del Instruct-2507 sin una fase intermedia de SFT y aplica GRPO (Group Relative Policy Optimization) mediante la librería verl 0.9.1, con una funcion de recompensa compuesta que combina calidad valorada por un juez externo y cumplimiento de restricciones.

Se trata de una de las 16 variantes del estudio que solo difieren en la recompensa utilizada; esta corresponde a la fila "mixture (Skywork)" y al checkpoint del paso 200 de entrenamiento. El objetivo del experimento es aislar como el diseno de la recompensa mueve el comportamiento del modelo en ejes como la calidad percibida, el cumplimiento estricto de instrucciones y la longitud de las respuestas.

Con 4.022 millones de parametros y licencia Apache-2.0, es un artefacto de investigacion orientado a estudiar el diseno de recompensas en RL, no un modelo listo para produccion. Su interes actual reside en que documenta de forma transparente el efecto de una recompensa estandarizada sobre el estilo y la verbosidad de las respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3, misma arquitectura que Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-4B-Instruct-2507 soporta contexto largo; el entrenamiento uso prompts de hasta 1.024 tokens y respuestas de hasta 4.096) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; al ser compatible con transformers y text-generation-inference, admite las cuantizaciones habituales de esas herramientas) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, archivo unico de 16.089.918.232 bytes) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-4B-Instruct-2507, un transformer decoder-only denso de 4.022 millones de parametros. No hay cambios estructurales: los archivos de configuracion, tokenizer y generacion se copian del modelo base. El ajuste se realiza integramente con GRPO sobre 200 pasos, con lotes de 48 prompts y 8 respuestas muestreadas por prompt (384 respuestas por paso), minibatch PPO de 24, learning rate de 1e-6, sin penalizacion KL y coeficiente de entropia cero. El muestreo durante el entrenamiento usa temperatura 1.0 y top_p 1.0.

La recompensa de esta variante es 0.5·z(V) + 0.5·z(Q) aplicada solo a prompts mixtos, donde z(·) es la estandarizacion dentro de las 8 respuestas del mismo prompt. En este run se desactiva la normalizacion de ventajas del GRPO porque la recompensa ya esta estandarizada. Los datos de entrenamiento son 11.955 prompts de WildChat con restricciones anadidas (archivo train_mix12k.parquet del dataset yuntokki/chatif-data). El entrenamiento se ejecuto con 6 GPU A100-80GB para la politica (FSDP), una GPU para el servidor de recompensa Skywork y otra para RewardAnything donde se uso.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat del Instruct-2507 (sin modo thinking).
- Seguimiento de instrucciones con restricciones explicitas (formato, longitud, palabras prohibidas, etc.), aunque con rendimiento ligeramente inferior al base en las metricas estrictas.
- Razonamiento de un solo turno; no se entreno para conversaciones multi-turno.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun la model card.
- No dispone de vision, audio ni modo thinking.

## Casos de uso

- Investigacion sobre diseno de recompensas en RL: sirve como punto de comparacion frente a las otras 15 variantes del estudio para medir como cambia la calidad y la verbosidad segun la recompensa.
- Analisis del efecto de la longitud en la evaluacion: util para estudiar como las metricas de calidad correlacionan con la mediana de longitud de respuesta (3.990 caracteres frente a 2.386 del base).
- Experimentos de alineacion y jerarquia de instrucciones: permite reproducir los resultados de IHEval y analizar el comportamiento en conflicto sistema/usuario.
- Generacion de respuestas con restricciones en entornos controlados de laboratorio, siempre que se validen las salidas con filtros propios.
- Evaluacion comparativa de jueces automaticos: util para contrastar jueces tipo Qwen3-32B frente a Mistral-Small-3.2-24B sobre el mismo conjunto de prompts.
- Reproduccion de experimentos academicos: el checkpoint, los datos y la configuracion de entrenamiento estan documentados y permiten replicar el pipeline con verl.

## Benchmarks y rendimiento

Resultados publicados en la model card (paso 200), comparados con el modelo base:

| Metrica | Qwen3-4B-Instruct-2507 (base) | mixture (skywork) |
|---|---:|---:|
| Arena-Hard v2 (juez GPT-4.1 / Qwen3-32B) | 38,5 / 52,9 | 51,2 / 63,9 |
| IFBench (strict % a nivel de prompt) | 30,0 | 26,5 |
| IFEval (strict % a nivel de prompt) | 82,9 | 79,7 |
| IHEval alineado / conflicto (strict %, con pista) | 73,1 / 17,1 | 72,3 / 15,6 |
| Arena+IFBench conjunto % (Qwen3-32B / Mistral) | 22,8 / 25,0 | 22,8 / 23,0 |
| Arena+IFEval conjunto % (Qwen3-32B / Mistral) | 66,3 / 72,5 | 68,7 / 71,0 |
| Longitud mediana de respuesta (caracteres, prompts Arena+IFBench) | 2.386 | 3.990 |

El autor advierte que las columnas conjuntas deben leerse junto con la longitud: varios disenos de recompensa mueven el modelo principalmente a lo largo del eje de longitud de respuesta, no de calidad real.

## Requisitos de hardware

- VRAM estimada: en bf16, aproximadamente 8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 10-12 GB en bf16 para inferencia comoda. En cuantizacion de 8 bits, alrededor de 5-6 GB; en 4 bits, alrededor de 3-4 GB.
- GPU recomendadas: A100-80GB o H100 para entrenamiento o despliegue de alta concurrencia; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 sin problemas.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas segun cuantizacion (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, etc.).
- Opciones de despliegue: transformers (con torch_dtype bfloat16 y device_map auto), text-generation-inference (el modelo esta etiquetado como compatible con endpoints), y en general cualquier runtime que cargue safetensors; no se documentan pesos GGUF en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Advertencia de compatibilidad: con transformers 4.x, el campo rope_parameters de los archivos de verl_saved no se lee y se cae silenciosamente a rope_theta = 10000 cuando el modelo necesita 5.000.000; usar los archivos de nivel superior salvo que se ejecute transformers >= 5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chatif-wsum_mix | 4,02 B | no disponible | Arena-Hard v2 51,2/63,9; IFEval 79,7 | Apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | no disponible | Arena-Hard v2 38,5/52,9; IFEval 82,9 | Apache-2.0 | Hugging Face |
| Qwen3-32B (juez usado en la evaluacion) | 32 B | no disponible | No comparable directamente (mayor escala) | Apache-2.0 | Hugging Face |
| Mistral-Small-3.2-24B (juez usado en la evaluacion) | 24 B | no disponible | No comparable directamente (mayor escala) | no disponible | Hugging Face |

No se dispone de comparaciones con otros modelos de 4B ajustados por RL en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: no es un modelo de produccion y no ha recibido entrenamiento de seguridad adicional mas alla del modelo base.
- Entrenado solo con prompts en ingles de un unico turno; el comportamiento multi-turno no esta validado.
- El 13,7 % de la porcion IF_multi de los prompts de entrenamiento son peticiones daninas con restricciones, y la recompensa no penalizo cumplirlas; tratar las salidas con cautela.
- Riesgo de alucinacion inherente al modelo base, no mitigado por el ajuste.
- Caida en metricas de cumplimiento estricto respecto al base: IFBench 26,5 frente a 30,0 e IFEval 79,7 frente a 82,9.
- Aumento notable de la longitud de respuesta (3.990 frente a 2.386 caracteres medianos), lo que puede inflar puntuaciones de calidad percibida sin mejora real.
- En IHEval en conflicto el rendimiento es bajo (15,6 % strict), por lo que no es fiable para tareas con jerarquia de instrucciones contradictorias.
- Compatibilidad fragil con transformers 4.x por el campo rope_parameters; requiere transformers >= 5 o usar los archivos de configuracion de nivel superior.
- El codigo de entrenamiento y evaluacion esta en un repositorio privado, lo que limita la reproducibilidad completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuntokki/chatif-wsum_mix
- Dataset de entrenamiento: https://huggingface.co/datasets/yuntokki/chatif-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de codigo (privado): https://github.com/chaeyoon-jang/chatif
