# skaltenp/functiongemma-270m-home-assistant

## Resumen

functiongemma-270m-home-assistant es un ajuste fino (SFT) del modelo google/functiongemma-270m-it, publicado por el usuario skaltenp en Hugging Face. Se trata de una especialización de un modelo Gemma 3 de texto de 270 millones de parámetros orientada a la interpretación de instrucciones en lenguaje natural dentro del dominio de domótica, concretamente para Home Assistant. El modelo base functiongemma está diseñado por Google para tareas de function calling y generación estructurada de llamadas a herramientas.

El ajuste se ha realizado con TRL (SFT) sobre el dataset skaltenp/amlta-2026-home-assistant, que contiene tareas de control de una vivienda simulada (encendido de luces, calefacción, preguntas de estado, instrucciones compuestas e instrucciones imposibles). La model card reporta una mejora sustancial en la tasa de tareas resueltas sobre 50 tareas de test: del 18 % global antes del entrenamiento al 86 % después, con categorías como heating o question pasando del 0 % al 100 %.

Su relevancia práctica reside en que demuestra que un modelo de 270 M de parámetros, ejecutable en CPU o en GPUs de consumo, puede especializarse mediante SFT para function calling de dominio cerrado con resultados aceptables, lo que lo hace atractivo para despliegues locales de asistentes domésticos sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 text (transformer decoder-only), variante functiongemma |
| Parametros totales | 268.098.176 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible (el modelo base Gemma 3 es multilingue, pero el autor no declara idiomas) |
| Licencia | no disponible (la model card incluye un campo `licence: license` sin especificar) |
| Formato de pesos | safetensors |
| Modelo base | google/functiongemma-270m-it |
| Dataset de ajuste | skaltenp/amlta-2026-home-assistant |
| Metodo de entrenamiento | SFT con TRL 1.20.0 |
| Tamano del repositorio | 1,1 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-13 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base google/functiongemma-270m-it, un transformer decoder-only de la familia Gemma 3 orientado a texto y especializado en function calling. Con 268 M de parámetros, es un modelo compacto pensado para inferencia de baja latencia y despliegue en entornos con recursos limitados. No se dispone de información detallada sobre el número de capas, dimensión oculta, cabezas de atención ni longitud de contexto en la información proporcionada.

El entrenamiento consistió en un ajuste fino supervisado (SFT) con TRL 1.20.0, Transformers 5.27.1, PyTorch 2.14.1+cu130 y Datasets 5.2.0, sobre el dataset skaltenp/amlta-2026-home-assistant. La model card documenta la evolución de la pérdida de validación a lo largo de 189 actualizaciones, descendiendo de 0,348 en el paso 20 a 0,124 en el paso 189, lo que indica convergencia estable sin señales evidentes de sobreajuste en la curva reportada. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas adicionales como RLHF o DPO; únicamente SFT.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline de text-generation con mensajes con rol user).
- Function calling orientado a Home Assistant: interpretación de instrucciones en lenguaje natural y emisión de llamadas a servicios/entidades del hogar.
- Control de dispositivos: encendido y ajuste de luces, gestión de calefacción y temperatura.
- Respuesta a preguntas de estado del hogar (categoría question en la evaluación del autor).
- Ejecución de instrucciones compuestas (categoría two), requiriendo varias acciones en una sola petición.
- Detección de instrucciones imposibles o no ejecutables (categoría impossible), con una tasa de acierto del 100 % antes y después del ajuste.
- Ajuste incremental de parámetros (categoría warmer), con mejora limitada (del 0 % al 25 %).
- No se declaran capacidades de visión, audio, tool calling genérico fuera del dominio ni modo thinking explícito en la información disponible.

## Casos de uso

- Asistente de voz local para Home Assistant: el modelo puede desplegarse en un servidor doméstico o Raspberry Pi con suficiente CPU/GPU y traducir frases como "enciende la luz del salón" en llamadas al servicio `light.turn_on`, gracias a su tamaño de 270 M y a su ajuste específico sobre tareas de domótica.
- Automatizaciones por lenguaje natural: integrado en un pipeline de Home Assistant, permite a usuarios no técnicos crear o disparar automatizaciones describiéndolas en lenguaje natural, con el modelo emitiendo la llamada de servicio correspondiente.
- Control de climatización: la categoría heating alcanza el 100 % de acierto tras el ajuste, por lo que es adecuado para gestionar termostatos y consignas de temperatura mediante instrucciones conversacionales.
- Preguntas de estado del hogar: responde a consultas como "¿está encendida la calefacción?" traduciéndolas en consultas de estado a las entidades de Home Assistant, con un 100 % de acierto reportado en la categoría question.
- Detección de peticiones no ejecutables: el 100 % en la categoría impossible permite al sistema rechazar o aclarar instrucciones que no corresponden a ninguna acción disponible, reduciendo acciones erróneas en producción.
- Despliegue en entornos con recursos limitados: al ser un modelo de 268 M de parámetros con pesos en safetensors de ~1,1 GB, puede ejecutarse en CPU o en GPUs de consumo, lo que facilita asistentes domésticos sin conexión a la nube y con baja latencia.
- Base para ajustes de dominio adicionales: sirve como punto de partida para otros fine-tunes de function calling doméstico, dado que el autor publica el dataset y el procedimiento SFT con TRL.

## Benchmarks y rendimiento

La model card reporta la proporción de tareas de test resueltas sobre 50 tareas del dataset skaltenp/amlta-2026-home-assistant, en una réplica de una vivienda de Home Assistant, antes y después del entrenamiento:

| Tipo de tarea | Antes | Después |
|---|---|---|
| heating | 0 % | 100 % |
| impossible | 100 % | 100 % |
| light | 13 % | 93 % |
| question | 0 % | 100 % |
| two | 0 % | 100 % |
| warmer | 0 % | 25 % |
| all | 18 % | 86 % |

Pérdida de validación durante el entrenamiento:

| Actualización | Pérdida de validación |
|---|---|
| 20 | 0,348 |
| 40 | 0,249 |
| 60 | 0,174 |
| 80 | 0,152 |
| 100 | 0,154 |
| 120 | 0,130 |
| 140 | 0,140 |
| 160 | 0,133 |
| 180 | 0,125 |
| 189 | 0,124 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan aproximadamente 1,1 GB en el repositorio; en precisión completa (fp32) se estiman unos 1,1 GB de pesos, y en bf16/fp16 alrededor de 0,55 GB, más el overhead de activaciones y caché KV (no cuantificado en la información disponible).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre debería ser suficiente para inferencia en bf16; no se dispone de mediciones específicas del autor.
- Cabe en GPU de consumo: sí, previsiblemente en GTX 1650, RTX 3050, RTX 4060 y superiores, así como en iGPU y CPU, dado el reducido tamaño del modelo.
- Opciones de despliegue: transformers (pipeline de text-generation, tal como muestra la model card), text-generation-inference (el modelo está etiquetado como endpoints_compatible y text-generation-inference), y previsiblemente llama.cpp/Ollama si se generan cuantizaciones GGUF, aunque el autor no las publica.
- Latencia y throughput: no disponibles; no se han publicado mediciones en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| functiongemma-270m-home-assistant (este) | 268 M | no disponible | Function calling Home Assistant (SFT) | no disponible | Hugging Face, 0 descargas |
| google/functiongemma-270m-it (base) | 268 M | no disponible | Function calling genérico | no disponible en la información | Hugging Face (Google) |
| Modelos de function calling de mayor tamaño (p. ej. variantes de 1-3 B) | 1-3 B | no disponible | Function calling general | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- El modelo está especializado en un dominio muy concreto (Home Assistant) y su rendimiento fuera de ese contexto no está evaluado; no debe usarse como asistente general sin validación previa.
- La categoría warmer solo alcanza el 25 % de acierto tras el ajuste, por lo que el ajuste incremental de parámetros numéricos sigue siendo un punto débil.
- La licencia no está especificada en la model card (`licence: license`), lo que impide confirmar si se permite uso comercial; debe consultarse con el autor antes de cualquier despliegue en producción.
- No se declaran idiomas soportados; el modelo base Gemma 3 es multilingüe, pero el ajuste podría haber degradado el rendimiento en idiomas distintos del usado en el dataset.
- Riesgo de alucinación inherente a modelos generativos pequeños: puede emitir llamadas a entidades o servicios inexistentes, por lo que se recomienda validación estructural (JSON schema, lista blanca de entidades) antes de ejecutar acciones.
- La evaluación se realizó sobre solo 50 tareas, lo que limita la significación estadística de los porcentajes reportados.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validación independiente por parte de la comunidad.
- No se han publicado cuantizaciones GGUF ni versiones optimizadas para llama.cpp/Ollama, lo que puede limitar el despliegue en algunos entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skaltenp/functiongemma-270m-home-assistant
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Dataset de ajuste: https://huggingface.co/datasets/skaltenp/amlta-2026-home-assistant
- Repositorio de TRL: https://github.com/huggingface/trl
