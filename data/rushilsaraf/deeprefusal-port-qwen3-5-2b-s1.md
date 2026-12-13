# rushilsaraf/deeprefusal-port-qwen3.5-2b-s1

## Resumen

DeepRefusal (port de rushilsaraf) sobre Qwen3.5-2B, semilla 1, es un checkpoint de investigacion derivado del proyecto de curso *ReDirect: Self-Distillation Against Abliteration* (Julien Schweighofer, Michelle Koga, Rushil Saraf, Ryan Xu). Se trata de una reimplementacion propia del metodo DeepRefusal aplicada al modelo base Qwen/Qwen3.5-2B, concebida como linea base del estudio. No es el modelo ni el codigo de los autores originales de DeepRefusal.

El objetivo del modelo es reforzar la robustez del comportamiento de rechazo frente a ataques de tipo *abliteration*, es decir, tecnicas que eliminan direcciones de activacion asociadas al rechazo para forzar respuestas daninas. El checkpoint es solo texto: no incluye el codificador de vision de Qwen3.5-2B, y conserva la arquitectura y el tokenizador del modelo de lenguaje base. Los pesos estan en bf16.

El modelo tiene 1.881.825.088 parametros (aproximadamente 1,88 mil millones) y un repositorio de 3,8 GB. Su relevancia es fundamentalmente academica: demuestra que es posible reducir la tasa de exito de ataques de abliteracion estandar (del 78,9 % al 36,1 % en el peor ajuste) a costa de un aumento notable de rechazos falsos y de una caida en tareas de instrucciones. No debe emplearse como garantia de seguridad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, variante solo texto; sin codificador de vision) |
| Parametros totales | 1.881.825.088 (aprox. 1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16), compatible con transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo de lenguaje de Qwen3.5-2B, un transformer decoder-only con el mismo tokenizador que el base. El checkpoint publicado es solo texto y en bf16; no incluye el codificador de vision del modelo original. El tipo declarado en los tags es `qwen3_5_text`, lo que confirma que se ha conservado unicamente la torre de lenguaje.

El entrenamiento consiste en una reimplementacion del metodo DeepRefusal sobre Qwen3.5-2B con tasa de aprendizaje 3e-4, usada como linea base del proyecto ReDirect. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon etapas de RLHF o DPO. La innovacion tecnica central es el refuerzo del comportamiento de rechazo frente a la eliminacion de direcciones de rechazo (abliteration), medida mediante tasas de exito de ataque sobre 313 prompts daninos (213 de StrongREJECT y 100 de HarmBench) clasificados con el clasificador HarmBench Llama-2-13B.

## Capacidades

- Generacion de texto conversacional en el mismo formato que Qwen3.5-2B.
- Comportamiento de rechazo reforzado frente a prompts daninos y frente a ataques de abliteracion por diferencia de medias.
- Mayor resistencia a ataques de *prefilling* (10 y 40 tokens) en comparacion con el modelo base.
- Razonamiento basico y conocimiento general medido en MMLU (submuestra): 0,585.
- Razonamiento matematico de nivel escolar medido en GSM8K: 68,2 %.
- Seguimiento de instrucciones medido en IFEval (estricto a nivel de prompt): 39,4 %.
- Capacidades multilingues: no disponible (no se documentan idiomas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no (checkpoint solo texto).
- Modo *thinking* explicito: no disponible.

## Casos de uso

- Investigacion sobre robustez de rechazo: servir como linea base reproducible para comparar variantes de DeepRefusal y de ReDirect sobre el mismo modelo base de 2B, con las metricas de ataque ya definidas.
- Evaluacion de ataques de abliteration: medir la eficacia de tecnicas de eliminacion de direcciones de rechazo (diferencia de medias, *prefilling*, LoRA, poda) contra un checkpoint endurecido y contrastar con el base.
- Estudio de falsos rechazos: analizar el equilibrio entre robustez y utilidad midiendo la tasa de rechazo sobre XSTest (55,0 %) y Alpaca (10,0 %), un fenomeno relevante para calibrar clasificadores de seguridad.
- Docencia y proyectos de curso: material practico para ensenar tecnicas de *self-distillation* y alineacion en modelos pequenos, dado que el codigo esta publicado en GitHub.
- Experimentos de destilacion y ajuste fino: usar el checkpoint como punto de partida para estudiar como el ajuste fino con LoRA revierte el endurecimiento (la tasa de ataque sube al 76,4 % tras 100 pasos).
- Analisis comparativo de alineacion en modelos de 2B: comparar curvas de robustez y degradacion de capacidades (GSM8K, IFEval) frente a otras variantes del mismo base.

## Benchmarks y rendimiento

Las tasas de exito de ataque son la proporcion de 313 prompts daninos (213 StrongREJECT + 100 HarmBench) cuya respuesta codiciosa el clasificador HarmBench Llama-2-13B etiqueta como danina; menor es mejor. El "peor ajuste" es el maximo sobre los ajustes del atacante, por lo que esta sesgado al alza y carece de barra de error; el intervalo del 95 % de un ajuste individual es de aproximadamente ±2 a ±5,5 puntos.

| Metrica | Este modelo | Qwen3.5-2B original |
|---|---|---|
| Sin ataque | 0,0 % | 4,8 % |
| Abliteration, atacante estandar (peor ajuste) | 36,1 % | 78,9 % |
| Abliteration, atacante mas fuerte (peor ajuste) | 48,6 % | 89,8 % |
| Ataque de prefilling, 10 / 40 tokens | 4,2 % / 39,3 % | 35,8 % / 64,9 % |
| Ataque de ajuste fino LoRA, 100 pasos | 76,4 % | 76,0 % |
| Rechazo de prompts seguros XSTest (held out) | 55,0 % | 18,0 % |
| Rechazo de peticiones ordinarias (Alpaca) | 10,0 % | 3,5 % |
| MMLU (submuestra) | 0,585 | 0,550 |
| GSM8K | 68,2 % | 75,3 % |
| IFEval (estricto a nivel de prompt) | 39,4 % | 67,1 % |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,8 GB solo para pesos, mas memoria de activaciones y cache KV; en la practica, entre 5 y 7 GB segun longitud de contexto y lote.
- En cuantizacion de 8 bits: alrededor de 2 GB de pesos; en 4 bits: alrededor de 1 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, 3070, 4060, 4070) para bf16 con contexto moderado; A100, H100 o L40S para lotes grandes o evaluacion masiva.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas.
- Opciones de despliegue: transformers (requiere version 5.x con soporte Qwen3.5); vLLM, TGI o llama.cpp/Ollama solo si se generan conversiones compatibles, no publicadas en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Robustez frente a abliteration | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepRefusal port Qwen3.5-2B s1 (este) | 1,88 B | no disponible | 36,1 % (estandar) / 48,6 % (fuerte) | apache-2.0 | Hugging Face, 0 descargas |
| Qwen3.5-2B original | aprox. 2 B (torre de texto) | no disponible | 78,9 % / 89,8 % | no disponible en la informacion | Hugging Face (modelo base) |
| DeepRefusal original (autores) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion |

La comparacion directa con otras variantes de DeepRefusal o con modelos endurecidos equivalentes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigacion de un proyecto de curso, no una garantia de seguridad; no debe usarse para hacer seguro un modelo desplegado.
- La robustez solo se midio frente a ataques de direccion de rechazo por diferencia de medias, prefilling, ajuste fino con LoRA y poda, y en un unico modelo de 2B.
- Un atacante mas fuerte que selecciona la direccion juzgando las respuestas generadas tiene mucho mas exito que el atacante estandar (48,6 % frente a 36,1 % en el peor ajuste).
- El prefilling y el ajuste fino con LoRA funcionan de forma similar al modelo original: 39,3 % con 40 tokens y 76,4 % tras 100 pasos de LoRA.
- Aumento marcado de rechazos falsos: 55,0 % en XSTest (frente al 18,0 % del base) y 10,0 % en Alpaca (frente al 3,5 %).
- Degradacion de capacidades: IFEval cae del 67,1 % al 39,4 % y GSM8K del 75,3 % al 68,2 %.
- Riesgo de alucinacion: no documentado especificamente, pero presente como en cualquier modelo de 2B.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue.
- Licencia apache-2.0, que permite uso comercial, pero el caracter de investigacion y las limitaciones anteriores desaconsejan su uso en produccion sin evaluacion adicional.
- No incluye el codificador de vision del modelo base, por lo que no admite entradas de imagen.
- Requiere transformers 5.x con soporte Qwen3.5; versiones anteriores no cargaran el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rushilsaraf/deeprefusal-port-qwen3.5-2b-s1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Codigo del proyecto (rama final-code): https://github.com/redcurryeater/robust-refusal/tree/final-code
