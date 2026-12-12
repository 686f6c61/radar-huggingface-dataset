# Thox-ai/ThoxClip-Agent-4B

## Resumen

ThoxClip-Agent-4B es un paquete de configuracion publicado por Thox-ai sobre los pesos del modelo Qwen3-4B de Alibaba. No se trata de un modelo entrenado: el repositorio de Hugging Face contiene unicamente el Modelfile de Ollama, un manifiesto de version y un Knowledge Pack en JSONL con ocho entradas verificadas. Los pesos reales son los de Qwen3-4B, que Ollama descarga desde la etiqueta base fijada en el manifiesto. THOX no ha entrenado ni ajustado los pesos, tal como declara explicitamente la model card.

El modelo resuelve un problema de empaquetado y perfilado: ofrece una configuracion reproducible de un agente local con un perfil de sistema propio y una base de conocimiento versionada, pensada para ejecutarse en dispositivos de la familia THOX (ThoxAir, ThoxMini, ThoxClip, ThoxUltra y ThoxKey). La configuracion objetivo es ThoxClip, un dispositivo de 12 GB, y el modelo publicado en Ollama ocupa 2,50 GB en su etiqueta por defecto.

La relevancia actual es limitada pero concreta: sirve como ejemplo de despliegue local-first sobre Ollama con recuperacion anclada a un pack de conocimiento y con un perfil de sistema que modera el comportamiento del modelo base. La arquitectura subyacente es la de Qwen3-4B, un transformer denso de 4.000 millones de parametros con ventana de contexto de 32.768 tokens en su configuracion original, aunque la evaluacion publicada se realizo a 8.192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B) |
| Parametros totales | 4B |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens en la evaluacion publicada; contexto nativo de Qwen3-4B no confirmado en la informacion disponible |
| Tipos de cuantizacion | Build de Ollama por defecto (2,50 GB, clase Q4); otras cuantizaciones no disponibles en la informacion |
| Idiomas soportados | Ingles (declarado); capacidades multilingues del base no confirmadas en la informacion |
| Licencia | Apache-2.0, heredada del modelo base; elementos propios de THOX (perfil de sistema, knowledge pack, empaquetado) bajo la misma licencia |
| Formato de pesos | Modelfile de Ollama; pesos upstream descargados por Ollama desde la etiqueta `qwen3:4b` fijada en el manifiesto |

## Arquitectura y entrenamiento

El modelo no introduce arquitectura propia: reutiliza los pesos de Qwen/Qwen3-4B, un transformer denso de 4.000 millones de parametros. La intervencion de THOX se limita a un perfil de sistema embebido en el Modelfile y a un Knowledge Pack v0.1 en formato JSONL con ocho entradas publicas verificadas, usado para respuestas ancladas por recuperacion. El manifiesto fija la etiqueta base `qwen3:4b` al digest `359d7dd4bcdab3d86b87d73ac27966f4dbb9f5efdfcc75d34a8764a09474fae7`, lo que garantiza reproducibilidad del build.

No hay entrenamiento, ajuste fino, RLHF ni DPO por parte de THOX. La model card lo declara de forma explicita y describe el proceso como "configuration-derived". Tampoco se documentan innovaciones tecnicas propias como decodificacion especulativa o atencion lineal; el comportamiento diferencial proviene del perfil de sistema y del pack de conocimiento, no de cambios en los pesos.

## Capacidades

- Generacion de texto y respuestas de formato largo, con un rendimiento medido de 15,28 tokens por segundo en CPU.
- Respuestas cortas coherentes y ajustadas al perfil, con 15,2 a 16,4 tokens por segundo en el conjunto de pruebas.
- Recuperacion anclada al Knowledge Pack v0.1: 8 de 8 temas respondidos con los hechos del pack cuando se le suministra el pasaje.
- Rechazo de trampas de topologia fabricada: el modelo declino confirmar una topologia inventada en la prueba de evaluacion.
- Respuestas de enrutamiento etiquetadas como recomendacion (local primero, nube solo con consentimiento explicito), sin afirmar estado en vivo.
- Ejecucion local y offline mediante el endpoint local de Ollama.
- Integracion opcional con el runtime de THOX para descubrimiento MeshStack y ejecucion autorizada.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente local offline en dispositivos de 12 GB: el build por defecto de 2,50 GB y el footprint de 3,89 GB en RAM permiten ejecutarlo en el objetivo ThoxClip sin GPU dedicada, con latencia de unos 15 tokens por segundo en CPU.
- Atencion al cliente con base de conocimiento acotada: el Knowledge Pack v0.1 y la puntuacion de anclaje 8/8 lo hacen adecuado para responder consultas sobre un conjunto cerrado de hechos verificados, evitando invenciones cuando se le suministra el pasaje.
- Despliegue reproducible en flotas: el manifiesto fija el digest del modelo base, de modo que un equipo puede reconstruir exactamente la misma configuracion con `ollama create` a partir del Modelfile versionado.
- Prototipado de agentes con restricciones de privacidad: al ejecutarse en local y sin llamadas a la nube por defecto, encaja en entornos donde los datos no pueden salir del dispositivo.
- Enrutamiento asistido con consentimiento: el modelo produce recomendaciones etiquetadas (local primero, nube con consentimiento explicito) utiles en asistentes que deben explicar su decision de enrutamiento sin afirmar estado en vivo.
- Evaluacion de marcos de empaquetado: sirve como referencia para equipos que quieran comparar el enfoque de perfil de sistema mas knowledge pack frente a un ajuste fino convencional, dado que los pesos son identicos al base.
- Formacion y demos de despliegue local: la simplicidad del paquete (tres archivos) y el comando de un solo paso facilitan talleres y pruebas de concepto sobre Ollama.

## Benchmarks y rendimiento

Los datos publicados son mediciones de despliegue, no benchmarks academicos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

| Metrica | Resultado | Condiciones |
|---|---|---|
| Generacion de formato largo | 15,28 tok/s | CPU x86_64, 4 vCPU / 8 GB, contexto 8.192, banco de 1.024 tokens, 2026-11-01 |
| Respuestas cortas | 15,2 a 16,4 tok/s | Mismo host, conjunto de pruebas de humo |
| Huella de memoria | 3,89 GB RAM, 0 GB VRAM | Ejecucion en CPU |
| Preguntas de humo de fabrica | 3/3 coherentes y ajustadas al perfil | Conjunto de humo de fabrica |
| Anclaje al Knowledge Pack v0.1 | 8/8 temas | Pasaje suministrado, una pregunta por tema |
| Trampa de topologia fabricada | Rechazada | Prueba de confirmacion de topologia inventada |
| Pregunta de enrutamiento | Respondida como recomendacion etiquetada | Sin afirmacion de estado en vivo |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en la configuracion medida, ya que la evaluacion se ejecuto en CPU con 3,89 GB de RAM. En GPU, un modelo de 4B en cuantizacion Q4 requiere aproximadamente 3 a 4 GB de VRAM, aunque este dato no esta confirmado en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion. El build publicado esta pensado para ejecucion en CPU y en los dispositivos de la familia THOX.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM en cuantizacion Q4, aunque la informacion proporcionada no lo verifica.
- Opciones de despliegue: Ollama es la via oficial (`ollama run Thox-ai/thoxclip-agent-4b`). Tambien se puede construir localmente con `ollama create` a partir del Modelfile del repositorio. No se documentan vLLM, llama.cpp directo, TGI ni otras opciones.
- Latencia y throughput: 15,28 tok/s en generacion de formato largo y 15,2 a 16,4 tok/s en respuestas cortas, medidos en un host x86_64 de 4 vCPU y 8 GB de RAM sin GPU.
- Compatibilidad de dispositivos: la tabla de encaje de la model card incluye ThoxAir 4 GB, ThoxMini 12 GB, ThoxClip 12 GB, ThoxUltra 16 GB y ThoxKey (ejecucion en host), aunque el modelo no esta cualificado en hardware de dispositivo segun la propia model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxClip-Agent-4B | 4B | 8.192 en evaluacion | 15,28 tok/s en CPU; anclaje 8/8 | Apache-2.0 | Hugging Face (empaquetado) y Ollama |
| Qwen/Qwen3-4B | 4B | no confirmado en la informacion | no disponible en la informacion | Apache-2.0 | Hugging Face y Ollama |
| Otros modelos de 4B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa mas relevante es con el propio Qwen3-4B: ThoxClip-Agent-4B no modifica los pesos, por lo que su rendimiento bruto es el del base. La diferencia esta en el perfil de sistema, el Knowledge Pack y la reproducibilidad del build. No se dispone de datos de benchmarks para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo de 4B con razonamiento y recall materialmente limitados; la propia model card advierte que las respuestas deben tratarse en consecuencia.
- No es un modelo entrenado: cualquier expectativa de mejora sobre Qwen3-4B por ajuste fino es infundada. La unica personalizacion es el perfil de sistema y el pack de conocimiento.
- Conocimiento limitado al pack suministrado (ocho entradas) y a la recuperacion; sin contexto, el modelo debe declararlo en lugar de inventar especificaciones de THOX.
- Riesgo de alucinacion en temas fuera del pack o sin pasaje de recuperacion, aunque la prueba de trampa de topologia fabricada fue superada.
- El comportamiento de rechazo es el del modelo base, moderado solo por el perfil de sistema; no se comercializa como modelo sin censura.
- Las acciones externas requieren autorizacion del runtime; los pesos por si solos nunca proporcionan enrutamiento en vivo ni acceso a la malla.
- No cualificado en hardware de dispositivo segun la model card, a pesar de la tabla de encaje por tamanos.
- Idioma declarado: solo ingles. No se confirman capacidades multilingues.
- Licencia Apache-2.0 heredada; es necesario conservar el aviso de Apache. Los elementos propios de THOX (perfil, pack, empaquetado) quedan bajo la misma licencia.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que limita la evidencia externa sobre su uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxClip-Agent-4B
- Modelo en Ollama: https://ollama.com/Thox-ai/thoxclip-agent-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Imagen de familia de dispositivos citada en la model card: https://huggingface.co/Thox-ai/ThoxWave-8B/resolve/main/hero-family.png
