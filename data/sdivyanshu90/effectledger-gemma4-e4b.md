# sdivyanshu90/effectledger-gemma4-e4b

## Resumen

EffectLedger es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base google/gemma-4-E4B-it, desarrollado por el usuario sdivyanshu90 para la competición White Circle Halo. El adaptador está especializado en un dominio muy concreto: la toma de decisiones ante incidentes de recuperación de compras, donde el modelo debe elegir entre consultar el estado de una operación, reintentar con la misma clave de idempotencia o escalar el caso tras un tiempo de espera agotado.

El modelo no es un modelo de propósito general, sino un ajuste fino supervisado de bajo rango (rank-16 LoRA) sobre las proyecciones de atención del modelo base. Se entrenó a partir de 81 calificaciones de decisión sobre 27 escenarios aportadas por White Circle, que un script agregó en preferencias de acción para ocho estados y se expandieron en 2.304 prompts de incidentes sintéticos con respuesta en JSON.

Su relevancia es acotada pero ilustrativa: demuestra cómo un adaptador pequeño puede codificar una política de decisión determinista en un modelo de lenguaje, aunque los propios autores advierten de que los resultados simulados no establecen seguridad para despliegue real. El repositorio no contiene pesos publicados (tamaño 0.0 GB) y no registra descargas ni interacciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer google/gemma-4-E4B-it |
| Parametros totales | no disponible (adaptador rank-16; el modelo base no se detalla) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 sobre las proyecciones de atención del modelo google/gemma-4-E4B-it, fijado en el commit 4ecc2ba6. El entrenamiento se realizó con Halo 1.3.0, semilla 73, tamaño de lote cuatro, tasa de aprendizaje 0,00008 y 576 pasos supervisados sobre una única GPU RTX PRO 6000. Los datos de partida fueron 81 calificaciones de decisión sobre 27 escenarios proporcionadas por White Circle, que un script separado agregó en una preferencia de acción para cada uno de ocho estados. Esa tabla se expandió en 2.304 prompts de incidentes variados, cada uno con una respuesta en formato JSON.

Además del ajuste supervisado, se realizaron dos comparaciones offline más pequeñas con GRPO usando las mismas calificaciones, aunque esta release contiene únicamente los pesos del entrenamiento supervisado. La tarea modelada exige que el modelo razone sobre tres condiciones simultáneas: si el servicio informa de que la consulta de estado es posible, si el proveedor garantiza la supresión de peticiones duplicadas y cuánto tiempo ha transcurrido, con una bandera de expiración calculada por el cliente. La evaluación también elimina esa bandera para probar la robustez del criterio.

## Capacidades

- Clasificación de incidentes de recuperación de compras en una de tres acciones: consulta de estado, reintento con la misma clave o escalado.
- Generación de respuestas estructuradas en JSON con la acción seleccionada.
- Razonamiento condicional sobre tres señales (posibilidad de consulta, garantía de idempotencia del proveedor y tiempo transcurrido).
- Manejo de la bandera de expiración calculada por el cliente, incluida su ausencia en la evaluación.
- Procesamiento de descripciones de incidentes sintéticas con variación de redacción (2.304 prompts expandidos).
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni multilingüismo más allá de lo que herede del modelo base.

## Casos de uso

- Enrutamiento de decisiones en sistemas de pago: el adaptador puede clasificar un incidente de compra en consulta, reintento o escalado, siempre que un servicio autoritativo aporte el estado y la garantía de idempotencia en el momento de la decisión.
- Prototipado de políticas de recuperación: útil para comparar una política codificada en un LLM frente a reglas deterministas antes de llevar la lógica a producción.
- Generación de respuestas JSON para pipelines de automatización: la salida estructurada facilita la integración con orquestadores que consumen la acción decidida.
- Evaluación de robustez ante señales incompletas: sirve para estudiar cómo se comporta el modelo cuando falta la bandera de expiración, un escenario contemplado en la evaluación.
- Investigación sobre ajuste fino de bajo rango: ejemplo reproducible de cómo 2.304 ejemplos sintéticos derivados de 81 calificaciones bastan para especializar un adaptador rank-16.
- Docencia y experimentación con PEFT: el adaptador es ligero y se puede cargar sobre el modelo base para estudiar el efecto de LoRA en una tarea de decisión acotada.
- No debe usarse para ejecutar compras reales sin una verificación de estado y validez fresca bajo un contrato de servicio autoritativo, según advierten los propios autores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona 81 calificaciones sobre 27 escenarios y una evaluación que elimina la bandera de expiración, pero no presenta métricas numéricas agregadas ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base google/gemma-4-E4B-it y de la cuantización elegida, no documentada.
- GPU de entrenamiento documentada: una RTX PRO 6000 para 576 pasos supervisados con lote de cuatro.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, requiere cargarse junto al modelo base mediante la librería peft; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (adaptadores LoRA para decisión de recuperación de compras) ni se aportan métricas que permitan una comparación con alternativas.

## Limitaciones y advertencias

- El benchmark no tiene acceso a pagos ni a red en el momento de la decisión, por lo que los resultados simulados no establecen seguridad para despliegue real.
- Un reintento incorrecto podría duplicar una compra; la política debe ejecutarse siempre bajo un contrato de servicio autoritativo con verificación fresca de estado y validez.
- La bandera de expiración puede quedar obsoleta entre la planificación y el despacho, un riesgo que el propio diseño del modelo no elimina.
- El adaptador está entrenado sobre datos sintéticos derivados de 81 calificaciones, lo que limita su generalización fuera de los ocho estados modelados.
- El repositorio no contiene pesos publicados (tamaño 0.0 GB), no registra descargas ni interacciones, y no documenta idiomas soportados ni pipeline.
- Licencia apache-2.0 declarada por el autor, pero conviene verificar las condiciones del modelo base google/gemma-4-E4B-it antes de un uso comercial.
- No se documentan sesgos conocidos, riesgo de alucinación medido ni limitaciones de contexto o idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sdivyanshu90/effectledger-gemma4-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/sdivyanshu90/effectledger-recovery-data
- Casos interactivos (Space): https://huggingface.co/spaces/sdivyanshu90/effectledger-gemma-halo
- Implementación en GitHub: https://github.com/sdivyanshu90/halo/tree/effectledger-ft-gemma/projects/track_pilots
