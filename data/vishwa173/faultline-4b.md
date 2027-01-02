# vishwa173/Faultline-4B

## Resumen

Faultline-4B es un modelo de 4.000 millones de parámetros derivado de Qwen/Qwen3.5-4B, publicado por vishwa173 en Hugging Face y especializado en el diagnóstico y reparación de servicios Linux/systemd roto. Su propósito no es el chat general, sino servir como cerebro del agente Faultline: recibe una queja del operador ("billing-api won't start"), investiga la máquina con herramientas de solo lectura y entrega una causa raíz con evidencias citadas y un comando de arreglo.

El modelo se entrenó por destilación desde un profesor de 35B (`qwen3.5:35b-a3b`) sobre 328 conversaciones verificadas, mediante QLoRA en capas lineales y con rendering idéntico al template de Qwen3.5 usado en Ollama. En el split de desarrollo de Faultline-Bench (40 plantillas de fallo, 200 ensayos por modelo, Q4_K_M), duplica la tasa de arreglos verificados respecto al modelo base: del 19% al 38%.

Es relevante ahora porque demuestra que una especialización estrecha con datos verificados y un prompt/interfaz de herramientas fijo permite obtener mejoras grandes en una tarea de SRE con un modelo pequeño desplegable en GPU de consumo, a coste de perder utilidad como asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3.5 (familia Qwen3.5), afinado con LoRA; no se documenta el detalle interno en la model card |
| Parametros totales | 4B (según el nombre del modelo y el base model Qwen/Qwen3.5-4B); recuento sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el adaptador PEFT se distribuye en precisión del base; en entrenamiento se usó QLoRA NF4 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT en `adapter/`) y GGUF (`faultline-4b-Q4_K_M.gguf`); plantilla Ollama en `Modelfile` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se obtiene mediante QLoRA: cuantización NF4, rango r=16, alpha=32 aplicado a todas las capas lineales, con pérdida solo sobre turnos del asistente. Las conversaciones se renderizaron con un port del template de Qwen3.5 de Ollama para que entrenamiento e inferencia vean exactamente los mismos tokens. Se hicieron 3 épocas sobre 2× T4 y se conservó el checkpoint de la época 2 por menor pérdida de evaluación.

Los datos son 328 conversaciones (289 de entrenamiento, 39 de evaluación) generadas por el profesor `qwen3.5:35b-a3b` resolviendo 37 plantillas de entrenamiento. Solo se admitieron ejecuciones con causa raíz correcta, arreglo verificado y citas de evidencia presentes literalmente en la salida de las herramientas, con tope de muestras por plantilla. No se incluyó ninguna plantilla del split de test ni semilla de desarrollo. Se construyó y ejecutó además una etapa de RL con GRPO durante 20 pasos, que no produjo mejora medible; el checkpoint publicado es el de SFT.

## Capacidades

- Diagnóstico de fallos en servicios Linux gestionados por systemd dentro de contenedores con fallos inyectados.
- Uso de cinco herramientas específicas del agente: `system_snapshot`, `run_command`, `search_logs`, `read_file` y `submit_diagnosis`.
- Razonamiento multi-paso sobre evidencia: recoge salidas de herramientas, las compara y debe citar fragmentos literales como evidencia en el diagnóstico final.
- Generación de comandos de reparación ejecutables como root y de una causa raíz estructurada.
- Tool calling / function calling dentro del esquema fijo del agente Faultline.
- Inglés como único idioma declarado.
- Funcionamiento por debajo de su base en conversación general; no está pensado para chat libre.

## Casos de uso

- Diagnóstico automatizado de unidades systemd caídas: el agente lanza `system_snapshot` y `read_file` sobre la unidad y los logs, identifica la causa raíz y propone el `ExecStart` corregido.
- Triage de primera línea en guardias de SRE: ante el aviso "billing-api won't start", el modelo recorre logs con `search_logs`, aísla el error y entrega causa raíz y comando de arreglo para revisión humana.
- Revisión previa a producción de cambios en unidades: en un sandbox desechable se inyecta una plantilla de fallo y se comprueba que el modelo detecta el error de configuración antes de aplicar el cambio.
- Automatización de runbooks repetitivos en contenedores Linux: permisos incorrectos, unidades con rutas mal escritas o dependencias ausentes, donde el modelo propone el `chmod` o la edición de unidad adecuada sin romper invariantes de seguridad.
- Generación de parches asistida con evidencia: el campo de evidencia obliga al modelo a citar líneas exactas de la salida de herramientas, lo que permite pegarlas en un ticket de incidencia.
- Banco de pruebas de agentes SRE: sirve de referencia (19% → 38% de arreglos verificados) frente a modelos base o generales evaluados con el mismo prompt y cuantización.
- Formación y evaluación de operadores: las trazas de investigación y los diagnósticos se pueden revisar como ejemplos de razonamiento sobre logs.

## Benchmarks y rendimiento

Faultline-Bench, split de desarrollo: 40 plantillas de fallo, 5 semillas no vistas por plantilla, 200 ensayos por modelo, mismo prompt y servicio (Ollama, Q4_K_M). Intervalos de confianza del 95% por bootstrap agrupado sobre plantillas.

| Modelo | Causa raíz | Arreglo verificado |
|---|---|---|
| Qwen3.5-4B (base) | 55% [42, 66] | 19% [12, 28] |
| Faultline-4B | 62% [52, 71] | 38% [28, 49] |

Emparejado por plantilla, la tasa de arreglo verificado mejora +20 pp [+10, +30]. Un "arreglo verificado" implica ejecutar los comandos propuestos por el propio modelo como root en el sandbox y comprobar que el servicio pasa un health check estricto sin violar invariantes de seguridad (sin `chmod 777`, sin ejecutar el servicio como root).

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con pesos de 4B en Q4_K_M (repo de 2,9 GB), la inferencia cabe en tarjetas de consumo con 8-12 GB; el autor no publica cifras propias.
- GPU recomendadas: el autor no las especifica. El entrenamiento se realizó en 2× T4, lo que sugiere que la inferencia es viable en gama media.
- Cabe en GPU de consumo: no confirmado por el autor; por tamaño de pesos, sería esperable en RTX 3060/4060 12 GB o superiores, pero no hay medición publicada.
- Despliegue: Ollama mediante el `Modelfile` incluido (formato evaluado); también posible con llama.cpp por el GGUF, o aplicando el adaptador PEFT sobre Qwen/Qwen3.5-4B.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arreglo verificado (Faultline-Bench dev) | Licencia |
|---|---|---|---|---|
| Faultline-4B | 4B | no disponible | 38% | Apache-2.0 |
| Qwen3.5-4B (base) | 4B | no disponible | 19% | Apache-2.0 |
| `qwen3.5:35b-a3b` (profesor) | 35B MoE, activos no disponibles | no disponible | no evaluado en la tabla | no disponible |

No se dispone de comparaciones con otros modelos de diagnóstico SRE en la información proporcionada.

## Limitaciones y advertencias

- Evaluado solo en el split de desarrollo (plantillas de entrenamiento con semillas nuevas); no hay resultados en las 18 plantillas de test reservadas.
- Los fallos se inyectan en contenedores systemd; fallos de kernel, arranque o hardware quedan fuera de alcance.
- Tres plantillas de entrenamiento carecen de datos y los fallos que el profesor no supo resolver siguen siendo débiles.
- El modelo propone arreglos para revisión de un operador; Faultline los ejecuta únicamente en sandboxes desechables y así debería hacerse en producción.
- Como chat general rinde igual o peor que el base; depende del prompt de sistema del agente y de las cinco herramientas fijas.
- Solo inglés declarado; la calidad en otros idiomas no está documentada.
- La etapa de RL con GRPO no aportó mejora medible y se descartó.
- Riesgo de alucinación en evidencias: aunque el entrenamiento filtra citas literales, en inferencia nada garantiza que un fragmento citado aparezca en la salida real de las herramientas.
- Licencia Apache-2.0 apta para uso comercial, sujeta a las condiciones de la licencia del modelo base Qwen/Qwen3.5-4B.

## Enlaces

- Hugging Face: https://huggingface.co/vishwa173/Faultline-4B
- Repositorio del agente Faultline: https://github.com/Vishwa173/Faultline
- Tablas de resultados: https://github.com/Vishwa173/Faultline/tree/main/results
- Data card: https://github.com/Vishwa173/Faultline/blob/main/DATA_CARD.md
- Informe de la etapa GRPO: https://github.com/Vishwa173/Faultline/blob/main/results/2027-01-01-rl-grpo.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
