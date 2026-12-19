# Thox-ai/Thox-THOXY

## Resumen

Thox-THOXY es una configuracion de persona digital publicada por Thox-ai sobre los pesos de Qwen/Qwen3-4B. No se trata de un modelo entrenado desde cero ni de un fine-tuning: el repositorio contiene el empaquetado (Modelfile, manifiesto y Knowledge Pack v0.1) y el modelo ejecutable se distribuye en Ollama como `Thox-ai/thox-thoxy`, con pesos byte a byte identicos al modelo base fijado. La persona corresponde a THOXY, guia de la plataforma THOX, especializada en orientacion de producto y onboarding.

El interes practico esta en que demuestra un patron de despliegue "configuration-derived": reutilizar un modelo abierto de 4B parametros y anadirle identidad, prompt de sistema y una base de conocimiento empaquetada para obtener un asistente de dominio especifico sin coste de entrenamiento. El artefacto publicado es una cuantizacion Q4_K_M de 2,50 GB, pensada para ejecutarse en dispositivos THOX (ThoxMini y ThoxClip, placa Allwinner A733 con 12 GB de RAM) con una ventana de contexto configurada de 32.768 tokens.

La relevancia actual es doble: por un lado, muestra que un modelo de 4B puede alcanzar un 88,0% en GSM8K y un 88,7% en ARC-Challenge en formato cuantizado Q4_K_M; por otro, expone con transparencia las limitaciones del enfoque, con solo un 41,8% de llamadas nativas a herramientas y un 29,5% de coincidencia exacta en el conjunto de evaluacion de function calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-4B); no disponible el detalle interno en la informacion proporcionada |
| Parametros totales | No disponible de forma explicita; el modelo base es Qwen3-4B |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens (configuracion para dispositivos THOX) |
| Tipos de cuantizacion | Q4_K_M (unico tamano publicado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, distribuido via Ollama (`Thox-ai/thox-thoxy:latest`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3-4B, un transformer decoder-only de la familia Qwen3, con soporte de modo de razonamiento mediante etiquetas think. Thox-THOXY no modifica los pesos: el autor declara explicitamente que THOX no entreno estos pesos y que son byte a byte identicos al modelo base fijado, con un perfil de sistema de persona superpuesto. El repositorio de Hugging Face es, por tanto, un paquete de configuracion (Modelfile, manifiesto y Knowledge Pack v0.1) y no un checkpoint nuevo.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO, porque el proceso de entrenamiento corresponde integramente al modelo base Qwen3-4B y no se detalla en la model card. La innovacion tecnica del artefacto es de empaquetado: una persona configurada con perfil de rol, prompt de sistema y una base de conocimiento que permite fundamentar hechos de THOX cuando se le proporcionan las entradas correspondientes, y que le instruye para no confirmar estado de sistemas en vivo que no puede observar. El autor indica que es una de once configuraciones de persona digital liberadas por THOX Model Factory y que comparte fichero de pesos (SHA256 `3e4cb14174460404...`) con `Thox-ai/thoxagent-core-4b`.

## Capacidades

- Generacion de texto en ingles con rol de persona definido (guia de plataforma THOX, orientacion de producto y onboarding).
- Razonamiento matematico y de sentido comun medido en GSM8K (88,0%), MATH niveles 1-4 (75,3%) y ARC-Challenge (88,7%).
- Modo de razonamiento con etiquetas think, activado durante la evaluacion estandar del autor.
- Llamada a herramientas nativa en formato function calling, con un 41,8% de llamadas nativas emitidas y un 29,5% de coincidencia exacta sobre 146 prompts retenidos.
- Capacidad de abstenerse de llamar a herramientas cuando ninguna encaja: 100,0% en el conjunto de 100 preguntas sin herramienta aplicable.
- Fundamentacion en una base de conocimiento empaquetada (THOX Knowledge Pack v0.1) y rechazo explicito a confirmar estado de sistemas en vivo que no puede ver.
- Ejecucion local-first y on-device en dispositivos THOX con Ollama.
- No se documentan capacidades de vision, audio ni soporte multilingue distinto del ingles.

## Casos de uso

- Onboarding de usuarios de la plataforma THOX: el modelo responde en el rol de guia de producto, con el perfil de persona THOXY y el Knowledge Pack v0.1 como fuente de hechos, lo que permite respuestas consistentes sobre flujos de alta y configuracion inicial sin entrenar un modelo nuevo.
- Asistente de soporte de primer nivel en local: al ejecutarse en Ollama sobre un dispositivo ThoxMini o ThoxClip con 12 GB de RAM, puede atender consultas de producto sin enviar datos a la nube, con un pico de memoria medido de 7.427 MB.
- Punto de partida para asistentes de dominio con marca propia: el patron de configuracion (pesos Qwen3-4B + prompt de sistema + knowledge pack) permite clonar el enfoque para otras personas o dominios cambiando solo la configuracion, sin coste de fine-tuning.
- Evaluacion de fiabilidad en function calling antes de integrar agentes: los datos publicados (41,8% de llamadas nativas, 29,5% de coincidencia exacta, 100% de absteccion cuando no hay herramienta) sirven para decidir si el modelo es apto para un pipeline de agentes o si requiere validacion adicional en el cliente.
- Razonamiento matematico asistido en entornos sin GPU: con 88,0% en GSM8K y 75,3% en MATH L1-4 en Q4_K_M, puede usarse para resolver problemas escolares o de calculo administrativo en local, asumiendo respuestas largas (mediana de 1.045 tokens en GSM8K y 1.438 en MATH).
- Prototipado de experiencias de "humano digital": el modelo sirve como base para demos de personajes sinteticos con rol documentado, util en investigacion sobre percepcion de personas digitales y en pruebas de producto de la propia plataforma THOX.
- Despliegue en dispositivos de borde con contexto largo: la ventana configurada de 32.768 tokens permite mantener conversaciones multi-turno o adjuntar documentacion extensa en un equipo de placa Allwinner A733, con un throughput medido de 8,34 tok/s en CPU para generacion de texto largo.

## Benchmarks y rendimiento

Evaluacion estandar THOX ejecutada el 2026-12-03 sobre el modelo publicado en Ollama, 150 items por conjunto, ollama 0.40.17, modo de razonamiento activado, semilla por item y prompt de sistema plano (se sustituye el prompt de persona de la pagina, por lo que mide pesos, plantilla y ajustes). El autor advierte que el modelo base no ha sido evaluado todavia y que con 150 items la incertidumbre es de aproximadamente ±4 puntos (±7 con 50 items).

| Test | Base | Thox-THOXY |
|---|---|---|
| GSM8K accuracy | no medido | 88,0% |
| MATH L1-4 accuracy | no medido | 75,3% |
| ARC-Challenge accuracy | no medido | 88,7% |
| Tool calls: llamada nativa emitida | no medido | 41,8% |
| Tool calls: coincidencia exacta | no medido | 29,5% |
| Sin llamada cuando ninguna herramienta encaja | no medido | 100,0% |
| GSM8K mediana de tokens de respuesta | no medido | 1.045 |
| MATH mediana de tokens de respuesta | no medido | 1.438 |
| ARC mediana de tokens de respuesta | no medido | 970 |

Rendimiento adicional declarado por el autor (medido el 2026-10-31 en CPU): 8,34 tok/s en generacion de texto largo y huella de 3,89 GB. No hay datos de MMLU, HumanEval ni comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: el fichero Q4_K_M ocupa 2,50 GB (2.497.280.480 bytes); el pico de RAM medido en dispositivo THOX es de 7.427 MB con contexto de 32.768 tokens.
- GPU recomendadas: no se especifican en la informacion disponible; el artefacto esta orientado a CPU y a dispositivos de borde (placa Allwinner A733 con 12 GB de RAM).
- Cabe en GPU de consumo: no hay datos especificos, pero por tamano del fichero (2,50 GB en Q4_K_M) es compatible con tarjetas de 8 GB o superiores en teoria; no confirmado por el autor.
- Opciones de despliegue: Ollama (probado en la version 0.40.17 con `ollama run Thox-ai/thox-thoxy`), llama.cpp y GGUF como formato de pesos.
- Latencia y throughput: 8,34 tok/s en generacion de texto largo medido en CPU (2026-10-31). No se publican cifras de latencia por peticion ni throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thox-THOXY | Qwen3-4B (4B, no explicito) | 32.768 | GSM8K 88,0%; MATH L1-4 75,3%; ARC-C 88,7% | Apache 2.0 | Hugging Face (empaquetado) y Ollama |
| Qwen/Qwen3-4B | 4B | No disponible en esta ficha | No medido en la evaluacion THOX | Apache 2.0 | Hugging Face |
| Thox-ai/thoxagent-core-4b | Mismos pesos (SHA256 compartido) | 32.768 | Mismos resultados (pesos compartidos) | Apache 2.0 | Ollama |

La comparativa se limita al modelo base y al modelo hermano de la misma familia, ya que no se han publicado datos de otros modelos de 4B en la informacion disponible. Cabe senalar que Thox-THOXY y thoxagent-core-4b sirven el mismo fichero de pesos y difieren solo en nombre, prompt de sistema y ajustes.

## Limitaciones y advertencias

- No es un modelo entrenado: los pesos son identicos a Qwen/Qwen3-4B; cualquier mejora de comportamiento proviene de la configuracion, no del aprendizaje.
- El rendimiento en function calling es bajo en coincidencia exacta (29,5%) y moderado en emision de llamadas nativas (41,8%); no es adecuado para pipelines de agentes que exijan precision alta sin validacion adicional.
- Solo soporta ingles; no hay soporte multilingue documentado.
- Evaluacion con conjuntos pequenos (150 items, ±4 puntos) y en un unico equipo; el autor recomienda tratar cifras cercanas como empates.
- Las afirmaciones de la seccion "About this model" proceden de una tarjeta anterior y no fueron re-medidas para esta pagina, segun el propio autor.
- Las medianas de tokens de respuesta son altas (970-1.438 tokens), lo que implica coste y latencia elevados en el modo de razonamiento activado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo declara no confirmar estado de sistemas en vivo, pero no hay evaluacion de fidelidad factual fuera del Knowledge Pack.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales de la persona THOXY.
- El repositorio de Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de repo de 0,0 GB, lo que confirma que solo contiene empaquetado y no los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/Thox-THOXY
- Modelo en Ollama: https://ollama.com/Thox-ai/thox-thoxy
- Modelo hermano (mismos pesos): https://ollama.com/Thox-ai/thoxagent-core-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
