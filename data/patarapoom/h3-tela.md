# Patarapoom/h3-tela

## Resumen

MiniMax-H3 Tela Render Subset es un repositorio de distribucion que empaqueta seis archivos del modelo de generacion de video MiniMax-H3, organizados en la estructura de directorios que espera la herramienta `tela --models` para su uso como modelos cacheados en RunPod Serverless. No se trata de un modelo entrenado por el autor del repositorio (Patarapoom), sino de una recopilacion de pesos ya cuantizados procedentes de otros repositorios de Hugging Face: sfumato-ai, Comfy-Org y Pika-Labs. El repositorio tiene 24,6 GB de tamano total y declara 44,70 GB de contenido en la model card, discrepancia que conviene verificar antes de descargar.

El interes del paquete reside en que ofrece dos rutas de cuantizacion del modulo de difusion (DiT) para distintas generaciones de GPU: una version INT4/W4A8 compatible con arquitecturas Ampere y Ada (sm_86/sm_89, es decir RTX 3090, RTX 4090, L40S) y una version NVFP4 orientada a Blackwell (sm_120/sm_121, RTX 5090, RTX PRO 6000). Incluye ademas el text encoder Qwen3-VL de 32B en INT4, dos VAE (video en INT8 y audio en FP32) y un LoRA de Pika-Labs en bf16.

La relevancia es operativa: simplifica el despliegue de un pipeline de generacion de video con audio sobre infraestructura serverless, evitando al usuario tener que reunir manualmente pesos de cuatro repositorios distintos y resolver las incompatibilidades de cuantizacion entre generaciones de GPU. No aporta innovacion en arquitectura ni en entrenamiento; su valor es de empaquetado y compatibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete contiene un modulo de difusion tipo DiT, un text encoder Qwen3-VL 32B y dos VAE) |
| Parametros totales | no disponible (el text encoder es de 32B; el DiT no declara tamano) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4/W4A8 (Ampere/Ada), NVFP4 y NVFP4A8 (Blackwell), INT8 (VAE de video), FP32 (VAE de audio), BF16 (LoRA) |
| Idiomas soportados | no disponible |
| Licencia | other, con licencia independiente por archivo segun el repositorio de origen |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: redistribuye pesos ya publicados. El componente principal es un modulo de difusion (denominado `dit` en la model card) del modelo MiniMax-H3, en su variante `ref2va`, que por la nomenclatura apunta a generacion de video con referencia y audio. Acompana a un text encoder basado en Qwen3-VL de 32B parametros, adaptado al modelo con el sufijo `minimax_h3_int4`, y a dos autocodificadores: un VAE de video cuantizado a INT8 con la tecnica `convrot` (2,81 GB) y un VAE de audio en FP32 (0,61 GB). Se incluye ademas un LoRA de Pika-Labs (`pika_h3_flex_ref2va_comfy_bf16`) de 1,96 GB en bf16, pensado para la integracion con ComfyUI.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, el proceso de alineacion (RLHF/DPO) ni innovaciones tecnicas del modelo original. La unica innovacion atribuible al paquete es la doble ruta de cuantizacion: W4A8 para GPUs Ampere y Ada, y NVFP4 (formato de 4 bits nativo de Blackwell) para las GPU de nueva generacion, lo que permite ejecutar el mismo pipeline en hardware de dos eras distintas.

## Capacidades

- Generacion de video a partir de texto y de referencias, segun la nomenclatura `ref2va` del modulo de difusion.
- Generacion de audio asociada al video, dado que el paquete incluye un VAE de audio dedicado.
- Codificacion de prompts multimodales mediante el text encoder Qwen3-VL de 32B, que aporta comprension de imagen y texto.
- Aplicacion de estilos o ajustes mediante el LoRA de Pika-Labs incluido.
- Ejecucion en dos familias de GPU con cuantizaciones distintas (INT4/W4A8 y NVFP4).
- Integracion con ComfyUI, a juzgar por la ruta `comfy/loras/...` del LoRA y por el origen Comfy-Org de los VAE.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible; el paquete esta orientado a generacion de video, no a tareas de lenguaje.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de clips de video con audio para prototipado creativo: el pipeline completo (DiT + text encoder + VAE de video y audio) permite producir videos con pista sonora a partir de prompts, usando la ruta INT4 en GPUs Ampere/Ada o NVFP4 en Blackwell.
- Despliegue serverless en RunPod: la estructura `tela --models` esta pensada para modelos cacheados, de modo que el contenedor arranca sin descargar pesos en cada invocacion, reduciendo la latencia de arranque en produccion.
- Renderizado por referencia: la variante `ref2va` admite imagenes o clips de referencia, util para mantener coherencia de personaje o estilo entre tomas en produccion audiovisual.
- Estilizado con LoRA en ComfyUI: el LoRA de Pika-Labs en bf16 se puede cargar en flujos de ComfyUI para aplicar un estilo concreto sin reentrenar el modelo base.
- Laboratorio de investigacion en cuantizacion: el paquete permite comparar directamente la calidad de salida entre W4A8 y NVFP4 sobre el mismo modelo, aislando el efecto del formato numerico.
- Evaluacion de hardware para video generativo: al cubrir sm_86, sm_89, sm_120 y sm_121, sirve para medir throughput y consumo en RTX 3090, RTX 4090, L40S, RTX 5090 y RTX PRO 6000 antes de comprometer una compra de infraestructura.
- Pipeline de postproduccion asistida: el VAE de audio en FP32 y el de video en INT8 permiten decodificar por separado, lo que facilita mezclar el audio generado con locucion o musica en herramientas de edicion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad (FVD, CLIP score, IS), latencia ni throughput para ninguna de las dos rutas de cuantizacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia de orden de magnitud, los pesos suman 44,70 GB en disco; en la ruta INT4 el DiT ocupa 11,77 GB y el text encoder 14,73 GB, y en la ruta NVFP4 el DiT ocupa 12,83 GB. A ello hay que sumar activaciones y buffers de decodificacion, por lo que no cabe en GPUs de 8 o 12 GB.
- GPUs soportadas segun la model card: RTX 3090 y L40S (sm_86), RTX 4090 (sm_89) mediante `dit=w4a8`; RTX 5090 y RTX PRO 6000 (sm_120/sm_121) mediante `dit=nvfp4` o `nvfp4a8`.
- GPU consumer: si, en RTX 3090, RTX 4090 y RTX 5090, siempre que se descargue el text encoder de 32B en INT4 y se gestione con offloading si la VRAM es de 24 GB.
- GPU de datacenter: L40S y RTX PRO 6000 figuran como soportadas; A100 y H100 no se mencionan en la model card, por lo que su compatibilidad no esta confirmada.
- Opciones de despliegue: la herramienta `tela` con el flag `--models` y el backend de RunPod Serverless; ComfyUI para el LoRA y los VAE; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un pipeline de difusion de video.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Patarapoom/h3-tela | no disponible (text encoder 32B) | no disponible | INT4/W4A8, NVFP4, INT8, FP32, BF16 | other (por archivo) | Hugging Face, 0 descargas |
| sfumato-ai/MiniMax-H3-INT4 | no disponible | no disponible | INT4 | no disponible | Hugging Face (origen de 3 archivos) |
| sfumato-ai/MiniMax-H3-NVFP4 | no disponible | no disponible | NVFP4 | no disponible | Hugging Face (origen de 1 archivo) |
| Comfy-Org/MiniMax-H3 | no disponible | no disponible | INT8, FP32 | no disponible | Hugging Face (origen de los 2 VAE) |

La comparativa relevante no es frente a otros modelos de video, sino frente a los repositorios de origen: h3-tela no anade pesos nuevos, solo reorganiza y agrupa los de sfumato-ai, Comfy-Org y Pika-Labs. La diferencia practica es la estructura de directorios para `tela --models` y la coexistencia de ambas rutas de cuantizacion en un solo paquete.

## Limitaciones y advertencias

- El repositorio no es un modelo original: es una copia reorganizada de pesos ajenos, por lo que la calidad, los sesgos y las limitaciones reales dependen de MiniMax-H3 y de sus procesos de entrenamiento, sobre los que no hay informacion en la model card.
- La licencia es `other` y cada archivo conserva la licencia de su repositorio de origen; antes de cualquier uso comercial hay que revisar por separado las condiciones de sfumato-ai, Comfy-Org y Pika-Labs.
- Discrepancia de tamano: la model card declara 44,70 GB de contenido mientras que el repositorio figura con 24,6 GB; conviene verificar los archivos antes de asumir el espacio en disco.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni de validacion por parte de la comunidad.
- Riesgo de alucinacion y artefactos visuales o de sincronizacion audio-video inherente a los modelos de difusion de video; no se documenta ninguna evaluacion al respecto.
- Idiomas soportados no declarados; el comportamiento multilingue del text encoder Qwen3-VL en este pipeline concreto no esta verificado.
- La compatibilidad con A100 y H100 no se menciona; la model card solo garantiza sm_86, sm_89, sm_120 y sm_121.
- No se documentan requisitos de VRAM, latencia ni limites de resolucion o duracion de los clips generados.
- La fecha de creacion del repositorio (2026-12-07) y la actualizacion ocho minutos despues sugieren un paquete subido de una sola vez y sin mantenimiento posterior.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Patarapoom/h3-tela
- Origen de los pesos INT4 y del text encoder: https://huggingface.co/sfumato-ai/MiniMax-H3-INT4
- Origen de los pesos NVFP4: https://huggingface.co/sfumato-ai/MiniMax-H3-NVFP4
- Origen de los VAE de video y audio: https://huggingface.co/Comfy-Org/MiniMax-H3
- Origen del LoRA: https://huggingface.co/Pika-Labs/Pika-H3-Flex
