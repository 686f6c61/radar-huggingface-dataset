# Thox-ai/Thox-Kai

## Resumen

Thox-Kai es una configuracion de persona digital ("digital human") publicada por Thox-ai sobre los pesos de Qwen/Qwen3-4B, un modelo de 4.000 millones de parametros de la familia Qwen3. El repositorio no contiene pesos entrenados por Thox: lo que se distribuye es un empaquetado (Modelfile, manifiesto y un Knowledge Pack v0.1) que anade un perfil de sistema de persona llamado Kai, orientado a operaciones de dispositivo, ThoxOS y tareas de MeshStack. El autor declara explicitamente que los pesos son byte-identicos al modelo base fijado.

El modelo resulta relevante como ejemplo de una categoria distinta de la habitual en Hugging Face: modelos derivados por configuracion en lugar de por fine-tuning. Todos los resultados publicados corresponden a los pesos compartidos con Thox-ai/thoxagent-core-4b (mismo SHA256), medidos una sola vez con una evaluacion propia de Thox (GSM8K, MATH niveles 1-4, ARC-Challenge y un conjunto de 146 prompts de function calling). La distribucion es en GGUF Q4_K_M de 2,50 GB, pensada para ejecucion local en dispositivos ThoxMini y ThoxClip con 12 GB de RAM, mediante Ollama.

La utilidad practica es acotada: sirve para desplegar un asistente con rol predefinido de operador de dispositivos en hardware de gama baja, con contexto de 32.768 tokens y sin necesidad de entrenar nada. La licencia Apache 2.0 del modelo base se mantiene, aunque el autor no documenta la licencia del perfil de persona ni del Knowledge Pack.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3 (según el modelo base Qwen/Qwen3-4B; el autor no publica detalles adicionales) |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el empaquetado de Thox para dispositivos ThoxMini y ThoxClip) |
| Tipos de cuantizacion | Q4_K_M (unico tamano publicado) |
| Idiomas soportados | Ingles (tag `en`) |
| Licencia | Apache 2.0 (heredada del modelo base; no se documenta licencia separada para el perfil de persona) |
| Formato de pesos | GGUF (archivo `thox-kai:latest`, 2.497.280.480 bytes / 2,50 GB, SHA256 `3e4cb14174460404…`) |

## Arquitectura y entrenamiento

Thox no ha entrenado este modelo. La arquitectura corresponde integramente a Qwen/Qwen3-4B, un transformer denso de 4.000 millones de parametros con modo de razonamiento activable mediante etiquetas think. El repositorio distribuye un Modelfile de Ollama, un manifiesto y un Knowledge Pack v0.1 que define el perfil de sistema de la persona Kai (operador de dispositivos, especializado en operaciones de dispositivo, ThoxOS y tareas de MeshStack). Los pesos son byte-identicos al modelo base fijado, con el mismo SHA256 que la pagina de Thox-ai/thoxagent-core-4b.

No hay informacion disponible sobre el dataset de preentrenamiento, el numero de tokens, la composicion de los datos ni sobre si Qwen3-4B recibio RLHF o DPO, mas alla de lo que publique el autor del modelo base. La unica medicion de rendimiento del repositorio se ejecuto el 2026-12-03 sobre el modelo Ollama publicado, con 150 items por conjunto, ollama 0.40.17, razonamiento activado, semilla por item y un prompt de sistema generico (reemplazando el prompt de persona de la propia pagina), de modo que lo medido son los pesos, la plantilla y los ajustes. El autor advierte que la columna del modelo base no se evaluo y que con 150 items el margen es de ±4 puntos (±7 con 50), por lo que diferencias pequenas deben tratarse como empates.

## Capacidades

- Generacion de texto en ingles con el rol de persona Kai y su estilo de trabajo documentado por Thox.
- Razonamiento matematico: 88,0% en GSM8K y 75,3% en MATH niveles 1-4, con razonamiento activado.
- Razonamiento de sentido comun y cientifico: 88,7% en ARC-Challenge.
- Soporte de function calling / tool calling nativo: 41,8% de llamadas nativas emitidas y 29,5% de coincidencia exacta sobre 146 prompts retenidos de llamadas a funciones.
- Abstencion ante herramientas no aplicables: 100,0% de no-llamada en las 100 preguntas donde ninguna herramienta ofrecida encaja.
- Grounding en el Knowledge Pack v0.1 suministrado para hechos de Thox y negativa a confirmar estado de sistema en vivo que no puede observar.
- Modo de razonamiento con etiquetas think presente en el modelo base Qwen3.
- Capacidades multilingues: limitadas al ingles segun la metadata del repositorio.

## Casos de uso

- Asistente de operaciones en dispositivos ThoxMini y ThoxClip: el empaquetado incluye el tamano Q4_K_M de 2,50 GB y un contexto de 32.768 tokens, con un pico de RAM medido de 7.427 MB sobre un SoC Allwinner A733 con 12 GB, lo que permite ejecutarlo en el propio dispositivo sin nube.
- Soporte de tareas de ThoxOS y MeshStack: el perfil de persona esta especializado en operaciones de dispositivo y consulta el Knowledge Pack v0.1 para hechos de Thox, absteniendose de confirmar estado en vivo que no puede ver.
- Despliegue local con Ollama: el modelo se publica como `Thox-ai/thox-kai` y se ejecuta con `ollama run Thox-ai/thox-kai`, integrable en scripts y servicios locales sin GPU dedicada.
- Clasificacion y enrutado de solicitudes de herramientas: con un 100% de no-llamada cuando ninguna herramienta encaja, el modelo sirve para decidir si una peticion requiere una funcion o no antes de invocar un backend.
- Prototipado de agentes con contexto largo: los 32.768 tokens permiten mantener conversaciones multi-turno con documentos breves o historiales de sesion de dispositivo.
- Evaluacion de personas sinteticas: al compartir pesos con Thox-ai/thoxagent-core-4b y documentar el perfil de sistema por separado, permite comparar configuraciones de persona manteniendo los pesos constantes.
- Razonamiento matematico asistido en entornos sin conexion: con 88,0% en GSM8K y 75,3% en MATH L1-4, cubre calculos de nivel escolar y universitario basico en local.

## Benchmarks y rendimiento

Evaluacion estandar de Thox, 150 items por conjunto, ollama 0.40.17, razonamiento activado, 2026-12-03. El autor no publico resultados del modelo base.

| Prueba | Thox-Kai | Base Qwen3-4B |
|---|---|---|
| GSM8K (exactitud) | 88,0% | no medido |
| MATH L1-4 (exactitud) | 75,3% | no medido |
| ARC-Challenge (exactitud) | 88,7% | no medido |
| Tool calls: llamada nativa emitida | 41,8% | no medido |
| Tool calls: coincidencia exacta | 29,5% | no medido |
| No llamada cuando no aplica herramienta | 100,0% | no medido |
| GSM8K: mediana de tokens de respuesta | 1.045 | no medido |
| MATH: mediana de tokens de respuesta | 1.438 | no medido |
| ARC: mediana de tokens de respuesta | 970 | no medido |

Advertencia del autor: conjuntos pequenos (±4 puntos con 150 items, ±7 con 50) medidos en un unico PC; los valores cercanos deben leerse como empates. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en GGUF Q4_K_M: archivo de 2,50 GB; pico de RAM medido de 7.427 MB con contexto de 32.768 tokens.
- Dispositivos de referencia del autor: ThoxMini y ThoxClip, ambos con SoC Allwinner A733 y 12 GB de RAM; ThoxClip anade un XIAO ESP32-S3 Sense.
- Throughput: 13,78 tok/s en generacion de texto largo medido el 2026-10-31 sobre CPU, con una huella de 3,89 GB (cifra de la tarjeta anterior, no re-medida).
- GPU: no disponible. El autor no publica requisitos ni rendimientos en GPU (A100, H100, RTX 4090 u otras).
- Despliegue: Ollama 0.40.17 probado por el autor; el formato GGUF es compatible con llama.cpp. No hay datos de vLLM ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thox-Kai | 4.000 M (Qwen3-4B) | 32.768 | GSM8K 88,0%, MATH L1-4 75,3%, ARC-C 88,7% | Apache 2.0 | GGUF en Ollama; repo de empaquetado en Hugging Face |
| Thox-ai/thoxagent-core-4b | 4.000 M (mismo SHA256) | 32.768 | Mismo archivo y mismas mediciones | Apache 2.0 | Ollama |
| Qwen/Qwen3-4B | 4.000 M | No disponible en la informacion | No medido por Thox | Apache 2.0 | Hugging Face |

El unico comparable directo documentado es el propio modelo base y el repo hermano de Thox; no hay datos de terceros publicados en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo entrenado: es configuracion sobre Qwen3-4B. Cualquier mejora de rendimiento frente al base no esta demostrada, ya que la columna del modelo base no se evaluo.
- Tool calling debil: 29,5% de coincidencia exacta en 146 prompts de llamadas a funciones, lo que desaconseja su uso en pipelines de automatizacion que requieran argumentos exactos.
- Solo ingles: la metadata declara exclusivamente el idioma `en`; no hay soporte documentado de castellano.
- Contexto configurado en 32.768 tokens, con un pico de RAM de 7.427 MB; en hardware por debajo de 8 GB de RAM habria que reducir el contexto.
- Riesgo de alucinacion en hechos de Thox fuera del Knowledge Pack v0.1; el modelo esta disenado para abstenerse sobre estado en vivo, pero no hay medicion publicada de esa tasa de error.
- Licencia: el modelo base es Apache 2.0, pero el autor no documenta la licencia del perfil de persona ni del Knowledge Pack, lo que impide confirmar los terminos de uso comercial de esos artefactos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta y tamano de repo de 0,0 GB (solo empaquetado); los pesos ejecutables viven en Ollama.
- Resultados medidos con 150 items por conjunto en un unico PC por el propio autor, sin evaluacion independiente ni del modelo base.
- Modelo de persona digital sintetica: su rol y estilo estan definidos por Thox y no reflejan una identidad real.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/Thox-Kai
- Repositorio hermano en Ollama: https://ollama.com/Thox-ai/thoxagent-core-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Imagen de badges: https://huggingface.co/Thox-ai/Thox-Kai/resolve/main/assets/thox-kai-badges.png
- Diagrama de construccion y ejecucion: https://huggingface.co/Thox-ai/Thox-Kai/resolve/main/assets/thox-kai-stack.png
- Diagrama de dispositivos Thox: https://huggingface.co/Thox-ai/Thox-Kai/resolve/main/assets/devices.png
- Grafica de exactitud en razonamiento: https://huggingface.co/Thox-ai/Thox-Kai/resolve/main/assets/thox-kai-accuracy.png
- Grafica de tool calling: https://huggingface.co/Thox-ai/Thox-Kai/resolve/main/assets/thox-kai-tools.png
- Grafica de longitud de respuesta: https://huggingface.co/Thox-ai/Thox-Kai/resolve/main/assets/thox-kai-tokens.png
