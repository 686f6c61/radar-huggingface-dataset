# romand001/nano-voice-agent-models

## Resumen

nano-voice-agent-models es un paquete de pesos ONNX en precisión `f32` publicado por el usuario romand001 para el proyecto nano-voice-agent, un asistente de voz para domótica. El paquete no contiene un único modelo generativo, sino seis clasificadores especializados construidos sobre encoders Ettin de 17M y 32M de parámetros (derivados de ModernBERT), distribuidos en dos arquitecturas de inferencia: un Agentic Loop de cuatro etapas y una Cascade de tres fases.

El problema que resuelve es el de la comprensión de intenciones en un entorno cerrado de casa inteligente: decidir si una frase debe activar al asistente, planificar la acción, seleccionar la entidad y el parámetro afectados, y elegir la respuesta hablada. Al trabajar con modelos de 17-32M de parámetros en lugar de LLM generativos, el conjunto mantiene latencias de decenas o centenas de milisegundos en CPU, lo que lo hace viable en dispositivos de borde.

Es relevante porque demuestra una alternativa práctica a los asistentes basados en LLM: modelos pequeños, entrenados con datos 100 % sintéticos y sin información personal, con licencia Apache-2.0 y artefactos exportados tanto a ONNX como a OpenVINO (el autor reporta diferencias máximas frente a ONNX en el orden de 10⁻⁶ a 10⁻⁴). La longitud de contexto no está documentada en la información disponible, aunque el backbone ModernBERT/Ettin suele soportar ventanas de 8K tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer tipo ModernBERT (backbones Ettin) con cabezales de clasificación por etapa; dos pipelines: Agentic Loop y 3-Stage Cascade |
| Parámetros totales | 17M (bundles `trigger` y `readout_selector`) y 32M (bundles `step_planner`, `param_selector`, `cascade_entity`, `cascade_action`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Pesos publicados en ONNX `f32`; exportación verificada a OpenVINO `f32`; no se documentan variantes cuantizadas (int8/fp16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`f32`), con artefactos OpenVINO verificados; tamaño total del repo 0.8 GB |

## Arquitectura y entrenamiento

El paquete se compone de seis bundles ONNX que actúan como clasificadores independientes. El Agentic Loop encadena `TriggerGate` (17M), `StepPlanner` (32M), `ParamSelector` (32M) y `ReadoutSelector` (17M); la Cascade sustituye la planificación por una fase de `EntitySelector` con reranker (32M) seguida de `ActionSelector` (32M) y `ReadoutSelector` (17M). Todos los backbones son encoders Ettin de jhu-clsp (`ettin-encoder-17m` y `ettin-encoder-32m`), derivados de la familia ModernBERT.

El entrenamiento se realizó íntegramente con episodios sintéticos generados de forma determinista a partir del catálogo `configs/demo_house_catalog.json`, compuesto por 8 habitaciones y 55 entidades. El particionado está agrupado para que comandos similares no aparezcan simultáneamente en entrenamiento y test. El autor declara cero emisiones privadas, cero nombres de hogares y cero salidas de LLM de terceros. No se documenta en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron fases de RLHF o DPO; al tratarse de clasificadores, no se espera un ajuste de preferencias al uso.

## Capacidades

- Detección de activación (TriggerGate): decide si un enunciado debe disparar el asistente, con una tasa de falsos descartes prematuros del 0,14 %.
- Planificación de acciones en varios pasos (StepPlanner) dentro del Agentic Loop.
- Selección de entidad y reranking de candidatos (EntitySelector con reranker) sobre un catálogo cerrado de 8 habitaciones y 55 entidades.
- Selección de acción y de parámetros de estado (ActionSelector, ParamSelector).
- Selección de respuesta hablada (ReadoutSelector), con una métrica de coincidencia de habla del 97,8-98,2 % en los conjuntos de evaluación.
- Control de escrituras no intencionadas: 98,0-99,0 % de episodios sin escrituras no deseadas.
- Inferencia en CPU con latencias de decenas de milisegundos por episodio.
- Exportación a ONNX y OpenVINO para despliegue en borde.
- No se documentan capacidades de generación libre de texto, visión, audio directo, tool calling genérico ni razonamiento matemático.

## Casos de uso

- Asistente de voz para domótica local: el pipeline completo recibe la transcripción del usuario y decide activación, acción, entidad y parámetro sobre el catálogo de la vivienda, ejecutando el comando sin salir del dispositivo.
- Control por voz en dispositivos de borde sin GPU: con backbones de 17-32M y latencias de 45,6 ms (P50, Cascade) a 105,7 ms (media, Agentic Loop) en CPU, cabe en Raspberry Pi o mini-PC y evita enviar audio a la nube.
- Enrutado previo a un LLM mayor: usar `TriggerGate` como filtro para descartar enunciados irrelevantes antes de invocar un modelo generativo, reduciendo coste y latencia del sistema completo.
- Automatización de escenas multi-paso: el Agentic Loop puede descomponer una orden compuesta (por ejemplo, apagar luces y bajar persianas en varias habitaciones) en pasos secuenciales mediante `StepPlanner`.
- Integración en pasarelas de hogar inteligente (Home Assistant, Matter): los clasificadores traducen lenguaje natural a acciones sobre entidades concretas, actuando como capa de intención entre el reconocedor de voz y el bus de dispositivos.
- Evaluación y prototipado de agentes compactos: el paquete sirve como referencia reproducible (checksums SHA-256, métricas held-out, datos sintéticos) para investigar arquitecturas de agente sin LLM generativo.
- Confirmación hablada determinista: `ReadoutSelector` elige la frase de respuesta a partir de plantillas, lo que permite auditar exactamente qué se va a decir al usuario antes de sintetizarlo.

## Benchmarks y rendimiento

El autor publica métricas sobre 400 episodios held-out del catálogo de demostración y sobre 5.363 filas de test para el TriggerGate compartido. No hay comparación con modelos externos en la información disponible.

| Pipeline / componente | Métrica | Valor |
|---|---|---|
| Agentic Loop (400 episodios) | Éxito completo | 90,2 % |
| Agentic Loop | Coincidencia de estado del mundo | 91,8 % |
| Agentic Loop | Coincidencia de habla | 98,2 % |
| Agentic Loop | Episodios sin escrituras no intencionadas | 99,0 % |
| Agentic Loop | Latencia media en CPU | 105,7 ms |
| 3-Stage Cascade (400 episodios) | Éxito completo | 94,2 % |
| 3-Stage Cascade | Coincidencia de estado del mundo | 95,8 % |
| 3-Stage Cascade | Coincidencia de habla | 97,8 % |
| 3-Stage Cascade | Episodios sin escrituras no intencionadas | 98,0 % |
| 3-Stage Cascade | Latencia P50 en CPU | 45,6 ms |
| TriggerGate (17M, 5.363 filas) | Exactitud de compuerta | 97,9 % |
| TriggerGate | F1 de acción | 94,8 % |
| TriggerGate | Tasa de descarte prematuro erróneo | 0,14 % |

| Bundle | Backbone | Tamaño (MB) | Diferencia máxima OpenVINO `f32` vs ONNX |
|---|---|---:|---:|
| `trigger` | ettin-encoder-17m | 68,3 | 5,25e-06 |
| `step_planner` | ettin-encoder-32m | 131,2 | 9,48e-06 |
| `param_selector` | ettin-encoder-32m | 134,6 | 5,95e-05 |
| `readout_selector` | ettin-encoder-17m | 70,1 | 2,12e-06 |
| `cascade_entity` | ettin-encoder-32m | 261,8 | 2,03e-05 |
| `cascade_action` | ettin-encoder-32m | 134,6 | 4,91e-04 |

## Requisitos de hardware

- VRAM estimada: los pesos están en `f32`; el bundle mayor (`cascade_entity`) ocupa 261,8 MB, por lo que el pipeline completo (Cascade, unos 530 MB de pesos, o Agentic Loop, unos 405 MB) cabe en memoria RAM de cualquier equipo actual sin necesidad de GPU.
- GPU recomendadas: no se requieren; el autor reporta latencias en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090) puede ejecutar los grafos ONNX o OpenVINO con latencias menores, pero no se aportan cifras.
- Cabe en GPU consumer: sí, y también en CPU de clase Raspberry Pi o mini-PC; no se aportan mediciones específicas por dispositivo.
- Opciones de despliegue: runtime ONNX (librería `onnx`) y OpenVINO para CPUs Intel; el proyecto expone CLI (`nano-voice-agent demo`) y simulador web (`nano-voice-agent web`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a clasificadores de este tamaño.
- Latencia y throughput estimados: 45,6 ms P50 por episodio en CPU para la Cascade y 105,7 ms de media en CPU para el Agentic Loop. El throughput no está documentado.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables de forma directa. Como referencia estructural, los backbones empleados proceden de la familia jhu-clsp Ettin, que son encoders de texto generalistas sin cabezales de agente.

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nano-voice-agent-models (este paquete) | 17M y 32M por bundle | No disponible | Clasificación de intención para domótica (agente de voz) | Apache-2.0 | ONNX en Hugging Face, código en GitHub |
| jhu-clsp/ettin-encoder-17m | 17M | No disponible | Encoder de texto generalista | No disponible en la información | Hugging Face |
| jhu-clsp/ettin-encoder-32m | 32M | No disponible | Encoder de texto generalista | No disponible en la información | Hugging Face |
| Asistentes basados en LLM generativo | Miles de millones | Decenas de miles de tokens | Comprensión y generación libre | Variable | Variable |

## Limitaciones y advertencias

- Dominio cerrado: los modelos se entrenaron exclusivamente sobre un catálogo sintético de 8 habitaciones y 55 entidades; fuera de ese catálogo el rendimiento no está garantizado y no se han publicado métricas de generalización a otras viviendas.
- Idioma único: solo inglés; cualquier enunciado en otro idioma queda fuera del ámbito declarado.
- Datos 100 % sintéticos: no hay exposición a lenguaje real de usuarios, por lo que pueden aparecer problemas de generalización ante variaciones de habla, ruido de transcripción o errores ASR no representados.
- No son modelos generativos: no producen texto libre, no tienen modo de razonamiento extendido y no soportan tool calling genérico; todas las respuestas de voz dependen de plantillas.
- No se documenta la longitud de contexto admitida; asumir ventanas de 8K como en ModernBERT es una inferencia, no un dato del autor.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución con atribución y aviso de licencia, sin restricción de campos de uso declarada.
- El paquete tiene 0 descargas y 0 likes en el momento de redactar la ficha y se creó el mismo día de la consulta: se trata de un artefacto recién publicado y sin validación externa independiente.
- Los benchmarks publicados son del propio autor sobre sus propios splits held-out; no hay réplica independiente.
- No se documenta si los pesos OpenVINO se publican en el repositorio o se derivan en tiempo de ejecución; el repositorio tiene 0,8 GB, superior a la suma de los seis bundles ONNX en `f32`, lo que sugiere artefactos adicionales no detallados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/romand001/nano-voice-agent-models
- Repositorio del proyecto: https://github.com/romand001/nano-voice-agent
- Backbones base: https://huggingface.co/jhu-clsp/ettin-encoder-17m y https://huggingface.co/jhu-clsp/ettin-encoder-32m
