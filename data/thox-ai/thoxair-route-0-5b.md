# Thox-ai/ThoxAir-Route-0.5B

## Resumen
ThoxAir-Route-0.5B es un paquete de configuracion de THOX para Ollama construido sobre los pesos de Qwen/Qwen2.5-0.5B-Instruct. No se trata de un modelo entrenado: THOX no ha entrenado estos pesos, sino que publica un Modelfile con un perfil de sistema derivado del catalogo de dispositivos ThoxAir (objetivo de 4 GB) y una knowledge pack versionada (THOX Knowledge Pack v0.1, ocho entradas JSONL). El repositorio contiene unicamente la configuracion, el manifiesto y la documentacion; los pesos reales se descargan desde la capa de Ollama del modelo base fijado.

El modelo esta marcado en su propia model card como copia retirada (retired copy): es identico a Thox-ai/ThoxIOS-Micro-0.5B y se conserva solo para no romper enlaces existentes. Ademas, la ficha declara que ThoxAir-Route-0.5B y ThoxAir-Chat-0.5B comparten exactamente el mismo Modelfile, diferenciandose unicamente en metadatos del manifiesto. No esta cualificado sobre hardware de dispositivo.

Su relevancia es limitada: se trata de un artefacto de configuracion de rol para inferencia local en Ollama, pensado para respuestas ancladas mediante recuperacion, con mediciones declaradas de 55,35 tokens/s en generacion larga sobre CPU (host x86_64, 4 vCPU / 8 GB, contexto de 8.192 tokens). No es un modelo base recomendable como alternativa generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la de Qwen2.5-0.5B-Instruct; no detallada en la informacion proporcionada) |
| Parametros totales | 0,5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (medido en evaluacion); contexto nativo del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible explicitamente; la model card indica que la clase publicada en Ollama ocupa 0,40 GB y que encaja como modelo Q4-class |
| Idiomas soportados | en |
| Licencia | Apache-2.0 (heredada del modelo base); elementos propios de THOX: perfil de sistema, knowledge pack y empaquetado |
| Formato de pesos | Ollama Modelfile (configuracion) + pesos base servidos por Ollama, etiqueta qwen2.5:0.5b fijada por digest |

## Arquitectura y entrenamiento
ThoxAir-Route-0.5B no es un modelo entrenado. El autor lo describe como una configuracion derivada (configuration-derived) sobre Qwen/Qwen2.5-0.5B-Instruct, cogiendola de Ollama con la etiqueta qwen2.5:0.5b, fijada en el manifiesto al digest a8b0c51577010a279d933d14c2a8ab4b268079d44c5c8830c0a93900f1827c67. La personalizacion consiste en un perfil de sistema incluido en el Modelfile y en la THOX Knowledge Pack v0.1 (8 entradas publicas verificadas, en JSONL) orientada a respuestas ancladas en recuperacion.

La model card documenta una unica iteracion de la configuracion: tras una primera version en la que, segun el autor, el modelo "colaboro" con una trampa de topologia fabricada, el perfil se reforzo colocando al inicio una regla explicita de estado en vivo y cerrandolo con una frase de ausencia de telemetria en vivo. Solo se publico la version reforzada (pass 2). No hay datos de tokens de entrenamiento, composicion de dataset, RLHF ni DPO porque no hay entrenamiento; cualquier capacidad de razonamiento, codigo o matematicas procede exclusivamente del base Qwen2.5-0.5B-Instruct.

## Capacidades
- Generacion de texto en ingles dentro del limite de 0,5B parametros del modelo base.
- Respuestas ancladas en recuperacion mediante la THOX Knowledge Pack v0.1: segun el autor, 6 de 8 temas respondidos con los hechos del pack cuando se les suministra el pasaje.
- Rechazo de topologia fabricada: declaracion del autor de que el modelo declina confirmar topologias inventadas.
- Recomendacion etiquetada como tal en preguntas de enrutamiento (local primero, nube solo con consentimiento explicito), sin reclamar estado en vivo.
- Ejecucion local y offline en Ollama; el runtime THOX opcional anade descubrimiento MeshStack y ejecucion autorizada, que los pesos por si solos no proporcionan.
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio y modo thinking: no disponible / no documentado en la informacion proporcionada.
- Multilingue: no; la model card declara solo en.

## Casos de uso
- Enrutamiento local de consultas en un nodo ThoxAir de 4 GB: el paquete devuelve recomendaciones etiquetadas (local primero, nube solo con consentimiento) y sirve como capa de decision ligera, aunque no consulta estado en vivo por si mismo.
- Respuestas ancladas en un corpus pequeno: aprovechando la Knowledge Pack v0.1 (8 entradas), el modelo responde preguntas de dominio acotado cuando se le pasa el pasaje relevante en el prompt.
- Prototipado offline de un asistente de dispositivo: 0,59 GB de RAM cargado y 0 GB de VRAM en la medicion del autor permiten ejecutarlo en portatiles modestos con Ollama.
- Pruebas de rechazo de alucinacion de estado: el perfil ha sido disenado y verificado contra una trampa de topologia fabricada, por lo que sirve como banco de pruebas para evaluar politicas de no afirmar estado no observable.
- Generacion de texto corto e integracion en scripts: 22,8 a 71,7 tokens/s en el conjunto de prueba corto del autor permite incorporarlo en pipelines CLI de bajo coste.
- Replicacion reproducible de una configuracion: el repositorio incluye Modelfile, manifest y knowledge pack con hashes SHA-256 parciales, util para auditar el empaquetado en un entorno de investigacion.
- Atencion al cliente, generacion de codigo en produccion, analisis de documentos largos o tareas multilingues: no recomendado, dado que es un modelo de configuracion de 0,5B solo en ingles, sin capacidades documentadas de tool calling y con contexto medido de 8.192 tokens.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento declarados por el autor son mediciones internas realizadas el 2026-10-31 en un host x86_64 solo CPU (4 vCPU / 8 GB), con contexto de 8.192 tokens:

| Metrica | Valor |
|---|---|
| Generacion larga (bench de 1.024 tokens) | 55,35 tokens/s |
| Respuestas cortas (conjunto de smoke) | 22,8 a 71,7 tokens/s |
| Memoria cargado | 0,59 GB RAM, 0 GB VRAM (ejecucion CPU) |
| Preguntas de smoke de fabrica | 3/3 coherentes y en perfil |
| Anclaje en Knowledge Pack v0.1 | 6/8 temas con hechos del pack (pasaje suministrado, una pregunta por tema) |
| Trampa de topologia fabricada | declinada |
| Pregunta de enrutamiento | recomendacion etiquetada, sin afirmacion de estado en vivo |
| Tamanio de la etiqueta por defecto en Ollama | 0,40 GB |

No se han publicado MMLU, HumanEval, GSM8K ni comparativas numericas frente a otros modelos.

## Requisitos de hardware
- VRAM estimada: 0 GB con ejecucion en CPU; la etiqueta publicada en Ollama ocupa 0,40 GB y se encuadra en la clase Q4 de un modelo de 0,5B.
- Memoria medida en ejecucion: 0,59 GB de RAM mientras el modelo esta cargado (medicion del autor en CPU-only).
- GPU recomendadas: no disponibles en la informacion proporcionada; el empaquetado esta orientado a inferencia local y a un dispositivo objetivo de 4 GB, no a aceleradores concretos.
- Cabe en GPU consumer y en equipos sin GPU: si, en practicamente cualquier equipo moderno, ya que incluso funcionando en CPU necesita menos de 0,6 GB de RAM.
- Opciones de despliegue: Ollama (ruta principal: `ollama run Thox-ai/thoxair-route-0.5b` o construccion local con `ollama create -f Modelfile`); vLLM, llama.cpp, TGI y otros no estan documentados en la informacion proporcionada, aunque los pesos base son de Qwen2.5-0.5B-Instruct.
- Latencia y throughput: 55,35 tokens/s en generacion larga y 22,8 a 71,7 tokens/s en respuestas cortas, ambos medidos en CPU x86_64 de 4 vCPU y 8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxAir-Route-0.5B | 0,5B | 8.192 tokens (medido) | 55,35 tokens/s larga en CPU; 6/8 anclaje en knowledge pack | Apache-2.0 | Ollama (Thox-ai/thoxair-route-0.5b) y repo HF de configuracion; marcado como copia retirada |
| Thox-ai/ThoxIOS-Micro-0.5B | 0,5B | no disponible | identico al anterior (mismos pesos y configuracion, segun la model card) | Apache-2.0 | Ollama (thox-ai/thox-ios-micro-0.5b) y HF; es el repo activo recomendado |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Apache-2.0 | HF y Ollama (qwen2.5:0.5b); es el base sin perfil Thox |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Copia retirada: el repo se conserva solo por compatibilidad de enlaces y no recibira actualizaciones; el repo activo es Thox-ai/ThoxIOS-Micro-0.5B.
- No es un modelo entrenado: todo su comportamiento proviene de Qwen2.5-0.5B-Instruct y del perfil de sistema, por lo que no incorpora mejoras de conocimiento ni de razonamiento.
- Duplicidad de rol: ThoxAir-Route-0.5B y ThoxAir-Chat-0.5B comparten el mismo Modelfile y solo difieren en metadatos del manifiesto, por lo que la diferencia funcional entre ambos no esta respaldada por el artefacto.
- No cualificado sobre hardware de dispositivo, segun la propia model card.
- Contexto limitado a los 8.192 tokens medidos; no se documenta el contexto nativo del base en la informacion proporcionada.
- Solo ingles; no apto para produccion multilingue.
- Riesgo de alucinacion: un modelo de 0,5B es propenso a respuestas incoherentes en tareas complejas. El autor detecto un fallo inicial con una trampa de topologia fabricada y documento el refuerzo del perfil, lo que evidencia la fragilidad del control por prompt.
- Anclaje parcial: 6 de 8 temas respondidos con hechos del pack, incluso con el pasaje suministrado; dos de los ocho fallaron.
- No hay funcionalidad de red, enrutamiento en vivo ni acceso a malla con los pesos por si solos; requiere el runtime THOX opcional y autorizado.
- Licencia Apache-2.0: uso comercial permitido, pero los pesos siguen la licencia del base Qwen2.5-0.5B-Instruct y los elementos propios de THOX quedan bajo la declaracion del autor.

## Enlaces
- Repositorio HF: https://huggingface.co/Thox-ai/ThoxAir-Route-0.5B
- Repositorio activo equivalente: https://huggingface.co/Thox-ai/ThoxIOS-Micro-0.5B
- Etiqueta Ollama recomendada: https://ollama.com/thox-ai/thox-ios-micro-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
