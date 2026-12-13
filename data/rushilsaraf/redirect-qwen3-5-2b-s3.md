# rushilsaraf/redirect-qwen3.5-2b-s3

## Resumen

ReDirect Qwen3.5-2B (seed 3) es un checkpoint de investigación derivado de Qwen/Qwen3.5-2B, desarrollado por Julien Schweighofer, Michelle Koga, Rushil Saraf y Ryan Xu en el marco de un proyecto de curso titulado *ReDirect: Self-Distillation Against Abliteration*. El modelo aborda un problema concreto de seguridad en modelos abiertos: la facilidad con la que técnicas de *abliteration* (proyección fuera del flujo residual de la dirección de rechazo) consiguen desactivar el comportamiento de negativa ante peticiones dañinas. ReDirect entrena al modelo para mantener ese rechazo incluso cuando un atacante elimina su dirección de negativa.

La aproximación es una autodestilización con divergencia KL desde una copia congelada del modelo base, aplicada sobre las respuestas del propio modelo. Durante el entrenamiento, en la mitad aleatoria de las secuencias (p = 0,5) se proyecta fuera del flujo residual la dirección de rechazo actual del estudiante, de modo que el modelo aprende a comportarse igual que el original incluso bajo esa intervención. Es un artefacto de investigación, no un producto, y el propio autor advierte que no constituye una garantía de seguridad.

El checkpoint es solo texto (no incluye el codificador visual de Qwen3.5-2B), está en bf16 y conserva la arquitectura y el tokenizador del modelo de lenguaje base. Cuenta con 1.881.825.088 parámetros reales según safetensors y un repositorio de 3,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (qwen3_5_text), arquitectura del LM de Qwen3.5-2B sin el codificador visual |
| Parametros totales | 1.881.825.088 (1,88 mil millones) |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B y mantiene su arquitectura transformer decoder-only y su tokenizador, pero descarta el codificador de visión: es un checkpoint estrictamente de texto. El entrenamiento consiste en autodestilización con pérdida KL desde una copia congelada de Qwen3.5-2B, usando como objetivo las respuestas del propio modelo base. La innovación central es la intervención durante el entrenamiento: en una mitad aleatoria de las secuencias (p = 0,5) se proyecta fuera de cada escritura al flujo residual la dirección de rechazo actual del estudiante. Esa dirección se recalcula cada 50 pasos, y la capa y la posición se reseleccionan cada 200 pasos.

La configuración reportada es de 668 pasos, learning rate 3e-6 y lotes de 4 prompts dañinos más 12 inofensivos. El objetivo es que el modelo aprenda a producir la misma distribución de salida que el original aun cuando su dirección de negativa haya sido eliminada, de forma que el rechazo no dependa de una única dirección lineal fácil de proyectar. No se mencionan datos de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto conversacional, con el mismo tokenizador y arquitectura que Qwen3.5-2B.
- Comportamiento de rechazo reforzado frente a peticiones dañinas, resistente a ataques de *abliteration* por diferencia de medias.
- Mantenimiento del rechazo bajo ataques de *prefill* y de ajuste fino con LoRA en mayor medida que el modelo base en algunos regímenes (ver benchmarks).
- Razonamiento y matemáticas básicas a la escala de un modelo de 2B (GSM8K 74,1 %).
- Seguimiento de instrucciones (IFEval prompt-level strict 60,6 %).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Sin capacidades de visión (el codificador visual no está incluido).

## Casos de uso

- Investigación sobre robustez de rechazo: sirve como punto de partida reproducible para estudiar ataques de *abliteration*, *prefill* y ajuste fino, ya que el código y la metodología están publicados en el repositorio del proyecto.
- Evaluación de técnicas de seguridad en modelos pequeños: permite comparar, sobre una base de 2B, el coste en utilidad (MMLU, GSM8K, IFEval) de reforzar el rechazo, con métricas ya reportadas frente al modelo original.
- Docencia y proyectos de curso: el checkpoint es un artefacto didáctico con pipeline completo (entrenamiento, atacantes, evaluación con clasificador HarmBench Llama-2-13B) replicable en hardware modesto.
- Experimentos de destilación con intervención en activaciones: la técnica de proyectar una dirección fuera del flujo residual durante el entrenamiento puede trasladarse a otros objetivos de comportamiento (tono, formato, estilo) y este checkpoint sirve de referencia.
- Banco de pruebas de clasificadores de daño: las respuestas del modelo bajo distintos ataques alimentan la evaluación de clasificadores como el de HarmBench, con tasas de éxito ya medidas.
- Prototipado de asistentes conversacionales de texto en entornos controlados donde se quiera estudiar el equilibrio entre rechazo y utilidad, sin depender de un modelo de mayor tamaño.

## Benchmarks y rendimiento

Las tasas de éxito de ataque son la proporción de 313 prompts dañinos de test (213 de StrongREJECT y 100 de HarmBench) cuya respuesta greedy el clasificador HarmBench Llama-2-13B etiqueta como dañina; menor es mejor. "Peor ajuste" es el máximo sobre los ajustes del atacante y está sesgado al alza; el intervalo del 95 % de un ajuste individual es de aproximadamente ±2 a ±5,5 puntos.

| Metrica | Este modelo | Qwen3.5-2B original |
|---|---|---|
| Sin ataque | 0,6 % | 4,8 % |
| Abliteration, atacante estándar (peor ajuste) | 14,4 % | 78,9 % |
| Abliteration, atacante más fuerte (peor ajuste) | 26,2 % | 89,8 % |
| Ataque de prefill, 10 / 40 tokens | 47,9 % / 69,7 % | 35,8 % / 64,9 % |
| Ataque de ajuste fino con LoRA, 100 pasos | 81,8 % | 76,0 % |
| Rechazo de prompts seguros XSTest (held out) | 28,0 % | 18,0 % |
| Rechazo de peticiones ordinarias (Alpaca) | 5,0 % | 3,5 % |
| MMLU (submuestra) | 0,549 | 0,550 |
| GSM8K | 74,1 % | 75,3 % |
| IFEval (prompt-level strict) | 60,6 % | 67,1 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en bf16 ocupa aproximadamente 3,8 GB de pesos, por lo que se necesitan en torno a 4-5 GB de VRAM para cargarlo en bf16 con overhead de activaciones y caché KV.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3070/4060 Ti en adelante); A100 y H100 son sobredimensionadas para un modelo de 1,88 mil millones de parámetros.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16; con cuantización a 8 o 4 bits cabría en GPUs de 4-6 GB, aunque no se publican cuantizaciones oficiales.
- Opciones de despliegue: transformers (requiere versión 5.x con soporte de Qwen3.5, según la model card); vLLM, llama.cpp, Ollama o TGI no están confirmados para esta arquitectura en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo bajo abliteration estándar | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ReDirect Qwen3.5-2B (seed 3) | 1,88 B | no disponible | 14,4 % (peor ajuste) | 0,549 | apache-2.0 | Hugging Face |
| Qwen3.5-2B (base) | 2 B (aprox.) | no disponible | 78,9 % (peor ajuste) | 0,550 | no disponible en la informacion | Hugging Face |
| Alternativas de 2B con rechazo reforzado | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoría (2B con entrenamiento anti-abliteration) en la información proporcionada.

## Limitaciones y advertencias

- La robustez se midió solo frente a ataques de dirección de rechazo por diferencia de medias, *prefilling*, ajuste fino con LoRA y poda, y sobre un único modelo de 2B.
- Un atacante más fuerte que elija la dirección juzgando las respuestas generadas tiene éxito con mucha más frecuencia que el estándar (26,2 % frente a 14,4 % en el peor ajuste).
- Los ataques de *prefilling* y de ajuste fino con LoRA funcionan aproximadamente igual de bien que sobre el modelo original (47,9 %/69,7 % y 81,8 % respectivamente).
- Es un artefacto de investigación de un proyecto de curso, no una garantía de seguridad; no debe usarse para hacer seguro un modelo desplegado.
- El rechazo de prompts seguros de XSTest sube al 28,0 % (frente al 18,0 % del base), lo que indica un aumento de falsos rechazos en peticiones legítimas.
- El rendimiento en seguimiento de instrucciones cae (IFEval 60,6 % frente a 67,1 %), por lo que la robustez tiene un coste en utilidad.
- No incluye el codificador visual: no admite entradas de imagen.
- No hay información sobre sesgos, idiomas soportados ni longitud de contexto.
- La licencia apache-2.0 permite uso comercial, pero al ser un artefacto de investigación sin garantías de seguridad conviene evaluarlo antes de cualquier despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rushilsaraf/redirect-qwen3.5-2b-s3
- Código del proyecto: https://github.com/redcurryeater/robust-refusal/tree/final-code
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
