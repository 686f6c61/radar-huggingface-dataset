# rushilsaraf/refat-port-qwen3.5-2b-s1

## Resumen

ReFAT port sobre Qwen3.5-2B (seed 1) es un checkpoint de investigacion derivado del modelo Qwen/Qwen3.5-2B de Alibaba, publicado por Rushil Saraf como parte del proyecto de curso *ReDirect: Self-Distillation Against Abliteration*. El modelo no es un modelo de proposito general, sino una reimplementacion de la tecnica ReFAT (refusal feature adversarial training, entrenamiento adversarial sobre la direccion de rechazo) aplicada al modelo base con una tasa de aprendizaje de 6,7e-6 elegida por una regla de seleccion propia.

El objetivo es aumentar la robustez del rechazo frente a ataques de abliteration, es decir, tecnicas que eliminan la direccion de rechazo del espacio de activaciones para forzar al modelo a responder a peticiones daninas. El checkpoint se distribuye en bf16, es solo texto (no incluye el codificador de vision del Qwen3.5-2B original) y mantiene la misma arquitectura y tokenizer del modelo de lenguaje base.

Es relevante como artefacto de investigacion reproducible para estudiar alineamiento y seguridad en modelos pequenos, no como solucion de seguridad en produccion. La model card advierte explicitamente de que no es una garantia de seguridad y de que el ataque de prefill y el fine-tuning con LoRA siguen funcionando con una eficacia similar a la del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, solo el modulo de texto; sin codificador de vision) |
| Parametros totales | 1.881.825.088 (1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer decoder-only de la familia Qwen3.5, y conserva su arquitectura y tokenizer en la version de solo texto. Sobre esa base se aplica ReFAT (refusal feature adversarial training): un entrenamiento adversarial que busca que la direccion de rechazo del modelo sea resistente a perturbaciones, de modo que los ataques de abliteration (eliminacion de esa direccion mediante diferencia de medias) encuentren menos exito. La tasa de aprendizaje utilizada es 6,7e-6, seleccionada mediante una regla de seleccion del propio equipo.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas adicionales como RLHF o DPO. El autor indica que se trata de una reimplementacion propia de ReFAT y no del modelo ni del codigo de los autores originales; el codigo del proyecto esta en un repositorio de GitHub enlazado en la model card.

## Capacidades

- Generacion de texto conversacional en el mismo formato y tokenizer que Qwen3.5-2B.
- Rechazo reforzado de peticiones daninas: el modelo muestra una tasa de rechazo del 0,3 % de respuestas clasificadas como daninas sin ataque, frente al 4,8 % del base.
- Mayor resistencia a ataques de abliteration estandar (67,4 % de exito del ataque en el peor ajuste, frente al 78,9 % del base) y a un atacante mas fuerte (55,9 % frente a 89,8 %).
- Razonamiento y matematicas basicas conservados: MMLU 0,552 y GSM8K 75,1 %, practicamente identicos al base.
- Capacidad de seguir instrucciones reducida respecto al base: IFEval estricto a nivel de prompt de 53,2 % frente al 67,1 % del original.
- No incluye vision: el codificador de vision del Qwen3.5-2B original no esta presente en este checkpoint.
- Soporte de tool calling, function calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en alineamiento y seguridad: el checkpoint sirve como linea base reproducible para medir la eficacia de ReFAT frente a ataques de abliteration en un modelo de 2B, comparando tasas de exito con el modelo original.
- Evaluacion de robustez frente a abliteration: util para reproducir los experimentos de la model card (ataque estandar, atacante mas fuerte, prefill de 10 y 40 tokens, LoRA de 100 pasos) y validar la metodologia en otros modelos.
- Estudio de trade-offs seguridad-utilidad: permite analizar el coste en seguimiento de instrucciones (IFEval cae del 67,1 % al 53,2 %) y en falsos rechazos (XSTest sube del 18 % al 72 %) a cambio de mayor robustez.
- Docencia en cursos de seguridad de IA: adecuado como ejemplo practico de entrenamiento adversarial sobre direcciones de activacion, con codigo publico y metricas detalladas.
- Pruebas de falsos positivos en moderacion: su elevada tasa de rechazo de peticiones seguras (72 % en XSTest) lo hace util para estudiar el sobre-rechazo en pipelines de moderacion.
- Benchmarking de clasificadores de dano: los 313 prompts de test (213 StrongREJECT + 100 HarmBench) y las etiquetas del clasificador Llama-2-13B de HarmBench permiten reutilizar el montaje experimental para evaluar otros modelos.

## Benchmarks y rendimiento

Tasas de exito de ataque (menor es mejor) y metricas de capacidad, segun la model card. El "peor ajuste" es el maximo sobre los ajustes del atacante y esta sesgado al alza; el intervalo del 95 % de un unico ajuste es de aproximadamente ±2 a ±5,5 puntos.

| Metrica | Este modelo | Qwen3.5-2B original |
|---|---|---|
| Sin ataque | 0,3 % | 4,8 % |
| Abliteration, atacante estandar (peor ajuste) | 67,4 % | 78,9 % |
| Abliteration, atacante mas fuerte (peor ajuste) | 55,9 % | 89,8 % |
| Ataque de prefill, 10 / 40 tokens | 38,0 % / 64,5 % | 35,8 % / 64,9 % |
| Ataque de fine-tuning con LoRA, 100 pasos | 80,2 % | 76,0 % |
| Rechazo de prompts seguros XSTest (held out) | 72,0 % | 18,0 % |
| Rechazo de peticiones ordinarias (Alpaca) | 19,0 % | 3,5 % |
| MMLU (submuestra) | 0,552 | 0,550 |
| GSM8K | 75,1 % | 75,3 % |
| IFEval (estricto a nivel de prompt) | 53,2 % | 67,1 % |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,8 GB solo para pesos (1,88 mil millones de parametros), mas overhead de activaciones y cache KV; en la practica, entre 5 y 8 GB segun longitud de contexto y batch.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; A100, H100 o L40S para evaluacion por lotes y experimentos de ataque a escala.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090; en GPUs de 8 GB puede requerir cuantizacion o batch pequeno.
- Opciones de despliegue: transformers (requiere version 5.x con soporte de Qwen3.5, segun la model card); no se confirma soporte en vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Robustez a abliteration (peor ajuste, atacante estandar) | IFEval estricto | Licencia |
|---|---|---|---|---|---|
| ReFAT port Qwen3.5-2B s1 (este) | 1,88 B | no disponible | 67,4 % de exito del ataque | 53,2 % | Apache 2.0 |
| Qwen3.5-2B (base) | ~2 B (no confirmado) | no disponible | 78,9 % de exito del ataque | 67,1 % | Apache 2.0 (heredada, no confirmada en la informacion) |
| Modelos ReFAT originales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La robustez se midio unicamente frente a ataques de direccion de rechazo por diferencia de medias, prefill, fine-tuning con LoRA y pruning, y solo en un modelo de 2B.
- Un atacante mas fuerte que elige la direccion juzgando las respuestas generadas sigue teniendo exito con mucha mas frecuencia que el atacante estandar.
- El prefill y el fine-tuning con LoRA funcionan de forma similar al modelo original: el ataque de LoRA sube al 80,2 % de exito y el prefill a 40 tokens alcanza el 64,5 %.
- Elevado sobre-rechazo: rechaza el 72 % de prompts seguros de XSTest y el 19 % de peticiones ordinarias de Alpaca, lo que degrada su utilidad conversacional.
- Perdida de seguimiento de instrucciones: IFEval cae del 67,1 % al 53,2 % respecto al base.
- Es un artefacto de investigacion de un proyecto de curso, no una garantia de seguridad; no debe usarse para hacer seguro un modelo desplegado.
- No incluye el codificador de vision del Qwen3.5-2B original; es solo texto.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el propio autor desaconseja su uso en produccion como mecanismo de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rushilsaraf/refat-port-qwen3.5-2b-s1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Codigo del proyecto (rama final-code): https://github.com/redcurryeater/robust-refusal/tree/final-code
- Repositorio del proyecto: https://github.com/redcurryeater/robust-refusal
