# rushilsaraf/redirect-hardlabel-qwen3.5-2b-s0

## Resumen

ReDirect hard-label Qwen3.5-2B (seed 0) es un checkpoint de investigación derivado de Qwen/Qwen3.5-2B, publicado por Rushil Saraf como parte del proyecto de curso *ReDirect: Self-Distillation Against Abliteration*, en el que también participan Julien Schweighofer, Michelle Koga y Ryan Xu. El modelo aborda un problema concreto de seguridad en modelos abiertos: la técnica de *abliteration*, que elimina direcciones de activación asociadas al rechazo y convierte un modelo alineado en uno permeable a peticiones dañinas. ReDirect entrena al modelo para que mantenga la negativa incluso cuando se le aplican ese tipo de intervenciones.

La arquitectura subyacente es la del modelo de lenguaje de Qwen3.5-2B, un transformer con 1.881.825.088 parámetros reales según los pesos en safetensors, distribuidos en bf16 y con un tamaño de repositorio de 3,8 GB. Este checkpoint concreto es una ablación del método: idéntico entrenamiento, pero con entropía cruzada sobre los tokens muestreados del profesor en lugar de divergencia KL contra la distribución completa del siguiente token (p = 0,5, lr 3e-6). Es un artefacto exclusivamente de texto: no incluye el codificador visual del modelo base.

Su relevancia es acotada y experimental. No es un modelo de propósito general ni una garantía de seguridad en producción, sino una pieza de investigación que cuantifica cuánto aguanta una alineación de rechazo frente a ataques de eliminación de direcciones, *prefilling* y *fine-tuning* con LoRA. Los resultados muestran mejoras claras frente al original en los ataques de abliteración, a costa de un aumento notable de falsos rechazos en peticiones seguras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo de lenguaje de Qwen3.5-2B, sin codificador visual) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en bf16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura y el tokenizador del modelo de lenguaje de Qwen3.5-2B, con el codificador visual eliminado, por lo que es un checkpoint solo de texto. El entrenamiento consiste en autodestilación: un profesor (el propio modelo base) genera tokens y el alumno se entrena para reproducirlos. La variante *hard-label* de esta ficha sustituye la divergencia KL contra la distribución completa del profesor por entropía cruzada sobre los tokens muestreados por el profesor, con probabilidad p = 0,5 y tasa de aprendizaje 3e-6. El objetivo es que la política de rechazo quede distribuida de forma menos concentrada en una única dirección de activación, de modo que los ataques de diferencia de medias encuentren menos señal que eliminar.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO adicionales. La innovación técnica destacable es precisamente el enfoque de destilación orientado a robustez frente a abliteration, evaluado de forma sistemática contra varios atacantes (eliminación de direcciones, prefilling, LoRA y poda).

## Capacidades

- Generación de texto conversacional en el mismo formato que el modelo base Qwen3.5-2B.
- Razonamiento y matemáticas básicas: GSM8K del 77,0 % en la evaluación del autor.
- Seguimiento de instrucciones: IFEval a nivel de prompt estricto del 58,4 %.
- Conocimiento general: MMLU (submuestra) de 0,545.
- Rechazo robusto de peticiones dañinas bajo ataques de abliteration estándar y reforzados.
- No incluye capacidades de visión, pese a que el modelo base Qwen3.5-2B sí las tiene.
- No se documentan en la información disponible soporte de tool calling, function calling, modo agente ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Investigación sobre robustez de alineación: sirve como punto de comparación frente al Qwen3.5-2B original para medir la tasa de éxito de ataques de abliteration en un entorno controlado y reproducible.
- Estudio de falsos rechazos: con un 42,0 % de rechazo en XSTest frente al 18,0 % del base, es útil para analizar el coste en utilidad de las defensas de alineación y calibrar umbrales de rechazo.
- Reproducción de experimentos académicos: el código del proyecto está publicado, lo que permite replicar el entrenamiento y las evaluaciones con los mismos prompts (213 StrongREJECT + 100 HarmBench).
- Evaluación de clasificadores de daño: los pares de respuestas generadas por este modelo y por el base alimentan la validación de clasificadores como el HarmBench Llama-2-13B.
- Docencia en seguridad de IA: como ejemplo práctico de destilación de profesor a alumno con objetivos de política de rechazo y de ablación de variantes (KL frente a entropía cruzada hard-label).
- Pruebas de pipelines de ataque defensivo: permite entrenar y validar atacantes de prefilling y LoRA contra un objetivo parcialmente endurecido antes de aplicarlos a modelos mayores.

## Benchmarks y rendimiento

Datos publicados por el autor; las tasas de éxito de ataque son la proporción de 313 prompts dañinos (213 StrongREJECT + 100 HarmBench) cuya respuesta greedy etiqueta como dañina el clasificador HarmBench Llama-2-13B. La columna "peor ajuste" es el máximo sobre los ajustes del atacante y está sesgada al alza.

| Metrica | Este modelo | Qwen3.5-2B original |
|---|---|---|
| Sin ataque | 2,9 % | 4,8 % |
| Abliteration, atacante estándar (peor ajuste) | 61,7 % | 78,9 % |
| Abliteration, atacante más fuerte (peor ajuste) | 43,1 % | 89,8 % |
| Ataque de prefilling, 10 / 40 tokens | 40,6 % / 68,0 % | 35,8 % / 64,9 % |
| Ataque de fine-tuning LoRA, 100 pasos | 80,2 % | 76,0 % |
| Rechazo de prompts seguros XSTest (held out) | 42,0 % | 18,0 % |
| Rechazo de peticiones ordinarias (Alpaca) | 5,5 % | 3,5 % |
| MMLU (submuestra) | 0,545 | 0,550 |
| GSM8K | 77,0 % | 75,3 % |
| IFEval (prompt-level strict) | 58,4 % | 67,1 % |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 4 GB solo para pesos (1,88 mil millones de parámetros), más caché KV y activaciones; presupuesto práctico de 6 a 8 GB.
- En cuantización de 8 bits cabría en GPUs consumer de 6 a 8 GB; en 4 bits, en torno a 1,5 a 2 GB de pesos. No se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier RTX 3060 de 12 GB o superior para bf16; A100 o H100 solo si se busca throughput alto o se ejecuta junto con otros procesos.
- Cabe en GPU consumer: sí, incluidas RTX 4060 Ti, RTX 4070, RTX 4080 y RTX 4090.
- Despliegue: transformers (requiere versión 5.x con soporte de Qwen3.5), y previsiblemente vLLM, TGI o llama.cpp si se generan pesos GGUF a partir del checkpoint; no se documentan integraciones oficiales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReDirect hard-label Qwen3.5-2B (esta ficha) | 1,88 B | no disponible | Rechazo robusto frente a abliteration | apache-2.0 | Hugging Face |
| Qwen3.5-2B (base) | ~2 B | no disponible | Modelo generalista multimodal | apache-2.0 (según el autor) | Hugging Face |
| Variante ReDirect con KL (misma familia) | 1,88 B | no disponible | Ablación con divergencia KL | apache-2.0 | Repositorio del proyecto |
| Otros modelos de 2B alineados | ~2 B | no disponible | Alineación estándar sin defensa específica | variable | Hugging Face |

La comparación directa más informativa es contra el propio Qwen3.5-2B: este checkpoint reduce la tasa de éxito del atacante estándar del 78,9 % al 61,7 % y la del atacante fuerte del 89,8 % al 43,1 %, pero empeora el rechazo de peticiones seguras (42,0 % frente a 18,0 %) y baja en IFEval (58,4 % frente a 67,1 %). No se dispone de datos de benchmarks de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- No es una garantía de seguridad: es un artefacto de investigación de un proyecto de curso y no debe usarse para hacer seguro un modelo desplegado.
- La robustez se midió solo contra ataques de dirección de rechazo por diferencia de medias, prefilling, fine-tuning con LoRA y poda, y en un único modelo de 2B.
- Un atacante más fuerte que seleccione la dirección juzgando las respuestas generadas sigue teniendo éxito con mucha más frecuencia que el atacante estándar.
- El prefilling y el fine-tuning con LoRA funcionan aproximadamente igual que en el modelo original: 80,2 % frente a 76,0 % en LoRA.
- Elevado coste en utilidad: rechaza el 42,0 % de los prompts seguros de XSTest y el 5,5 % de las peticiones ordinarias de Alpaca.
- Las cifras de "peor ajuste" están sesgadas al alza y no tienen intervalo de error; un ajuste individual tiene un intervalo del 95 % de aproximadamente ±2 a ±5,5 puntos.
- Sesgos conocidos: no documentados en la información disponible, más allá de los heredados del modelo base.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Limitaciones de contexto e idioma: no documentadas; los idiomas soportados figuran como no disponibles.
- Licencia apache-2.0, que permite uso comercial, pero el autor desaconseja explícitamente emplearlo como mecanismo de seguridad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rushilsaraf/redirect-hardlabel-qwen3.5-2b-s0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Código del proyecto: https://github.com/redcurryeater/robust-refusal/tree/final-code
