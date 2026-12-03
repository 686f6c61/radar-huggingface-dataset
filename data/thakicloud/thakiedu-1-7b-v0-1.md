# ThakiCloud/ThakiEdu-1.7B-v0.1

## Resumen

ThakiEdu-1.7B-v0.1 es un modelo de lenguaje especializado en tareas educativas en coreano, desarrollado por ThakiCloud. Se trata de un ajuste fino por destilación (LoRA) del modelo base Qwen3-1.7B de Alibaba, entrenado a partir de las salidas de un modelo profesor interno de 27B (Qwen3.8-27B). El modelo está diseñado para tres tareas concretas: redacción de ítems de examen, razonamiento sobre rúbricas de puntuación y generación de pistas de tutoría paso a paso sin revelar la respuesta.

La relevancia del modelo radica en su enfoque de destilación verificada: cada respuesta de entrenamiento fue generada por el profesor y solo se conservó si superaba una verificación determinista. Con 1.720 millones de parámetros, el modelo es ligero y desplegable en hardware modesto, lo que lo hace atractivo para entornos educativos con recursos limitados. Se publica como research preview, con advertencias explícitas sobre sus limitaciones.

La arquitectura subyacente es la de Qwen3-1.7B, un transformer denso con soporte de modo thinking (desactivado durante el entrenamiento y la evaluación de este modelo). El contexto máximo de entrenamiento fue de 4.096 tokens. El modelo se distribuye tanto con pesos fusionados en la raíz del repositorio como en formato adaptador PEFT en el directorio `lora/`, bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el repositorio no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Coreano (ko); la sección de resumen de razonamiento tiende a producirse en inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados) y adaptador PEFT/LoRA en `lora/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B (revisión `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`), un transformer denso de 1.720 millones de parámetros. El ajuste se realizó mediante LoRA con r=16, α=32, dropout 0.05, aplicado a todos los módulos lineales, con learning rate 2e-4, scheduler coseno, 30 pasos de warmup, 600 pasos totales, batch efectivo de 16 y longitud máxima de 4.096 tokens.

El entrenamiento empleó 3.275 filas: 1.043 de evaluación (assessment), 1.036 de tutoría, 1.023 de examen y 173 de formato. Todas las respuestas fueron generadas por un modelo profesor interno Qwen3.8-27B (Apache-2.0) y se conservaron únicamente si pasaban una verificación determinista, lo que constituye un proceso de destilación filtrada. Algunos prompts de tutoría y examen usan pasajes del dataset AI Hub (국어 교과 지문형 문제, referencia 71857), pero no se redistribuye ningún dato original de AI Hub. El entrenamiento y la evaluación se realizaron con el modo thinking desactivado (`enable_thinking=False`), y el modelo aprende un formato de salida con secciones `[풀이 요약]` (resumen de razonamiento) y `[최종 답변]` (respuesta final).

## Capacidades

- Generación de ítems de examen en coreano, con formato estructurado aprendido durante el entrenamiento.
- Razonamiento sobre rúbricas de puntuación: produce puntuaciones que coinciden con rúbricas sintéticas (no con evaluadores humanos).
- Tutoría paso a paso: genera pistas graduales sin revelar la respuesta directa, aunque requiere un guardián del lado del servidor para evitar fugas.
- Generación de texto conversacional en coreano con formato de chat (chat template de Qwen3).
- Soporte de adaptador PEFT para aplicar sobre el modelo base.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.
- Capacidad multilingüe limitada: el coreano es el idioma principal; el resumen de razonamiento se produce mayoritariamente en inglés.

## Casos de uso

- Generación de ítems de examen: el modelo puede producir preguntas de opción múltiple y de desarrollo a partir de pasajes, gracias a su entrenamiento específico en la tarea `exam` (1.023 filas) y a su formato de salida estructurado. Adecuado para borradores que un docente revisa después.
- Asistencia a la corrección con rúbricas: puede proponer puntuaciones preliminares sobre rúbricas sintéticas, útil como segunda opinión en flujos donde un humano valida. No debe usarse como calificador automático sin supervisión.
- Tutoría con pistas graduales: integrado en un chatbot educativo, puede ofrecer pistas de una sola etapa sin desvelar la solución, siempre que se añada un guardián del lado del servidor que detecte y enmascare la respuesta.
- Práctica de lectura comprensiva: con pasajes de textos coreanos, puede generar preguntas de comprensión y explicaciones paso a paso, aprovechando su entrenamiento con pasajes de tipo `reading_hint` y `reading_mcq`.
- Despliegue en entornos con recursos limitados: con 1.720 millones de parámetros y pesos en bfloat16 (aproximadamente 3,5 GB de repositorio), cabe en GPUs de consumo y en servidores modestos, lo que facilita su uso en centros educativos o proyectos de investigación con presupuesto ajustado.
- Investigación en destilación: sirve como caso de estudio reproducible de destilación filtrada desde un profesor de 27B a un estudiante de 1.7B, con manifiesto de integridad (`release_manifest.json`) y métricas por semilla.
- Prototipado de asistentes educativos en coreano: al ser un research preview con licencia Apache-2.0, permite experimentar en pipelines de generación de texto con `transformers` y text-generation-inference sin restricciones comerciales de licencia.

## Benchmarks y rendimiento

Los datos provienen de un conjunto verificador sintético interno de 360 ítems (held-out de destilación, decodificación greedy), no de un benchmark sellado.

| Modelo | Pass held-out | Nota |
|---|---|---|
| Qwen3-1.7B base | 163/360 = 0.453 | mismos prompts y verificadores |
| ThakiEdu-1.7B, checkpoint publicado (seed 28) | 294/360 = 0.817 (rerun 296/360 = 0.822) | remedido sobre los pesos fusionados publicados |
| ThakiEdu-1.7B, media de 3 semillas | 0.830 (semillas 28/29/30 = 0.817/0.881/0.792) | cada semilla remedida sobre sus pesos fusionados |
| Profesor 27B (autoalojado, sin thinking) | 289/360 = 0.803 | línea de referencia, no cota superior |

Desglose por tarea (seed 28, fusionado): assessment 141/190, exam 189/195, tutor 170/194; base 74/190, 111/195, 18/194. El profesor de 27B puntúa por debajo del estudiante porque este fue entrenado en el formato de salida que exigen los verificadores; el autor no afirma que supere al profesor. La evaluación repetida de los mismos pesos varía en ±2 ítems.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB según longitud de contexto y batch.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16 (RTX 3070/4060 Ti o superiores); A100/H100 no son necesarias pero ofrecen mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090). Con cuantización a 8 bits o 4 bits cabría en GPUs de 4-6 GB, aunque el repositorio no publica pesos cuantizados.
- Opciones de despliegue: `transformers` (documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. El autor menciona que un guardián del lado del servidor multiplica los tokens por 4,5-5,3 y la latencia por 1,56-1,75, pero no da cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (verificador interno) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThakiEdu-1.7B-v0.1 | 1.720 M | 4.096 | 0.817 (seed 28) | Apache-2.0 | Hugging Face, pesos fusionados y adaptador |
| Qwen3-1.7B (base) | 1.720 M | 4.096 en este ajuste (el base soporta más) | 0.453 | Apache-2.0 | Hugging Face |
| Profesor Qwen3.8-27B (interno) | 27.000 M (aproximado) | no disponible | 0.803 | Apache-2.0 | no disponible públicamente (autoalojado) |

No se dispone de comparación con otros modelos educativos coreanos en la información proporcionada. La comparación con el profesor de 27B no es concluyente porque el estudiante fue entrenado en el formato que exigen los verificadores.

## Limitaciones y advertencias

- No es un calificador validado: el acuerdo con puntuaciones humanas (QWK) fue de 0,21-0,34 en los estudios del autor (el profesor alcanzó 0,339; el estudiante de 1.7B, 0,21-0,27), frente a 0,638 entre humanos. Coincidir con rúbricas sintéticas no equivale a corregir redacciones reales.
- Fuga de respuestas en tutoría: sin guardián, el modelo enuncia la respuesta directamente en aproximadamente el 11,8 % de los casos. Un guardián del lado del servidor lo reduce al 0,2 % a costa de un 5,6 % de fallback, 4,5-5,3 veces más tokens y 1,56-1,75 veces más latencia. El guardián no forma parte del repositorio.
- La sección `[풀이 요약]` (resumen de razonamiento) es mayoritariamente en inglés: 2.769 de las 3.102 filas de entrenamiento (89 %) tienen un resumen con letras predominantemente inglesas. Todas las `[최종 답변]` (respuesta final) son mayoritariamente en coreano. Si el alumnado ve la salida, conviene mostrar solo la respuesta final o eliminar el resumen.
- Evaluación sintética: los ítems son sintéticos más algunos pasajes de libros de texto coreanos; no se midió el rendimiento sobre distribuciones reales de aula.
- Varianza entre semillas elevada (0,79-0,88): no deben compararse ejecuciones individuales.
- Diferencia entre adaptador y pesos fusionados: son los mismos pesos, pero la fusión en bfloat16 puede producir salidas ligeramente distintas de la inferencia adaptador-sobre-base.
- Restricciones de datos: no se redistribuye ningún dato original o reprocesado de AI Hub; solo se publican pesos y métricas agregadas, conforme a la política de uso de AI Hub.
- Licencia Apache-2.0: permite uso comercial, pero el estado de research preview y las limitaciones anteriores desaconsejan producción sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/ThakiEdu-1.7B-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Tarjeta en coreano: https://huggingface.co/ThakiCloud/ThakiEdu-1.7B-v0.1/blob/main/MODEL_CARD.ko.md
- Adaptador LoRA: https://huggingface.co/ThakiCloud/ThakiEdu-1.7B-v0.1/tree/main/lora
- Manifiesto de integridad: https://huggingface.co/ThakiCloud/ThakiEdu-1.7B-v0.1/blob/main/release_manifest.json
- Dataset AI Hub (국어 교과 지문형 문제, 71857): no disponible como enlace directo en la información proporcionada.
