# PageEcho/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit

## Resumen

Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit es la conversion a 8 bits en formato MLX del modelo de sintesis de voz Qwen3-TTS-12Hz-0.6B-CustomVoice, desarrollado originalmente por el equipo Qwen de Alibaba Cloud y convertido por la comunidad MLX. Este repositorio concreto es un espejo (mirror) publicado por PageEcho, una aplicacion de lectura offline para iOS e iPadOS, que lo utiliza para leer libros en voz alta directamente en el dispositivo. No se trata de un modelo nuevo ni de una cuantizacion adicional: los ficheros son identicos byte a byte a los del repositorio `mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit` en la revision `049ef77fe8816b536193c0c25f9a214d17921282`.

El modelo resuelve el problema de la sintesis de voz (text-to-speech) con voces personalizables en entornos de computo local, sin depender de la nube. Con 905.788.672 parametros totales y un peso de 1,29 GB en safetensors (mas 682,3 MB del tokenizer de voz), esta pensado para ejecutarse en hardware Apple Silicon mediante MLX, incluyendo telefonos como el iPhone 15 Pro. La salida es audio mono a 24 kHz.

Su relevancia actual radica en que demuestra que un TTS de calidad puede correr integramente en un dispositivo movil con 8 GB de RAM, con un consumo de memoria de aproximadamente 2.055 MB con el modelo cargado. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (text-to-speech, 12 Hz); pesos en formato MLX |
| Parametros totales | 905.788.672 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); incluye tokenizer de voz en safetensors aparte |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3-TTS-12Hz-0.6B-CustomVoice mas alla de que se trata de un sistema de sintesis de voz con un tokenizer de habla dedicado (682,3 MB en safetensors) y un modelo principal de 1,29 GB. El sufijo "12Hz" hace referencia a la tasa de tokens de audio del modelo, y "CustomVoice" indica que soporta voces personalizables. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de este repositorio concreto es la conversion a 8 bits en MLX, que reduce el peso lo suficiente para caber en la memoria de un telefono moderno. PageEcho documenta varios detalles de integracion relevantes: el repositorio no incluye `tokenizer.json` (hay que ensamblarlo a partir de `vocab.json`, `merges.txt` y `tokenizer_config.json`), los ids 2048-3071 del primer codebook son tokens de control que deben enmascararse excepto el token de fin (2150), y la cache de buffers de MLX debe acotarse porque por defecto es ilimitada y supone un riesgo en telefonos con 4-6 GB de memoria.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto, con salida de audio mono a 24 kHz.
- Soporte de voces personalizables (CustomVoice) segun el nombre del modelo base.
- Ejecucion en dispositivo (on-device) mediante MLX en hardware Apple Silicon.
- Inferencia en iOS/iPadOS a traves de mlx-swift, con implementacion propia de PageEcho.
- Generacion por codebooks con tokens de control enmascarables para controlar la muestreo.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Lectura en voz alta de libros en una app iOS: PageEcho usa este modelo para narrar libros offline en el dispositivo, sin enviar texto a servidores externos, lo que protege la privacidad del usuario y elimina la latencia de red.
- Audiolibros y contenido largo: el modelo sintetiza parrafos completos y, cuando la generacion supera el limite de tokens sin emitir el token de fin, PageEcho regenera el texto en dos mitades para completar el render.
- Accesibilidad: conversion de texto a voz para usuarios con discapacidad visual o dificultades de lectura, ejecutandose localmente en el telefono sin conexion.
- Asistentes de voz offline: integracion en apps que necesitan respuestas habladas sin depender de APIs en la nube, gracias al bajo consumo de memoria (unos 2 GB con el modelo cargado).
- Prototipado de TTS en macOS con MLX: uso con mlx-audio 0.3.0 o superior para experimentar con sintesis de voz en Apple Silicon antes de portar a movil.
- Aplicaciones de lectura infantil o aprendizaje de idiomas: narracion de cuentos y textos con voces personalizables, con la ventaja de funcionar sin conexion.
- Investigacion en TTS eficiente: punto de partida para estudiar cuantizacion 8-bit en MLX y su impacto en calidad y latencia en dispositivos de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MOS, WER, etc.) en la informacion disponible. Las unicas mediciones son de memoria, realizadas por PageEcho en un iPhone 15 Pro (8 GB) el 25 de noviembre de 2026, como observaciones unicas y no como benchmark:

| Medicion | Resultado |
|---|---|
| Memoria de la app con el modelo cargado y reproduccion en pausa | ~2.055 MB |
| Memoria de la app tras liberar el modelo | 374 MB |
| Limite de memoria de la app en ese telefono | 3.376 MB por defecto; 6.144 MB con el entitlement de limite ampliado |

La velocidad de sintesis en el telefono no se registro como numero.

## Requisitos de hardware

- Memoria estimada con el modelo cargado: aproximadamente 2.055 MB en iPhone 15 Pro (modelo de 1,29 GB mas tokenizer de voz de 682,3 MB y overhead de MLX).
- Almacenamiento: PageEcho recomienda 4,5 GB libres para la descarga y el despliegue (los ficheros se preparan primero y luego se mueven a su ubicacion).
- GPU recomendadas: Apple Silicon (M1 en adelante) y chips A-series recientes con Metal; probado en iPhone 15 Pro.
- Cabe en hardware de consumo: si, en iPhone/iPad con 8 GB de RAM; en telefonos con 4-6 GB hay que acotar la cache de buffers de MLX.
- Opciones de despliegue: mlx-audio 0.3.0 o superior, mlx-swift (implementacion propia de PageEcho); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Limitacion de plataforma: iOS no permite trabajo de Metal en segundo plano, por lo que el modelo no puede seguir sintetizando cuando la app pasa a segundo plano; PageEcho cede la reproduccion a la voz del sistema en ese caso.
- Latencia y throughput: no disponibles como cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparacion mas directa es con el propio modelo base sin cuantizar y con la conversion original de mlx-community:

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| PageEcho/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit | 905.788.672 | MLX 8-bit | Apache 2.0 | Espejo exacto del de mlx-community |
| mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit | 905.788.672 | MLX 8-bit | Apache 2.0 | Conversion original con mlx-audio 0.3.0 |
| Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice | no disponible | safetensors (sin cuantizar) | Apache 2.0 | Modelo base de Alibaba Cloud |

No se dispone de informacion sobre otros modelos TTS comparables (parametros, contexto, rendimiento) en la documentacion proporcionada.

## Limitaciones y advertencias

- Es un espejo, no un modelo nuevo: no se ha reconvertido ni recuantizado nada; para uso con mlx-audio y versiones mas recientes hay que acudir al repositorio original de mlx-community.
- No incluye `tokenizer.json`: los runtimes que necesitan el formato de fichero unico deben ensamblarlo a partir de `vocab.json`, `merges.txt` y `tokenizer_config.json` (el ensamblaje es determinista, 5.364.050 bytes).
- Los ids 2048-3071 del primer codebook son tokens de control y deben enmascararse al muestrear, excepto el token de fin (2150); ignorarlo degrada la calidad del audio.
- La cache de buffers de MLX es ilimitada por defecto, lo que puede provocar problemas de memoria en telefonos con 4-6 GB de RAM.
- En iOS no hay GPU en segundo plano: la sintesis se interrumpe al salir de la app.
- La generacion puede alcanzar el limite de tokens sin emitir el token de fin; hay que prever regeneracion o troceado del texto.
- Salida limitada a audio mono a 24 kHz.
- No se documentan los idiomas soportados ni sesgos conocidos del modelo base.
- Riesgo de alucinacion en el sentido de prosodia o pronunciacion incorrecta no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el espejo no esta afiliado ni respaldado por Qwen ni por mlx-community.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PageEcho/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Conversion original de mlx-community: https://huggingface.co/mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- App PageEcho en App Store: https://apps.apple.com/app/id6755965837
- Sitio de PageEcho: https://page-echo.com
