# speakleash/Bielik-1.5B-v3.0-Instruct-LiteRT-LM

## Resumen

Bielik-1.5B-v3.0-Instruct-LiteRT-LM es una distribucion cuantizada del modelo Bielik 1.5B v3.0 Instruct, desarrollado por el proyecto polaco SpeakLeash, empaquetada en formato `.litertlm` para su ejecucion con LiteRT-LM (el runtime de Google derivado de TensorFlow Lite para modelos de lenguaje en dispositivo). El modelo base es un transformer de 1.500 millones de parametros afinado para instrucciones y especializado en polaco, y esta version traslada ese modelo a un formato pensado para inferencia local en dispositivos moviles y CPU sin aceleracion dedicada.

La relevancia de esta ficha es acotada y muy especifica: no es un modelo nuevo ni un afinado adicional, sino un artefacto de despliegue experimental. La model card lo describe explicitamente como "test build" generado desde una revision concreta del codigo fuente, con bundles que cubren ventanas de contexto de 1024 y 2048 tokens y recetas de cuantizacion INT4 blockwise (bloque 32), INT8 dinamica por canal e INT4 dinamica por canal. Su interes practico esta en evaluar si un modelo polaco de 1.5B puede correr en Android o en CPU x86-64 dentro del ecosistema LiteRT-LM.

Conviene subrayar que el bundle incluye el tokenizer de Bielik y una plantilla de chat adaptada a LiteRT-LM, con firma de prefill fija de 128 tokens. Todas las pruebas documentadas por el autor se hicieron en Linux x86-64 con LiteRT-LM 0.20.1 y backend CPU; la compatibilidad con GPU Android esta sin verificar y un tester de la comunidad reporto que los bundles INT4 blockwise originales funcionan en CPU Android pero fallan en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Bielik 1.5B v3.0 Instruct); grafo empaquetado para LiteRT-LM |
| Parametros totales | 1.500 millones (1.5B, segun el nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (bundle ctx1024) y 2048 tokens (bundles ctx2048); firma de prefill de 128 tokens |
| Tipos de cuantizacion | INT4 blockwise (bloque 32), INT8 dinamica por canal (`dynamic_wi8c_afp32`), INT4 dinamica por canal (`dynamic_wi4c_afp32`) |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM con tokenizer y plantilla de chat embebidos); cada bundle incluye fichero SHA-256 companero |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Bielik 1.5B v3.0 Instruct, un transformer decoder-only de 1.5B parametros desarrollado por SpeakLeash y afinado para seguir instrucciones en polaco. Esta publicacion no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF, DPO u otras) empleadas en el modelo original; esos datos corresponden a la model card del modelo base y no se reproducen aqui.

La innovacion tecnica de este artefacto es puramente de despliegue. El bundle `.litertlm` integra pesos, tokenizer y plantilla de chat en un unico fichero consumible por LiteRT-LM, con una firma de prefill de 128 tokens y cuantizacion blockwise INT4 de tamano de bloque 32 en los dos bundles originales. Las variantes experimentales cambian solo la receta de cuantizacion de pesos (INT8 dinamica por canal e INT4 dinamica por canal) manteniendo el mismo grafo, tokenizer, plantilla y contexto de 2048 tokens, con el objetivo de diagnosticar compatibilidad con GPU Android. El autor probo los bundles en Linux x86-64 con LiteRT-LM 0.20.1 sobre backend CPU, ejercitando generacion polaca de un solo turno y multi-turno.

## Capacidades

- Generacion de texto en polaco, con soporte de conversacion de un solo turno y multi-turno segun las pruebas del autor.
- Seguimiento de instrucciones (modelo Instruct del linaje Bielik v3.0).
- Procesamiento de prompts largos hasta el limite de contexto del bundle (1024 o 2048 tokens), con prefill probado de 1387 tokens en los bundles de 2048.
- Ejecucion en dispositivo (on-device) mediante LiteRT-LM, sin dependencia de servidores.
- Integracion con Google AI Edge Gallery para pruebas locales en dispositivos.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Pruebas de viabilidad de LLM en Android: importar el bundle en Google AI Edge Gallery y medir si un modelo polaco de 1.5B responde de forma coherente en CPU del dispositivo, usando los bundles INT4 blockwise como punto de partida.
- Diagnostico de compatibilidad GPU en moviles: desplegar las variantes INT8 dinamica o INT4 dinamica por canal en dispositivos Android con GPU compatible y recoger el primer error de `logcat` para reportarlo al proyecto, tal como solicita el autor.
- Asistentes de texto offline en polaco para entornos sin conectividad: el modelo cabe en un bundle unico y puede ejecutarse en CPU x86-64 o ARM sin backend en la nube.
- Prototipado de chat multi-turno en polaco sobre escritorio Linux: usar LiteRT-LM 0.20.1 con backend CPU para validar plantillas de chat y flujos conversacionales antes de portar a movil.
- Evaluacion comparativa de recetas de cuantizacion: comparar la calidad de respuesta entre INT4 blockwise, INT8 por canal e INT4 por canal sobre los mismos prompts de smoke test (incluido el de capital de Polonia, donde la variante INT4 por canal fallo en la prueba corta).
- Integracion en pipelines de CI para verificar bundles: automatizar la comprobacion de los ficheros SHA-256 companeros y ejecutar los prompts de smoke test en cada nueva revision del build.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta pruebas cualitativas de humo: un prefill de 1387 tokens procesado correctamente en los bundles de 2048 tokens, respuestas correctas en generacion polaca de un solo turno y multi-turno en Linux CPU, y un fallo documentado de la variante INT4 por canal que respondio "Kraków" a la pregunta por la capital de Polonia en la prueba corta. No hay datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 4,3 GB e incluye varios bundles, por lo que el peso de un bundle individual es inferior a esa cifra.
- GPU recomendadas: no disponibles; el autor solo valido backend CPU en Linux x86-64. La compatibilidad con GPU Android esta sin verificar.
- CPU: probado en Linux x86-64 con LiteRT-LM 0.20.1; un tester de la comunidad ejecuto los bundles INT4 blockwise en CPU Android.
- Cabe en dispositivos moviles: si, ese es el objetivo del formato `.litertlm`; la ejecucion en GPU Android fallo en las pruebas comunitarias de los bundles originales.
- Opciones de despliegue: LiteRT-LM 0.20.1 o superior, Google AI Edge Gallery para pruebas en dispositivo. La API legacy MediaPipe LLM Inference no ha sido verificada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Bielik-1.5B-v3.0-Instruct-LiteRT-LM | 1.5B | 1024 / 2048 | pl | Apache 2.0 | `.litertlm` (LiteRT-LM, on-device) |
| Bielik-1.5B-v3.0-Instruct (modelo base) | 1.5B | no disponible en esta ficha | pl | Apache 2.0 | safetensors / GGUF segun publicacion original (no confirmado aqui) |
| Alternativas on-device de 1-2B en formato LiteRT-LM | no disponible | no disponible | no disponible | no disponible | `.litertlm` |

No se dispone de datos de rendimiento comparado entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Es un "test build" experimental generado desde una revision concreta del codigo; no debe tratarse como una release estable para produccion.
- Solo soporta polaco; no hay capacidades multilingues documentadas.
- Ventana de contexto limitada a 1024 o 2048 tokens segun el bundle, muy inferior a la de modelos actuales.
- La cuantizacion INT4 puede degradar la calidad: la variante INT4 por canal fallo una pregunta factual simple en la prueba corta.
- Compatibilidad con GPU Android no verificada y con fallos reportados en los bundles INT4 blockwise originales; el backend CPU es el unico validado por el autor.
- La API legacy MediaPipe LLM Inference no ha sido verificada.
- Riesgo de alucinacion inherente a un modelo de 1.5B cuantizado; no se documentan evaluaciones de sesgo.
- Licencia Apache 2.0 permite uso comercial, pero la falta de validacion y el caracter experimental desaconsejan su uso en produccion sin pruebas adicionales.
- El repositorio incluye varios bundles (4,3 GB en total); conviene descargar solo el necesario y verificar el SHA-256 companero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/speakleash/Bielik-1.5B-v3.0-Instruct-LiteRT-LM
- Modelo base: https://huggingface.co/speakleash/Bielik-1.5B-v3.0-Instruct
- Google AI Edge Gallery (importacion de modelos locales): https://github.com/google-ai-edge/gallery/wiki/6.-Importing-Local-Models-%28optional%29
