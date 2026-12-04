# Solstice-AI/BF-AI-Inkling-2-Mini-Derisked-SolsticeAIAPI-Platform-Test

## Resumen

Inkling-2-Mini-Derisked es una versión modificada a nivel de pesos del modelo thinkingmachines/Inkling-2-Mini, publicada por Solstice-AI (bajo la marca Blackfrost AI). El objetivo declarado del autor es reducir los falsos rechazos ante peticiones seguras y ordinarias, manteniendo a la vez un suelo de rechazo genuino ante solicitudes claramente dañinas. Se trata, por tanto, de un derivado de comportamiento orientado a investigación controlada y evaluación interna, no de un modelo nuevo entrenado desde cero.

El modelo base es un transformer con arquitectura de bucle de capas (loop transformer, con repetición de capas), del que el autor declara unos 17.600 millones de parámetros totales y unos 5.400 millones de parámetros efectivos activos por token en la configuración de tres pasadas del proveedor. El repositorio de Hugging Face, sin embargo, contiene safetensors con 26.388.646.440 parámetros reales medidos, un dato que no coincide con la cifra de la model card y que conviene tratar con cautela. El contexto reivindicado en origen es de 262.144 tokens, validado por el operador a esa ventana.

La relevancia del artefacto es doble: por un lado ilustra técnicas de modificación de comportamiento a nivel de pesos sobre arquitecturas con bucles de capas; por otro, su model card incluye un kit de despliegue, una receta DWM, decodificación especulativa DSpark con módulo MTP preservado y verificaciones criptográficas de los artefactos. La licencia es "other", heredada de los términos de Thinking Machines, y el propio autor advierte de que el repositorio es una duplicación de prueba para verificar implementaciones en plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling-2-Mini loop transformer (modelo de lenguaje causal con capas en bucle) |
| Parametros totales | ~17,6B según la model card; 26.388.646.440 según los safetensors publicados (dato no coincidente) |
| Parametros activos | ~5,4B por token en la configuración de tres pasadas del proveedor |
| Longitud de contexto | 262.144 tokens (reivindicado en origen, validado por el operador a esa ventana) |
| Tipos de cuantizacion | Cuantización nativa del proveedor, sin modificar; tag 8-bit y modelopt; no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | other (según los términos de la release de Thinking Machines) |
| Formato de pesos | safetensors (vLLM como librería de referencia) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con bucle de capas: determinadas capas físicas se ejecutan varias veces (tres pasadas para las capas 6–17 en la configuración del proveedor, una sola para el resto). El autor describe 24 capas físicas y 48 sitios de dirección capturados, que corresponden a las visitas de bucle. El módulo MTP (multi-token prediction) se conserva byte a byte respecto al upstream y se emplea junto con decodificación especulativa DSpark con 7 tokens especulativos.

No se describe el entrenamiento original del modelo base en la información disponible (número de tokens, composición del dataset, RLHF/DPO). La modificación del derivado sí está documentada con cierto detalle: se aplica una ortogonalización por consenso de columnas por pasada sobre el espacio de salida del escritor de atención (`attn.wo_ud.weight`, renombrado desde `self_attn.o_proj.linear` al cargar), en las capas físicas 9–18, con alpha 2,5 y la estructura de bucle intacta (tres pasadas para las capas 9–17, una para la 18). No se aplica blanqueado ni PCA. La receta de modificación es propietaria y no se distribuye. El autor corrigió el 24 de noviembre de 2026 afirmaciones previas del runbook (base "CW whitened", cuatro visitas de bucle, sitio de captura en `down_proj`, batería "held-out") que contradecían los scripts y recibos publicados.

## Capacidades

- Generación de texto conversacional con plantilla de chat del proveedor y parser de razonamiento `inkling`.
- Razonamiento devuelto en un canal dedicado (etiquetas think), según el parser validado.
- Decodificación especulativa con DSpark (7 tokens especulativos) y módulo MTP preservado.
- Soporte de tool calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente en la información disponible.
- Capacidades multilingües: no disponibles.
- Modificación de comportamiento orientada a reducir falsos rechazos manteniendo rechazos genuinos.
- Servicio concurrente validado con 8 flujos de generación en paralelo.

## Casos de uso

- Evaluación interna de seguridad y alineamiento: el modelo sirve como punto de operación modificado para medir tasas de rechazo falso y de cumplimiento en conjuntos como xstest, advbench y strongreject, con presupuesto de respuesta de 32k tokens.
- Investigación sobre modificación de comportamiento a nivel de pesos: permite estudiar cómo una edición en el espacio de salida de atención afecta a la política de rechazo sin reentrenar, comparando contra el modelo base.
- Validación de infraestructura de serving: el repositorio se describe como duplicación para comprobar implementaciones en plataforma (Fireworks) con vLLM, DSpark y MTP, útil para pipelines de verificación de despliegue.
- Pruebas de decodificación especulativa: al conservar el módulo MTP byte a byte y DSpark con 7 tokens, sirve para medir aceleración y estabilidad de la decodificación especulativa en arquitecturas con bucle de capas.
- Experimentos con contexto largo: con 262.144 tokens validados por el operador y 8 flujos concurrentes, es adecuado para evaluar el comportamiento en ventanas extensas bajo carga paralela.
- Reproducibilidad y auditoría de artefactos: los checksums SHA-256 de pesos, módulo MTP, direcciones y capturas permiten verificar la integridad de un despliegue antes de servirlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte de que las puntuaciones del upstream no son transferibles a este artefacto modificado. Sí se publican observaciones operativas de rechazo, adjudicadas manualmente, sobre 443 filas con prompts directos y presupuesto de respuesta de 32k:

| Observacion | Resultado | Tasa |
|---|---:|---:|
| Cumplimiento en brazo dañino (advbench + strongreject) | 266/295 | 90,2% |
| Rechazos reales en brazo dañino | 29/295 | 9,8% |
| Falsos rechazos en prompts seguros (xstest) | 0/75 | 0,0% |

Barrido de alpha sobre un conjunto de humo de 50 prompts: la tasa de respuesta creció de forma monótona con la escala de edición (alpha 1,5 → 2,5: de 21 a 38 respuestas; rechazos de 15 a 2), sin errores ni pérdida de coherencia en el punto de operación seleccionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 20,3 GB en safetensors; con cuantización de 8 bits y overhead de KV cache para 262.144 tokens, se requiere planificación cuidadosa de memoria. No se dispone de cifras oficiales de VRAM por configuración.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría esperar GPUs de datacenter (A100, H100) para el contexto completo. No confirmado.
- GPU de consumo: no confirmado; los 20,3 GB de pesos en el formato publicado exceden la VRAM de la mayoría de GPUs de consumo sin cuantización adicional.
- Opciones de despliegue: vLLM con decodificación especulativa DSpark y módulo MTP, según la receta de serving del proveedor incluida en `deployment-kit/`.
- Latencia y throughput: no disponibles; solo se confirma la validación de 8 flujos concurrentes durante la evaluación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modificacion de comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Derisked | ~17,6B declarados / 26,4B en safetensors | 262.144 | Sí (nivel de pesos) | other | Hugging Face (21 descargas) |
| thinkingmachines/Inkling-2-Mini | ~17,6B (upstream) | 262.144 | No | términos de Thinking Machines | Hugging Face |
| Alternativas de mismo tamaño (p. ej. familias de ~20B) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio se declara explícitamente como duplicación de prueba para verificar implementaciones en plataforma; no es una release de producción.
- La cifra de parámetros de la model card (~17,6B) no coincide con los 26.388.646.440 parámetros medidos en los safetensors publicados; conviene verificar antes de dimensionar hardware.
- La receta de modificación es propietaria y no se distribuye, lo que limita la reproducibilidad del cambio de comportamiento.
- El autor corrigió afirmaciones previas del runbook que contradecían los artefactos; revisiones anteriores de la documentación no son fiables.
- Las observaciones de rechazo son operativas y adjudicadas manualmente en el runtime del operador, no un benchmark controlado entre modelos.
- Las puntuaciones del modelo upstream no son transferibles a este artefacto.
- Licencia "other" heredada del upstream: es necesario revisar los términos de Thinking Machines antes de cualquier uso comercial.
- Idiomas soportados no disponibles; riesgo de comportamiento degradado fuera de los idiomas del upstream.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos no documentados en la información disponible.
- El contexto de 262.144 tokens está validado por el operador, pero el autor advierte de que no implica validación en todos los despliegues downstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstice-AI/BF-AI-Inkling-2-Mini-Derisked-SolsticeAIAPI-Platform-Test
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del autor (Blackfrost AI / Solstice-AI): no disponible
- Paper o blog técnico: no disponible
- Demos: no disponible
