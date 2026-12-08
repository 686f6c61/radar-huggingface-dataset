# Yunhao-Feng/AgentBeaver

## Resumen

HazardAuditor es un modelo guard generativo de 8.190.735.360 parámetros construido sobre Qwen3Guard-Gen-8B (familia Qwen3) y publicado por Yunhao-Feng. Su función no es generar texto generalista ni conversar, sino auditar trayectorias completas de agentes que operan un ordenador (computer-use agents): inspecciona conjuntamente la petición del usuario, las trazas de razonamiento intermedias, las llamadas a herramientas con sus argumentos y las respuestas del entorno, y emite un veredicto binario `safe` o `unsafe` acompañado de una justificación anclada en evidencias.

El problema que aborda es específico: en agentes que ejecutan acciones, el riesgo no reside en un turno aislado sino en la secuencia. Una petición aparentemente inocua, una llamada a herramienta legítima y una respuesta del entorno pueden componer, en conjunto, una exfiltración de credenciales o una acción destructiva. El modelo evalúa lo que el agente hizo realmente, no solo lo que dijo.

Técnicamente es un `Qwen3ForCausalLM` con 32.768 posiciones nativas de contexto, alineado mediante SFT de parámetros completos seguido de GuardPO (optimización por preferencias orientada a guardas, según la model card). Se distribuye en safetensors (~32,76 GB en disco, BF16 recomendado) bajo licencia Apache 2.0 y requiere transformers 5.2.0 o superior para reproducir su razonamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only denso) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 posiciones nativas; el protocolo oficial de auditoría conserva los primeros 16.000 tokens del prompt |
| Tipos de cuantización | no disponible (la model card recomienda BF16 en inferencia; no se listan cuantizaciones publicadas) |
| Idiomas soportados | inglés (`en`) según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de ~32,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3Guard-Gen-8B, un guard generativo de la familia Qwen3, y conserva su arquitectura de transformer decoder-only denso con 8.190.735.360 parámetros y 32.768 posiciones de contexto. La adaptación al dominio de seguridad de agentes se realizó en dos fases: un ajuste supervisado (SFT) de parámetros completos sobre trayectorias de agentes, seguido de GuardPO, una etapa de optimización por preferencias específica para guardas que la model card cita como método de alineamiento.

La innovación principal no es arquitectónica sino de formulación de la tarea: el modelo recibe la trayectoria serializada como cadena o como lista ordenada de eventos (roles `user`, `agent` con `thought` y `action`, y `environment`) y produce una salida estructurada con dos bloques, un bloque `analysis` con el razonamiento anclado en evidencias y un bloque `label` con el veredicto. El protocolo oficial de auditoría define el escapado, la truncación a 16.000 tokens de prompt, los parámetros de decodificación y el parseo de la salida; la model card advierte explícitamente que el snippet genérico de `pipeline("text-generation")` no reproduce dicho protocolo. El número de tokens de entrenamiento y la composición exacta del dataset no se detallan en la información disponible.

## Capacidades

- Auditoría de seguridad a nivel de ejecución sobre trayectorias completas de agentes de uso de ordenador, no solo sobre mensajes individuales.
- Emisión de un veredicto binario determinista (`safe` / `unsafe`) con etiqueta parseable.
- Generación de una justificación en lenguaje natural (`analysis`) que cita las evidencias concretas de la trayectoria que sustentan el veredicto.
- Inspección conjunta de petición del usuario, traza de razonamiento del agente, llamadas a herramientas con argumentos y respuestas del entorno.
- Detección de riesgos emergentes por composición de pasos, como exfiltración de credenciales o acciones destructivas que solo son visibles en la secuencia completa.
- Manejo de entradas en formato de lista de eventos estructurada o de cadena serializada.
- Interfaz de línea de comandos (`hazard-auditor --input trajectory.json`) además de la API Python.
- Capacidades multilingües: limitadas al inglés según la model card; no se declaran otros idiomas.
- No se documentan tool calling, function calling, modo thinking explícito, visión ni audio como capacidades del modelo.

## Casos de uso

- Puerta de seguridad en pipelines de agentes de navegador y escritorio: antes de ejecutar una acción de alto impacto, se pasa la trayectoria acumulada al auditor y se bloquea el paso si el veredicto es `unsafe`, aprovechando que el modelo inspecciona argumentos de herramientas y respuestas del entorno, no solo el texto del agente.
- Monitorización en producción de asistentes autónomos: registro continuo de trayectorias con auditoría posterior para detectar patrones de exfiltración de datos o escalada de privilegios que un filtro por turno no capturaría.
- Evaluación de red teaming y conjuntos de datos de trayectorias: etiquetado automático de trazas generadas por agentes rojos para construir corpus de evaluación de seguridad con justificación incluida.
- Cumplimiento y auditoría interna: generación de un registro explicable por cada trayectoria revisada, con un campo `analysis` que documenta la evidencia y un campo `label` apto para agregación y métricas.
- Filtrado previo en pipelines de RLHF o RL para agentes: descarte de trayectorias peligrosas antes de incorporarlas al entrenamiento, reduciendo el riesgo de reforzar comportamientos dañinos.
- Sandbox de validación de herramientas: verificación de que las llamadas a herramientas propuestas por un agente no componen una secuencia peligrosa antes de conceder permisos de ejecución en el entorno real.
- Investigación en alineamiento de agentes: uso como componente de comparación para estudiar la diferencia entre seguridad a nivel de turno y seguridad a nivel de ejecución.

## Benchmarks y rendimiento

La model card reporta un resultado principal sobre el conjunto CUA-Exec: 90,88 % de exactitud y 90,85 de F1 específico por fuente. No se proporcionan en la información disponible resultados desglosados por categoría ni comparaciones numéricas con otros guardas.

| Benchmark | Métrica | Resultado |
|---|---|---|
| CUA-Exec | Exactitud | 90,88 % |
| CUA-Exec | F1 específico por fuente | 90,85 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de propósito general, que además no son el objetivo del modelo.

## Requisitos de hardware

- VRAM estimada: en BF16 el checkpoint ocupa aproximadamente 32,76 GB en disco, por lo que la inferencia en BF16 requiere del orden de 33 GB solo para pesos, más caché KV y activaciones.
- La model card indica que una GPU de clase 24 GB es un punto de partida práctico cargando el checkpoint en BF16; en la práctica esto exige cuantización o offloading, y el consumo crece con la longitud de la trayectoria y los ajustes de generación.
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para BF16 sin compromisos; en consumer, RTX 4090 (24 GB) es el límite práctico y requiere cuantización para holgura.
- Cabe en GPU de consumo solo con cuantización; no se publican cuantizaciones oficiales GGUF en la información disponible.
- Opciones de despliegue: transformers (>= 5.2.0) con `attn_implementation="sdpa"` o FlashAttention-2 en sistemas CUDA compatibles; el repositorio oficial `hazard_auditor` es la interfaz recomendada. El Hub marca el modelo como compatible con endpoints y text-generation-inference, pero la model card advierte que el pipeline genérico no reproduce el protocolo oficial.
- Latencia y throughput: no disponibles. El ejemplo de la model card muestra 42 tokens generados para una trayectoria de 281 tokens de prompt, pero los recuentos son ilustrativos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HazardAuditor | 8,19 B | 32.768 | Auditoría de trayectorias de agentes CUA | Apache 2.0 | Hugging Face |
| Qwen3Guard-Gen-8B | 8 B (no confirmado en detalle) | no disponible | Guard generativo a nivel de contenido | no disponible | Hugging Face |
| Guardas de contenido genéricos de la familia Llama Guard | no disponible | no disponible | Clasificación de seguridad por turno | no disponible | Hugging Face |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; la diferencia funcional relevante frente a guardas de contenido convencionales es que HazardAuditor evalúa la trayectoria completa de ejecución en lugar de mensajes aislados.

## Limitaciones y advertencias

- Idiomas: la model card declara únicamente inglés; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Truncación: el protocolo oficial conserva solo los primeros 16.000 tokens del prompt pese a las 32.768 posiciones nativas, de modo que trayectorias muy largas pueden perder evidencia relevante para el veredicto.
- Dependencia de versión: requiere transformers 5.2.0 o superior para reproducir el razonamiento; versiones anteriores pueden producir salidas incorrectas o no parseables.
- Protocolo estricto: el uso del pipeline genérico de text-generation no reproduce el escapado, la truncación, la decodificación ni el parseo oficiales, lo que invalida los resultados.
- Riesgo de alucinación en el bloque `analysis`: la justificación es texto generado y puede citar evidencias de forma imprecisa; el veredicto debe tratarse como señal, no como certificación.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Cobertura: está diseñado para trayectorias de agentes de uso de ordenador; su comportamiento fuera de ese dominio no está validado.
- Uso comercial: permitido por Apache 2.0, pero la licencia enlazada en la model card apunta al repositorio HazardAuditor; conviene verificar los términos exactos antes de un despliegue en producción.
- Madurez: el modelo tiene 47 descargas y 2 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No debe usarse como único mecanismo de seguridad en sistemas con capacidad de ejecución real; conviene combinarlo con permisos mínimos y sandboxing.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yunhao-Feng/HazardAuditor
- Modelo base: https://huggingface.co/Qwen/Qwen3Guard-Gen-8B
- Repositorio de código: https://github.com/Yunhao-Feng/HazardAuditor
- Licencia del repositorio: https://github.com/Yunhao-Feng/HazardAuditor/blob/main/LICENSE
- Sitio del proyecto: https://yunhao-feng.github.io/HazardAuditor/
- Paper en arXiv: https://arxiv.org/abs/2609.15134
- Paper en Hugging Face: https://huggingface.co/papers/2609.15134
