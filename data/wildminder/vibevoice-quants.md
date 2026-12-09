# Wildminder/VibeVoice-Quants

## Resumen

VibeVoice-Quants es un repositorio de checkpoints cuantizados de la familia VibeVoice de Microsoft, publicados por el usuario Wildminder para su uso con el paquete de nodos ComfyUI-VibeVoice. No se trata de un modelo nuevo, sino de una coleccion de conversiones de precision reducida (bf16, fp8, int8 y GGUF) de los modelos oficiales VibeVoice-1.5B, VibeVoice-7B, VibeVoice-Realtime-0.5B y VibeVoice-ASR-HF, orientados a sintesis de voz (TTS) y reconocimiento automatico de voz (ASR) dentro de flujos de trabajo de ComfyUI.

El repositorio resuelve un problema practico de despliegue: los checkpoints oficiales en bf16 ocupan entre 2 GB y 16,7 GB, lo que dificulta su ejecucion en GPU de consumo. Las versiones fp8 e int8 reducen el peso aproximadamente a la mitad, y la variante GGUF q8_0 permite cargar el modelo con el ecosistema llama.cpp. El nodo detecta el formato y la arquitectura a partir de los metadatos incrustados en el propio checkpoint, sin necesidad de ficheros de configuracion auxiliares.

El dato de parametros totales del repositorio (2.704.021.987, unos 2,7 mil millones) corresponde al mayor de los safetensors alojados y no representa a toda la familia, que abarca desde 0,5B hasta 7B. La licencia es MIT, heredada de los modelos base de Microsoft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos base VibeVoice de Microsoft; arquitectura concreta no detallada en la informacion proporcionada) |
| Parametros totales | 2.704.021.987 en el safetensors de mayor tamano; la familia cubre variantes de 0,5B, 1,5B y 7B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, fp8 (e4m3 con escalas por bloque), int8 (rowwise/blockwise, variantes convrot y simple-heur), GGUF q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de los modelos VibeVoice subyacentes. Se trata de modelos de Microsoft orientados a voz: la familia incluye un modelo TTS de 1,5B, una variante de 7B, un modelo Realtime de 0,5B pensado para baja latencia y un modelo ASR (VibeVoice-ASR-HF). El repositorio no aporta datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de este repositorio es la propia cadena de cuantizacion: conversiones fp8 con escalas por bloque que mantienen los pesos empaquetados en memoria durante la ejecucion, variantes int8 con rotacion de pesos (convrot) o cuantizacion por bloques (simple-heur), y una exportacion GGUF q8_0 compatible con llama.cpp. Los metadatos de cuantizacion van embebidos en cada checkpoint, lo que permite al nodo de ComfyUI autodetectar formato y arquitectura.

## Capacidades

- Sintesis de voz (TTS) a partir de texto mediante los modelos VibeVoice-1.5B y VibeVoice-7B.
- Generacion de voz en tiempo real de baja latencia con VibeVoice-Realtime-0.5B.
- Reconocimiento automatico de voz (ASR) con VibeVoice-ASR-HF.
- Integracion nativa en ComfyUI mediante el nodo `Load VibeVoice Model`, que permite sustituir el modelo oficial por un checkpoint cuantizado.
- Carga de pesos en bf16, fp8, int8 y GGUF q8_0 segun el compromiso deseado entre calidad y VRAM.
- Autodeteccion de formato y arquitectura desde los metadatos del checkpoint, sin ficheros de configuracion adicionales.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni vision en la informacion disponible.

## Casos de uso

- Locucion automatizada de articulos y boletines: el modelo TTS de 1,5B en fp8 (2,8 GB) permite generar narraciones de forma local en una GPU de consumo, integrándose en un pipeline de publicacion de contenidos.
- Doblaje y voice-over para video: dentro de ComfyUI se puede encadenar la generacion de voz con otros nodos de edicion, usando el checkpoint bf16 como referencia de calidad y el fp8 para iteraciones rapidas.
- Asistentes de voz interactivos: VibeVoice-Realtime-0.5B en int8 (1,1 GB) esta pensado para respuestas habladas de baja latencia, adecuado para prototipos de agentes conversacionales por voz.
- Transcripcion de reuniones y notas de voz: VibeVoice-ASR-HF en bf16 (16,7 GB) cubre el reconocimiento de voz cuando se dispone de una GPU con VRAM suficiente (A100, H100 o RTX 4090 de 24 GB).
- Generacion de audiolibros y contenido accesible: la variante de 7B en fp8 (9,5 GB) ofrece mayor calidad de sintesis para produccion de audio largo en una unica GPU de 16-24 GB.
- Automatizacion de pruebas de interfaz de voz: el checkpoint GGUF q8_0 (3,2 GB) permite ejecutar el modelo en entornos con llama.cpp, util para tests de regresion de audio en CI sin depender de los pesos oficiales completos.
- Prototipado en equipos con hardware limitado: las variantes int8 y GGUF reducen el peso a 1-3 GB, lo que hace viable experimentar con TTS en portatiles con GPU modesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada por checkpoint: VibeVoice-Realtime-0.5B int8, 1,1 GB; Realtime-0.5B bf16, 2,0 GB; VibeVoice-1.5B fp8, 2,8 GB; 1.5B int8, 3,1 GB; 1.5B GGUF q8_0, 3,2 GB; 1.5B bf16, 5,4 GB; VibeVoice-7B fp8, 9,5 GB; VibeVoice-ASR-HF bf16, 16,7 GB. A estas cifras hay que sumar el coste de activaciones y buffers del nodo de ComfyUI.
- GPU recomendadas: RTX 4090 (24 GB) o superior para la variante ASR en bf16 y para el modelo de 7B en fp8 con margen; RTX 3060/4060 Ti (8-16 GB) para las variantes de 0,5B y 1,5B en fp8, int8 o GGUF.
- Cabe en GPU de consumo: si, las variantes de 0,5B y 1,5B en fp8, int8 y GGUF; el modelo de 7B en fp8 requiere al menos 12-16 GB de VRAM efectiva.
- Opciones de despliegue: nodo ComfyUI-VibeVoice (via `Load VibeVoice Model`), y llama.cpp para el fichero GGUF q8_0 (requiere el paquete `gguf`). No se documentan otras opciones como vLLM o TGI para estos checkpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VibeVoice-Quants (este repo) | 0,5B / 1,5B / 2,7B / 7B segun checkpoint | no disponible | safetensors, GGUF | MIT | Hugging Face (Wildminder) |
| microsoft/VibeVoice-1.5B | 1,5B | no disponible | safetensors bf16 | MIT | Hugging Face (oficial) |
| microsoft/VibeVoice-Realtime-0.5B | 0,5B | no disponible | safetensors bf16 | MIT | Hugging Face (oficial) |
| microsoft/VibeVoice-ASR-HF | no disponible | no disponible | safetensors bf16 | MIT | Hugging Face (oficial) |

La diferencia principal frente a los checkpoints oficiales es el tamano en disco y en VRAM: el paso de bf16 a fp8 reduce el peso aproximadamente 1,9 veces, y las variantes int8 y GGUF lo recortan aun mas. La contrapartida es una posible perdida de calidad de sintesis no cuantificada en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: los checkpoints estan pensados para el nodo ComfyUI-VibeVoice y no se garantiza su funcionamiento fuera de ese ecosistema, salvo el GGUF con llama.cpp.
- La cuantizacion puede degradar la calidad de la voz generada; el repositorio no publica metricas comparativas (MOS, WER) frente a los pesos bf16 originales.
- No se especifican los idiomas soportados por los modelos base en la informacion proporcionada, por lo que el rendimiento multilingue es desconocido.
- Riesgo de alucinacion y artefactos de audio inherente a los modelos TTS y ASR; no se documentan mitigaciones especificas.
- Sesgos: no disponibles en la informacion proporcionada; al derivar de modelos de Microsoft, heredan los sesgos de sus datos de entrenamiento.
- La licencia MIT se declara heredada de los modelos base, pero conviene verificar los terminos de Microsoft para uso comercial de VibeVoice antes de desplegar en produccion.
- El repositorio tiene un volumen de descargas bajo (33) y un unico like, lo que sugiere poca validacion por parte de la comunidad.
- El dato de parametros totales del repositorio (2,7B) no corresponde a un unico modelo de la familia y puede inducir a confusion al seleccionar checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Wildminder/VibeVoice-Quants
- Repositorio del nodo ComfyUI-VibeVoice: https://github.com/wildminder/ComfyUI-VibeVoice
- Documentacion del nodo: https://github.com/wildminder/ComfyUI-VibeVoice/blob/main/README.md
- Issues del nodo: https://github.com/wildminder/ComfyUI-VibeVoice/issues
- Releases del nodo: https://github.com/wildminder/ComfyUI-VibeVoice/releases
- Modelo base microsoft/VibeVoice-1.5B: https://huggingface.co/microsoft/VibeVoice-1.5B
- Modelo base vibevoice/VibeVoice-7B: https://huggingface.co/vibevoice/VibeVoice-7B
- Modelo base microsoft/VibeVoice-Realtime-0.5B: https://huggingface.co/microsoft/VibeVoice-Realtime-0.5B
- Modelo base microsoft/VibeVoice-ASR-HF: https://huggingface.co/microsoft/VibeVoice-ASR-HF
- Repositorio oficial de Microsoft VibeVoice: https://github.com/microsoft/VibeVoice
