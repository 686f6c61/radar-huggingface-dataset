# talkxo/saymore-e1

## Resumen

Saymore E1 es un modelo de lenguaje de texto de aproximadamente 0,8 mil millones de parametros desarrollado por TalkXO, derivado de Qwen/Qwen3.5-0.8B-Base mediante cuantizacion a 4 bits en formato GGUF. Su proposito es ejecutar la funcion Autocomplete de la aplicacion Saymore para Mac: sugiere la siguiente palabra o el final de una frase mientras el usuario escribe en cualquier aplicacion, de forma completamente local y sin conexion a servidores.

La relevancia del modelo radica en su enfoque de inferencia en dispositivo: un unico archivo de 542 MB, compatible con llama.cpp, que se descarga una vez durante la configuracion y se ejecuta sin envio de datos a la nube. Se trata de un modelo base (no ajustado para instrucciones ni conversacion) optimizado para continuaciones cortas de texto, con soporte declarado para ingles, espanol, frances, aleman, italiano, portugues e hindi, aunque la model card advierte que la calidad varia entre idiomas y que algunos solo se probaron con muestras pequenas.

El modelo forma parte de una familia que preve adaptadores LoRA (E1 Autocomplete y E1 Rewrite) para anadir capacidades sobre una unica copia de los pesos en el dispositivo; ninguno de esos adaptadores esta publicado todavia. La licencia Apache 2.0 facilita su uso comercial y su integracion en productos de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (herencia de Qwen3.5-0.8B-Base; detalles internos de la arquitectura no disponibles) |
| Parametros totales | 772.845.888 (~0,8 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits), con tensores MTP conservados |
| Idiomas soportados | Ingles, espanol, frances, aleman, italiano, portugues e hindi (probados en Saymore; la metadata del Hub solo lista en e hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo saymore-base-q4.gguf, 541.903.424 bytes) |

## Arquitectura y entrenamiento

Saymore E1 es un modelo base derivado de Qwen/Qwen3.5-0.8B-Base, cuantizado a 4 bits (Q4_K_M) para su ejecucion con llama.cpp. La model card no detalla la arquitectura interna mas alla de su base, ni el numero de tokens de entrenamiento ni la composicion del dataset original; tampoco indica si hubo fases de RLHF o DPO en el modelo base. El autor declara que los tensores MTP (multi-token prediction) se conservan en la cuantizacion, lo que sugiere soporte para decodificacion especulativa en llama.cpp, si bien no se documentan tasas de aceleracion.

El modelo no ha sido ajustado para seguir instrucciones ni para mantener conversaciones: es un modelo de continuacion de texto. Sobre el se preve cargar adaptadores LoRA (E1 Autocomplete y E1 Rewrite) para especializarlo en tareas concretas sin duplicar los pesos en disco. La model card indica que el modelo no se reentrena con lo que el usuario escribe; el aprendizaje de nombres y frases se gestiona en la aplicacion Saymore, no en los parametros.

## Capacidades

- Continuacion de texto para autocompletado: sugiere la siguiente palabra o el final de una frase a partir del contexto previo al cursor.
- Generacion de texto corto en modo completado (llama-completion) con control de temperatura y numero de tokens.
- Servidor local compatible con llama-server para integracion en aplicaciones de escritorio.
- Inferencia completamente en dispositivo y sin conexion, sin llamadas a servidores externos.
- Contexto conversacional en aplicaciones de chat: la aplicacion Saymore le pasa la conversacion previa como prefijo (no es una capacidad del modelo por si mismo).
- Multilinguee en siete idiomas declarados (en, es, fr, de, it, pt, hi), con calidad variable segun idioma.
- No soporta instrucciones, tool calling, function calling ni razonamiento multi-paso: es un modelo base de continuacion.
- No dispone de vision, audio ni modo de pensamiento.

## Casos de uso

- Autocompletado de escritorio: integrado en Saymore for Mac, el modelo sugiere la siguiente palabra en ambar tras el cursor y el usuario acepta con Tab (palabra) o flecha derecha (sugerencia completa); funciona en cualquier aplicacion y sin conexion.
- Asistentes de escritura locales: un editor de texto o correo puede llamar a llama-server en localhost para ofrecer sugerencias inline sin enviar el contenido del usuario a la nube, lo que es adecuado para documentos confidenciales.
- Extensiones de navegador o IDE para continuaciones rapidas: al ser un GGUF Q4_K_M de 542 MB, puede empaquetarse en una aplicacion Electron o Tauri y ejecutarse con llama.cpp en segundo plano.
- Autocompletado en aplicaciones de mensajeria: con el contexto anterior de la conversacion como prefijo, el modelo propone terminaciones de frase de forma local en chat.
- Prototipado de funciones de escritura asistida: un desarrollador puede usar llama-completion con temperatura 0 para obtener continuaciones deterministas al disenar un flujo de dictado o redaccion.
- Complemento para herramientas de transcripcion de voz: la aplicacion Saymore combina dictado y escritura; el modelo puede cerrar frases transcritas con la siguiente palabra probable.
- Evaluacion y comparacion de modelos pequenos en dispositivo: sirve como referencia de cuantizacion Q4_K_M de Qwen3.5-0.8B-Base para medir latencia y calidad en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 0,6-0,8 GB para el archivo GGUF Q4_K_M de 542 MB, mas la memoria de la cache KV que dependa de la longitud de contexto (no especificada).
- GPU recomendadas: no se publican recomendaciones del autor; por tamano, el modelo es apto para GPUs de consumo como RTX 3060, RTX 4060 o superiores, y funcionara tambien en Apple Silicon (Saymore for Mac se ejecuta en Mac).
- Cabe en GPU de consumo: si, incluida cualquier GPU con 1-2 GB de VRAM libre, y tambien en CPU.
- Opciones de despliegue: llama.cpp (llama-completion y llama-server), descarga via hf download talkxo/saymore-e1 saymore-base-q4.gguf; no se indica compatibilidad con vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saymore E1 (talkxo/saymore-e1) | ~0,8B | no disponible | GGUF Q4_K_M | Apache 2.0 | Hugging Face y Saymore for Mac |
| Qwen/Qwen3.5-0.8B-Base | ~0,8B | no disponible | no disponible en esta busqueda | Apache 2.0 (segun la model card de Saymore E1) | Hugging Face |
| Otros modelos de autocompletado on-device | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion solida es con su propio modelo base, Qwen3.5-0.8B-Base: Saymore E1 es una cuantizacion Q4_K_M de ese modelo con los tensores MTP conservados, sin ajuste adicional documentado en este repositorio.

## Limitaciones y advertencias

- Es un modelo base, no un modelo de chat ni ajustado a instrucciones: no sigue ordenes ni mantiene conversaciones.
- Las sugerencias son conjeturas de continuacion, no hechos, y pueden ser incorrectas o contradictorias.
- Puede reproducir sesgos presentes en el texto web con el que se entreno el modelo base.
- La calidad varia entre idiomas; la model card indica que algunos de los siete idiomas se probaron solo con muestras pequenas.
- La metadata del Hub solo lista ingles e hindi, mientras que la model card declara siete idiomas: existe una discrepancia que conviene tener en cuenta.
- La longitud de contexto no esta documentada, lo que complica dimensionar la cache KV en produccion.
- El funcionamiento de Autocomplete en Saymore se describe como experimental y en mejora.
- El modelo lee las palabras antes del cursor y, en aplicaciones de chat, la conversacion previa; no se ejecuta en campos de contrasena ni en aplicaciones excluidas por el usuario, pero conviene revisar esos controles en despliegues propios.
- La licencia Apache 2.0 permite uso comercial y modificacion; no se documentan restricciones adicionales.
- Los adaptadores LoRA E1 Autocomplete y E1 Rewrite no estan publicados todavia, por lo que las capacidades futuras de la familia no son verificables.

## Enlaces

- Hugging Face: https://huggingface.co/talkxo/saymore-e1
- Producto Saymore: https://talkxo.com/saymore
- Sitio de TalkXO: https://talkxo.com
- Perfil de TalkXO en Hugging Face: https://huggingface.co/talkxo
- Modelo base Qwen3.5-0.8B-Base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Peso cuantizado: https://huggingface.co/talkxo/saymore-e1/blob/main/saymore-base-q4.gguf
