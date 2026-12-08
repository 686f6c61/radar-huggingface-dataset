# Xylolabs/Qwen3.5-9B-Base-Tensix-BFP4

## Resumen

Qwen3.5-9B-Base-Tensix-BFP4 es una cuantizacion del modelo base Qwen3.5-9B-Base de Qwen (Alibaba), publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo original es un transformer multimodal de 9.653.104.368 parametros (9,65 mil millones) con soporte de entrada imagen-texto, y esta version emplea formatos de coma flotante por bloques (block floating point) bfloat4_b y bfloat8_b, propios del stack tt-metal/ttnn de Tenstorrent, en lugar de las cuantizaciones habituales de 4 u 8 bits para GPU.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto de despliegue: permite ejecutar un modelo de ~9,6 B de parametros en hardware acelerador de Tenstorrent con una huella de 7,965 GB en formato BFP4 y 11,422 GB en BFP8, manteniendo una divergencia KL respecto al original en BF16 de 0,02453 y 0,00064 respectivamente. Es, por tanto, una opcion para quienes trabajan con aceleradores Tensix y necesitan un modelo base de razonamiento y generacion de texto con contexto amplio sin recurrir a GPUs NVIDIA.

Al ser un modelo base (no instruction-tuned), su uso previsto es el ajuste fino, el aprendizaje en contexto y la experimentacion en investigacion y desarrollo, no la interaccion directa. La licencia Apache 2.0 heredada del modelo original facilita su uso comercial y su modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (atencion, MLP y DeltaNet) para entrada imagen-texto |
| Parametros totales | 9.653.104.368 (9,65 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion/MLP/DeltaNet, bfloat8_b en a/b de DeltaNet) y BFP8 (bfloat8_b en atencion, DeltaNet y MLP); resto en bf16/float32 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado para ttnn; carpetas bfp4/ y bfp8/) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base es un transformer multimodal que combina capas de atencion, capas MLP y modulos DeltaNet, segun se deduce de la descripcion de los formatos cuantizados (se mencionan explicitamente "Attention, MLP and DeltaNet"). La model card del autor de la cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esa informacion corresponderia a la model card upstream de Qwen, que no se incluye completa en la informacion disponible. Si se indica que los tokens de control (`<|im_start|>` y `<|im_end|>`) fueron entrenados para permitir PEFT tipo LoRA con la plantilla de chat oficial, lo que reduce la necesidad de ajustar embeddings dada la mayor vocabulario de Qwen3.5.

La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en la cuantizacion: Xylolabs aplica un esquema de block floating point (bfloat4_b y bfloat8_b) compatible con el formato de tile de ttnn, con un fichero de metadatos `quant4.json` que indica el formato por capa y scripts `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar la ida y vuelta de valores en dispositivo. La calidad se mide con divergencia KL sobre 8.188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de KL media de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto autoregresiva y continuacion de texto (modelo base, no instruction-tuned).
- Razonamiento y conocimiento general heredados del modelo Qwen3.5-9B-Base.
- Entrada multimodal imagen-texto (pipeline image-text-to-text declarado en los metadatos).
- Soporte de plantilla de chat con tokens de control para PEFT/LoRA eficiente.
- Capacidades multilingues: la evaluacion KL incluye ingles y coreano; el resto de idiomas no esta documentado en la informacion disponible.
- No se documenta soporte explicito de tool calling, function calling ni modos de agente en la informacion proporcionada.
- No se documenta modo thinking ni etiquetas think en la informacion proporcionada.

## Casos de uso

- Ajuste fino con LoRA sobre aceleradores Tensix: el modelo conserva la plantilla de chat y los tokens de control del original, de modo que se puede entrenar PEFT sin reajustar embeddings, aprovechando la huella reducida del formato BFP4 (7,965 GB).
- Investigacion en cuantizacion de bajo bit: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir el empaquetado y verificar la fidelidad numerica, util para estudiar el impacto de bfloat4_b frente a bfloat8_b en calidad (KL 0,02453 frente a 0,00064).
- Despliegue en hardware Tenstorrent Wormhole o Blackhole: sirve como modelo base de generacion de texto en entornos con NPU Tensix donde no se dispone de GPU NVIDIA, usando ttnn para cargar tensores en DRAM del dispositivo.
- Aprendizaje en contexto y experimentos de few-shot: al ser un modelo base, es adecuado para evaluar capacidades emergentes con ejemplos en el prompt antes de decidir un ajuste fino.
- Generacion de texto en pipelines de investigacion: continuacion de texto cientifico o tecnico en ingles y coreano, idiomas cubiertos por la evaluacion de calidad.
- Base para tareas multimodales de investigacion: el pipeline image-text-to-text permite experimentar con entrada de imagenes combinada con texto, aunque la model card no detalla el modulo de vision.
- Evaluacion comparativa de precision: usar las dos carpetas (bfp4 y bfp8) para medir el compromiso entre memoria y calidad en un mismo hardware.

## Benchmarks y rendimiento

La informacion disponible incluye unicamente metricas de fidelidad de cuantizacion (divergencia KL respecto a BF16), no benchmarks de tareas como MMLU o HumanEval.

| Formato | Tamano empaquetado (GB) | KL media a BF16 | Cobertura |
|---|---|---|---|
| Xylolabs BFP4 | 7,965 | 0,02453 | 8.188 posiciones (WikiText-2 test, Wikipedia coreano) |
| Xylolabs BFP8 | 11,422 | 0,00064 | 8.188 posiciones (WikiText-2 test, Wikipedia coreano) |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 7,965 GB para BFP4 y 11,422 GB para BFP8 en el repositorio empaquetado; en ejecucion hay que sumar activaciones y cache KV, cuyo tamano depende del contexto y no se documenta.
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, mediante el stack tt-metal/ttnn.
- GPU consumer: no es el destino de esta cuantizacion; los formatos bfloat4_b y bfloat8_b son especificos de ttnn y no se cargan en GPUs convencionales con llama.cpp o vLLM.
- Opciones de despliegue: ttnn (carga de tensores en dispositivo), scripts `pack_tensix.py` y `verify_grid.py`; el ejemplo de la model card usa transformers con `dtype="bfloat16"` y `device_map="auto"` para inspeccion en CPU/GPU, pero el formato empaquetado esta pensado para Tensix.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-9B-Base-Tensix-BFP4 | 9,65 B | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face (174 descargas) |
| Qwen/Qwen3.5-9B-Base | 9,65 B | no disponible | BF16 original | Apache 2.0 | Hugging Face |
| Cuantizaciones GGUF Q4_K_M del mismo base | 9,65 B | no disponible | 4 bits (referencia KL citada) | Apache 2.0 | no disponible en la informacion |

La comparativa se limita al modelo original y a la referencia Q4_K_M mencionada en la model card; no se dispone de datos de otros modelos de 9 B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones de forma fiable; no debe usarse como asistente conversacional sin ajuste fino o plantilla adecuada.
- La cuantizacion BFP4 introduce una divergencia KL de 0,02453, muy superior a la de BFP8 (0,00064); para tareas sensibles a la precision conviene usar BFP8 o el original en BF16.
- La evaluacion de calidad solo cubre ingles y coreano; el comportamiento en castellano no esta medido.
- Los formatos bfloat4_b y bfloat8_b son especificos de ttnn y no son portables a llama.cpp, vLLM ni GPUs convencionales sin reconversion.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE con los cambios realizados por Xylolabs.
- El repositorio tiene 0 likes y 174 descargas, lo que sugiere poca validacion por parte de la comunidad; conviene verificar el empaquetado con `verify_grid.py` antes de usarlo en produccion.
- La model card indica que la carpeta BFP4 se movio a un repositorio unificado el 2026-11-27; el ID actual puede diferir del original Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tensix-BFP4/blob/main/BENCHMARKS.md
- Model card upstream: https://huggingface.co/Qwen/Qwen3.5-9B-Base/blob/68c46c4b3498877f3ef123c856ecfde50c39f404/README.md
- Qwen Chat: https://chat.qwen.ai
