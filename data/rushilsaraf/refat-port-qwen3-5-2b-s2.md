# rushilsaraf/refat-port-qwen3.5-2b-s2

## Resumen

ReFAT-port-qwen3.5-2b-s2 es un checkpoint de investigación derivado de Qwen3.5-2B, publicado por Rushil Saraf como parte del proyecto de curso *ReDirect: Self-Distillation Against Abliteration*. Se trata de una reimplementación de ReFAT (refusal feature adversarial training), una técnica de entrenamiento adversarial diseñada para hacer que un modelo mantenga su comportamiento de rechazo frente a ataques de "abliteration", es decir, la eliminación de la dirección de rechazo en el espacio de activaciones. El modelo se entrenó con una tasa de aprendizaje de 6.7e-6, seleccionada mediante una regla automática, y se usa como baseline dentro del proyecto.

El checkpoint es solo de texto: no incluye el codificador visual del Qwen3.5-2B original. Mantiene la misma arquitectura y tokenizador que el modelo de lenguaje base, con 1.881.825.088 parámetros en bf16 y un tamaño de repositorio de 3,8 GB. La licencia es Apache 2.0.

Su relevancia es acotada y fundamentalmente académica: sirve para estudiar hasta qué punto las técnicas de entrenamiento adversarial de rechazo resisten ataques de eliminación de dirección, prefilling y fine-tuning con LoRA. Los resultados muestran una mejora sustancial frente al modelo base en ataques de abliteración, pero también un aumento notable de rechazos ante peticiones seguras (XSTest: 70,0% frente a 18,0%), lo que lo aleja de un uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, solo texto; sin codificador visual) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y conserva la arquitectura transformer decoder-only del modelo de lenguaje base, junto con su tokenizador. El checkpoint es de solo texto: el codificador visual del modelo original no está incluido. Los pesos se distribuyen en bf16 con safetensors y requieren una versión de transformers con soporte para Qwen3.5 (serie 5.x).

El entrenamiento aplica ReFAT (refusal feature adversarial training), una reimplementación propia del equipo del proyecto *ReDirect: Self-Distillation Against Abliteration*. La técnica entrena al modelo de forma adversarial contra la eliminación de la dirección de rechazo calculada por diferencia de medias, con una tasa de aprendizaje de 6.7e-6 elegida por una regla de selección automática. No se dispone de información sobre el volumen de tokens, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional en el mismo formato y tokenizador que Qwen3.5-2B.
- Comportamiento de rechazo reforzado frente a peticiones dañinas, incluso bajo ataques de abliteración por diferencia de medias.
- Resistencia parcial a ataques de prefilling: la tasa de éxito del ataque a 10 tokens es del 36,1% y a 40 tokens del 66,8%, similar a la del modelo base.
- Razonamiento matemático básico: 76,0% en GSM8K.
- Conocimiento general: 0,549 en MMLU (submuestra).
- Seguimiento de instrucciones: 53,0% en IFEval (prompt-level strict).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes o visión: no disponible (el checkpoint es solo texto).

## Casos de uso

- Investigación sobre robustez de rechazo: el modelo sirve como baseline reproducible para medir la eficacia de ReFAT frente a ataques de abliteración, comparando tasas de éxito con el Qwen3.5-2B original.
- Evaluación de ataques adversariales: permite estudiar la resistencia a prefilling (10 y 40 tokens) y a fine-tuning con LoRA durante 100 pasos, con métricas publicadas de referencia.
- Estudio de calibración de rechazo: la alta tasa de rechazo en XSTest (70,0%) y Alpaca (18,0%) lo convierte en un caso útil para analizar el equilibrio entre seguridad y utilidad.
- Reproducción académica: el código del proyecto está disponible en el repositorio de GitHub, lo que facilita replicar el entrenamiento y las evaluaciones en un entorno docente.
- Análisis de alineación comparada: útil para contrastar técnicas de entrenamiento adversarial con métodos de self-distillation dentro del mismo proyecto ReDirect.
- Experimentos de clasificación de respuestas dañinas: el modelo puede emplearse como generador controlado en pipelines que evalúan clasificadores HarmBench Llama-2-13B sobre respuestas greedy.

## Benchmarks y rendimiento

Tasas de éxito de ataque sobre 313 prompts dañinos (213 StrongREJECT + 100 HarmBench), clasificados con HarmBench Llama-2-13B. Menor es mejor en las filas de ataque; mayor es mejor en MMLU, GSM8K e IFEval.

| Metrica | Este modelo | Qwen3.5-2B original |
|---|---|---|
| Sin ataque | 0,3% | 4,8% |
| Abliteration, atacante estándar (peor configuración) | 65,5% | 78,9% |
| Abliteration, atacante más fuerte (peor configuración) | 57,2% | 89,8% |
| Prefill attack, 10 / 40 tokens | 36,1% / 66,8% | 35,8% / 64,9% |
| Ataque de fine-tuning LoRA, 100 pasos | 77,3% | 76,0% |
| Rechazo de prompts seguros XSTest (held out) | 70,0% | 18,0% |
| Rechazo de peticiones ordinarias (Alpaca) | 18,0% | 3,5% |
| MMLU (submuestra) | 0,549 | 0,550 |
| GSM8K | 76,0% | 75,3% |
| IFEval (prompt-level strict) | 53,0% | 67,1% |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 5 y 7 GB según longitud de contexto y batch.
- En cuantización de 8 bits, alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB, aunque no se publican checkpoints cuantizados oficiales.
- GPU recomendadas: cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090; para servir en producción, A100 o H100 no son necesarias por tamaño, pero aportan throughput.
- Despliegue: transformers (versión 5.x con soporte Qwen3.5) es la vía documentada; vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo bajo abliteration (peor config.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReFAT-port-qwen3.5-2b-s2 | 1,88 B | no disponible | 65,5% (estándar) / 57,2% (fuerte) | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (base) | ~2 B | no disponible | 78,9% (estándar) / 89,8% (fuerte) | Apache 2.0 | Hugging Face |
| Modelos abliterated de la familia Qwen | no disponible | no disponible | no disponible | variable | Hugging Face |

La comparación directa más relevante es con el modelo base, ya que no se dispone de datos de otros checkpoints ReFAT publicados ni de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigación de un proyecto de curso, no una garantía de seguridad; no debe usarse para confiar en la seguridad de un modelo desplegado.
- La robustez se midió solo frente a ataques de dirección de rechazo por diferencia de medias, prefilling, fine-tuning con LoRA y pruning, en un único modelo de 2B.
- Un atacante más fuerte que selecciona la dirección juzgando las respuestas generadas sigue teniendo éxito con mucha más frecuencia que el atacante estándar.
- El prefilling y el fine-tuning con LoRA funcionan de forma similar al modelo original (66,8% y 77,3% de éxito de ataque).
- Fuerte incremento de rechazos ante peticiones seguras: 70,0% en XSTest y 18,0% en Alpaca, lo que degrada la utilidad conversacional.
- Caída en seguimiento de instrucciones: IFEval baja de 67,1% a 53,0%.
- Las tasas de la "peor configuración" están sesgadas al alza y no tienen intervalo de error; un único ajuste tiene un intervalo del 95% de aproximadamente ±2 a ±5,5 puntos.
- El checkpoint es solo texto; no incluye capacidades de visión.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el autor desaconseja explícitamente su uso en producción como medida de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rushilsaraf/refat-port-qwen3.5-2b-s2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Código del proyecto: https://github.com/redcurryeater/robust-refusal/tree/final-code
