# PedroMarinhoDev/Qwen3-ASR-ComfyUI

## Resumen

Qwen3-ASR-ComfyUI es un repositorio de pesos redistribuidos y adaptados del modelo de reconocimiento automático del habla Qwen3-ASR, empaquetado específicamente para su uso con los nodos nativos del paquete ComfyUI-Drama3. El autor, PedroMarinhoDev, no entrena un modelo nuevo: convierte los checkpoints bf16 originales de Qwen (ASR de 1.7B y 0.6B, más el alineador forzado de 0.6B) a un único archivo safetensors por tamaño, con el encoder de audio bajo el prefijo `audio_tower.` y el decodificador bajo `decoder.model.`, para que ComfyUI pueda cargarlos sin dependencias Python adicionales.

La relevancia del repositorio es de integración más que de investigación: permite transcribir audio en 30 idiomas y 22 dialectos chinos dentro de un flujo ComfyUI, con detección o forzado de idioma y un campo de contexto para sesgar el reconocimiento hacia nombres y términos propios. El alineador forzado añade marcas de tiempo por palabra, lo que habilita subtítulos sincronizados en el editor de Drama 3.

Técnicamente se apoya en el decodificador Qwen3 nativo de ComfyUI con un encoder de audio añadido. El repo ocupa 7.5 GB e incluye tres archivos: 4.1 GB para el ASR de 1.7B, 1.6 GB para el de 0.6B y 1.8 GB para el alineador. La licencia es Apache 2.0, igual que los modelos originales de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con encoder de audio y decodificador Qwen3 (según model card) |
| Parametros totales | 1.7B (ASR grande), 0.6B (ASR pequeño), 0.6B (alineador forzado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el encoder atiende en ventanas de 8 s en clips largos |
| Tipos de cuantizacion | bf16 (único formato publicado en el repo) |
| Idiomas soportados | 30 idiomas y 22 dialectos chinos (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un archivo por modelo) |

## Arquitectura y entrenamiento

El repositorio no entrena ni afina ningún modelo: redistribuye los tensores bf16 originales de Qwen3-ASR-1.7B, Qwen3-ASR-0.6B y Qwen3-ForcedAligner-0.6B sin modificar, reorganizados en un solo archivo por checkpoint mediante `tools/convert.py asr`. La arquitectura subyacente combina un encoder de audio (`audio_tower.`) con un decodificador de la familia Qwen3 (`decoder.model.`), y la LM head se omite porque coincide tensor a tensor con la tabla de embeddings. La configuración del modelo se guarda en los metadatos del archivo safetensors.

El alineador forzado conserva su cabeza de clasificación (`timestamp_head.weight`), que asigna a cada palabra una marca temporal en pasos de 80 ms. En clips largos, el encoder atiende en ventanas de 8 s, replicando el comportamiento del backend vLLM de Qwen (su backend de transformers atiende el clip completo), lo que puede alterar puntuación menor. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO, ya que esos detalles pertenecen a los modelos originales de Qwen y no se documentan en este repositorio.

## Capacidades

- Reconocimiento automático del habla (ASR) en 30 idiomas y 22 dialectos chinos, incluyendo canto.
- Detección automática de idioma o forzado manual mediante el parámetro `language`.
- Sesgo de reconocimiento mediante un campo `context` para nombres propios y terminología específica.
- Alineación forzada a nivel de palabra con resolución de 80 ms mediante Qwen3-ForcedAligner.
- Integración nativa en ComfyUI con los nodos Load Qwen3-ASR y Qwen3-ASR Transcribe.
- Salida de texto y del idioma detectado en una sola pasada.
- Generación de subtítulos sincronizados palabra a palabra en el editor de Drama 3.
- No se documentan capacidades de tool calling, agentes, visión ni audio generativo.

## Casos de uso

- Transcripción de voz en flujos ComfyUI: el nodo Qwen3-ASR Transcribe convierte un clip de audio en texto directamente dentro del grafo, sin salir del entorno, lo que simplifica pipelines de vídeo con narración.
- Subtitulado automático sincronizado: el alineador forzado proporciona la marca temporal de cada palabra, que el editor de Drama 3 usa para generar subtítulos que siguen la voz palabra a palabra.
- Doblaje y localización: la detección de idioma y el soporte de 30 idiomas permiten transcribir material en varios idiomas y forzar el idioma cuando la detección automática falla en clips cortos o con ruido.
- Transcripción con vocabulario específico: el campo `context` permite sesgar el reconocimiento hacia nombres de personajes, marcas o jerga técnica, útil en entrevistas, podcasts o documentales.
- Contenido en chino con dialectos: el soporte de 22 dialectos chinos cubre casos que los ASR genéricos suelen fallar, como material audiovisual regional.
- Prototipado rápido en estación de trabajo: con el modelo de 0.6B, un clip de 6,6 s se transcribe en aproximadamente 1 s en una RTX 3090, incluida la carga del modelo, lo que permite iterar sobre guiones y borradores.
- Análisis de material musical o cantado: la model card indica soporte de canto, lo que abre la puerta a extraer letras de grabaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta comparaciones cualitativas y de fidelidad frente al código original de Qwen:

| Prueba | Resultado |
|---|---|
| Ids de prompt frente a `qwen-asr` | idénticos |
| Salida del encoder en fp32 | coincide dentro de 1e-6 |
| Primer token generado | idéntico |
| Transcripciones en clips de hasta 8 s | coincidentes |
| Alineador en toma de 40 s (131 palabras) | 121 palabras con tiempos idénticos; el resto dentro de 0,16 s |
| Clip de 6,6 s en RTX 3090 (1.7B) | ~2 s, carga incluida |
| Clip de 6,6 s en RTX 3090 (0.6B) | ~1 s, carga incluida |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño de archivo, el ASR de 1.7B en bf16 requiere al menos ~4,1 GB solo para pesos, el de 0.6B ~1,6 GB y el alineador ~1,8 GB, más overhead de activaciones y encoder de audio.
- GPU recomendadas: RTX 3090 verificada en la model card; previsiblemente cualquier GPU con 8 GB o más para el modelo de 0.6B y 12 GB o más para el de 1.7B.
- Cabe en GPU de consumo: sí, al menos el modelo de 0.6B y el alineador; el de 1.7B en bf16 debería caber en tarjetas de 8-12 GB, aunque no se documenta el consumo exacto.
- Opciones de despliegue: ComfyUI con el paquete ComfyUI-Drama3 (v0.40 o superior); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para estos archivos concretos.
- Latencia y throughput: ~2 s por clip de 6,6 s con el 1.7B y ~1 s con el 0.6B en RTX 3090, incluyendo carga del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-ASR-ComfyUI (este repo) | 1.7B / 0.6B + alineador 0.6B | no disponible (ventanas de 8 s en encoder) | 30 idiomas + 22 dialectos chinos | Apache 2.0 | safetensors |
| Qwen3-ASR-1.7B original | 1.7B | no disponible | 30 idiomas + 22 dialectos chinos | Apache 2.0 | safetensors (checkpoint original) |
| Qwen3-ASR-0.6B original | 0.6B | no disponible | 30 idiomas + 22 dialectos chinos | Apache 2.0 | safetensors (checkpoint original) |
| Qwen3-ForcedAligner-0.6B original | 0.6B | no disponible | no disponible | Apache 2.0 | safetensors (checkpoint original) |

No se dispone de datos de benchmarks comparativos con otros ASR (Whisper, Parakeet, etc.) en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de calidad.

## Limitaciones y advertencias

- El repositorio es una redistribución de pesos de Qwen, no un modelo propio; el autor declara no estar afiliado ni respaldado por el equipo Qwen.
- Solo se publican pesos en bf16; no hay versiones cuantizadas (GGUF, int8, int4) en el repo, lo que limita el despliegue en hardware con poca VRAM.
- En clips de más de 8 s el encoder atiende por ventanas, lo que puede introducir diferencias de puntuación (por ejemplo, comas) frente al backend de transformers de Qwen.
- El alineador no es perfecto: en la prueba de 40 s, 10 de 131 palabras difirieron, con desviaciones de hasta 0,16 s.
- No se documentan sesgos específicos, pero al heredar el comportamiento de Qwen3-ASR, es previsible que arrastre los sesgos del dataset original, no detallado aquí.
- Riesgo de alucinación en audio ruidoso o con habla solapada: no se aportan tasas de error (WER) que permitan acotar el riesgo.
- No se especifican los 30 idiomas concretos ni el rendimiento por idioma; el soporte multilingüe se anuncia pero no se cuantifica.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y el NOTICE del repositorio.
- Dependencia de ComfyUI v0.40 o superior y del paquete ComfyUI-Drama3; no hay soporte documentado para otros runtimes.
- El campo `context` y el forzado de idioma pueden degradar el reconocimiento si se usan con valores incorrectos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PedroMarinhoDev/Qwen3-ASR-ComfyUI
- Nodos en GitHub: https://github.com/PedroMarinhoDev/ComfyUI-Drama3
- Drama 3 para ComfyUI: https://huggingface.co/PedroMarinhoDev/Drama-3-ComfyUI
- Modelo original Qwen3-ASR-1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio Qwen3-ASR en GitHub: https://github.com/QwenLM/Qwen3-ASR
