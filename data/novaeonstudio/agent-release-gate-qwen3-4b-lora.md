# NovaeonStudio/agent-release-gate-qwen3-4b-lora

## Resumen

agent-release-gate-qwen3-4b-lora es un adaptador LoRA publicado por Novaeon Studio que convierte el modelo base Qwen3-4B-Instruct-2507 en un clasificador de riesgo para cambios en agentes de IA y automatizaciones. Dado un change request, el modelo devuelve un objeto JSON con la clase de riesgo (low, medium, high o critical), las puertas de control requeridas (regression_tests, security_review, peer_review, business_approval, cab_approval, rollback_plan, staged_rollout) y una justificación breve. El adaptador se entrena sobre el modelo de 4.000 millones de parámetros de Qwen, por lo que hereda su ventana de contexto y su tokenizador.

El interés del modelo es doble. Por un lado, demuestra que un fine-tuning LoRA de bajo coste (unos 20 minutos en un Apple M5 Max) puede mejorar de forma medible una tarea de clasificación estructurada sobre el modelo base: la precisión de riesgo sube de 0,545 a 0,633 y el micro-F1 de puertas de 0,766 a 0,866 frente al modelo base con el rubric completo en el prompt. Por otro, es un ejemplo de modelo especializado en gobernanza de agentes, un nicho emergente en el que las organizaciones necesitan automatizar la evaluación de cambios en sistemas autónomos.

El adaptador está pensado para despliegue local en Apple Silicon mediante MLX y solo se ha validado contra la build de 4 bits del modelo base. La licencia es Apache-2.0, igual que el modelo original, y el idioma de trabajo es únicamente el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.000 millones (modelo base); adaptador LoRA de rango 8 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | 4 bits (build MLX del modelo base); el adaptador no se ha probado con otras cuantizaciones |
| Idiomas soportados | ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | adaptador LoRA para MLX (libreria mlx) |

## Arquitectura y entrenamiento

El adaptador se entrena con `mlx_lm lora` sobre la build de 4 bits `mlx-community/Qwen3-4B-Instruct-2507-4bit`. La configuración es LoRA de rango 8 con escala 20, aplicada a 16 capas, con batch de 4, learning rate 1e-4, longitud máxima de 1024 tokens y enmascarado del prompt (solo se entrena sobre la respuesta). Se ejecutan 1.200 iteraciones, aproximadamente 1,6 épocas sobre 2.926 filas de entrenamiento, con 153 filas reservadas para validación (los recuentos son previos a un filtro de privacidad de 8 filas). La pérdida final de validación es 0,856, con un mejor valor de 0,833 en la iteración 500. El entrenamiento completo tarda unos 20 minutos en un Apple M5 Max con un pico de 51 GB de memoria del sistema.

El dataset es completamente sintético, generado por un modelo de lenguaje a partir de un rubric fijo, y se publica como NovaeonStudio/agent-release-gate. No hay datos reales de cambios, clientes, sistemas ni personas. El adaptador no se ha fusionado con el modelo base ni se ha validado contra otras cuantizaciones distintas de la build MLX de 4 bits.

## Capacidades

- Clasificación de riesgo de change requests en cuatro niveles: low, medium, high y critical.
- Selección de puertas de control entre un conjunto cerrado de siete opciones (regression_tests, security_review, peer_review, business_approval, cab_approval, rollback_plan, staged_rollout).
- Generación de una justificación breve en texto para cada decisión.
- Salida estructurada en JSON válido, con una tasa de JSON válido de 1,000 en el conjunto de test.
- Especialización en cambios sobre agentes de IA y automatizaciones (por ejemplo, sustitución de modelos en producción, modificaciones de prompts o de herramientas).
- No soporta tool calling, agentes multi-paso, visión, audio ni otras capacidades del modelo base más allá de la generación de texto.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Puerta de calidad en pipelines de CI/CD para agentes: el modelo puede invocarse como paso previo a un despliegue para asignar un nivel de riesgo al cambio y decidir automáticamente qué controles exigir antes de fusionar o promover el cambio.
- Triaje de change requests en equipos de plataforma: un servicio interno puede enviar cada solicitud al adaptador y enrutar automáticamente las de riesgo high o critical a revisión humana, reduciendo el tiempo de clasificación manual.
- Generación de checklists de aprobación: a partir del JSON devuelto, un orquestador puede construir la lista de puertas obligatorias (por ejemplo, rollback_plan y security_review) y adjuntarla al ticket del cambio.
- Asistente para comités de cambio (CAB): el modelo propone una clasificación inicial y una justificación que el comité revisa, acelerando la preparación de la reunión sin sustituir la decisión humana.
- Evaluación de cambios en prompts y herramientas de agentes: cuando un equipo modifica el system prompt o el conjunto de tools de un agente, el adaptador puede señalar el riesgo y las pruebas de regresión necesarias.
- Filtro previo en herramientas de gestión de releases: integrado en un bot de Slack o en un webhook de GitHub, el modelo clasifica cada pull request que afecte a agentes y añade etiquetas de riesgo y puertas requeridas.
- Prototipado de políticas de gobernanza: equipos que aún no tienen un rubric propio pueden usar el modelo como punto de partida para definir sus propios umbrales de riesgo y puertas de control.

## Benchmarks y rendimiento

Resultados sobre el split de test reservado (n=341, decodificación greedy), según la model card:

| Modelo | Precision de riesgo | Micro-F1 de puertas | Exact match de puertas | JSON valido |
|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (4 bits), zero-shot, prompt corto | 0,513 | 0,728 | 0,194 | 1,000 |
| Qwen3-4B-Instruct-2507 (4 bits), zero-shot, rubric completo en el prompt | 0,545 | 0,766 | 0,320 | 0,994 |
| + agent-release-gate LoRA (prompt corto) | 0,633 | 0,866 | 0,478 | 1,000 |

El prompt corto es el system prompt de una línea usado durante el entrenamiento. La fila con rubric completo muestra lo que alcanza el modelo base cuando se le da la rúbrica de etiquetado completa en el prompt. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador se ejecuta sobre la build de 4 bits de Qwen3-4B-Instruct-2507; el pico de memoria del sistema durante el entrenamiento fue de 51 GB en un Apple M5 Max, pero la inferencia con el modelo de 4 bits requiere bastante menos (no se especifica cifra exacta en la información disponible).
- GPU recomendadas: el adaptador está entrenado y validado para MLX en Apple Silicon (se cita un M5 Max). No se ha probado en GPUs NVIDIA ni en otras plataformas.
- Cabe en GPU de consumo: previsiblemente sí, al tratarse de un modelo de 4.000 millones de parámetros en 4 bits, aunque la model card no aporta cifras concretas de VRAM para inferencia.
- Opciones de despliegue: `mlx_lm` (load y generate) con `adapter_path` apuntando al adaptador descargado con `huggingface_hub.snapshot_download`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. El único punto de referencia es el propio modelo base sin adaptador, cuyos resultados se recogen en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Precision de riesgo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agent-release-gate-qwen3-4b-lora | 4.000 M (base) + LoRA rango 8 | no disponible | 0,633 | Apache-2.0 | Hugging Face (MLX) |
| Qwen3-4B-Instruct-2507 (base, 4 bits) | 4.000 M | no disponible | 0,545 (con rubric) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Dataset completamente sintético: escrito por un modelo de lenguaje a partir de un rubric fijo, sin registros reales de cambios, clientes, sistemas ni personas. El fraseado es más limpio y uniforme que el de tickets reales.
- Las etiquetas codifican un único rubric, no un estándar de la industria. Cada organización pondera el riesgo de forma distinta (regulación, cultura de CAB, herramientas); debe tratarse como punto de partida y no como asesoramiento de cumplimiento.
- Solo inglés. Los módulos SAP y algunos nombres de producto aparecen únicamente como contexto genérico; todas las organizaciones, equipos, sistemas e identificadores son inventados.
- La salida puede comenzar con un bloque vacío de etiquetas think procedente de la plantilla de chat; conviene parsear el primer objeto JSON que aparezca.
- Las etiquetas suelen ser la parte más fiable; las justificaciones son cortas y pueden ser internamente inconsistentes (la model card cita un caso que califica un cambio como critical y después afirma que "no es crítico").
- Es una ayuda a la decisión, no un aprobador: cualquier resultado high o critical debe enrutarse a revisión humana.
- El adaptador no se ha fusionado con el modelo base ni se ha probado con cuantizaciones distintas de la build MLX de 4 bits.
- Licencia Apache-2.0, igual que el modelo base, sin restricciones adicionales conocidas para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NovaeonStudio/agent-release-gate-qwen3-4b-lora
- Dataset: https://huggingface.co/datasets/NovaeonStudio/agent-release-gate
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Build MLX de 4 bits del modelo base: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Novaeon Studio: https://novaeon.studio/
