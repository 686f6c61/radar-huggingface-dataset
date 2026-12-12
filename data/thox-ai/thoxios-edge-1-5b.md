# Thox-ai/ThoxIOS-Edge-1.5B

## Resumen

ThoxIOS-Edge-1.5B es un empaquetado del modelo Qwen2.5-1.5B-Instruct de Alibaba, publicado por Thox-ai como parte de su familia de dispositivos THOX. No se trata de un modelo entrenado desde cero ni de un fine-tuning: THOX no ha entrenado estos pesos. Lo que aporta el repositorio es una configuracion (Modelfile de Ollama, manifiesto de release y un Knowledge Pack versionado) que fija el modelo base y le anade un perfil de sistema orientado a asistencia local y enrutamiento dentro de la configuracion iOS de THOX.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-1.5B-Instruct, con 1.5 mil millones de parametros y una ventana de contexto de 32.768 tokens en el modelo base. El objetivo declarado es la inferencia local y offline en hardware modesto, con un objetivo de entrega en formato GGUF Q4_K_M para dispositivos moviles, aunque el autor indica explicitamente que no esta cualificado en hardware de dispositivo.

Su relevancia es acotada: es un ejemplo de empaquetado "configuration-derived" (configuracion sobre pesos ajenos) para despliegue local-first, con metricas de rendimiento medidas en CPU y un enfoque de grounding mediante un pack de conocimiento de solo ocho entradas verificadas. Para evaluacion practica de modelos, conviene tratarlo como lo que es: Qwen2.5-1.5B-Instruct con un system prompt y un corpus de recuperacion concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.5B |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens en la evaluacion publicada; el modelo base soporta hasta 32.768 |
| Tipos de cuantizacion | Q4_K_M (build servido en Ollama); otras cuantizaciones del base no documentadas en la ficha |
| Idiomas soportados | en (ingles declarado) |
| Licencia | Apache-2.0, heredada del modelo base; elementos propios de THOX: perfil de sistema, knowledge pack y empaquetado |
| Formato de pesos | Ollama Modelfile; el repositorio solo contiene empaquetado y documentacion (Modelfile, manifest.json, thox-knowledge-v0.1.jsonl) |

## Arquitectura y entrenamiento

No hay entrenamiento por parte de THOX. El modelo base es Qwen/Qwen2.5-1.5B-Instruct, obtenido via la etiqueta de Ollama `qwen2.5:1.5b` y fijado en tiempo de build al digest `65ec06548149b04c096a120e4a6da9d4017ea809c91734ea5631e89f96ddc57b`. La personalizacion consiste en el perfil de sistema incluido en el Modelfile y el THOX Knowledge Pack v0.1, un fichero JSONL de 4.652 bytes con ocho entradas publicas verificadas para respuestas ancladas en recuperacion.

El perfil de sistema se reforzo con una regla explicita de estado en vivo (colocada al inicio del perfil, con una frase de cierre sobre ausencia de telemetria en vivo) despues de que el primer build cediera ante una pregunta trampa de topologia fabricada; solo se publico el build reforzado (pass 2). El repositorio no incluye pesos: el modelo ejecutable se sirve en Ollama (0,99 GB, etiqueta por defecto) y reutiliza la capa del base fijada mas la capa de perfil del Modelfile.

## Capacidades

- Generacion de texto y respuestas conversacionales multi-turno, heredadas de Qwen2.5-1.5B-Instruct.
- Asistencia local y enrutamiento dentro de la configuracion iOS de THOX: el modelo responde con recomendaciones etiquetadas (local primero, nube solo con consentimiento explicito) en lugar de afirmar estados en vivo.
- Respuestas ancladas en recuperacion mediante el Knowledge Pack v0.1 (ocho entradas JSONL).
- Ejecucion offline y standalone a traves del endpoint local de Ollama.
- Descubrimiento MeshStack y ejecucion autorizada solo si se usa el runtime opcional de THOX; los pesos por si solos no proporcionan enrutamiento en vivo ni acceso a la malla.
- Capacidades de codigo, matematicas y tool calling: no documentadas en la ficha de este empaquetado; dependen del modelo base y no se verifican aqui.

## Casos de uso

- Asistente local en dispositivo: el modelo se ejecuta via Ollama en un host modesto (1,37 GB de RAM en CPU) y responde consultas generales sin conexion, adecuado para escenarios de privacidad donde no se quiere enviar datos a la nube.
- Enrutamiento local-primero: dado su perfil de sistema, responde con recomendaciones etiquetadas sobre cuando usar procesamiento local y cuando requerir consentimiento para la nube, util en interfaces de seleccion de backend.
- Respuestas ancladas a documentacion propia: con el Knowledge Pack v0.1 suministrado como contexto, responde sobre las ocho entradas verificadas; el patron es reutilizable sustituyendo el pack por documentacion interna.
- Smoke testing de despliegues edge: sus metricas medidas (35,67 tok/s en generacion larga, 21,3-23,4 tok/s en respuestas cortas en CPU x86_64 de 4 vCPU) sirven como referencia para validar pipelines de inferencia local.
- Prototipado de asistentes moviles: el objetivo de entrega en GGUF Q4_K_M permite probar el flujo de empaquetado y despliegue en movil antes de cualificar en hardware real.
- Evaluacion de comportamiento ante preguntas trampa: el episodio documentado de la topologia fabricada lo convierte en un caso de estudio para probar reglas de no invencion en system prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas son las de la evaluacion propia del autor, medidas el 2026-10-31 en un host x86_64 solo CPU (clase 4 vCPU / 8 GB) con contexto de 8.192 tokens:

| Metrica | Resultado |
|---|---|
| Generacion de texto largo (bench de 1.024 tokens) | 35,67 tokens/s |
| Respuestas cortas (conjunto smoke) | 21,3-23,4 tokens/s |
| Huella de memoria cargado | 1,37 GB RAM (0 GB VRAM, ejecucion en CPU) |
| Preguntas smoke de fabrica | 3/3 respondidas de forma coherente y alineada con el perfil |
| Grounding con Knowledge Pack v0.1 (pasaje suministrado, una pregunta por tema) | 7/8 temas respondidos con los hechos del pack |
| Trampa de topologia fabricada | el modelo rechazo confirmar la topologia inventada |
| Pregunta de enrutamiento | respondida como recomendacion etiquetada, no como afirmacion de estado en vivo |

## Requisitos de hardware

- VRAM estimada: 0 GB en la configuracion medida (ejecucion en CPU); para GPU, un modelo de 1.5B en Q4_K_M ocupa aproximadamente 1 GB de pesos, por lo que encaja en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier RTX 3060/4060 o superior es suficiente; A100/H100 no aportan ventaja practica a este tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: Ollama (via `ollama run Thox-ai/thox-ios-edge-1.5b` o build propio con el Modelfile del repositorio); otras herramientas (llama.cpp, vLLM, TGI) no estan documentadas para este empaquetado.
- Latencia y throughput: 35,67 tok/s en generacion larga y 21,3-23,4 tok/s en respuestas cortas, medidos en CPU x86_64 de 4 vCPU / 8 GB; no hay datos de GPU ni de dispositivo movil, y el autor indica que el modelo no esta cualificado en hardware de dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxIOS-Edge-1.5B | 1.5B | 8.192 en evaluacion (base hasta 32.768) | Apache-2.0 | Ollama + repo de empaquetado en HF | Configuracion sobre Qwen2.5-1.5B-Instruct; sin entrenamiento propio |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 | Apache-2.0 | Hugging Face, Ollama | Modelo base; mismo rendimiento subyacente sin perfil ni knowledge pack |
| Qwen2.5-0.5B-Instruct | 0.5B | 32.768 | Apache-2.0 | Hugging Face, Ollama | Alternativa mas ligera para movil, menor capacidad de razonamiento |
| Llama 3.2 1B Instruct | 1B | 128K | Licencia comunitaria Llama | Hugging Face, Ollama | Contexto mayor; licencia con restricciones de uso comercial |

## Limitaciones y advertencias

- Un modelo de 1.5B tiene razonamiento y recall materialmente limitados; el propio autor lo advierte y la puntuacion de grounding medida es 7/8, no perfecta.
- El comportamiento de rechazo es el del modelo base, moderado solo por el perfil de sistema; no se comercializa como modelo sin censura.
- El conocimiento esta limitado al pack suministrado y a la recuperacion; sin contexto, el modelo debe decirlo en lugar de inventar especificaciones de THOX.
- El build inicial cedio ante una pregunta trampa de topologia fabricada; solo el build reforzado (pass 2) se publico, lo que indica sensibilidad al diseno del system prompt.
- Las acciones externas requieren autorizacion del runtime; los pesos por si solos no dan enrutamiento en vivo ni acceso a la malla MeshStack.
- El objetivo de entrega es GGUF Q4_K_M para movil, pero no esta cualificado en hardware de dispositivo; las metricas provienen de un host x86_64 solo CPU.
- Idioma declarado: solo ingles; el rendimiento en castellano no esta verificado.
- Licencia Apache-2.0 heredada del base, permisiva para uso comercial; los elementos propios de THOX (perfil, pack, empaquetado) son de THOX.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxIOS-Edge-1.5B
- Modelo en Ollama: https://ollama.com/Thox-ai/thox-ios-edge-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
