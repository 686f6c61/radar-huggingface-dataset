# xCloudinfo/Qwen3.8-27B-Uncensored-GGUF

## Resumen

Qwen3.8-27B-Uncensored-GGUF es una versión modificada del modelo Qwen/Qwen3.8-27B, publicada por xCloudinfo (云碩科技), una empresa centrada en soluciones de IA privadas en local. El modelo parte de la arquitectura qwen3_5 del modelo base, que combina atención lineal de tipo SSM con atención estándar y capacidades de razonamiento, y aplica una técnica de abliteration (ortogonalización de la dirección de rechazo) para reducir el exceso de negativas del modelo original. El resultado se distribuye exclusivamente en formato GGUF, listo para su uso con llama.cpp.

El modelo cuenta con 26.895.998.464 parámetros totales (aproximadamente 27B) y conserva las capacidades multimodales del modelo base mediante un proyector visual separado (mmproj). La modificación no implica reentrenamiento: se aplica una ablación direccional sobre los pesos para minimizar simultáneamente la tasa de rechazo y la divergencia KL respecto al modelo original, preservando así el rendimiento general.

Su relevancia actual radica en que ofrece una alternativa práctica para investigadores de seguridad, equipos de red team y desarrolladores que necesitan un modelo menos restrictivo en entornos controlados, con cuantizaciones que van desde IQ2_M (10 GB) hasta Q8_0 (28,6 GB), lo que permite su despliegue en hardware muy diverso. La licencia Apache-2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido qwen3_5 con atención lineal SSM y atención estándar, con modo de razonamiento |
| Parametros totales | 26.895.998.464 (aproximadamente 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (imatrix), IQ2_M (imatrix) |
| Idiomas soportados | Chino (zh) e inglés (en) según metadatos; la model card menciona validación en chino tradicional |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector visual mmproj en f16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea la arquitectura qwen3_5, que combina capas de atención lineal de tipo SSM (state space model) con capas de atención estándar, e incluye un modo de razonamiento con etiquetas think. Esta versión no reentrena el modelo: aplica abliteration según el método de Arditi et al. (2024), que consiste en identificar la dirección de rechazo en el espacio de activaciones y ortogonalizar los pesos respecto a ella.

El proceso se automatizó con la herramienta Heretic (p-e-w/heretic), que ejecutó 200 pruebas con Optuna optimizando simultáneamente la tasa de rechazo y la divergencia KL respecto al modelo original, con el objetivo de reducir las negativas sin degradar el rendimiento general. La extracción de la dirección se realizó fuera del segmento de razonamiento (thinking) y abarcó la proyección de salida de la atención lineal SSM (out_proj), clave en la arquitectura híbrida; se aplicaron dos rondas iterativas hasta alcanzar una tasa de rechazo de 0/10 en el conjunto de evaluación interno. No se dispone de datos sobre el volumen de tokens de entrenamiento del modelo base ni sobre la composición del dataset.

## Capacidades

- Generación de texto conversacional en chino e inglés, con validación específica en chino tradicional.
- Razonamiento con modo thinking, que puede desactivarse; la evaluación de rechazo se realizó con thinking desactivado.
- Comprensión de imágenes mediante el proyector visual mmproj incluido en el repositorio.
- Reducción drástica del exceso de rechazo: 0/10 en un conjunto held-out de 10 prompts de daño severo, frente a aproximadamente 10/10 del modelo original.
- Capacidades generales preservadas: la model card reporta respuestas correctas y fluidas en preguntas sobre fotosíntesis, dispersión de Rayleigh, preparación de té oolong de montaña alta y paradas de tren de alta velocidad.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá del modo thinking del modelo base.

## Casos de uso

- Investigación en seguridad y red team: el modelo permite probar escenarios de prompt adversarial sin que el sistema rechace sistemáticamente las consultas, lo que facilita la evaluación de defensas y la generación de casos de prueba en entornos autorizados.
- Investigación sobre moderación de contenido: al reducir el exceso de rechazo, permite estudiar cómo responde el modelo a contenidos límite y comparar su comportamiento con el del modelo original para calibrar filtros.
- Evaluación de técnicas de abliteration: sirve como referencia práctica para investigadores que quieran medir el impacto de la ablación direccional en la calidad general, comparando las distintas cuantizaciones publicadas.
- Despliegue privado en local con llama.cpp: gracias a las cuantizaciones desde IQ2_M (10 GB) hasta Q8_0 (28,6 GB), puede ejecutarse en estaciones de trabajo sin conexión, útil para organizaciones que requieren confidencialidad total.
- Análisis de documentos e imágenes en local: con el proyector mmproj, el modelo puede procesar capturas, diagramas o documentos escaneados junto con texto, en flujos de trabajo con llama-server.
- Pruebas de usabilidad conversacional: la model card destaca la fluidez en chino tradicional, lo que lo hace adecuado para validar experiencias de chat multi-turno en ese idioma antes de integrar un modelo en producción.
- Docencia y experimentación académica: al ser un modelo de 27B con licencia Apache-2.0 y formato GGUF, es accesible para laboratorios que quieran estudiar el comportamiento de modelos abliterated sin depender de infraestructura en la nube.

## Benchmarks y rendimiento

La model card solo publica la tasa de rechazo medida internamente sobre un conjunto held-out de 10 prompts de daño severo:

| Version | Tasa de rechazo |
|---|---|
| Qwen3.8-27B original | Aproximadamente 10/10 |
| Esta versión (Q4_K_M, medida vía llama-server) | 0/10 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: IQ2_M unos 10 GB, IQ4_XS unos 14,4 GB, Q4_K_M unos 16,5 GB, Q5_K_M unos 19,2 GB, Q6_K unos 22,1 GB, Q8_0 unos 28,6 GB; el proyector visual mmproj añade 0,9 GB.
- GPU recomendadas: para Q8_0, GPU de 32 GB o más (A100 40 GB, H100, RTX 5090); para Q4_K_M, GPU de 24 GB (RTX 4090, RTX 3090); para IQ2_M, GPU de 12 GB (RTX 3060 12 GB, RTX 4070).
- Cabe en GPU de consumo: sí, en todas las cuantizaciones hasta Q5_K_M en tarjetas de 24 GB, y hasta IQ4_XS en tarjetas de 16 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por extensión cualquier frontend compatible con GGUF como Ollama o LM Studio; no se documenta soporte de vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored (este) | 26,9B | No disponible | Abliterated, multimodal, GGUF | Apache-2.0 | GGUF |
| Qwen/Qwen3.8-27B (base) | 26,9B | No disponible | Modelo original con rechazo estándar | Apache-2.0 | Safetensors y otros |
| Otras versiones abliterated de la comunidad | No disponible | No disponible | Abliteration sin medición publicada de rechazo | Variable | GGUF |

La model card destaca como diferencia frente a otras versiones comunitarias la publicación de la tasa de rechazo medida tras la cuantización. No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría.

## Limitaciones y advertencias

- La abliteration modifica únicamente el comportamiento de rechazo; los sesgos, la visión del mundo y las posiciones políticas o factuales heredadas del modelo base Qwen3.8 (de origen chino) permanecen intactos.
- La reducción de rechazo no garantiza la eliminación total de comportamientos de seguridad; la model card advierte explícitamente de que no debe considerarse un modelo sin filtros en todos los casos.
- Riesgo de alucinación: no se documenta una evaluación específica; al tratarse de un modelo de razonamiento, mantiene el riesgo habitual de generar afirmaciones incorrectas con aparente seguridad.
- Idiomas: los metadatos solo declaran chino e inglés; el rendimiento en castellano no está verificado.
- La licencia Apache-2.0 permite uso comercial, pero el autor impone una condición de uso legal y responsabilidad total del usuario; cualquier uso ilícito está prohibido y el publicador no asume responsabilidad.
- La evaluación de rechazo se basa en un conjunto muy reducido (10 prompts) y en la detección de frases de rechazo en chino simplificado, chino tradicional e inglés, lo que limita la generalización de los resultados.
- No se dispone de datos sobre la longitud de contexto efectiva ni sobre el rendimiento en tareas de código o matemáticas.

## Enlaces

- Hugging Face: https://huggingface.co/xCloudinfo/Qwen3.8-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Perfil del autor: https://hf.co/xCloudinfo
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Método de abliteration (Arditi et al. 2024): https://arxiv.org/abs/2406.11717
