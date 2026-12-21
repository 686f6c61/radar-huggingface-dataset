# Thox-ai/ThoxAgent-Core-4B

## Resumen

ThoxAgent-Core-4B es un paquete de despliegue publicado por Thox-ai que envolver los pesos upstream de Qwen/Qwen3-4B con un perfil de sistema orientado a planificacion de agentes y un Knowledge Pack versionado (v0.1). No es un modelo entrenado por THOX: los pesos son byte-identicos a los de Qwen3-4B y la aportacion del autor se limita a la configuracion (Modelfile de Ollama, manifiesto de release y knowledge pack). El modelo esta pensado para ejecucion on-device en los dispositivos THOX (ThoxMini y ThoxClip, basados en Allwinner A733 con 12 GB de RAM) y se distribuye principalmente como cuantizacion GGUF Q4_K_M de 2,50 GB.

La relevancia de esta ficha radica en que ilustra una categoria creciente de artefactos en Hugging Face: "configuration-derived models", donde un tercero empaqueta pesos open source con prompts de sistema, knowledge packs y ajustes de inferencia para un caso de uso concreto. El modelo hereda la licencia Apache-2.0 de Qwen3 y declara soporte solo para ingles. Su evaluacion publicada (GSM8K 88,0 %, MATH L1-4 75,3 %, ARC-C 88,7 %) corresponde a una unica ejecucion del 3 de diciembre de 2026 con 150 items por conjunto, thinking activado y Ollama 0.40.17.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B); no disponible el detalle interno en la informacion proporcionada |
| Parametros totales | 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion para dispositivos THOX); 8.192 tokens en la medicion de huella de 3,89 GB |
| Tipos de cuantizacion | Q4_K_M (GGUF, 2,50 GB, SHA256 `3e4cb14174460404e7a233e531675303b2fbf7749c02f91864fe311ab6344e4f`) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (heredada de Qwen3; conservar el aviso Apache) |
| Formato de pesos | GGUF / Ollama Modelfile; pesos base en safetensors en el repositorio de Qwen/Qwen3-4B |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado por THOX. Los pesos son los de Qwen/Qwen3-4B, un transformer decoder-only de 4.000 millones de parametros con soporte de modo thinking (etiquetas think) en la familia Qwen3. THOX no aporta datos de entrenamiento, RLHF ni DPO propios; su contribucion es un Modelfile de Ollama (1.192 B, SHA256 `1c395e7ccfc83e9d9356d88fa76fc51c1d0bb0a65f890ca785b5783f6632ddf7`) que fija la base, un perfil de sistema de agente y un manifiesto de release (`manifest.json`, 377 B) que registra la version del knowledge pack. El knowledge pack v0.1 se distribuye como `thox-knowledge-v0.1.jsonl` y actua como grounding externo en tiempo de inferencia, no como fine-tuning.

La innovacion tecnica declarada es de empaquetado, no de arquitectura: un perfil de agente para planificacion general y trabajo de conocimiento, y un knowledge pack versionado que el autor reporta con grounding 8/8 en su evaluacion interna. En la evaluacion estandar de THOX se indica que el prompt de persona propio de la pagina se reemplaza por un system prompt plano, de modo que las cifras miden pesos, plantilla y ajustes de inferencia, no el perfil de agente.

## Capacidades

- Generacion de texto en ingles con modo thinking (etiquetas think) activado durante la evaluacion.
- Razonamiento matematico: GSM8K 88,0 % y MATH niveles 1-4 75,3 % en la evaluacion THOX.
- Razonamiento de sentido comun y ciencia: ARC-Challenge 88,7 %.
- Tool calling / function calling nativo: 41,8 % de llamadas nativas realizadas y 29,5 % de coincidencia exacta sobre 146 prompts held-out de function calling.
- Abstencion ante herramientas no aplicables: 100,0 % de no-llamada en 100 preguntas donde ninguna herramienta ofrecida encaja.
- Planificacion de agentes y trabajo de conocimiento mediante el perfil de sistema THOX y el Knowledge Pack v0.1.
- Ejecucion on-device en dispositivos THOX (ThoxMini, ThoxClip) con Ollama.
- Capacidades multilingues: no disponibles; el modelo declara solo ingles.
- Vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Agentes locales en dispositivos THOX: el modelo esta empaquetado para ThoxMini y ThoxClip (Allwinner A733, 12 GB de RAM) con Q4_K_M y 32.768 tokens de contexto, con un pico medido de 7.427 MB en Ollama; es adecuado porque el footprint cabe en el hardware objetivo y el Modelfile ya incluye el perfil de agente.
- Planificacion multi-paso con absto de herramientas: con 100 % de no-llamada cuando ninguna herramienta aplica, sirve para orquestadores que deben decidir si invocar o responder directamente, reduciendo llamadas erroneas en pipelines automatizados.
- Asistencia de razonamiento matematico en local: GSM8K 88,0 % y MATH L1-4 75,3 % con una mediana de 1.045 y 1.438 tokens de respuesta respectivamente; util para tutoria o resolucion de problemas donde no se quiere enviar datos a la nube.
- Trabajo de conocimiento con grounding: el Knowledge Pack v0.1 como JSONL permite inyectar un corpus versionado en el prompt de sistema; el autor reporta grounding 8/8, adecuado para asistentes internos con documentacion controlada.
- Despliegue en CPU sin GPU: con 15,12 tok/s en formato largo medido en CPU y 3,89 GB de huella a 8.192 de contexto, es viable en portatiles, mini-PC y edge devices sin acelerador.
- Prototipado de function calling en local-first: los 146 prompts held-out de evaluacion y el 29,5 % de coincidencia exacta permiten calibrar expectativas antes de integrar el modelo en un flujo de agentes con herramientas; util como baseline reproducible con Ollama.
- Base para experimentos de empaquetado: al ser pesos Qwen3-4B con configuracion THOX, sirve para comparar el efecto de perfiles de sistema y knowledge packs frente al modelo base sin reentrenar.

## Benchmarks y rendimiento

Evaluacion estandar de THOX ejecutada el 2026-12-03 con Ollama 0.40.17, thinking activado, semilla por item, 150 items por conjunto y system prompt plano. Los intervalos de confianza indicados por el autor son de ±4 puntos a 150 items y ±7 a 50 items.

| Test | Base Qwen3-4B | ThoxAgent-Core-4B |
|---|---|---|
| GSM8K accuracy | no medido | 88,0 % |
| MATH L1-4 accuracy | no medido | 75,3 % |
| ARC-Challenge accuracy | no medido | 88,7 % |
| Tool calls: llamada nativa realizada | no medido | 41,8 % |
| Tool calls: coincidencia exacta | no medido | 29,5 % |
| No llamada cuando ninguna herramienta encaja | no medido | 100,0 % |
| GSM8K tokens medianos de respuesta | no medido | 1.045 |
| MATH tokens medianos de respuesta | no medido | 1.438 |
| ARC tokens medianos de respuesta | no medido | 970 |

El autor advierte que los conjuntos son pequenos y que las cifras cercanas deben tratarse como empates. No hay columna de modelo base evaluada.

## Requisitos de hardware

- VRAM/RAM para Q4_K_M: 2,50 GB de fichero; pico medido de 7.427 MB en ThoxMini/ThoxClip con 32.768 tokens de contexto.
- Huella a 8.192 de contexto: 3,89 GB (medicion del autor).
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo esta orientado a ejecucion en CPU y en dispositivos THOX con Allwinner A733.
- Cabe en GPU consumer: no hay datos especificos; por tamano (4B en Q4_K_M, 2,50 GB) es compatible con GPUs consumer de 8 GB o mas, aunque el autor no publica mediciones en GPU.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxagent-core-4b`), llama.cpp y GGUF; el repositorio distribuye Modelfile, no safetensors propios.
- Latencia y throughput: 15,12 tok/s en formato largo medido en CPU; no hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxAgent-Core-4B | 4B | 32.768 (THOX) / 8.192 medido | GSM8K 88,0 %, MATH L1-4 75,3 %, ARC-C 88,7 %, tool calls exactos 29,5 % | Apache-2.0 | Ollama, GGUF Q4_K_M |
| Qwen/Qwen3-4B | 4B | no disponible en la informacion proporcionada | no medido en la evaluacion THOX | Apache-2.0 | Hugging Face, safetensors |
| Alternativas de 4B open source | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa posible es con el modelo base Qwen/Qwen3-4B, del que ThoxAgent-Core-4B hereda los pesos; el autor no publica resultados del base en su evaluacion. No se dispone de datos de otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado: los pesos son Qwen3-4B sin modificaciones; cualquier mejora atribuida al perfil de agente o al knowledge pack depende del prompt y del contexto, no de los pesos.
- Evaluacion limitada: una sola ejecucion, 150 items por conjunto, intervalos de ±4 puntos; el modelo base no fue evaluado, por lo que no hay evidencia de mejora frente a Qwen3-4B.
- Tool calling debil: 29,5 % de coincidencia exacta en 146 prompts held-out; no es adecuado para integraciones de agentes que exijan fiabilidad alta en llamadas a funciones.
- Solo ingles: el modelo declara `language: en`; no hay soporte multilingue verificado.
- Riesgo de alucinacion: no se han publicado mediciones especificas de factualidad ni de tasas de alucinacion; el grounding 8/8 del knowledge pack es una muestra muy pequena.
- Contexto: 32.768 tokens en dispositivos THOX, pero la huella medida de 3,89 GB corresponde a 8.192; el uso a contexto completo en hardware limitado puede no ser viable.
- Licencia: Apache-2.0 heredada de Qwen3; es obligatorio conservar el aviso Apache. Los elementos propios de THOX (perfil de sistema, knowledge pack, empaquetado) no tienen licencia separada declarada.
- Repositorio sin pesos: el repo de Hugging Face contiene solo empaquetado y documentacion (tamano 0,0 GB); los pesos se obtienen desde Ollama o desde el repositorio de Qwen3-4B.
- Popularidad nula en el momento de la consulta: 0 descargas y 0 likes, sin comunidad que haya validado las cifras.
- Las afirmaciones de la seccion "About this model" proceden de una tarjeta anterior y el propio autor indica que no fueron re-medidas.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxAgent-Core-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paquete en Ollama: `ollama run Thox-ai/thoxagent-core-4b` (referencia `Thox-ai/thoxagent-core-4b:latest`)
- Imagenes de la tarjeta: `assets/thoxagent-core-4b-badges.png`, `assets/thoxagent-core-4b-stack.png`, `assets/devices.png`, `assets/thoxagent-core-4b-accuracy.png`, `assets/thoxagent-core-4b-tools.png`, `assets/thoxagent-core-4b-tokens.png` (relativas a https://huggingface.co/Thox-ai/ThoxAgent-Core-4B/resolve/main/)
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.
