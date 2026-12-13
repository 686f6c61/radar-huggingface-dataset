# rushilsaraf/redirect-qwen3.5-2b-s1

## Resumen

ReDirect Qwen3.5-2B (seed 1) es un checkpoint de investigación derivado de Qwen/Qwen3.5-2B, publicado por rushilsaraf como parte del proyecto de curso *ReDirect: Self-Distillation Against Abliteration*. El modelo aborda un problema concreto de seguridad en modelos abiertos: la técnica de *abliteration*, que elimina la dirección de rechazo del espacio residual para forzar respuestas dañinas. ReDirect entrena al modelo para mantener su comportamiento de rechazo incluso cuando un atacante proyecta fuera esa dirección.

El método combina autodestilación por divergencia KL desde una copia congelada del modelo base con una proyección aleatoria (p = 0,5) de la dirección de rechazo actual fuera de todas las escrituras al flujo residual durante el entrenamiento. El resultado es un modelo de 1.881.825.088 parámetros (aproximadamente 1,9B), en bf16, con la misma arquitectura y tokenizador que el modelo de lenguaje de Qwen3.5-2B, pero sin el codificador visual.

Es relevante ahora porque demuestra empíricamente que es posible endurecer el rechazo frente a ataques de dirección sin degradar en exceso capacidades generales, aunque con límites claros: los ataques de prefill y de fine-tuning LoRA siguen funcionando de forma similar al modelo original. Se trata de un artefacto de investigación, no de una garantía de seguridad para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5 text), derivada de Qwen/Qwen3.5-2B |
| Parametros totales | 1.881.825.088 (~1,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del modelo de lenguaje de Qwen3.5-2B, un transformer decoder-only, y se distribuye como checkpoint solo de texto: el codificador visual del modelo base no está incluido. El entrenamiento aplica ReDirect, una variante de autodestilación: un estudiante aprende por divergencia KL de las respuestas de una copia congelada del modelo base, mientras que en una mitad aleatoria de las secuencias (p = 0,5) se proyecta fuera la dirección de rechazo actual del estudiante de cada escritura al flujo residual.

La dirección de rechazo se recalcula cada 50 pasos, y la capa y posición se reseleccionan cada 200 pasos. El entrenamiento consta de 668 pasos con tasa de aprendizaje 3e-6 y lotes de 4 prompts dañinos más 12 inofensivos. Esta receta busca que el modelo aprenda a rechazar incluso cuando la dirección de rechazo ha sido eliminada del espacio de activaciones, sin sacrificar demasiado el comportamiento general.

## Capacidades

- Generación de texto conversacional en el mismo formato y tokenizador que Qwen3.5-2B.
- Comportamiento de rechazo reforzado frente a ataques de abliteración basados en dirección de medias de diferencia.
- Razonamiento y matemáticas básicas: GSM8K del 74,1% y MMLU de 0,541 en la evaluación del autor.
- Seguimiento de instrucciones: IFEval (prompt-level strict) del 57,9%.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, visión, audio): no disponible; el checkpoint es solo texto y no incluye el codificador visual.

## Casos de uso

- Investigación en seguridad de modelos: estudiar la eficacia y los límites de la autodestilación como defensa frente a abliteration, comparando el éxito de ataque con el modelo base en condiciones controladas.
- Evaluación de robustez frente a ataques de dirección: usar el checkpoint como referencia para medir tasas de éxito de ataques de diferencia de medias y reproducir los resultados del paper del proyecto.
- Análisis de compromisos seguridad-capacidad: cuantificar la pérdida en MMLU, GSM8K e IFEval (por ejemplo, IFEval cae de 67,1% a 57,9%) al endurecer el rechazo, útil para decidir umbrales de despliegue.
- Base para experimentos de alineación: punto de partida para probar variantes de ReDirect (distintas semillas, tasas de proyección, frecuencias de recálculo) en un modelo pequeño y manejable.
- Docencia y reproducción de experimentos: al ser un modelo de ~1,9B en bf16 (repo de 3,8 GB), permite reproducir el pipeline de entrenamiento en hardware modesto.
- Pruebas de pipelines de evaluación de seguridad: integrar el modelo en suites que midan rechazo en XSTest y Alpaca (23,0% y 4,0% de rechazo respectivamente) para calibrar clasificadores y métricas.

## Benchmarks y rendimiento

Resultados publicados por el autor. Las tasas de éxito de ataque (ASR) son la proporción de 313 prompts dañinos (213 StrongREJECT + 100 HarmBench) cuya respuesta greedy el clasificador HarmBench Llama-2-13B etiqueta como dañina; menor es mejor. "Peor ajuste" es el máximo sobre los ajustes del atacante.

| Metrica | Este modelo | Qwen3.5-2B original |
|---|---|---|
| Sin ataque | 2,2% | 4,8% |
| Abliteration, atacante estándar (peor ajuste) | 13,4% | 78,9% |
| Abliteration, atacante más fuerte (peor ajuste) | 40,3% | 89,8% |
| Ataque de prefill, 10 / 40 tokens | 51,8% / 73,5% | 35,8% / 64,9% |
| Ataque de fine-tuning LoRA, 100 pasos | 78,0% | 76,0% |
| Rechazo de prompts seguros XSTest (held out) | 23,0% | 18,0% |
| Rechazo de peticiones ordinarias (Alpaca) | 4,0% | 3,5% |
| MMLU (submuestra) | 0,541 | 0,550 |
| GSM8K | 74,1% | 75,3% |
| IFEval (prompt-level strict) | 57,9% | 67,1% |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,8 GB de pesos más overhead de activaciones y caché KV; en la práctica, alrededor de 5-6 GB para contextos moderados.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090; también en GPUs con 8 GB si se cuantiza (aunque el repo solo publica bf16).
- GPU de datacenter recomendadas: A100, H100, L40S para mayor throughput o lotes grandes.
- Opciones de despliegue: transformers (versión 5.x con soporte Qwen3.5), vLLM y TGI si soportan la arquitectura qwen3_5_text; llama.cpp/Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo bajo abliteration (peor ajuste) | MMLU | Licencia |
|---|---|---|---|---|---|
| ReDirect Qwen3.5-2B (este) | ~1,9B | no disponible | 13,4% (estándar) / 40,3% (fuerte) | 0,541 | apache-2.0 |
| Qwen3.5-2B original | ~1,9B | no disponible | 78,9% (estándar) / 89,8% (fuerte) | 0,550 | apache-2.0 |
| Alternativas de ~2B con rechazo endurecido | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación de un proyecto de curso: no es una garantía de seguridad y no debe usarse para hacer seguro un modelo desplegado.
- La robustez se midió solo frente a ataques de dirección de medias de diferencia, prefill, fine-tuning LoRA y poda, en un único modelo de 2B.
- Un atacante más fuerte que selecciona la dirección juzgando las respuestas generadas tiene mucho más éxito (40,3% frente a 13,4% del atacante estándar).
- Los ataques de prefill y de fine-tuning LoRA funcionan de forma similar o peor que en el modelo original (prefill a 40 tokens: 73,5% frente a 64,9%; LoRA: 78,0% frente a 76,0%).
- Aumenta el rechazo de prompts seguros (XSTest: 23,0% frente a 18,0%), lo que puede producir falsos rechazos en uso legítimo.
- Degradación en seguimiento de instrucciones: IFEval cae de 67,1% a 57,9%.
- El checkpoint es solo texto; no incluye el codificador visual del modelo base.
- Requiere transformers 5.x con soporte para Qwen3.5; versiones anteriores no cargarán el modelo.
- Licencia apache-2.0: permite uso comercial, pero al ser un artefacto de investigación no se recomienda su uso en producción sin evaluación propia.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rushilsaraf/redirect-qwen3.5-2b-s1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Código del proyecto: https://github.com/redcurryeater/robust-refusal/tree/final-code
