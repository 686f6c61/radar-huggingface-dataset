# Renesas/SmolVLM2-2.2B-Instruct-GGUF

## Resumen

SmolVLM2-2.2B-Instruct-GGUF es una cuantizacion en formato GGUF del modelo vision-language SmolVLM2-2.2B-Instruct de Hugging Face, publicada por Renesas para ejecutarse en la NPU NPX6 del SoC R-Car X5H mediante su SDK NPX_Toolkit, que no es sino llama.cpp con un backend de NPU. El modelo resuelve tareas de image-text-to-text (descripcion de imagenes, preguntas sobre imagenes y conversacion multimodal) en un dispositivo embebido de automocion, donde no hay GPU dedicada y el presupuesto de memoria y potencia es limitado.

El repo contiene unicamente el fichero W8A8 (Q8_0 con escalado por fila, `SmolVLM2-2.2B-Instruct-Q8_0-rowscale.gguf`) construido a partir del GGUF FP16 publicado por ggml-org; el FP16 y el codificador de vision (mmproj) se enlazan en la model card a un commit concreto del repositorio de ggml-org. Los pesos completos suman 1.812.563.968 parametros segun los metadatos del Hub, y el repositorio ocupa 2,7 GB. Es relevante ahora porque demuestra una ruta reproducible de despliegue de un VLM de 2,2B en NPU con cuantizacion W8A8 verificada por SHA-256 y con metricas de divergencia KL frente a CPU en F32.

La licencia es Apache 2.0 y la arquitectura base es la de SmolVLM2-2.2B-Instruct, un transformer multimodal con codificador de vision separado (mmproj) y un modelo de lenguaje de 2,2B; la model card no detalla la arquitectura interna ni los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM); codificador de vision separado en fichero mmproj; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 1.812.563.968 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; los ejemplos de ejecucion usan `-c 4096` y las mediciones incluyen cache de 2048 tokens |
| Tipos de cuantizacion | W8A8 (Q8_0 con escalado por fila, `--q8-0-row-scale`), FP16; tambien cuantizacion W8A8 en carga con `NPX_W8A8=1` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto) y GGUF mmproj (codificador de vision, F16) |
| Modelo base | HuggingFaceTB/SmolVLM2-2.2B-Instruct |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 2,7 GB |
| SDK de despliegue | NPX_Toolkit 1.0-rc5 (llama.cpp con backend de NPU), llama-cli, llama-server con API compatible con OpenAI, llama-bench |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de SmolVLM2-2.2B-Instruct (Hugging Face), un VLM conversacional con codificador de vision separado que se ejecuta junto al modelo mediante el fichero mmproj de llama.cpp (`mmproj-SmolVLM2-2.2B-Instruct-f16.gguf`). La model card de Renesas no describe la arquitectura interna, el numero de capas, la dimension de las cabezas de atencion, ni la composicion del dataset de entrenamiento, los tokens vistos ni si hubo RLHF o DPO: esos datos deben consultarse en la model card del modelo base.

Lo relevante tecnicamente en esta publicacion es el proceso de cuantizacion y su verificacion: el W8A8 se genera desde el GGUF FP16 con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16 --tensor-type ffn_gate=f16`, de modo que las matrices `ffn_down` y `ffn_gate` permanecen en FP16 y el resto se cuantiza a Q8_0 con escalado por fila. La model card indica que el fichero W8A8 se verifico contra una ejecucion equivalente con `NPX_W8A8=1` (cuantizacion al cargar el FP16): su perplejidad queda dentro del 2% o por debajo y las respuestas de chat son correctas. Las mediciones de exactitud se realizaron con `llama-perplexity --kl-divergence` frente a CPU en F32 sobre 6 x 256 tokens.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el Hub).
- Comprension de imagenes: descripcion de imagenes (`start-llama-mtmd-cli.sh --image photo.jpg -p "Describe the image in one sentence."`) y respuesta a preguntas sobre imagenes.
- Tareas image-text-to-text en general: el pipeline declarado es `image-text-to-text`.
- Ejecucion en NPU NPX6 del R-Car X5H (12 nucleos a 1066 MHz) con una instancia de NPU.
- Compatible con la API de OpenAI a traves de `llama-server` del SDK NPX_Toolkit.
- Benchmarks reproducibles con `llama-bench` (`pp512` para prefill y `tg64` para decode).
- No se documentan capacidades de tool calling, agentes, audio, thinking mode ni soporte multilingue en la informacion disponible.

## Casos de uso

- Inspeccion visual en el vehiculo: el modelo puede describir una imagen capturada por una camara en el propio SoC R-Car X5H con 11,0 tok/s en FP16 y 12,9 tok/s en W8A8, sin depender de conectividad con la nube, lo que encaja en funciones de asistencia en cabina o registro de incidencias.
- Clasificacion y descripcion automatica de imagenes en dispositivos embebidos: con 844 tok/s de prefill en FP16 para un prompt de 512 tokens, el coste de procesar la imagen y el texto de entrada es bajo, lo que permite etiquetar capturas en flujos de vigilancia o control de calidad en planta.
- Asistente conversacional multimodal de bajo consumo: el modelo responde en modo chat a traves de `llama-server` con API compatible con OpenAI, habilitando prototipos de asistente local que reciben imagenes y texto.
- Integracion en pipelines de automocion con requisitos de memoria acotada: el fichero W8A8 con `ffn_down` y `ffn_gate` en FP16 reduce el peso de memoria sin perdida apreciable (perplejidad dentro del 2% o inferior, 94,2% de coincidencia del token top frente a CPU F32) y mantiene 12,9 tok/s de decode.
- Validacion de cuantizaciones en produccion: el repositorio incluye SHA-256 de los tres ficheros y los comandos exactos de cuantizacion, por lo que un equipo puede reconstruir el W8A8 desde el FP16 y comprobar bit a bit que coincide con el publicado.
- Evaluacion comparativa de rendimiento en NPU: la model card proporciona datos de `llama-bench` con y sin cache de 2048 tokens (prefill 415 y decode 4,06 tok/s en FP16; prefill 401 y decode 4,29 tok/s en W8A8) utiles para dimensionar aplicaciones que requieren conversaciones largas.
- Demostracion de despliegue de VLMs en un SDK unico: NPX_Toolkit expone llama-cli, llama-server, llama-bench y `start-llama-mtmd-cli.sh`, lo que permite reutilizar el mismo flujo de trabajo para todos los modelos soportados.

## Benchmarks y rendimiento

Mediciones en una instancia de NPU NPX6 (12 nucleos, 1066 MHz), batch 1, en R-Car X5H con xOS v4.32 y NPX_Toolkit 1.0-rc5:

| SDK | Precision | Decode (tok/s) | Prefill, prompt de 512 tokens (tok/s) | Divergencia KL vs CPU F32 | Mismo token top |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 11,0 | 844 | 0,00015 | 99,3% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 12,9 | 794 | 0,02 | 94,2% |

Con 2048 tokens ya en cache: FP16, prefill 415 tok/s y decode 4,06 tok/s; W8A8, prefill 401 tok/s y decode 4,29 tok/s.

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible. La exactitud se reporta como divergencia KL con `llama-perplexity --kl-divergence` frente a CPU en F32 sobre 6 x 256 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 2,7 GB y los ejemplos del SDK reservan `NPX_MEMORY_MB=18432` (18 GB de memoria de NPU), con `NPX_W8A8_EXCLUDE=ffn_down,ffn_gate`.
- GPU recomendadas: el objetivo es la NPU NPX6 del SoC Renesas R-Car X5H (una instancia de 12 nucleos a 1066 MHz). El GGUF es compatible con llama.cpp generico, pero la model card no documenta rendimiento en GPU de escritorio o de servidor.
- GPU consumer: no disponible; no hay datos de ejecucion en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`, requiere login en el portal seguro de Renesas), con `start-llama-cli.sh`, `start-llama-mtmd-cli.sh`, `llama-server` con API compatible con OpenAI y `llama-bench`. El driver de la NPU debe estar cargado y el sistema probado es xOS v4.32.
- Latencia y throughput: 11,0 tok/s de decode y 844 tok/s de prefill en FP16; 12,9 tok/s y 794 tok/s en W8A8 (prompt de 512 tokens, batch 1). Con 2048 tokens en cache el decode cae a 4,06-4,29 tok/s.
- Preprocesado de imagenes: requiere cargar el mmproj F16 junto al modelo (`--mmproj`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/SmolVLM2-2.2B-Instruct-GGUF (W8A8) | 1.812.563.968 | No disponible; ejemplos con `-c 4096` | 11,0 tok/s FP16 y 12,9 tok/s W8A8 en NPX6 | Apache 2.0 | Hugging Face; SDK NPX_Toolkit via portal seguro con login |
| ggml-org/SmolVLM2-2.2B-Instruct-GGUF (FP16 + mmproj) | 1.812.563.968 | No disponible | No disponible | Apache 2.0 | Hugging Face, commit `1bc3c9f` |
| HuggingFaceTB/SmolVLM2-2.2B-Instruct | 2,2B (nominal) | No disponible | No disponible | Apache 2.0 | Hugging Face |

La ventaja diferencial del modelo de Renesas frente al GGUF de ggml-org es la cuantizacion W8A8 con escalado por fila y las mediciones en NPU; el GGUF de ggml-org aporta los ficheros FP16 y mmproj de referencia con los que se construye el W8A8.

## Limitaciones y advertencias

- La model card no documenta sesgos del modelo base ni el idioma de entrenamiento; los idiomas soportados figuran como no disponibles, por lo que no hay garantia de calidad en castellano.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de calidad tipo MMLU, GSM8K o HumanEval en la informacion disponible.
- La perdida de fidelidad del W8A8 frente a FP16 es pequena pero medible: divergencia KL de 0,02 y 94,2% de coincidencia del token top, frente a 0,00015 y 99,3% en FP16.
- El SDK NPX_Toolkit se descarga desde el portal seguro de Renesas con login myRenesas; no es un artefacto publico abierto en el Hub, aunque el enlace a la guia de inicio es publico.
- La ejecucion esta validada en un unico entorno: R-Car X5H con xOS v4.32 y NPX_Toolkit 1.0-rc5, con el driver de NPU cargado.
- El repositorio solo aloja el fichero W8A8; el FP16 y el mmproj deben descargarse del repositorio de ggml-org en un commit concreto (`1bc3c9f`) y verificarse con los SHA-256 indicados.
- El rendimiento con cache caliente cae de forma marcada (decode de 11,0 a 4,06 tok/s en FP16), lo que limita conversaciones largas y multi-turno a partir de los 2048 tokens de contexto en cache.
- Licencia Apache 2.0 permite uso comercial siempre que se cumplan los requisitos de notificacion y atribucion de la licencia; consultar la licencia del modelo base SmolVLM2-2.2B-Instruct.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/SmolVLM2-2.2B-Instruct-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct
- GGUF FP16 y mmproj (ggml-org): https://huggingface.co/ggml-org/SmolVLM2-2.2B-Instruct-GGUF/blob/1bc3c9f74ceafd4c8d4411cc9cf188bba3798f91/SmolVLM2-2.2B-Instruct-f16.gguf
- mmproj F16 (ggml-org): https://huggingface.co/ggml-org/SmolVLM2-2.2B-Instruct-GGUF/blob/1bc3c9f74ceafd4c8d4411cc9cf188bba3798f91/mmproj-SmolVLM2-2.2B-Instruct-f16.gguf
- NPX_Toolkit (space): https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Guia de inicio de NPX_Toolkit: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Portal seguro de Renesas (Gen5 R-Car X5x SW AI): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
