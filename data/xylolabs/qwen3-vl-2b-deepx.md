# Xylolabs/Qwen3-VL-2B-DEEPX

## Resumen

Xylolabs/Qwen3-VL-2B-DEEPX es una compilación del decodificador de texto de Qwen/Qwen3-VL-2B-Instruct para la NPU de borde DEEPX DX-M1. No es un modelo entrenado desde cero, sino una cuantización y compilación a grafos DXNN que la NPU ejecuta directamente, dejando en la CPU del host las operaciones que la NPU no implementa: embeddings, normalizaciones, atención, los 8 valores de entrada más grandes de la proyección `down` en 13 capas y el muestreo. El resultado ocupa 2,43 GiB de grafos NPU con 116 grafos de decodificación y 112 de prefill a unos 5,49 bits por peso.

El modelo resuelve el problema de desplegar un modelo de lenguaje y visión de 2.000 millones de parámetros en hardware de borde con presupuesto térmico y de memoria reducido, sin depender de CUDA. Según los datos publicados por el autor, alcanza 22,6 tokens por segundo en decodificación y un TTFT de 617 ms sobre una DX-M1 en formato M.2 con PCIe 3.0 x4, con una pérdida de fidelidad frente al modelo BF16 medida en KL de 0,0332 en WikiText-2 y 0,0325 en chat.

Es relevante porque demuestra que un modelo multimodal reciente de la familia Qwen3-VL puede ejecutarse en una NPU de bajo consumo con cuantización mixta de 4, 6 y 8 bits y grafos INT8 de prompt. La torre de visión está en un repositorio separado, Qwen3-VL-2B-Vision-DEEPX, y el runtime necesario es dx-open-runtime con el driver dxm1-open.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-VL) compilado a grafos DXNN para NPU DX-M1; la parte de visión esta en un repositorio separado |
| Parametros totales | No disponible en la informacion proporcionada (modelo base de 2B, 2.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No especificada en la model card; el ejemplo de ejecucion usa `--ctx 1024` |
| Tipos de cuantizacion | Grafos con pesos de 4, 6 y 8 bits (media de 5,49 bits por peso) y grafos INT8 de prompt; pesos auxiliares en BF16 para los outliers de `down` |
| Idiomas soportados | No disponibles (heredados del modelo base Qwen3-VL-2B-Instruct) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN propios de la NPU, empaquetados en el directorio `pack/` y `graphs/`; no son safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado por Xylolabs, sino una compilación del decodificador de texto de Qwen/Qwen3-VL-2B-Instruct (revisión `89644892e4d85e24eaac8bacfd4f463576704203`) a grafos ejecutables en la NPU DEEPX DX-M1. El reparto de trabajo es híbrido: la NPU ejecuta los grafos con pesos cuantizados (116 de decodificación y 112 de prefill, 2,43 GiB en total), mientras que el host calcula los embeddings, las normalizaciones, la atención, el muestreo y los 8 mayores valores de entrada de la proyección `down` en cada token para las 13 capas que no tienen grafo de feed-forward fusionado, usando `pack/outliers_wt.bf16`. La cuantización combina 4, 6 y 8 bits según la capa, con una media de 5,49 bits por peso.

No se proporcionan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO en la información disponible, al tratarse de un proceso de cuantización y compilación sobre un modelo preentrenado. La innovación técnica destacable es la estrategia de cuantización mixta por capa combinada con la delegación selectiva de operaciones al host, que permite mantener una fidelidad alta (KL de 0,0332 frente al BF16 en WikiText-2) con un presupuesto de pesos inferior a 6 bits. La torre de visión no está en este repositorio y se distribuye por separado como Qwen3-VL-2B-Vision-DEEPX.

## Capacidades

- Generación de texto multimodal heredada del modelo base Qwen3-VL-2B-Instruct, siempre que se combine con la torre de visión del repositorio Qwen3-VL-2B-Vision-DEEPX.
- Decodificación autoregresiva con prefill mediante grafos INT8 de prompt y decodificación mediante grafos cuantizados.
- Control de contexto en tiempo de ejecución mediante el parámetro `--ctx` (el ejemplo emplea 1024 tokens).
- Generación controlada por parámetros de muestreo configurables en el runtime (`--max-new`, generación voraz en los benchmarks).
- Ejecución con hilos de host configurables (`--threads 6` en el ejemplo) y espera activa ajustable (`--spin-us 2000`) para reducir la latencia entre el host y la NPU.
- No se documentan en la información disponible capacidades específicas de tool calling, agentes, modo thinking ni audio.

## Casos de uso

- Inferencia de visión y lenguaje en dispositivos de borde sin GPU: el modelo se ejecuta en una NPU DX-M1 de bajo consumo con 2,43 GiB de grafos, lo que permite integrar un VLM de 2B en equipos con restricciones térmicas y de espacio.
- Procesamiento de documentos y capturas en cámara o escáner industrial: combinando este decodificador con la torre de visión separada se pueden transcribir y resumir etiquetas, tickets o formularios en el propio dispositivo, sin enviar imágenes a la nube.
- Asistentes locales de texto con contexto moderado: el runtime admite `--ctx` configurable y el ejemplo usa 1024 tokens, suficiente para consultas de atención al cliente de uno o varios turnos en local.
- Clasificación y etiquetado de contenidos en tiempo real: con 22,6 tokens por segundo y TTFT de 617 ms, es viable generar descripciones cortas o etiquetas para flujos de vídeo o imagen de baja cadencia.
- Automatización de QA en línea de producción: el modelo puede responder preguntas guiadas sobre inspecciones visuales, con un coste energético mucho menor que una GPU dedicada.
- Prototipado e investigación en NPU: el repositorio incluye instrucciones para compilar dx_open_vlm y ejecutar el pipeline, lo que sirve como referencia para cuantizar y compilar otros modelos de la familia Qwen a DXNN.
- Evaluación de cuantización: los datos de KL y top-1 publicados permiten comparar estrategias de cuantización mixta frente a alternativas como llama.cpp Q4_K_M en el mismo hardware.

## Benchmarks y rendimiento

Las cifras siguientes corresponden al modelo compilado, medidas por el autor sobre DX-M1 M.2 (PCIe 3.0 x4) con Ryzen 5 9600X y `dxm1-open 3.2.2`, con un prompt de 128 tokens de WikiText-2 seguido de 128 tokens voraces, media de 6 ejecuciones arrancadas a 70 °C o menos (firmware 2.8.1, `dx-open-runtime` v0.5.0).

| Metrica | Valor |
|---|---|
| Decodificacion | 22,6 tok/s (44,18 ms/tok) |
| TTFT (`dx-open-runtime` v0.7.0, mediana de 4 ejecuciones) | 617 ms |
| Grafos NPU | 2,43 GiB (116 de decodificacion, 112 de prompt) |
| KL en WikiText-2 / top-1 | 0,0332 / 90,2 % |
| KL en chat / top-1 | 0,0325 / 97,3 % |
| Answer check | 30/33 (BF16: 30/33; 0 perdidos, 1 casi empate) |

Las comparaciones con llama.cpp `Q4_K_M` y con las cifras publicadas por DEEPX están en el archivo BENCHMARKS.md del repositorio, pero sus valores concretos no se recogen en la información disponible. No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 en formato M.2 con PCIe 3.0 x4 (probada con firmware 2.8.1 y driver dxm1-open 3.2.2).
- Memoria de grafos en la NPU: 2,43 GiB, repartidos en 116 grafos de decodificación y 112 de prompt.
- CPU host con al menos 6 hilos recomendados en el ejemplo de ejecución (Ryzen 5 9600X en los benchmarks); el host asume embeddings, normas, atención, outliers de `down` y muestreo.
- GPU: no aplica, el modelo está compilado para NPU DXNN y no para CUDA ni ROCm; no cabe en GPU de consumo en su formato actual.
- Despliegue: runtime propio `dx-open-runtime` (compilado con Cargo 0.7.0) más el driver `dxm1-open`; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 22,6 tok/s en decodificación y 617 ms de TTFT en la configuración citada.
- El repositorio ocupa 3,9 GB, por lo que conviene disponer de espacio libre en disco para el paquete completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-2B-DEEPX | Base 2B | Configurable (`--ctx`, ejemplo 1024) | NPU DEEPX DX-M1 | 4/6/8 bits mixta + INT8 prompt | Apache 2.0 | Hugging Face, runtime dx-open-runtime |
| Qwen/Qwen3-VL-2B-Instruct | 2B | No especificado en la informacion disponible | GPU CUDA | BF16 y cuantizaciones estándar | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-VL-2B-Vision-DEEPX | Torre de vision de Qwen3-VL-2B | No aplica | NPU DEEPX DX-M1 | No disponible | Apache 2.0 (heredada) | Hugging Face |
| llama.cpp Q4_K_M (mencionado en BENCHMARKS.md) | 2B | No disponible | CPU/GPU | 4 bits | Depende del modelo base | No disponible |

Los datos de la comparación con llama.cpp Q4_K_M y con DEEPX están referenciados en BENCHMARKS.md, pero no se incluyen en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo multimodal completo por sí solo: solo contiene el decodificador de texto; para visión hay que desplegar también Qwen3-VL-2B-Vision-DEEPX.
- Dependencia fuerte del hardware: solo funciona en NPU DEEPX DX-M1 con el driver dxm1-open y el runtime dx-open-runtime; no es portable a CUDA, ROCm ni CPU convencional.
- Requiere compilar el runtime desde fuentes con Rust/Cargo y una versión concreta (`tokenizers<1` en Python para la tokenización de ejemplo), lo que añade fricción al despliegue.
- Los 8 mayores outliers de `down` en 13 capas se calculan en el host en BF16, por lo que el rendimiento depende de la CPU y no solo de la NPU.
- El contexto recomendado en el ejemplo es 1024 tokens; no se documentan pruebas a contextos mayores ni el impacto en memoria.
- No se documentan idiomas soportados ni evaluaciones multilingües; el comportamiento lingüístico hereda las limitaciones del modelo base Qwen3-VL-2B-Instruct.
- Riesgo de alucinación propio de un modelo de 2B: la fidelidad frente al BF16 es alta en KL (0,0332–0,0325), pero eso mide la cuantización, no la veracidad del contenido generado.
- Licencia Apache 2.0 heredada del modelo base con un archivo NOTICE adicional; se debe revisar el NOTICE antes de redistribuir.
- El proyecto es una iniciativa comunitaria independiente y no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- Descargas y «likes» del repositorio son cero en el momento de la consulta, lo que indica una adopción todavía muy limitada y escasa validación externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct/tree/89644892e4d85e24eaac8bacfd4f463576704203
- Torre de visión: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Vision-DEEPX
- Runtime: https://github.com/XylolabsInc/dx-open-runtime (versión v0.7.0)
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio del modelo
- Licencia y avisos: LICENSE y NOTICE dentro del repositorio del modelo
