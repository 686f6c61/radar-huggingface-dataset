# romananderson/ACE-Music-V1-Flash-utils

## Resumen

ACE-Music-V1-Flash-utils es un repositorio de utilidades publicado por el usuario romananderson que contiene `AceSpecEncoderV2`, un codificador de audio estéreo a 48 kHz de 84,15 millones de parámetros, junto con nodos personalizados para ComfyUI. Su función es cubrir una pieza ausente en ACE Music V1 Flash: convertir audio real (MP3, WAV, FLAC) en el "blueprint" de audio de 128 canales y 25 fotogramas por segundo que espera el decodificador EAR-VAE2 de ACE Music V1 Flash. El modelo base, ACE-Music/ACE-Music-V1-Flash, solo publicó la mitad decodificadora de su códec de audio, por lo que sin este encoder no había forma oficial de introducir canciones reales en el pipeline.

La versión V2 es una reescritura completa respecto a la v1 (67,4 MB) que reduce el error de blueprint en más de un 43 %, eleva la similitud vocal con cantantes reales del 81,9 % al 86,1 % y añade un modo opcional de autocorrección en bucle cerrado que verifica su salida con el propio decodificador de ACE en menos de 0,8 segundos por canción de 30 segundos. El repositorio se distribuye bajo licencia Apache-2.0, con pesos en formato safetensors y código PyTorch independiente que solo requiere `torch` y `safetensors`.

Es relevante ahora porque habilita flujos de trabajo de edición, remezcla y condicionamiento de audio real sobre ACE Music V1 Flash tanto en ComfyUI como en código propio, algo que hasta la fecha no era posible con los componentes oficiales del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio con doble rejilla tiempo-frecuencia (bandas finas de 2.048 frecuencias a 11,7 Hz de espaciado y ventana temporal rápida de 20 ms); detalles internos de capas no disponibles |
| Parametros totales | 84,15 M (`ace_spec_encoder_v2.safetensors`, 168,9 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de audio); procesa audio a 48 kHz estéreo con salida de 25 fotogramas por segundo |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors (presumiblemente fp32/fp16, no especificado) |
| Idiomas soportados | No aplica (audio); idiomas no disponibles en la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`ace_spec_encoder_v2.safetensors`; también `ace_spec_encoder_v1.safetensors` heredado) |

## Arquitectura y entrenamiento

`AceSpecEncoderV2` es un codificador de audio diseñado específicamente para alinearse con el decodificador EAR-VAE2 SpecDecoder de ACE Music V1 Flash. La innovación principal es el procesamiento simultáneo con dos rejillas tiempo-frecuencia: una "oreja" de tono y armonía fina con 2.048 bandas de frecuencia y 11,7 Hz de espaciado, que replica banda por banda la rejilla del decodificador de ACE para mantener afinación de graves, acordes de guitarra y tono vocal; y una "oreja" de temporización rápida con ventana de 20 ms, orientada a capturar ataques de batería, púas de guitarra y transitorios vocales. La v1 heredaba una rejilla de 480 bandas, lo que limitaba su precisión.

La salida es un tensor de latentes de forma `[B, 128, T_25hz]`, es decir, 128 canales a 25 fotogramas por segundo, exactamente el formato `LATENT` de ComfyUI con `type: "audio"` que consumen los nodos `VAEDecodeAudio` y `KSampler` de ACE Music V1 Flash. El modo opcional de autocorrección en bucle cerrado ("Closed-Loop") reinyecta la salida por el decodificador de ACE para verificar y corregir el resultado, con un coste inferior a 0,8 segundos por canción de 30 segundos.

No se dispone de información sobre el número de tokens, composición del dataset de entrenamiento ni si se emplearon técnicas de RLHF o DPO; la model card no detalla el procedimiento de entrenamiento.

## Capacidades

- Codificación de audio real (MP3, WAV, FLAC) a 48 kHz estéreo en el blueprint de 128 canales y 25 fps de ACE Music V1 Flash.
- Remuestreo automático de 44,1 kHz a 48 kHz estéreo en el nodo de ComfyUI.
- Correspondencia de blueprint del 99,35 % en canciones de estudio reales no vistas y del 98,86 % en pistas nativas de ACE no vistas.
- Similitud vocal con cantantes reales del 86,1 % (frente al 81,9 % de la v1).
- Modo de autocorrección en bucle cerrado opcional mediante conexión del VAE de ACE, con verificación a través del decodificador propio de ACE.
- Integración nativa con ComfyUI mediante dos nodos personalizados: carga del encoder y codificación de audio a latente.
- Ejecución independiente en PyTorch con `AceSpecEncoderV2.from_pretrained(...)`, requiriendo solo `torch` y `safetensors`.
- No se mencionan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes; es un componente de audio, no un modelo de lenguaje.

## Casos de uso

- Edición y remezcla de canciones reales en ComfyUI: el usuario introduce un MP3 o WAV en el nodo de codificación, obtiene un latente compatible con ACE y lo pasa por `KSampler` y `VAEDecodeAudio` para regenerar o modificar secciones manteniendo la estructura armónica y rítmica de la grabación original.
- Condicionamiento de generación musical sobre audio de referencia: usar el blueprint extraído de una canción existente como entrada al DiT de ACE Music V1 Flash para generar variaciones con estilo, letra o instrumentación nuevos pero anclados al timbre y la progresión original.
- Clonación y transferencia de voz cantada: el 86,1 % de similitud vocal con cantantes reales permite usar el encoder para conservar características vocales de una grabación al regenerar la pista con ACE, útil en producción musical y demos.
- Flujos de trabajo de producción musical en estudio: convertir grabaciones de estudio a latentes para aplicar transformaciones (cambio de estilo, reorquestación, extensión de pistas) dentro de un pipeline de ComfyUI sin salir del entorno visual.
- Investigación sobre códecs de audio y latentes musicales: el encoder permite estudiar la correspondencia entre audio real y el espacio latente de 128 canales de EAR-VAE2, así como entrenar o evaluar modelos que operen en ese espacio.
- Integración en herramientas de DJ y mashup automatizado: codificar pistas de una biblioteca musical a latentes de 25 fps para mezclarlas, empalmar secciones o generar transiciones mediante el decodificador de ACE, con tiempos de codificación de aproximadamente 0,16 segundos por cada 30 segundos de audio en modo de una pasada.
- Validación de calidad mediante el modo de autocorrección: en pipelines donde la fidelidad al original es crítica, activar el bucle cerrado con el VAE de ACE para verificar que el blueprint reconstruye fielmente la canción antes de continuar el procesado.

## Benchmarks y rendimiento

| Metrica | AceSpecEncoderV2 | AceSpecEncoderV1 |
|---|---|---|
| Correspondencia de blueprint en canciones de estudio reales no vistas | 99,35 % | No disponible |
| Correspondencia de blueprint en pistas nativas de ACE no vistas | 98,86 % | 97,99 % |
| Similitud vocal con cantantes reales | 86,1 % | 81,9 % |
| Pruebas ciegas de escucha y similitud vocal | 3/3 PASS | No disponible |
| Reduccion del error de blueprint frente a v1 | > 43 % | Referencia |
| Tiempo de codificacion (30 s de audio, una pasada) | ~0,16 s | No disponible |
| Tiempo en modo autocorreccion (30 s de audio) | < 0,8 s | No aplica |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al tratarse de un codificador de audio y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 84,15 M de parámetros y pesos de 168,9 MB, la huella en VRAM es muy reducida (del orden de menos de 1 GB incluyendo buffers de activación), aunque la model card no proporciona cifras exactas.
- GPU recomendadas: no especificadas; por el tamaño del modelo, cualquier GPU con al menos unos pocos GB de VRAM es suficiente, incluidas GPUs de consumo.
- Compatibilidad con GPU de consumo: sí, previsiblemente en cualquier RTX o equivalente moderna; no se detallan modelos concretos.
- Opciones de despliegue: nodos personalizados de ComfyUI (instalación con `git clone` en `ComfyUI/custom_nodes/`), o ejecución independiente en PyTorch con `torch` y `safetensors`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 0,16 segundos por cada 30 segundos de audio en modo de una pasada; menos de 0,8 segundos por 30 segundos en modo de autocorrección en bucle cerrado. No se especifica el hardware usado para estas mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / formato | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AceSpecEncoderV2 (este repo) | Codificador de audio a latentes EAR-VAE2 | 84,15 M | Audio 48 kHz estéreo, salida 128 canales a 25 fps | 99,35 % de correspondencia de blueprint; 86,1 % similitud vocal | Apache-2.0 | Hugging Face, ComfyUI |
| AceSpecEncoderV1 (mismo repo) | Codificador de audio a latentes EAR-VAE2 | No disponible (67,4 MB de pesos) | Audio 48 kHz estéreo, salida 128 canales a 25 fps | 97,99 % de correspondencia en pistas nativas; 81,9 % similitud vocal | Apache-2.0 | Hugging Face, ComfyUI |
| HoppouAI/ACE-Music-v1-Flash-Audio-Tokenizer | Tokenizador de audio a codigos musicales (paso 1) | No disponible | Audio a codigos semanticos de 32.768 palabras | 22,8 % de coincidencia exacta top-1 | No disponible en la informacion proporcionada | Hugging Face |
| EAR-VAE2 SpecDecoder (componente oficial de ACE Music V1 Flash) | Decodificador de latentes a audio | No disponible | Latentes 128 canales a 25 fps a audio 48 kHz estéreo | No disponible | No disponible en la informacion proporcionada | Integrado en ACE Music V1 Flash |

## Limitaciones y advertencias

- Es un componente auxiliar de codificación, no un modelo generativo completo: por sí solo no produce música, solo convierte audio a latentes para el pipeline de ACE Music V1 Flash.
- La correspondencia de blueprint no es del 100 % (99,35 % en audio real, 98,86 % en pistas nativas), por lo que pueden existir diferencias audibles tras la reconstrucción, especialmente en material fuera de la distribución de entrenamiento.
- El modo de autocorrección requiere conectar el VAE de ACE Music V1 Flash y aumenta el tiempo de proceso de aproximadamente 0,16 s a menos de 0,8 s por cada 30 segundos de audio.
- La model card no detalla el dataset de entrenamiento ni el hardware de referencia para las mediciones, lo que dificulta reproducir los resultados.
- El repositorio tiene 0 descargas y 10 likes en el momento de la consulta; se trata de un proyecto reciente (creado el 13 de diciembre de 2026) sin adopción masiva demostrada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base ACE Music V1 Flash y el tokenizador recomendado de HoppouAI tienen sus propias condiciones que deben revisarse por separado.
- No se proporciona información sobre sesgos, comportamiento multilingüe ni riesgos de alucinación, que no aplican directamente a un codificador de audio, aunque la fidelidad de reconstrucción depende de la calidad y el formato del audio de entrada.
- La versión v1 se mantiene en el repositorio por compatibilidad, pero la model card recomienda usar V2 en configuraciones nuevas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/romananderson/ACE-Music-V1-Flash-utils
- Modelo base ACE Music V1 Flash: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Tokenizador de audio recomendado para el paso 1: https://huggingface.co/HoppouAI/ACE-Music-v1-Flash-Audio-Tokenizer
