# Xylolabs/Qwen3.5-4B-Tensix-BFP4

## Resumen

Qwen3.5-4B-Tensix-BFP4 es una cuantización del modelo multimodal Qwen3.5-4B de Qwen Team, adaptada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole) mediante el stack tt-metal/ttnn. El trabajo lo firma Xylolabs, que aplica su propia técnica de cuantización block floating point (BFP4 y BFP8, formatos nativos `bfloat4_b` y `bfloat8_b` del hardware Tensix) sobre las capas de atención, DeltaNet y MLP, manteniendo el resto en bf16/float32.

El modelo base es un transformer híbrido con atención clásica y capas DeltaNet (atención lineal recurrente), con 5.295.564.288 parámetros reales según los safetensors del repo y una ventana de contexto que la model card no detalla. La relevancia de esta ficha es doble: por un lado, demuestra que es posible llevar un modelo multimodal de ~5.300 millones de parámetros a NPUs de Tenstorrent con una pérdida de calidad medida (KL medio de 0,04447 frente a BF16 en la variante BFP4); por otro, ofrece una alternativa de despliegue fuera del ecosistema CUDA.

El repo empaqueta dos formatos en carpetas separadas (`bfp4/` y `bfp8/`) con un tamaño empaquetado de 3,281 GB y 5,065 GB respectivamente, frente a los 8,41 GB del BF16 original y los 2,783 GB de una cuantización Q4_K_M de llama.cpp. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención clásica y capas DeltaNet (atención lineal); multimodal image-text-to-text |
| Parametros totales | 5.295.564.288 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) en atención, DeltaNet y MLP; resto en bf16/float32 |
| Idiomas soportados | no disponible (la evaluación KL usa inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos `quant4.json` / índices para empaquetado Tensix); el repo base también ofrece GGUF Q4_K_M como referencia |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura híbrida que combina capas de atención transformer convencional con capas DeltaNet, un mecanismo de atención lineal recurrente que reduce el coste computacional y de memoria en secuencias largas. Es multimodal (pipeline `image-text-to-text`), por lo que integra un codificador visual junto al decodificador de lenguaje. Xylolabs no reentrena el modelo: parte de los pesos de Qwen y aplica cuantización post-entrenamiento de tipo block floating point, con formatos que el hardware Tensix ejecuta de forma nativa.

La innovación técnica principal está en el pipeline de cuantización y empaquetado: cada matriz se convierte a `ttnn.bfloat4_b` o `ttnn.bfloat8_b` con layout TILE y se verifica mediante un round-trip (`ttnn.to_torch` frente al tensor original) para garantizar que los valores empaquetados coinciden. Los scripts `pack_tensix.py` y `verify_grid.py`, publicados por Xylolabs, automatizan el empaquetado y la verificación. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en formato conversacional (chat template incluido).
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text).
- Cuantización nativa para NPUs Tenstorrent Wormhole y Blackhole mediante tt-metal v0.81.1 y ttnn.
- Ejecución verificada en el demo `models/demos/blackhole/qwen36/demo/text_demo.py` del repositorio tt-metal.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: la evaluación KL cubre inglés y coreano; el resto de idiomas no está documentado.
- Modo thinking u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal es ejecutar un modelo multimodal de ~5.300 millones de parámetros en tarjetas Wormhole o Blackhole sin GPU NVIDIA, usando la carpeta `bfp4/` para maximizar el número de instancias por dispositivo.
- Inferencia de bajo consumo en entornos edge: con 3,281 GB empaquetados en BFP4, el modelo cabe en memoria de NPUs modestas y permite servir chat multimodal con un coste energético inferior al de una GPU equivalente.
- Prototipado de asistentes multimodales: el pipeline image-text-to-text permite construir demos de descripción de imágenes, respuesta a preguntas sobre documentos escaneados o extracción de información visual, aprovechando el chat template incluido.
- Evaluación de calidad de cuantización: la carpeta `bfp8/` ofrece un KL medio de 0,00084 frente a BF16, útil como referencia cuando se necesita fidelidad casi exacta al modelo original en tareas sensibles.
- Investigación en atención lineal: al conservar las capas DeltaNet, el modelo sirve para estudiar el comportamiento de arquitecturas híbridas bajo cuantización agresiva, comparando BFP4 y BFP8 sobre el mismo checkpoint.
- Integración en pipelines tt-forge: los pesos empaquetados se pueden consumir desde el compilador tt-forge para generar kernels optimizados, lo que facilita llevar el modelo a producción dentro del ecosistema Tenstorrent.
- Referencia para cuantización BFP: los scripts `pack_tensix.py` y `verify_grid.py` sirven de plantilla para cuantizar otros modelos de Qwen sobre Tensix.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). El único dato de calidad disponible es la divergencia KL frente a BF16, medida sobre 16.312 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con chat template:

| Formato | Tamano empaquetado (GB) | KL medio vs BF16 |
|---|---|---|
| bfp4 | 3,281 | 0,04447 |
| bfp8 | 5,065 | 0,00084 |
| BF16 (base) | 8,41 | 0 |
| Q4_K_M (llama.cpp) | 2,783 | 0,03981 |

El límite de aceptación declarado es un KL medio de 1,5 veces el de la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- NPU Tenstorrent Wormhole o Blackhole con tt-metal v0.81.1 (compilado según su `INSTALLING.md`).
- Memoria: 3,281 GB para `bfp4/` y 5,065 GB para `bfp8/` en pesos empaquetados; hay que sumar activaciones, caché KV y buffers de ttnn.
- GPU consumer: no es el objetivo del repo; la ejecución con `transformers` y `device_map="auto"` permite cargar los pesos en una GPU con suficiente VRAM (el repo completo pesa 17,7 GB, pero solo se descarga la carpeta elegida).
- Despliegue: ttnn/tt-metal para Tensix; transformers para inferencia de referencia en GPU/CPU; no se documenta soporte de vLLM, llama.cpp u Ollama para estos pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Tensix-BFP4 (este) | 5.295.564.288 | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~5.300 M | no disponible | BF16 safetensors | Apache 2.0 | Hugging Face |
| Q4_K_M de llama.cpp (referencia del autor) | ~5.300 M | no disponible | GGUF Q4_K_M | Apache 2.0 | Hugging Face / llama.cpp |

La comparativa se limita al propio modelo base y a la cuantización GGUF de referencia; no se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Cuantización agresiva: BFP4 introduce un KL medio de 0,04447 frente a BF16, superior al de Q4_K_M (0,03981); para tareas sensibles conviene usar `bfp8/`.
- Dependencia de hardware: los pesos están pensados para Tensix; fuera de tt-metal la inferencia es solo de referencia y no aprovecha los formatos BFP.
- Contexto no documentado: se desconoce la longitud máxima de contexto del modelo base en esta ficha.
- Idiomas: la evaluación de calidad solo cubre inglés y coreano; el rendimiento en castellano no está medido.
- Sesgos y alucinaciones: no se documentan en la model card; se heredan los del modelo base Qwen3.5-4B.
- Tool calling, agentes y modo thinking: no confirmados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el archivo `NOTICE` por los cambios introducidos por Xylolabs.
- Repo consolidado: desde el 2026-11-27 los formatos BFP4 y BFP8 comparten repositorio; los antiguos `Qwen3.5-4B-Tenstorrent-Tensix-BFP4` y `-BFP8` quedaron obsoletos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Pesos BF16 del modelo base (árbol): https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix/blob/main/LICENSE
