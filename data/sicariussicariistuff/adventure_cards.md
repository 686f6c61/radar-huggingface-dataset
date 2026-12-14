# SicariusSicariiStuff/Adventure_Cards

## Resumen

Adventure_Cards no es un modelo de lenguaje, sino una coleccion de character cards en texto plano (formato SICAtxt) pensadas para experiencias de aventura abierta con interaccion de multiples personajes en modelos de rol. El repositorio lo mantiene el usuario SicariusSicariiStuff y se distribuye bajo licencia Apache 2.0. Cada tarjeta define un escenario, un world setting, un scenario y los rasgos del usuario, de modo que el modelo de turno interpreta el mundo y reacciona a las acciones del jugador en formato CYOA abierto.

El proposito es separar las tarjetas de aventura de las de rol uno a uno: el propio autor indica que para interacciones con un unico personaje deben usarse sus Roleplay_Cards. El repositorio se presenta como una lista en actualizacion continua, con previsualizaciones en PNG que constituyen la propia tarjeta y se importan tal cual en el frontend compatible.

La relevancia es practica para quien despliega modelos de rol o agentes conversacionales: proporciona un formato ligero y estandarizado (SICAtxt) que reduce el coste de tokens frente a fichas de personaje extensas y facilita la construccion de escenarios multi-personaje. No incluye pesos, tokenizador ni pipeline de inferencia; su valor depende del modelo sobre el que se carguen las tarjetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de lenguaje; es un repositorio de character cards en texto plano) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo que consuma las tarjetas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el contenido de las tarjetas esta en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | no aplica; tarjetas en texto plano y previsualizaciones PNG con la tarjeta incrustada |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni entrenamiento asociado. El repositorio contiene artefactos de prompt engineering: plantillas SICAtxt (Simple, Inexpensive, Character Attributes plain-text) con una estructura fija compuesta por una linea de contexto de aventura, un bloque `$World_Setting`, un bloque `$Scenario` y los rasgos del usuario. El formato esta disenado para minimizar el consumo de tokens y mantener la coherencia del escenario en conversaciones multi-turno.

La innovacion tecnica es el propio formato: un esquema de tarjeta legible por humanos y por modelos, con marcado de turno mediante el caracter `>` y convenciones explicitas (hablar en primera persona, entrecomillar el dialogo, no escribir las respuestas de los PNJ). Las tarjetas se distribuyen como imagenes PNG que contienen los metadatos incrustados, de forma que el frontend las importa directamente sin pasos de conversion.

## Capacidades

- Definicion de escenarios de aventura abierta con world setting, scenario y rasgos del jugador.
- Soporte de interacciones con multiples personajes no jugadores dentro de un mismo escenario.
- Formato de turno CYOA abierto: el usuario escribe libremente en lugar de elegir opciones numeradas.
- Convenciones de narracion que separan las acciones del jugador de las respuestas del mundo.
- Compatibilidad con frontends de rol que importen tarjetas en PNG con metadatos.
- No incluye capacidades de generacion, vision, audio, tool calling ni razonamiento por si mismo; estas dependen integramente del modelo subyacente.

## Casos de uso

- Prototipado de aventuras conversacionales: cargar una tarjeta SICAtxt en un modelo de rol para obtener en minutos un escenario jugable con world setting y rasgos del jugador ya definidos.
- Evaluacion comparativa de modelos de rol: usar el mismo escenario y las mismas convenciones de turno para medir la coherencia narrativa y el mantenimiento de personajes entre distintos modelos.
- Desarrollo de frontends de rol: importar las tarjetas PNG como fixtures de prueba para validar el parseo de metadatos y la representacion de escenarios multi-personaje.
- Construccion de agentes narrativos: emplear el esquema SICAtxt como base para un agente que gestione el mundo y responda a las acciones del jugador, con reglas explicitas sobre quien escribe cada parte.
- Docencia y talleres de prompt engineering: el formato sirve como ejemplo minimo de ficha de personaje con separacion clara de contexto, escenario y rasgos del usuario.
- Creacion de contenido para comunidades de rol: el autor mantiene la lista en actualizacion continua, de modo que los creadores pueden reutilizar y adaptar escenarios existentes bajo Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica: el repositorio no contiene pesos ni requiere GPU para su uso directo.
- El hardware necesario lo determina el modelo de lenguaje sobre el que se carguen las tarjetas (por ejemplo, un modelo de 7B a 70B en cuantizacion GGUF o safetensors).
- Opciones de despliegue: cualquier runtime de inferencia compatible con el modelo elegido (llama.cpp, Ollama, vLLM, TGI) mas un frontend de rol que acepte tarjetas en texto o PNG.
- Latencia y throughput: no disponibles; dependen del modelo y del backend seleccionados.

## Comparativa con modelos similares

| Repositorio | Tipo de contenido | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Adventure_Cards (SicariusSicariiStuff) | Character cards SICAtxt | Aventura abierta multi-personaje | Apache 2.0 | Hugging Face |
| Roleplay_Cards (SicariusSicariiStuff) | Character cards | Rol uno a uno | no disponible en la informacion | Hugging Face |
| Modelos de rol genericos (por ejemplo, series Mistral o Llama ajustadas) | Pesos de modelo | Generacion de rol | segun modelo | Hugging Face |

La comparativa con modelos de lenguaje no es directa porque Adventure_Cards no es un modelo entrenado, sino un conjunto de artefactos de prompting; su utilidad se mide por la calidad del modelo que lo consume y no por metricas propias.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto por si mismo ni puede evaluarse con benchmarks de MMLU, HumanEval o GSM8K.
- El contenido de las tarjetas esta en ingles; no se declaran idiomas soportados, por lo que la calidad en castellano dependera del modelo subyacente.
- El repositorio figura con 0 descargas y un tamano de 0.0 GB en el momento de la consulta, lo que sugiere que el contenido puede estar en construccion o distribuido mediante enlaces externos.
- Las tarjetas dependen de las convenciones del formato (primera persona, marcado `>`, no escribir PNJ); un modelo que no las respete producira respuestas incoherentes con el esquema.
- Riesgo de alucinacion y de deriva narrativa en sesiones largas, inherente al modelo que consuma la tarjeta y no al repositorio.
- Aunque la licencia es Apache 2.0, conviene revisar los derechos de los escenarios y personajes concretos antes de un uso comercial.
- No se dispone de informacion sobre sesgos, evaluaciones de seguridad ni limitaciones de contexto especificas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SicariusSicariiStuff/Adventure_Cards
- Roleplay_Cards del mismo autor: https://huggingface.co/SicariusSicariiStuff/Roleplay_Cards
- Previsualizacion de ejemplo (Sea Adventure): https://huggingface.co/SicariusSicariiStuff/Tiamat_70B/resolve/main/Character_Cards/Adventure/EIC_Sea_Adventure.png
