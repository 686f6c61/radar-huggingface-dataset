# Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.5-9B-Tenstorrent-Tensix-BFP4 es una cuantización del modelo multimodal Qwen/Qwen3.5-9B, publicada por Xylolabs, orientada específicamente a la ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos a formatos de bloque en coma flotante (block floating point, BFP) que las NPU de Tenstorrent pueden consumir de forma nativa a través de la pila tt-metal y TTNN. El modelo base, desarrollado por el equipo Qwen, es un transformer multimodal de aproximadamente 9.650 millones de parámetros con pipeline image-text-to-text.

La relevancia de esta ficha reside en que demuestra un camino práctico para desplegar un modelo de casi 10.000 millones de parámetros en hardware no-GPU con requisitos de memoria muy contenidos: el paquete BFP4 ocupa 7,962 GB y el BFP8 11,422 GB, frente a los aproximadamente 19 GB que exigiría una copia en bf16. La cuantización se aplica de forma selectiva a las capas de atención, DeltaNet y MLP, dejando el resto de tensores en bf16 o float32 para preservar la estabilidad numérica.

El repositorio fusiona desde el 27 de noviembre de 2026 los antiguos repositorios separados BFP4 y BFP8, y se distribuye bajo licencia Apache 2.0, la misma que el modelo base. Está pensado para investigadores y equipos de infraestructura que trabajen con aceleradores Tenstorrent y necesiten validar la fidelidad de la cuantización frente a la referencia en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con capas de atención, DeltaNet y MLP (detalle completo de la arquitectura base no disponible) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona pruebas de demo con variantes de 128 y 128k, pero no se confirma la ventana máxima oficial) |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b); resto en bf16/float32 |
| Idiomas soportados | no disponible (las pruebas KL cubren inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con metadatos de cuantización (quant4.json, model.safetensors.index.json) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer multimodal que combina capas de atención con bloques DeltaNet y MLP; la model card de esta conversión identifica explícitamente esos tres tipos de capas como los objetivos de la cuantización BFP. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo original dentro de la información proporcionada.

La innovación técnica de esta publicación es el esquema de cuantización BFP por bloques implementado en el repositorio tensix-bfp-gptq: cada matriz se empaqueta en formato bfloat4_b o bfloat8_b, que TTNN consume directamente en memoria DRAM de la NPU. La fidelidad se mide mediante divergencia KL frente a la referencia en bf16 sobre 16.312 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como aplicando la plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M. El paquete BFP4 alcanza una KL media de 0,03473 y el BFP8 de 0,00074. El repositorio incluye scripts pack_tensix.py y verify_grid.py para empaquetar y verificar el round-trip de los valores.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Qwen3.5-9B.
- Procesamiento image-text-to-text: el pipeline declarado es multimodal, por lo que acepta entradas de imagen y texto.
- Capacidad de código y matemáticas: no se detalla en la información disponible, pero es esperable en la familia Qwen; no confirmado explícitamente para esta conversión.
- Soporte de plantilla de chat (apply_chat_template) para conversaciones multi-turno.
- Ejecución en NPU Tenstorrent Tensix mediante ttnn y tt-metal, con round-trip verificado de pesos empaquetados.
- Compatibilidad con transformers para inferencia de referencia en bf16 (dtype="bfloat16", device_map="auto").
- Capacidades multilingües: las pruebas de fidelidad cubren inglés y coreano; el conjunto completo de idiomas no está disponible.
- Tool calling, function calling y razonamiento agéntico multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: equipos con Wormhole o Blackhole pueden cargar el paquete BFP4 (7,962 GB) o BFP8 (11,422 GB) y ejecutar el modelo mediante tt-metal v0.81.1, evitando depender de GPUs NVIDIA.
- Validación de fidelidad de cuantización: usar la métrica de KL media frente a bf16 (0,03473 en BFP4, 0,00074 en BFP8) para decidir qué formato emplear según la tolerancia del caso de aplicación.
- Investigación en formatos block floating point: el repositorio tensix-bfp-gptq y los scripts pack_tensix.py y verify_grid.py permiten reproducir el empaquetado y comprobar el round-trip de cada matriz en la NPU.
- Prototipado multimodal en laboratorio: al declarar pipeline image-text-to-text, sirve para experimentar con entradas de imagen y texto en entornos de investigación con hardware Tenstorrent.
- Inferencia de referencia en GPU o CPU: cargando la carpeta bfp4 o bfp8 con transformers en bf16 se obtiene una línea base para comparar latencias y salidas antes de portar a la NPU.
- Evaluación comparativa de cuantizaciones: el archivo BENCHMARKS.md del repositorio recoge la comparación entre BFP4, BFP8 y rivales, útil para seleccionar formato en función de memoria y calidad.

## Benchmarks y rendimiento

| Paquete | Formatos aplicados | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|---|
| Xylolabs BFP4 | bfloat4_b en atención, DeltaNet y MLP; resto bf16/float32 | 7,962 | 0,03473 |
| Xylolabs BFP8 | bfloat8_b en atención, DeltaNet y MLP; resto bf16/float32 | 11,422 | 0,00074 |

Las métricas de KL se calculan sobre 16.312 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un límite de KL media fijado en 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 7,962 GB para el paquete BFP4 y 11,422 GB para el BFP8, según los tamaños empaquetados declarados.
- Aceleradores objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, con pila tt-metal (probado con v0.81.1) y TTNN.
- GPU: el modelo puede cargarse en bf16 con transformers y device_map="auto", pero no se especifican GPUs concretas ni VRAM mínima para esa ruta; no disponible.
- ¿Cabe en GPU de consumo? No confirmado en la información proporcionada; el tamaño del repo (33,2 GB) y los paquetes empaquetados sugieren que la ruta nativa es la NPU Tenstorrent.
- Opciones de despliegue: tt-metal/ttnn en Tensix; transformers para inferencia de referencia; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-9B-Tenstorrent-Tensix-BFP4 | 9.653.104.368 | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face (192 descargas) |
| Qwen/Qwen3.5-9B (base) | 9.653.104.368 (aprox.) | no disponible | bf16/fp16, transformers | Apache 2.0 | Hugging Face |
| Qwen3.5-9B-Tenstorrent-Tensix-BFP8 (predecesor, fusionado) | 9.653.104.368 | no disponible | BFP8 para Tensix | Apache 2.0 | integrado en este repositorio desde 2026-11-27 |

No se dispone de datos de benchmarks de tareas para establecer una comparación de rendimiento con alternativas de la misma categoría; la comparación disponible se limita a formatos y fidelidad KL.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una KL media de 0,03473 frente a bf16, muy superior a la del BFP8 (0,00074); para aplicaciones sensibles a la fidelidad conviene usar BFP8.
- El modelo está diseñado para NPU Tenstorrent Tensix; su uso fuera de ese hardware requiere cargar los pesos en bf16 con transformers y pierde la ventaja de memoria de la cuantización.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluación de seguridad en la información proporcionada.
- El conjunto de idiomas soportados no está declarado; las pruebas de fidelidad solo cubren inglés y coreano.
- La longitud de contexto oficial no se especifica en la model card; las demos mencionan variantes de 128 y 128k, pero no se confirma el máximo.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el archivo NOTICE con los cambios realizados respecto al modelo base.
- El repositorio tiene 33,2 GB, por lo que la descarga completa exige espacio en disco considerable; la model card recomienda descargar solo la carpeta del formato deseado con --include.
- No se han publicado resultados de benchmarks de tareas, lo que limita la evaluación comparativa frente a otras cuantizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del repositorio: BENCHMARKS.md (referenciado en la model card)
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
