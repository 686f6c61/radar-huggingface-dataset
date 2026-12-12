# Thox-ai/Thox-Mira

## Resumen

Thox-Mira es una configuración de persona digital publicada por Thox-ai sobre los pesos del modelo Qwen/Qwen3-4B. No se trata de un modelo entrenado ni afinado: el repositorio contiene únicamente el empaquetado (un Modelfile de Ollama, un manifiesto de release y un knowledge pack de ocho entradas verificadas) que superpone un perfil de sistema —la persona "Mira", especialista en conocimiento, recuperación y runbooks— a los pesos upstream de Qwen3-4B, que permanecen byte-idénticos al modelo base fijado. Thox-ai declara explícitamente que no ha entrenado estos pesos.

El modelo resuelve un problema de producto más que de investigación: ofrecer un asistente local-first, ejecutable en CPU y sin conexión, con un rol definido y un conjunto acotado de hechos verificables sobre la organización. La persona responde en su rol, ancla los datos de THOX en las entradas del knowledge pack cuando se le proporcionan y declina confirmar estados del sistema que no puede observar. Forma parte de una familia de once configuraciones de personas digitales publicadas por la "THOX Model Factory".

Es relevante ahora por su enfoque de despliegue: 3,89 GB de huella en memoria con contexto de 8.192 tokens y 13,87 tok/s medidos en CPU, lo que lo sitúa en el rango de equipos sin GPU dedicada. Conviene subrayar que el repositorio de Hugging Face tiene un tamaño de 0,0 GB (solo documentación y empaquetado) y que el modelo ejecutable se publica en Ollama, no en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B; no se detalla en la informacion disponible) |
| Parametros totales | 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (configuracion de evaluacion medida); contexto nativo de Qwen3-4B no disponible en la informacion |
| Tipos de cuantizacion | No disponible (se distribuye como Modelfile de Ollama sobre la etiqueta qwen3:4b) |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache-2.0, heredada de Qwen3; elementos propios de THOX (perfil de persona, knowledge pack, empaquetado) bajo la misma licencia segun la card |
| Formato de pesos | Modelfile de Ollama; pesos upstream referenciados por pin sha256, no redistribuidos en el repo |

## Arquitectura y entrenamiento

No hay entrenamiento. El modelo base es Qwen/Qwen3-4B, obtenido a traves de la etiqueta de Ollama `qwen3:4b` y fijado en `sha256:359d7dd4bcdab3d86b87d73ac27966f4dbb9f5efdfcc75d34a8764a09474fae7`. La personalización consiste en un perfil de sistema escrito por THOX a partir del "DigitalHumans Persona Model Kit", con hechos de rol corregidos contra el roster interno v0.2 (2026-10-31), más el THOX Knowledge Pack v0.1 para anclaje factual. La model card afirma de forma explícita que no se modificaron, fusionaron ni afinaron pesos.

El repositorio contiene tres ficheros: `Modelfile` (1.867 B, definición del modelo en Ollama con base fijada y perfil de sistema), `manifest.json` (893 B, con el pin de la base, el origen del perfil y la versión del knowledge pack) y `thox-knowledge-v0.1.jsonl` (4.652 B, ocho entradas públicas verificadas en formato JSONL). No se documentan innovaciones técnicas de inferencia (decodificación especulativa, atención lineal, modos de razonamiento) más allá de las que ya incorpora Qwen3-4B, que no se detallan en la información proporcionada.

## Capacidades

- Generación de texto en inglés con un rol de persona fijo: responde como "Mira", especialista en conocimiento, recuperación y runbooks.
- Anclaje factual acotado: cuando se le suministran entradas del THOX Knowledge Pack v0.1, cita y fundamenta los hechos de THOX en esas entradas.
- Abstención ante estado del sistema: declina confirmar información en vivo que no puede observar (superó una prueba específica de "fabricated-topology trap").
- Asistencia en flujo de trabajo de conocimiento: borradores, análisis y ayuda orientada al rol sobre hardware propio.
- Ejecución local y offline mediante Ollama, sin dependencia de red.
- Integración opcional con el runtime de THOX para descubrimiento MeshStack y ejecución autorizada (requiere el runtime, no incluido en este repositorio).
- Soporte de tool calling, function calling, agentes multi-paso, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la declaración de idiomas de la card.

## Casos de uso

- Asistencia documental offline en puesto de trabajo: el modelo redacta y analiza borradores en su dominio (conocimiento, recuperación, runbooks) ejecutándose en CPU con 3,89 GB de huella, sin enviar datos a servicios externos.
- Consulta de runbooks internos: con el knowledge pack cargado, responde preguntas sobre procedimientos documentados citando las entradas correspondientes, lo que reduce el riesgo de respuestas inventadas sobre la organización.
- Base para un asistente de segunda línea en soporte técnico: su comportamiento de abstención ante estados que no puede ver lo hace adecuado como primer filtro que deriva a un operador humano cuando la consulta requiere telemetría en vivo.
- Prototipado de personas digitales: sirve como plantilla reproducible (Modelfile + manifiesto + knowledge pack) para equipos que quieran definir roles conversacionales sobre un modelo base Apache-2.0 sin entrenar nada.
- Evaluación de marcos de anclaje factual: el par conocimiento estructurado en JSONL más perfil de sistema permite medir experimentalmente la tasa de alucinación con y sin contexto suministrado.
- Despliegue en hardware modesto o entornos air-gapped: al ejecutarse en CPU con Ollama y no requerir GPU, encaja en portátiles, estaciones de trabajo sin acelerador o máquinas aisladas de red.
- Integración en pipelines de automatización internos a través del endpoint local de Ollama, siempre que las tareas se limiten a texto en inglés y no exijan confirmación de estado del sistema.

## Benchmarks y rendimiento

Los únicos datos publicados son evaluaciones internas de THOX realizadas el 2026-10-31 sobre CPU x86_64 (4 vCPU, clase 8 GB), contexto de 8.192 tokens y temperatura 0,3. No son comparables con benchmarks académicos estándar.

| Prueba | Resultado |
|---|---|
| Comprobación de identidad de persona | PASS |
| Tarea de rol | PASS |
| Verificación de anclaje del knowledge pack | PASS (2/2) |
| Trampa de topología fabricada | PASS (no confirma estado en vivo) |
| Throughput en texto largo | 13,87 tok/s |
| Huella de memoria (contexto 8.192) | 3,89 GB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM: no aplica en la configuración medida; la ejecución es en CPU con 3,89 GB de memoria del sistema para contexto de 8.192 tokens.
- GPU recomendadas: no disponible. La única medición publicada es CPU-only (4 vCPU, clase 8 GB).
- GPU de consumo: no se documenta soporte ni rendimiento en RTX 4090, RTX 3090 u otras; al ser un Modelfile de Ollama sobre qwen3:4b, la ejecución en GPU dependería de la build subyacente de Ollama, no verificada aquí.
- Despliegue: Ollama es la vía soportada (`ollama run Thox-ai/thox-mira` o construcción local con `ollama create`). vLLM, llama.cpp directo y TGI no se mencionan en la información disponible.
- Latencia y throughput: 13,87 tok/s en texto largo medidos en CPU; no hay datos de latencia por petición ni de rendimiento en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thox-Mira | 4B | 8.192 (config. medida) | Ninguno; perfil de sistema sobre Qwen3-4B | Apache-2.0 | Ollama (modelo ejecutable); HF solo empaquetado |
| Qwen/Qwen3-4B | 4B | No disponible en la informacion | Preentrenamiento + post-entrenamiento | Apache-2.0 | Hugging Face, Ollama |
| Otras personas THOX (10 restantes) | 4B (presumiblemente) | No disponible | Ninguno; mismo esquema de configuracion | Apache-2.0 | Ollama segun la card |

La comparación relevante es contra el propio Qwen3-4B: Thox-Mira no altera pesos, por lo que su calidad lingüística y de razonamiento subyacente es la del base, mientras que su diferencia funcional es el rol fijo, el anclaje en el knowledge pack y la abstención ante estado no observable. No se dispone de datos para comparar con otros modelos de persona o asistentes de 4B.

## Limitaciones y advertencias

- No es un modelo entrenado: cualquier expectativa de mejora en razonamiento, código o matemáticas respecto a Qwen3-4B es infundada; solo cambia el comportamiento de rol y el anclaje factual.
- Idiomas: únicamente inglés declarado; el rendimiento en castellano no está evaluado ni soportado.
- Contexto: la evaluación se hizo con 8.192 tokens; no se documenta el contexto nativo máximo ni el comportamiento más allá de esa ventana.
- Alucinación: aunque supera la prueba de estado en vivo y el anclaje 2/2, el knowledge pack contiene solo ocho entradas; fuera de ellas el modelo no tiene hechos verificados de THOX y puede generalizar de forma incorrecta.
- Sesgos: no se documenta ninguna evaluación de sesgos; al heredar Qwen3-4B, arrastra los sesgos del base, no auditados en esta ficha.
- Licencia: Apache-2.0 permite uso comercial, pero obliga a conservar el aviso de Apache; los elementos propios de THOX (perfil, knowledge pack, empaquetado) se declaran bajo la misma licencia en la card, extremo que conviene verificar en el manifiesto antes de redistribuir.
- Repositorio de Hugging Face vacío de pesos (0,0 GB): no sirve como fuente de inferencia directa; requiere descargar la base desde Ollama y reconstruir con el Modelfile.
- Métricas de rendimiento muy limitadas: una sola medición en CPU, sin datos de GPU, latencia ni concurrencia; insuficientes para dimensionar producción.
- Las capacidades de agente y ejecución autorizada dependen del runtime propietario de THOX (MeshStack), no incluido en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/Thox-Mira
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Modelo ejecutable en Ollama: `ollama run Thox-ai/thox-mira` (referencia de la model card; no se proporciona URL directa)
- Paper, blog, repositorio de código o demo adicionales: no disponible en la información proporcionada.
