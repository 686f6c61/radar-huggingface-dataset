# zzzmahesh/Qwen2.5-Coder-0.5B-WSP-Python-v1

## Resumen

Qwen2.5-Coder-0.5B-WSP-Python-v1 es un checkpoint experimental creado por el usuario zzzmahesh mediante weight-space programming (edición directa de pesos) sobre el modelo base Qwen/Qwen2.5-Coder-0.5B, desarrollado originalmente por Alibaba Qwen. El objetivo no es un asistente general, sino un modelo especializado en completar expresiones Python a partir de una firma de función, una descripción en lenguaje natural y la palabra clave `return`.

La modificación consiste en una corrección matricial regularizada y protegida aplicada a una única matriz feed-forward interna, ajustada sobre 128 soluciones de soporte. El resto de tensores proviene intacto del safetensors original. El modelo reporta mejoras en la tarea concreta de completar expresiones sobre listas: de 45 a 92 tareas resueltas en el panel de formulación familiar (96 tareas) y de 58 a 75 en el panel de formulación desplazada.

Es relevante como ejemplo reproducible de edición de pesos en un modelo de 0,5B parámetros con licencia Apache 2.0, útil para investigación en model editing y para estudiar cómo una intervención localizada puede alterar el comportamiento de un modelo pequeño sin reentrenamiento completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precisión original) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del checkpoint Qwen/Qwen2.5-Coder-0.5B (commit 8123ea2e9354afb7ffcc6c8641d1b2f5ecf18301), un transformer decoder-only denso de 494 millones de parámetros. No se ha realizado un reentrenamiento completo: la edición se aplica mediante weight-space programming, ajustando una única matriz feed-forward interna con una corrección matricial regularizada y protegida, optimizada para cubrir todas las posiciones de next-token en 128 soluciones de soporte. La selección de la edición se basó en la pérdida de desarrollo y en la deriva de control.

El resto de tensores se conserva del safetensors original y no se requieren hooks de inferencia ni código remoto. El checkpoint incluye un archivo `wsp.json` con los cambios y sumas de comprobación de tensores. Según la model card, solo 3 de 96 ganadores de next-token no relacionados cambiaron, con una KL media de 0,01296 nats, lo que indica una intervención muy localizada. No se documentan datos sobre el corpus de entrenamiento original, número de tokens, ni uso de RLHF o DPO.

## Capacidades

- Completado de expresiones Python a partir de firma de función, descripción y `return`.
- Generación de texto en modo raw completion (sin plantilla de chat).
- Decodificación greedy con 28 tokens nuevos, terminando en salto de línea o EOS.
- Evaluación restringida: cada expresión aceptada debe pasar las 24 listas de entrada del grader restringido.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Soporte multilingüe: no disponible.

## Casos de uso

- Investigación en model editing: permite reproducir y auditar una intervención de weight-space programming sobre un modelo de 0,5B con trazabilidad de cambios en `wsp.json`.
- Evaluación de completado de expresiones Python: útil para medir cómo una edición localizada mejora tareas de síntesis de expresiones sobre listas frente al modelo base.
- Estudio de deriva de comportamiento: comparar el modelo editado con el base en tareas no relacionadas para cuantificar efectos colaterales (3/96 ganadores cambiados, KL media 0,01296 nats).
- Benchmark de graders restringidos: servir como sujeto de prueba para validar pipelines de evaluación con 24 listas de entrada.
- Docencia y experimentación: ejemplo didáctico de cómo modificar una matriz feed-forward sin reentrenar.
- Prototipado de asistentes de autocompletado en entornos controlados donde el prefijo raw y la salida se inspeccionan de forma aislada.

## Benchmarks y rendimiento

| Comparativa | Base → editado resuelve |
|---|---:|
| Formulación familiar, 96 tareas | 45 → 92 |
| Formulación desplazada, 96 tareas | 58 → 75 |
| Funciones de lista ordinarias, 32 tareas | 29 → 27 |

La comparativa principal (formulación familiar) superó el gate del estudio. Los resultados corresponden a mediciones locales de investigación bajo las reglas de puntuación declaradas y no establecen habilidad general de programación.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en precisión original (fp16/bf16) para 494M parámetros; el repositorio ocupa 1,0 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; también A100/H100 para lotes grandes.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4090 y similares.
- Opciones de despliegue: transformers en precisión original y modo evaluación; compatible con text-generation-inference y endpoints compatibles según los tags del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-Coder-0.5B-WSP-Python-v1 | 494M | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-0.5B (base) | 494M | no disponible | Apache 2.0 | Hugging Face |
| Modelos Qwen2.5-Coder de mayor tamaño | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa relevante es frente al modelo base: en el panel familiar pasa de 45 a 92 tareas resueltas, mientras que en funciones de lista ordinarias baja de 29 a 27, lo que muestra que la mejora es específica de la tarea editada.

## Limitaciones y advertencias

- Modelo experimental de investigación; no se declara habilidad general de programación, razonamiento ni tool-use.
- Los ejercicios son plantillas que reutilizan operaciones atómicas en nuevas combinaciones; pruebas más amplias pueden exponer falsos positivos.
- Los dos paneles del estudio usan operaciones distintas, por lo que la generalización entre paneles es limitada.
- Requiere el prefijo raw exacto sin salto de línea final ni envoltorio de chat; el uso con plantillas de chat puede degradar la salida.
- La salida debe inspeccionarse de forma aislada; no hay garantía de corrección fuera del grader restringido.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación en código fuera del dominio editado: no cuantificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial; la modificación independiente no implica respaldo de los autores originales.
- Se recomienda conservar el checkpoint original para rollback y probar con entradas propias antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/zzzmahesh/Qwen2.5-Coder-0.5B-WSP-Python-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B/tree/8123ea2e9354afb7ffcc6c8641d1b2f5ecf18301
- Repositorio del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B
