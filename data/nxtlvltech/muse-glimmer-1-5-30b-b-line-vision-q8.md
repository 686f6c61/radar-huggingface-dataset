# nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Vision-Q8

## Resumen

Muse-Glimmer-1.5-30B-B-Line-Vision-Q8 es un paquete de cuantizacion del codificador visual (vision encoder) del modelo multimodal Muse-Glimmer-1.5-30B, publicado por el usuario nxtlvltech bajo licencia Apache-2.0. No es un modelo de lenguaje completo, sino un componente complementario de 2,05 GB que permite ejecutar el modelo base de 30.000 millones de parametros en modo multimodal sobre GPUs Intel Arc Pro B70 (1, 2 o 4 tarjetas) mediante el runtime B-Line, un fork modificado de Xenithium.

El paquete contiene un ViT-G/14 de 50 capas (`muse_glimmer_vision`) cuantizado a INT8 con agrupacion de 128 (`Q8-g128`), junto con un adaptador y una proyeccion en BF16. Su interes practico reside en que anade capacidad de vision al modelo de texto con un coste de VRAM muy bajo: 1,99 GiB en la tarjeta 0 en modo GPU, o 0 GiB de VRAM con descarga a CPU (2,10 GiB de RAM del sistema), sin penalizar la velocidad de decodificacion de texto.

El modelo base pertenece a Meta Superintelligence Labs y el runtime B-Line esta orientado especificamente a la ruta INT8xINT4 con oneDNN y XMX de Intel, por lo que este paquete no es portable a otros backends (vLLM, llama.cpp, Ollama) sin adaptacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-G/14 de 50 capas (`muse_glimmer_vision`) con adaptador y proyeccion BF16 |
| Parametros totales | no disponible (el paquete pesa 1,91 GiB / 2,05 GB en INT8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible para el encoder; el modelo base soporta hasta 1M tokens segun la model card |
| Tipos de cuantizacion | INT8 con agrupacion de 128 (`Q8-g128`); adaptador y proyeccion en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (pack propietario de B-Line, con fichero `SHA256SUMS`) |

## Arquitectura y entrenamiento

El componente es un codificador visual de tipo Vision Transformer, concretamente un ViT-G/14 de 50 capas denominado `muse_glimmer_vision`, acompanado de un adaptador y una proyeccion en BF16 que conectan las representaciones visuales con el modelo de lenguaje base. Los pesos del encoder estan cuantizados a INT8 por grupos de 128 elementos, lo que reduce el peso a 1,91 GiB manteniendo una similitud coseno de 0,9869 frente a la referencia FP32 en modo GPU, superior incluso al BF16 sin cuantizar (0,9829).

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos, ni sobre si el modelo base recibio RLHF o DPO. El modelo base Muse-Glimmer-1.5-30B es un modelo de Meta Superintelligence Labs del que solo se indica en esta ficha que es multimodal y de 30.000 millones de parametros. La innovacion tecnica destacable de este paquete es la doble modalidad de ejecucion: modo GPU (`--vision 1`), que anade 1,99 GiB de VRAM solo en la tarjeta 0 con 63-85 ms de codificacion por imagen, y modo CPU (`--vision-cpu 1`), que no consume VRAM y codifica en 5,4-6,1 s con similitud coseno de 0,9972.

## Capacidades

- Comprension de imagenes integrada en el modelo de texto Muse-Glimmer-1.5-30B: OCR, conteo de objetos y lectura de graficos de barras.
- Preguntas y respuestas visuales (visual Q&A) verificadas con un 22/22 de aciertos en los modos TP1, TP2 y TP4, tanto en GPU como en CPU.
- Soporte de slots concurrentes mixtos: 4/4 slots simultaneos combinando entradas multimodales y de texto (`--slots 4`).
- Codificacion de imagenes rapida en GPU (63-85 ms) o en CPU (5,4-6,1 s) sin penalizacion en la decodificacion de texto (0,0 % de caida).
- Compatibilidad con el runtime B-Line v1.4.0-rc1 sobre Intel Arc Pro B70, incluyendo KV cache en INT8 o INT4 y contexto de hasta 1M tokens en el modelo base.
- No se dispone de informacion sobre tool calling, function calling, agentes, razonamiento multi-paso ni capacidades de audio, al no estar documentadas en la model card.

## Casos de uso

- Digitalizacion de documentos con OCR: el encoder permite extraer texto de imagenes y pasarlo al modelo base de 30B, con 22/22 aciertos verificados en pruebas de OCR y lectura de graficos.
- Analisis de graficos y dashboards: la capacidad de lectura de graficos de barras verificada permite integrar el modelo en pipelines que extraigan valores de informes visuales.
- Conteo de objetos en imagenes: util en control de calidad industrial o inventario visual, donde el conteo de objetos es una tarea verificada.
- Despliegue en GPUs de 24 GB: el modo `--vision-cpu 1` permite anadir vision con 0 GiB de VRAM, adecuado para Intel Arc Pro B60 o configuraciones de una sola B70 con KV cache maxima.
- Servidores multimodales con multiples usuarios: con `--slots 4` o `--slots 8` y KV cache INT4, se pueden atender peticiones mixtas de imagen y texto en paralelo (hasta 8 x 1M de contexto en 48,4 GiB con 2x B70).
- Asistentes de edicion de codigo con contexto visual: combinado con `--copy-lookup 1` (1.165-1.781 tok/s) y el drafter DBlaze-P7, permite flujos de edicion de codigo a partir de capturas de pantalla o diagramas.
- Evaluacion de modelos multimodales en entornos Intel: el paquete sirve como referencia reproducible para medir calidad de cuantizacion (similitud coseno 0,9869 en GPU, 0,9972 en CPU) frente a FP32.

## Benchmarks y rendimiento

| Prueba | Resultado | Condiciones |
|---|---|---|
| Similitud coseno vs FP32 (GPU) | 0,9869 | `--vision 1`, supera al BF16 sin cuantizar (0,9829) |
| Similitud coseno vs FP32 (CPU) | 0,9972 | `--vision-cpu 1` |
| Codificacion de imagen (GPU) | 63-85 ms | 1x, 2x y 4x Intel Arc Pro B70 |
| Codificacion de imagen (CPU) | 5,4-6,1 s | Descarga a CPU, 2,10 GiB de RAM |
| Visual Q&A (OCR, conteo, graficos) | 22/22 (100 %) | TP1, TP2, TP4; GPU y CPU |
| Slots concurrentes mixtos | 4/4 | `--slots 4` |
| Caida en decodificacion de texto | 0,0 % | Ambos modos de vision |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este paquete de vision en la informacion disponible. La model card incluye cifras de throughput del modelo base con B-Line y DBlaze-P7 (hasta 164,7 tok/s en 1x B70, 243,6 tok/s en 2x y 317,9 tok/s en 4x con `temp=1.0`), pero corresponden al sistema completo, no al encoder visual.

## Requisitos de hardware

- VRAM adicional en modo GPU: 1,99 GiB en la tarjeta 0 y 0,000 GiB en las tarjetas 1 a 3.
- VRAM adicional en modo CPU: 0,000 GiB en todas las tarjetas; 2,10 GiB de RAM del sistema.
- GPU recomendadas: Intel Arc Pro B70 en configuraciones de 1x, 2x y 4x; el modo CPU esta pensado para Intel Arc Pro B60 de 24 GB o despliegues de una B70 con KV cache maxima.
- No hay informacion sobre compatibilidad con GPUs NVIDIA (A100, H100, RTX 4090) ni con GPUs de consumo; el runtime B-Line usa la ruta INT8xINT4 con oneDNN y XMX de Intel, por lo que no es portable directamente.
- Opciones de despliegue: `xenithium-server` de B-Line v1.4.0-rc1 (fork de Xenithium), con flags `--vision 1` o `--vision-cpu 1`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 63-85 ms por imagen en GPU y 5,4-6,1 s en CPU; el throughput de texto del sistema completo alcanza 164,7-200,2 tok/s en 1x B70, 243,6-298,9 tok/s en 2x y 317,9-399,4 tok/s en 4x, segun configuracion y sampling.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-B-Line-Vision-Q8 | 2,05 GB (encoder INT8) | no disponible (base hasta 1M) | 22/22 visual Q&A; coseno 0,9869 GPU | Apache-2.0 | Hugging Face (nxtlvltech) |
| Muse-Glimmer-1.5-30B-B-Line-Mix-B22 | 21,85 GB (texto completo) | hasta 1M | KL 0,00189 vs BF16 | Apache-2.0 | Hugging Face (nxtlvltech) |
| Muse-Glimmer-1.5-30B-B-Line-IQ4-XS | 14,83 GB (texto completo) | hasta 1M | 4-bit, KL no disponible | Apache-2.0 | Hugging Face (nxtlvltech) |
| Muse-Glimmer-1.5-30B-INT4 (QAT oficial) | no disponible | no disponible | Referencia QAT de Meta | Apache-2.0 | Meta |

La comparativa directa con otros encoders visuales de modelos multimodales de 30B (como Qwen2.5-VL o Llama 3.2 Vision) no esta disponible en la informacion proporcionada, ya que este paquete es especifico del runtime B-Line y de las GPUs Intel Arc.

## Limitaciones y advertencias

- El paquete no es un modelo autonomo: requiere el pack de texto de Muse-Glimmer-1.5-30B y el runtime B-Line v1.4.0-rc1 para funcionar.
- Dependencia de hardware Intel: la ruta INT8xINT4 con oneDNN y XMX limita el despliegue a GPUs Intel Arc Pro B70/B60; no hay soporte documentado para NVIDIA, AMD ni Apple Silicon.
- El runtime es un fork modificado de Xenithium en version release candidate (v1.4.0-rc1), lo que implica que la API y el formato pueden cambiar.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni comportamiento fuera de las tareas verificadas (OCR, conteo, graficos de barras).
- La longitud de contexto del encoder visual y los idiomas soportados no estan documentados.
- El modelo base y el runtime son Apache-2.0, pero el uso comercial debe verificar el cumplimiento de las condiciones de la licencia de Meta para el modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.
- El modo CPU introduce una latencia de 5,4-6,1 s por imagen, inadecuada para aplicaciones interactivas con multiples imagenes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Vision-Q8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Runtime B-Line v1.4.0-rc1: https://github.com/nxtlvlyt/b-line/releases/tag/v1.4.0-rc1
- Pack de texto Mix-B22: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Mix-B22
- Pack de texto Mix-A18: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Mix-A18
- Pack de texto W4-g32: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-W4-g32
- Pack de texto IQ4-XS: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-IQ4-XS
- Drafter DBlaze-P7: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-DBlaze-P7
