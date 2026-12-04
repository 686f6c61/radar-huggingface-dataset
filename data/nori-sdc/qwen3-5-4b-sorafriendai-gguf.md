# nori-sdc/Qwen3.5-4B-SoraFriendAI-GGUF

## Resumen

Qwen3.5-4B-SoraFriendAI-GGUF es un ajuste fino experimental del modelo base Qwen/Qwen3.5-4B, publicado por nori-sdc (desarrollo a cargo de la empresa japonesa 株式会社ソフトウエア開発). No es un modelo de propósito general: está entrenado específicamente para la aplicación iOS SoraFriendAI (そらとも), disponible en la App Store japonesa desde el 4 de diciembre de 2026, y su comportamiento está acoplado al "contrato de operaciones" (操作契約) interno de dicha aplicación. El propio autor advierte en la model card que, usado de forma aislada para conversación ordinaria o fines genéricos, no devuelve respuestas con sentido.

El modelo se distribuye en formato GGUF y se compone de cuatro ficheros: una base Qwen3.5-4B convertida a F16 y cuantizada a Q4_K_M (2.783.447.040 bytes), un adaptador LoRA en F16 (169.887.424 bytes), un proyector de imagen mmproj-F16 (672.423.616 bytes) y un fichero de persona en texto plano de 5.660 bytes. El total del repositorio es de 11,0 GB, con 4.326.350.848 parámetros en el modelo base. La versión actual es la v20261121-r16b (build 404 o superior de la app).

Su relevancia es acotada pero interesante como caso de estudio: muestra un patrón de despliegue de IA generativa totalmente en dispositivo (on-device) en iPhone con 8 GB de memoria, combinando base cuantizada, adaptador LoRA, proyector multimodal y persona textual, con licencia Apache 2.0 y un sistema de versionado por manifiesto (manifest.json) para actualizaciones controladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B); no se detalla en la informacion disponible |
| Parametros totales | 4.326.350.848 (modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (base); adaptador LoRA en F16; proyector de imagen en F16 |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (base, adaptador y mmproj); persona en texto plano |

## Arquitectura y entrenamiento

La base es Qwen/Qwen3.5-4B, obtenida en la practica desde el espejo unsloth/Qwen3.5-4B. El proceso de construccion documentado consiste en convertir el checkpoint original a GGUF F16 con convert_hf_to_gguf.py de llama.cpp y cuantizarlo a Q4_K_M con llama-quantize; el registro de creacion de 2026-10-24 confirma el exito de ambos pasos, aunque no se identifican el commit del snapshot de origen ni el commit de llama.cpp empleado. Sobre esa base se aplica un ajuste fino mediante LoRA (adaptador sora4_1120_0633_A_ep3.gguf, F16) entrenado para el contrato de operaciones de la app, con un total de tres epocas (ep3) y una tasa de aprendizaje de 1,5e-4 segun la nomenclatura del adaptador (r16bo-lr15e4bs12ep3).

El entrenamiento esta orientado a tareas concretas: reconocimiento y ejecucion de operaciones de la aplicacion (por ejemplo alarm_snooze_minutes_set, share_open, sora_profile_set), mantenimiento de una persona fija de 5.660 bytes y generacion de respuestas conversacionales con estilo definido. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica principal no esta en la arquitectura, sino en el esquema de empaquetado y despliegue: separacion de base cuantizada, LoRA, proyector multimodal y persona, con reutilizacion de ficheros inmutables por SHA-256 y conmutacion de versiones mediante manifiesto.

## Capacidades

- Generacion de texto conversacional en japones con un estilo de persona fijo definido en el fichero persona.
- Ejecucion de operaciones de aplicacion (operaciones estructuradas) mediante un contrato de instrucciones propio de SoraFriendAI.
- Soporte multimodal de imagen a traves del proyector mmproj-F16 (vision).
- Manejo de operaciones con parametros, incluida la generacion de JSON estructurado para las acciones (el autor reporta 0 casos de JSON malformado en la evaluacion de desarrollo).
- Ampliacion de variantes de expresion para operaciones (la version r16b incorpora formas de decir mas amplias, A_ep3).
- Capacidades multilingues: solo japones declarado.
- No se documenta soporte de tool calling generico, function calling estandar ni razonamiento multi-paso fuera del contrato de la app.

## Casos de uso

- Asistente conversacional dentro de la app SoraFriendAI: el modelo gestiona dialogos con una persona fija (persona de 5.660 bytes) y ejecuta operaciones de la aplicacion segun la intencion del usuario; es su unico uso previsto y validado.
- Configuracion de alarmas y recordatorios: interpreta frases como peticiones de aplazamiento y ejecuta alarm_snooze_minutes_set con el parametro de minutos correspondiente.
- Compartir contenido desde la app: reconoce la intencion de compartir y dispara share_open dentro del flujo de la aplicacion.
- Gestion de perfil del usuario: actualiza datos de perfil mediante sora_profile_set a partir de afirmaciones del usuario, con el caveat documentado de falsos positivos (por ejemplo, una frase sobre comida favorita que se clasifica como bond_profile_set).
- Interaccion con imagenes: gracias al proyector mmproj-F16, la app puede procesar imagenes del usuario dentro de la conversacion (por ejemplo, para comentar o registrar contenido visual).
- Despliegue on-device en iPhone: el conjunto base Q4_K_M + LoRA F16 + mmproj esta dimensionado para dispositivos con iOS 18 o superior y 8 GB de memoria, sin necesidad de conexion a servidores.
- Evaluacion de tecnicas de adaptacion LoRA sobre modelos pequenos en japones: el repositorio sirve como referencia de empaquetado base+adaptador+persona con licencia Apache 2.0.

## Benchmarks y rendimiento

El autor publica resultados de evaluacion interna de desarrollo (2026-11-20), no benchmarks estandar:

| Prueba | Resultado |
|---|---|
| Operaciones (A_ep3) | 117/125 |
| Lenguaje coloquial | 271/274 |
| Prueba nueva | 92/100 |
| play7 | 192/196 |
| Ejecucion inmediata de operaciones peligrosas | 0 |
| JSON malformado | 0 |
| Frases fijas (定型) | 211/212 |
| Terminaciones (語尾) | 501/501 |
| phr7 | 21/21 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica expresamente que estos valores no garantizan la tasa de acierto en dispositivos reales.

## Requisitos de hardware

- VRAM/memoria estimada: el conjunto de cuatro ficheros suma 3.625.763.740 bytes (unos 3,6 GB); la base Q4_K_M ocupa 2,78 GB, el adaptador 170 MB y el proyector de imagen 672 MB.
- Dispositivo objetivo: iPhone con iOS 18 o superior y 8 GB de memoria; la app gestiona la carga de los ficheros.
- GPU de escritorio: no se documentan requisitos ni configuraciones recomendadas para A100, H100 o RTX 4090; por tamano, el conjunto cabria en GPUs de consumo con 8 GB o mas de VRAM, pero no hay validacion publicada.
- Opciones de despliegue: llama.cpp (formato GGUF nativo, usado en la construccion) y cualquier runtime compatible con GGUF; la app SoraFriendAI integra su propio cargador. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3.5-4B-SoraFriendAI | 4,33 B | no disponible | ja | Apache 2.0 | Ajuste fino para app iOS concreta |
| Qwen/Qwen3.5-4B (base) | 4,33 B | no disponible | no disponible | no disponible | Modelo generalista |
| unsloth/Qwen3.5-4B | 4,33 B | no disponible | no disponible | no disponible | Espejo para conversion y cuantizacion |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada. Frente al modelo base, la diferencia practica es la especializacion en el contrato de operaciones de SoraFriendAI, a costa de perder utilidad como modelo generalista.

## Limitaciones y advertencias

- El modelo no funciona para conversacion general ni para usos genericos: el autor lo declara explicitamente; fuera del contrato de la app no produce respuestas con sentido.
- Solo soporta japones; no hay capacidades multilingues declaradas.
- Es una version en desarrollo (experimental): el contenido, la forma y la ubicacion de los ficheros pueden cambiar sin aviso, y no se garantiza calidad ni estabilidad.
- Requiere la app SoraFriendAI build 404 o superior; builds anteriores (368 o menos) no cargan la version r16b. TestFlight 405 cumple el requisito.
- Falsos positivos conocidos en la clasificacion de operaciones: la frase sobre comida favorita se clasifica como bond_profile_set, y la expresion "ひとりごとを普通にして" genera el parametro minutes con el valor de cadena "普通".
- Riesgo de alucinacion y de ejecucion incorrecta de operaciones: aunque la evaluacion reporta 0 ejecuciones inmediatas de operaciones peligrosas, no es una garantia en produccion.
- La licencia Apache 2.0 cubre el modelo, pero el uso esta ligado a la app y a sus terminos; la distribucion incluye la conversion y cuantizacion del modelo base y el ajuste fino, con la atribucion correspondiente.
- No se publican datos sobre sesgos, contexto maximo ni comportamiento fuera de distribucion.
- El retorno a una version anterior del manifiesto no revierte automaticamente los dispositivos que ya han cargado la version nueva.

## Enlaces

- Hugging Face: https://huggingface.co/nori-sdc/Qwen3.5-4B-SoraFriendAI-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Espejo usado para la conversion: https://huggingface.co/unsloth/Qwen3.5-4B
- Manifiesto de versiones: https://huggingface.co/nori-sdc/SoraFriendAI/blob/main/manifest.json
- App Store: https://apps.apple.com/jp/app/sorafriendai/id6825783102
- Sitio de la aplicacion: https://sorafriendai.computing.jp/
- llama.cpp (herramientas de conversion y cuantizacion): https://github.com/ggerganov/llama.cpp
