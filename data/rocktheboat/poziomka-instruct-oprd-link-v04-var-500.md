# RockTheBoat/poziomka-instruct-OPRD-Link-v04-var-500

## Resumen

Poziomka Instruct OPRD-Link v0.4 (variante 500) es un checkpoint experimental derivado de `cpral/poziomka_instruct_eksperiment_bieg15_5214`, publicado por el usuario RockTheBoat en Hugging Face. Se trata de un modelo de lenguaje de arquitectura MoE (Mixture of Experts) denominada `bailing_moe` en los metadatos, con un total de 4.119.797.632 parámetros según los pesos almacenados en el Hub, orientado al idioma polaco (`pl`) y entrenado mediante una técnica propia de destilación de conocimiento llamada OPRD-Link.

El modelo representa un experimento de refinamiento por política en línea (on-policy) sobre pesos ya existentes: cada actualización combina 64 respuestas generadas por el propio modelo con 8 conversaciones supervisadas de replay. Es relevante como caso de estudio metodológico más que como modelo listo para producción, ya que su rendimiento medido en la evaluación Łodyga (promedio de 2,21 sobre una escala no especificada) está por debajo del modelo base Run15 (2,25) y sin mejoras claras frente a la variante D24 Var-50 (2,36).

El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, ocupa 8,2 GB en el repositorio y requiere `trust_remote_code` para cargarse, lo que supone un riesgo adicional en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), tipo `bailing_moe` con código personalizado (`custom_code`) |
| Parametros totales | 4.119.797.632 (metadatos completos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (`pl`) |
| Licencia | no disponible |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `bailing_moe`, una implementación MoE con código de modelo personalizado que debe revisarse antes de habilitar `trust_remote_code`. Los pesos corresponden a la variante "Standalone D25" de la ronda de entrenamiento Run15, es decir, un checkpoint intermedio tras 500 actualizaciones (step 500) sobre el modelo base `cpral/poziomka_instruct_eksperiment_bieg15_5214`.

El procedimiento de entrenamiento descrito en la model card combina, en cada update, 64 respuestas generadas en política con 8 conversaciones de replay supervisado. Los objetivos de norma de gradiente por bloque se reparten al 50% entre coincidencia con la desviación estándar "White Conditional" y el replay supervisado. PowerOPD quedó desactivado y los routers permanecieron congelados durante el proceso, lo que implica que la estructura de expertos no se reasignó. La tasa de aprendizaje alcanzó 1e-5 tras cinco pasos de calentamiento.

En cuanto a resultados de entrenamiento, la evaluación Łodyga (tres mediciones) promedia 2,21 con un rango de 2,09 a 2,29; las puntuaciones por turno son 2,48 y 1,95. El modelo base Run15 obtuvo 2,25, y la variante D24 Var-50 alcanzó 2,36 con una tasa de aprendizaje de 5e-6, por lo que la comparación directa con esta variante no aísla el efecto de la duración del entrenamiento. La pérdida NLL con prefijo fijo en el paso 500 fue de 0,71262.

## Capacidades

- Generación de texto en polaco como único idioma declarado.
- Modelo instructivo (hereda la naturaleza instruct del modelo base), aunque no se detallan formatos de prompt ni plantillas de chat en la información disponible.
- Destilación on-policy para alineamiento con respuestas supervisadas de replay.
- Capacidades de razonamiento, código, matemáticas o conversación multi-turno no disponibles en la documentación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento explícito (thinking): no disponible.

## Casos de uso

- Evaluación experimental de metodologías de destilación on-policy: el checkpoint sirve como referencia reproducible para comparar el efecto de distintos números de pasos y tasas de aprendizaje en el pipeline OPRD-Link, como atestigua la comparación con D24 Var-50.
- Investigación académica en modelos MoE pequeños (4,1 mil millones de parámetros): permite estudiar el comportamiento de routers congelados y objetivos de norma de gradiente por bloque sin necesidad de reentrenar desde cero.
- Generación de texto en polaco en entornos de desarrollo: para pruebas preliminares de fluidez y calidad conversacional antes de decidir si conviene adoptar una versión posterior del mismo linaje.
- Análisis de pérdidas y curvas de entrenamiento: el valor NLL con prefijo fijo (0,71262) y las puntuaciones Łodyga permiten calibrar métricas internas de monitorización de experimentos.
- Base para congelación y fine-tuning posterior: al ser un checkpoint intermedio con pesos safetensors de ~8,2 GB, puede reutilizarse como punto de partida en investigaciones propias, siempre revisando el código personalizado.
- Validación de riesgos de `trust_remote_code`: útil como caso práctico para auditar el código embebido antes de cargarlo en un entorno aislado.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Notas |
|---|---|---|
| Łodyga (media de 3 evaluaciones) | 2,21 | Rango 2,09–2,29 |
| Łodyga (puntuación por turno 1) | 2,48 | — |
| Łodyga (puntuación por turno 2) | 1,95 | — |
| Fixed-prefix NLL (step 500) | 0,71262 | Pérdida, no métrica de calidad |

Como referencia interna del propio autor: Run15 obtuvo 2,25 y D24 Var-50 obtuvo 2,36 (con learning rate 5e-6). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- Los pesos suman aproximadamente 4,12 mil millones de parámetros en `safetensors`, con un repositorio de 8,2 GB, lo que sugiere pesos en BF16/FP16 (≈8,24 GB en memoria).
- En precisiones reducidas (por ejemplo, cuantización a 4 u 8 bits, no documentada oficialmente) el modelo podría encajar en GPUs de consumo como la RTX 4090 (24 GB de VRAM) o incluso en GPUs con 8–16 GB si se aplica cuantización agresiva, siempre que la arquitectura MoE personalizada lo permita.
- Para inferencia en BF16 se recomienda una GPU con al menos 16–24 GB de VRAM; tarjetas de datacenter como A100, H100 o L40S sobran para este tamaño.
- Opciones de despliegue: al tratarse de una arquitectura con `custom_code`, frameworks como vLLM, TGI, llama.cpp u Ollama no soportan `bailing_moe` de serie; la carga probablemente requiera `transformers` con `trust_remote_code=True` o código personalizado propio.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con parámetros activos desconocidos, no es posible estimar el ahorro computacional frente a un denso del mismo tamaño.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Poziomka Instruct OPRD-Link v0.4 Var-500 | 4,12 mil millones | no disponible | Łodyga 2,21 | no disponible | Hugging Face, experimental |
| Poziomka Instruct Run15 (base) | no disponible | no disponible | Łodyga 2,25 | no disponible | Hugging Face (`cpral`) |
| Poziomka Instruct D24 Var-50 | no disponible | no disponible | Łodyga 2,36 | no disponible | no disponible |

Los tres modelos pertenecen a la misma línea experimental y sus diferencias se centran en el número de pasos, la tasa de aprendizaje y la configuración del método OPRD-Link. No se dispone de comparaciones con modelos externos (por ejemplo, Llama 3 8B, Mistral 7B o Qwen 2.5) en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no puede utilizarse en producción ni en contextos comerciales sin la autorización explícita del autor original y del autor del modelo base.
- Experimento con métricas modestas: el checkpoint obtiene 2,21 en Łodyga frente a 2,25 de su propio modelo base, por lo que no representa una mejora demostrada.
- Riesgo de alucinación elevado en tareas no entrenadas: el entrenamiento se limita a 500 updates con replay supervisado y sin datos de refuerzo adicional amplios.
- Idioma restringido: solo se declara polaco (`pl`); no hay garantías de rendimiento multilingüe.
- `trust_remote_code` obligatorio: el código de modelo personalizado (`bailing_moe`) debe auditarse antes de ejecutarse; un fallo o malicioso en ese código puede comprometer el entorno de inferencia.
- Router congelado: la estructura de expertos no se reajustó durante el entrenamiento, lo que puede limitar la especialización de expertos.
- Modelo base experimental: hereda todas las limitaciones del checkpoint `cpral/poziomka_instruct_eksperiment_bieg15_5214`, que a su vez depende de un modelo de origen anterior.
- Sin soporte estándar en frameworks habituales: no se espera funcionamiento directo en vLLM, llama.cpp u Ollama, lo que dificulta la integración en pipelines productivos.
- Documentación incompleta: no se especifican parámetros activos, contexto, plantilla de chat ni metodología de la evaluación Łodyga.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/poziomka-instruct-OPRD-Link-v04-var-500
- Modelo base: https://huggingface.co/cpral/poziomka_instruct_eksperyment_bieg15_5214
- Código de entrenamiento: https://github.com/adamo1139/OPRD-Link
