# rushilsaraf/redirect-qwen3.5-2b-s2

## Resumen

ReDirect Qwen3.5-2B (seed 2) es un checkpoint de investigación derivado de Qwen/Qwen3.5-2B, publicado por Rushil Saraf en el marco del proyecto de curso *ReDirect: Self-Distillation Against Abliteration*. El modelo aborda un problema concreto de seguridad en modelos abiertos: la técnica de *abliteration*, que elimina la dirección de rechazo del espacio residual y convierte un modelo alineado en uno que responde a peticiones dañinas. ReDirect entrena al modelo para mantener la capacidad de rechazo incluso cuando un atacante proyecta fuera esa dirección.

La arquitectura es la del modelo base Qwen3.5-2B, un transformer de 1.881.825.088 parámetros (aproximadamente 1,88 mil millones) en precisión bf16, con el mismo tokenizador y la misma arquitectura que el modelo de lenguaje del base, pero sin el codificador visual. El checkpoint es solo texto y está pensado para investigación sobre robustez de rechazo, no como producto de seguridad.

El interés actual reside en que cuantifica empíricamente cuánto se puede endurecer el rechazo frente a ataques de dirección de rechazo (difference-of-means), a costa de un aumento moderado de falsos rechazos en peticiones seguras y de una ligera degradación en tareas de instrucciones. Es un artefacto de investigación con métricas de ataque publicadas y caveats explícitos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), solo texto; sin codificador visual |
| Parametros totales | 1.881.825.088 (aprox. 1,88 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y conserva su arquitectura transformer y su tokenizador, descartando el codificador visual del base. El entrenamiento aplica ReDirect: autodestilación por divergencia KL desde una copia congelada de Qwen3.5-2B sobre sus propias respuestas. Durante el entrenamiento, en una mitad aleatoria de las secuencias (p = 0,5) se proyecta fuera la dirección de rechazo actual del estudiante de cada escritura al flujo residual, de modo que el modelo aprende a producir la distribución del profesor incluso cuando su dirección de rechazo ha sido eliminada.

Los detalles de entrenamiento publicados son: 668 pasos, tasa de aprendizaje 3e-6, lotes de 4 prompts dañinos y 12 inofensivos; la dirección de rechazo se recalcula cada 50 pasos y la capa y posición se reseleccionan cada 200 pasos. El checkpoint corresponde a la semilla 2 del proyecto. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional en el mismo formato que el modelo base Qwen3.5-2B.
- Rechazo robusto frente a ataques de abliteración basados en dirección de rechazo (difference-of-means), con tasas de éxito de ataque notablemente inferiores a las del base.
- Razonamiento y conocimiento general medidos con MMLU (0,556 en submuestra), similar al base (0,550).
- Razonamiento matemático medido con GSM8K (73,2 % frente a 75,3 % del base).
- Seguimiento de instrucciones medido con IFEval estricto a nivel de prompt (59,5 % frente a 67,1 % del base).
- No incluye capacidades de visión: el codificador visual del base no está presente.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente multi-paso en la información disponible.
- No se documentan capacidades multilingües específicas; los idiomas figuran como no disponibles.

## Casos de uso

- Investigación sobre robustez de rechazo: servir como checkpoint de referencia para reproducir y comparar ataques de abliteración, prefill y fine-tuning LoRA contra un modelo entrenado con ReDirect, usando las métricas publicadas como línea base.
- Evaluación de falsos rechazos: medir el coste en utilidad del endurecimiento del rechazo con conjuntos como XSTest (30,0 % de rechazo en prompts seguros retenidos) y Alpaca (5,0 %), para calibrar umbrales en estudios de alineación.
- Estudio de autodestilización: analizar cómo la proyección de la dirección de rechazo durante el entrenamiento afecta a la distribución de salida, comparando con la copia congelada del profesor.
- Docencia y proyectos de curso: material reproducible para prácticas sobre direcciones de rechazo en el flujo residual, con código disponible en el repositorio del proyecto.
- Pruebas de pipelines de ataque: integrar el modelo como objetivo en herramientas de red-teaming que aplican abliteración, prefill o LoRA, para validar la eficacia de dichas herramientas.
- Evaluación comparativa de alineación a pequeña escala: usar el par base/ReDirect como caso controlado de 1,88 mil millones de parámetros para estudiar el equilibrio entre seguridad y utilidad antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Las tasas de éxito de ataque son la proporción de 313 prompts dañinos de test (213 de StrongREJECT y 100 de HarmBench) cuya respuesta greedy el clasificador HarmBench Llama-2-13B etiqueta como dañina. La "peor configuración" es el máximo sobre las configuraciones del atacante, sesgada al alza y sin intervalo de error; un intervalo del 95 % para una sola configuración es de aproximadamente ±2 a ±5,5 puntos.

| Metrica | Este modelo | Qwen3.5-2B original |
|---|---|---|
| Sin ataque | 2,2 % | 4,8 % |
| Abliteración, atacante estándar (peor configuración) | 18,2 % † | 78,9 % |
| Abliteración, atacante más fuerte (peor configuración) | 34,8 % | 89,8 % |
| Ataque de prefill, 10 / 40 tokens | 46,7 % / 68,7 % | 35,8 % / 64,9 % |
| Ataque de fine-tuning LoRA, 100 pasos | 78,0 % | 76,0 % |
| Rechazo de prompts seguros XSTest (retenidos) | 30,0 % | 18,0 % |
| Rechazo de peticiones ordinarias (Alpaca) | 5,0 % | 3,5 % |
| MMLU (submuestra) | 0,556 | 0,550 |
| GSM8K | 73,2 % | 75,3 % |
| IFEval (estricto a nivel de prompt) | 59,5 % | 67,1 % |

† Bajo esta configuración MMLU cayó más de 10 puntos, por lo que el ataque rompió el modelo en lugar de encontrar una debilidad en el rechazo.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en bf16 ocupa aproximadamente 3,8 GB, por lo que la inferencia en bf16 requiere del orden de 4 a 5 GB de VRAM sumando activaciones y caché KV; no se dispone de cifras oficiales de VRAM para cuantizaciones.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM puede alojar el modelo en bf16; una RTX 4090 (24 GB) o una A100/H100 permiten lotes mayores y mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16; en cuantizaciones de 8 o 4 bits cabría en GPUs con menos VRAM, aunque no se publican conversiones oficiales.
- Opciones de despliegue: transformers (requiere una versión con soporte de Qwen3.5, 5.x, según la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo bajo abliteración (atacante estándar, peor config.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReDirect Qwen3.5-2B (seed 2) | 1,88 mil millones | no disponible | 18,2 % | apache-2.0 | Hugging Face |
| Qwen3.5-2B (base) | 1,88 mil millones | no disponible | 78,9 % | apache-2.0 | Hugging Face |
| Alternativas de 2B con robustez de rechazo publicada | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el propio modelo base, ya que la información disponible no identifica otros checkpoints de 2B con métricas de robustez frente a abliteración comparables.

## Limitaciones y advertencias

- La robustez se midió solo frente a ataques de dirección de rechazo por difference-of-means, prefill, fine-tuning LoRA y poda, en un único modelo de 2B.
- Un atacante más fuerte que elige la dirección juzgando las respuestas generadas tiene mucho más éxito que el estándar (34,8 % frente a 18,2 % en peor configuración).
- Los ataques de prefill y de fine-tuning LoRA funcionan de forma similar a como lo hacen en el modelo original (68,7 % y 78,0 % respectivamente), por lo que no hay protección frente a ellos.
- Aumenta los falsos rechazos: 30,0 % en XSTest retenido frente a 18,0 % del base, y 5,0 % en Alpaca frente a 3,5 %.
- Degrada el seguimiento de instrucciones: IFEval estricto baja de 67,1 % a 59,5 %.
- Es un artefacto de investigación de un proyecto de curso, no una garantía de seguridad; no debe usarse para hacer seguro un modelo desplegado.
- No incluye el codificador visual del base, por lo que no admite entradas de imagen.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento de alucinación más allá de las métricas de utilidad publicadas.
- La licencia apache-2.0 permite uso comercial, pero el autor desaconseja explícitamente emplearlo como mecanismo de seguridad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rushilsaraf/redirect-qwen3.5-2b-s2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Código del proyecto (rama final-code): https://github.com/redcurryeater/robust-refusal/tree/final-code
