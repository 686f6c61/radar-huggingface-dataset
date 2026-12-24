# Thox-ai/ThoxDecide-0.6B

## Resumen

ThoxDecide-0.6B es un ajuste fino del modelo Qwen/Qwen3-0.6B desarrollado por Thox-ai, disenado como un modelo de decision y enrutamiento para dispositivos de borde (edge). A diferencia de un modelo generativo convencional, su proposito es puntuar opciones tipificadas con probabilidades por opcion, minimizando la generacion de tokens y priorizando decisiones rapidas y deterministas, un enfoque que el autor denomina "system-one".

El modelo hereda la arquitectura transformer densa de Qwen3-0.6B y se distribuye en formatos GGUF para llama.cpp y Ollama, con variantes Q4_K_M (397 MB), Q8_0 (639 MB) y BF16 (1.20 GB), ademas de pesos safetensors (1.19 GB) y adaptadores LoRA de 81 MB. Esta pensado para ejecutarse en hardware modesto, incluyendo placas como Allwinner A733, con contextos configurables de hasta 32.768 tokens.

Su relevancia radica en la especializacion: donde el modelo base Qwen3-0.6B obtiene un 73,3 % en GSM8K con una mediana de 703 tokens por respuesta, ThoxDecide-0.6B prioriza decisiones concisas (mediana de 40 tokens en GSM8K), sacrificando precision en tareas de razonamiento abierto para ganar en latencia y coste computacional en entornos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (ajuste fino de Qwen/Qwen3-0.6B) |
| Parametros totales | ~0,6B (segun modelo base; el recuento no esta verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32.768 tokens (segun configuracion del dispositivo); 8.192 en ThoxAir |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (GGUF); safetensors BF16; adaptadores LoRA |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, safetensors |

## Arquitectura y entrenamiento

ThoxDecide-0.6B parte del checkpoint Qwen/Qwen3-0.6B, un transformer denso de aproximadamente 0,6 mil millones de parametros con soporte para modo de razonamiento mediante etiquetas think. Sobre esta base, Thox-ai realizo un ajuste fino supervisado (SFT) utilizando el conjunto de datos Thox-ai/thoxmind-decision-sft, orientado a tareas de decision y enrutamiento con opciones tipificadas.

El objetivo del entrenamiento es transformar el comportamiento generativo del modelo base en un comportamiento de puntuacion: menor numero de tokens generados por respuesta (medianas de 18 a 81 tokens segun el conjunto de evaluacion, frente a 482 a 1.528 del base) y mayor consistencia en la devolucion de llamadas a herramientas. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni el uso de tecnicas de refuerzo como RLHF o DPO. El autor no describe innovaciones arquitectonicas adicionales; las mejoras proceden del ajuste fino de pesos y de la plantilla de chat.

## Capacidades

- Decision y enrutamiento: puntua opciones tipificadas con probabilidades por opcion, sin generar texto libre extenso.
- Llamadas a herramientas (tool calling): ejecuta llamadas nativas (65,8 % en el conjunto de evaluacion); coincidencia exacta del 34,2 %.
- Abstencion ante herramientas inexistentes: 100 % de no-llamada cuando ninguna herramienta ofrecida aplica.
- Generacion de texto conversacional: formato chat con soporte de system prompt.
- Razonamiento matematico limitado: GSM8K 30,7 %, MATH niveles 1-4 36,0 %.
- Razonamiento cientifico: ARC-Challenge 54,0 %.
- Modo de razonamiento configurable mediante etiquetas think (evaluado con thinking activado).
- Multilingue: no; solo ingles.
- Vision y audio: no disponible.

## Casos de uso

- Enrutamiento de peticiones en sistemas multiagente: el modelo puede clasificar la intencion de una consulta entre un conjunto de herramientas o agentes disponibles y devolver la opcion mas probable, reduciendo el coste frente a un LLM generativo en cada peticion.
- Clasificacion de intenciones en atencion al cliente: con 32.768 tokens de contexto en configuraciones ThoxMini y ThoxClip, puede recibir historiales largos de conversacion y decidir la siguiente accion entre opciones tipificadas.
- Automatizacion de gestos en dispositivos de borde: ejecutado en hardware como Allwinner A733 con 12 GB de RAM (pico medido de 4.604 MB en Q8_0), puede tomar decisiones rapidas sobre acciones locales sin conexion a la nube.
- Filtrado previo en pipelines RAG: decidir si una consulta requiere recuperacion documental, llamada a herramienta o respuesta directa, con abstenccion garantizada cuando ninguna herramienta encaja (100 % en el conjunto de prueba).
- Orquestacion en dominios con limites de latencia estrictos: con medianas de 18 a 81 tokens de respuesta, es adecuado para rutas criticas donde el tiempo de respuesta importa mas que el razonamiento profundo.
- Toma de decisiones en asistentes embebidos (ThoxKey): con 8 GB de RAM asumidos y pico de 4.604 MB, puede ejecutarse en un PC anfitrion como worker de decision para el dispositivo RV1103.
- Evaluacion comparativa de politicas de decision: gracias a la licencia Apache-2.0 y a los adaptadores LoRA publicados, es viable reentrenar el comportamiento de decision sobre dominios propios.

## Benchmarks y rendimiento

Evaluacion estandar THOX (150 items por conjunto, Ollama 0.40.17, thinking activado, semilla por item, system prompt simple, 2026-12-03). Segun el autor, los margenes son de +-4 puntos con 150 items y +-7 con 50.

| Prueba | Base (Qwen3-0.6B) | ThoxDecide-0.6B |
|---|---|---|
| Precision GSM8K | 73,3 % | 30,7 % |
| Precision MATH L1-4 | 66,7 % | 36,0 % |
| Precision ARC-Challenge | 64,0 % | 54,0 % |
| Tool calls: llamada nativa | 95,2 % | 65,8 % |
| Tool calls: coincidencia exacta | 34,2 % | 34,2 % |
| No llamar cuando no aplica herramienta | 100,0 % | 100,0 % |
| Mediana de tokens GSM8K | 703 | 40 |
| Mediana de tokens MATH | 1.528 | 81 |
| Mediana de tokens ARC | 482 | 18 |

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M 397 MB de fichero; Q8_0 639 MB; BF16 1,20 GB. Pico de RAM medido en Q8_0: 1.723 MB con contexto de 8.192 (ThoxAir) y 4.604 MB con contexto de 32.768 (ThoxMini, ThoxClip, ThoxKey).
- GPU recomendadas: no se especifican en la model card; al ser un modelo de 0,6B, cualquier GPU consumer con mas de 2 GB de VRAM es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual, y tambien en CPU y placas ARM (Allwinner A733).
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxdecide-0.6b`), llama.cpp (formatos GGUF), safetensors para transformers.
- Latencia y throughput: no disponibles; solo se documentan medianas de tokens generados por conjunto (18 a 81 tokens), lo que implica respuestas muy cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Tool calls exactas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ThoxDecide-0.6B | ~0,6B | hasta 32.768 | 30,7 % | 34,2 % | Apache-2.0 | Hub HF, Ollama, GGUF |
| Qwen/Qwen3-0.6B (base) | ~0,6B | no disponible en la informacion | 73,3 % | 34,2 % | Apache-2.0 | Hub HF, GGUF, Ollama |
| Modelos de enrutamiento de 0,5-1B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con el modelo base muestra que ThoxDecide-0.6B reduce drasticamente la longitud de respuesta (703 a 40 tokens en GSM8K) a costa de precision en razonamiento. No se han encontrado modelos comparables de enrutamiento de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion severa en tareas de razonamiento: GSM8K cae de 73,3 % a 30,7 % y MATH de 66,7 % a 36,0 % respecto al base. No es adecuado para matematicas ni razonamiento abierto.
- Tool calling imperfecto: solo el 65,8 % de los prompt ejecutan llamada nativa y la coincidencia exacta es del 34,2 %; el autor senala que los numeros cercanos deben tratarse como empates por el tamano reducido de las muestras.
- Solo ingles: la model card declara unico idioma `en`; no se ha evaluado en castellano ni en otros idiomas.
- Riesgo de alucinacion no cuantificado: no se han publicado metricas de veracidad ni de sesgo.
- Evaluacion limitada: 150 items por conjunto, una sola PC y una unica ejecucion (2026-12-03); la generalizacion fuera del entorno THOX no esta verificada.
- El repositorio contiene pesos duplicados y comparadores del modelo base (1,51 GB, 484 MB, 805 MB) que no forman parte del modelo; el tamano total del repo (13,6 GB) no debe confundirse con el requisito de memoria del modelo.
- Nota de visibilidad: la model card original describia el repositorio como privado o no publicado; el estado actual es publico y se le aplican los terminos de licencia y resultados de evaluacion indicados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los datos de entrenamiento propietarios (Thox-ai/thoxmind-decision-sft) no se publican, lo que puede afectar a la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxDecide-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/Thox-ai/thoxmind-decision-sft
- Imagenes de la model card:
  - https://huggingface.co/Thox-ai/ThoxDecide-0.6B/resolve/main/assets/thoxdecide-0.6b-badges.png
  - https://huggingface.co/Thox-ai/ThoxDecide-0.6B/resolve/main/assets/thoxdecide-0.6b-stack.png
  - https://huggingface.co/Thox-ai/ThoxDecide-0.6B/resolve/main/assets/devices.png
  - https://huggingface.co/Thox-ai/ThoxDecide-0.6B/resolve/main/assets/thoxdecide-0.6b-accuracy.png
  - https://huggingface.co/Thox-ai/ThoxDecide-0.6B/resolve/main/assets/thoxdecide-0.6b-tools.png
  - https://huggingface.co/Thox-ai/ThoxDecide-0.6B/resolve/main/assets/thoxdecide-0.6b-tokens.png
- Ollama: `ollama run Thox-ai/thoxdecide-0.6b` (modelo `Thox-ai/thoxdecide-0.6b:latest`)
- Paper tecnico, blog y repositorio del autor: no disponibles en la informacion proporcionada.
