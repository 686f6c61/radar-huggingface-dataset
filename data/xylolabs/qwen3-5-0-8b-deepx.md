# Xylolabs/Qwen3.5-0.8B-DEEPX

## Resumen

Qwen3.5-0.8B-DEEPX es una distribucion cuantizada y empaquetada del modelo vision-language Qwen/Qwen3.5-0.8B, publicada por Xylolabs como grafos DXNN para la NPU DEEPX DX-M1 y ejecutable mediante el runtime abierto dx-open-runtime. No es un modelo entrenado desde cero: es una adaptacion de despliegue que recompone el modelo base en un conjunto de grafos optimizados para inferencia en hardware edge con aceleracion NPU.

La relevancia tecnica esta en la mezcla de precisiones y en el reparto entre NPU y CPU: los grafos de feed-forward usan 6 bits, la LM head 4 bits, y atencion y proyecciones DeltaNet se mantienen en INT8, mientras el host ejecuta embeddings, normalizaciones, recurrencia DeltaNet, atencion y muestreo. Se incluyen conjuntos de prefill de 128 y 16 tokens y un encoder de vision INT8 de 51 grafos a 448x448 (99 MiB).

Con 0.8B parametros, el modelo esta orientado a cargas de trabajo de vision-lenguaje en dispositivos con NPU de bajo consumo, no a servidores. El repositorio ocupa 2.2 GB y se distribuye bajo Apache 2.0, heredando la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet y encoder de vision, empaquetado como grafos DXNN (base: Qwen/Qwen3.5-0.8B) |
| Parametros totales | 0.8B (segun el modelo base Qwen/Qwen3.5-0.8B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 1024 tokens en el ejemplo de ejecucion del runtime (maximo del modelo base: no disponible) |
| Tipos de cuantizacion | 6 bits (feed-forward), 4 bits (LM head), INT8 (atencion, proyecciones DeltaNet, encoder de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (binarios propietarios del runtime dxrt) mas tensor de IDs del tokenizer en `pack/tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-0.8B es un transformer de 0.8B parametros con modulos DeltaNet y capacidad de vision-lenguaje. Esta version no modifica el entrenamiento original: Xylolabs recompila los pesos en grafos DXNN para la NPU DX-M1, aplicando cuantizacion por capas (6 bits en feed-forward, 4 bits en LM head, INT8 en atencion y proyecciones DeltaNet). El encoder de vision se compila en 51 grafos INT8 a 448x448 (99 MiB), con una similitud coseno frente a PyTorch FP32 de 0.974 a 0.993.

El reparto de ejecucion es hibrido: la NPU ejecuta los grafos de feed-forward, cabezal de lenguaje, atencion y vision; el host (CPU) ejecuta embeddings, normalizaciones, recurrencia DeltaNet, atencion y muestreo. Se empaquetan dos conjuntos de prefill (128 tokens y 16 tokens) para procesar el prompt por bloques de 128 tokens y residuos menores de 64 tokens. No hay informacion sobre datos de entrenamiento, volumen de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la documentacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva con decodificacion greedy en los ejemplos del runtime.
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante el encoder de vision de 51 grafos a 448x448.
- Integracion de salidas de vision en el flujo de texto con `--embeds` y `--splice-token 248056`.
- Ejecucion por bloques de prefill de 128 tokens con colas de menos de 64 tokens.
- Modo de razonamiento con etiquetas think (en la comprobacion de respuestas: 2/7 con thinking activado frente a 0/7 del BF16).
- Ejecucion en NPU DEEPX DX-M1 con runtime Rust (dx-open-runtime) y drivers abiertos (dxm1-open).
- No se documenta soporte de tool calling, function calling, agentes ni audio en la informacion disponible.

## Casos de uso

- Asistente visual en dispositivos edge: el modelo procesa imagenes de 448x448 y responde en texto con 115 ms de TTFT en prompts cortos de chat, lo que permite interfaces de consulta visual en placas con NPU DX-M1 sin GPU dedicada.
- Clasificacion y descripcion de imagenes en produccion industrial: con un encoder de vision de 57.1 ms en NPU, se puede integrar en lineas de inspeccion donde el coste por inferencia y la latencia de 21.99 ms por token son criticos.
- Procesamiento local de documentos con OCR y pregunta-respuesta: el pipeline image-text-to-text permite extraer texto de capturas o formularios y responder preguntas sobre ellos con un contexto de 1024 tokens en el ejemplo de ejecucion.
- Prototipado de agentes visuales en portatiles y mini-PC: al ejecutarse sobre CPU Ryzen 5 9600X y NPU M.2, el modelo permite experimentar con flujos de vision-lenguaje sin depender de servicios en la nube.
- Evaluacion y comparacion de cuantizacion en pipelines de investigacion: el repositorio incluye BENCHMARKS.md con metricas KL y top-1 frente a BF16, util para medir el impacto de la cuantizacion 6/4/INT8 en tareas concretas.
- Despliegue de asistentes de accesibilidad offline: al no requerir conexion, el modelo puede describir imagenes o leer texto en entornos sin conectividad, con consumo de 1.42 GiB de grafos NPU.
- Filtrado multimodal en bordes de red: con un encoder de vision rapido y un modelo de 0.8B, se puede preclasificar contenido visual antes de enviarlo a un modelo mayor en servidor.

## Benchmarks y rendimiento

Datos medidos por el autor en DX-M1 M.2 (PCIe 3.0 x4), Ryzen 5 9600X, dxm1-open 3.2.2, temperatura <= 70 C, con prompt de 128 tokens de WikiText-2 y 128 tokens greedy (media de 6 ejecuciones, firmware 2.8.1, dx-open-runtime v0.5.0).

| Metrica | Valor |
|---|---|
| Decode | 45.5 tok/s (21.99 ms/token) |
| TTFT (128 tokens, dx-open-runtime v0.7.0, mediana de 4 ejecuciones) | 243 ms |
| TTFT (25 tokens de chat, firmware 2.7.6) | 115 ms |
| Grafos NPU | 1.42 GiB (104 decode, 72 + 96 prompt) |
| WikiText-2 KL / top-1 | 0.0201 / 91.9% |
| Chat KL / top-1 | 0.0174 / 96.8% |
| Comprobacion de respuestas | 20/33 (BF16: 22/33, ninguna perdida); 2/7 con thinking activado (BF16: 0/7) |
| Encoder de vision (448x448, 51 grafos) | 57.1 ms NPU / 435-452 ms wall (99 MiB, coseno 0.974-0.993) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU: DEEPX DX-M1, en formato M.2 (PCIe 3.0 x4 en las mediciones). Consumo de grafos: 1.42 GiB.
- Driver y firmware: dxm1-open (driver abierto) y firmware 2.7.6 o 2.8.1, segun la metrica consultada.
- CPU host: Ryzen 5 9600X en las mediciones; ejecuta embeddings, normalizaciones, recurrencia DeltaNet, atencion y muestreo.
- Runtime: dx-open-runtime >= f9a0909 (v0.7.0 en el quickstart), compilado con Cargo en Linux.
- GPU: no aplica; el despliegue no usa GPU en el flujo documentado.
- Opciones de despliegue: `dx_open_vlm` de dx-open-runtime; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 45.5 tok/s de decode, 243 ms de TTFT para 128 tokens y 115 ms para chat de 25 tokens.
- Repositorio: 2.2 GB en disco; encoder de vision de 99 MiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-DEEPX | 0.8B | 1024 en el ejemplo de ejecucion | Apache 2.0 | Hugging Face, runtime dxrt | Grafos DXNN para NPU DX-M1 |
| Qwen/Qwen3.5-0.8B | 0.8B | no disponible | Apache 2.0 | Hugging Face | Modelo base en BF16, sin cuantizacion NPU |
| Otros modelos de 0.8B para edge | no disponible | no disponible | no disponible | no disponible | No hay datos comparables en la informacion disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al derivar de Qwen3.5-0.8B, el modelo hereda los sesgos del modelo base.
- Riesgo de alucinacion: el autor reporta 20/33 respuestas correctas en su comprobacion (frente a 22/33 en BF16) y 2/7 con thinking activado, lo que indica una degradacion medible por cuantizacion.
- Contexto limitado: el ejemplo de ejecucion usa 1024 tokens; el maximo real del modelo base no se detalla.
- Idiomas: no se especifican idiomas soportados; no asumir cobertura multilingue amplia sin validacion.
- Dependencia de hardware: requiere NPU DEEPX DX-M1, driver dxm1-open y runtime dx-open-runtime; no es desplegable en GPU ni en CPU stand-alone segun la documentacion.
- Latencia de vision en wall clock: 435-452 ms pese a 57.1 ms en NPU, por la transferencia y el procesamiento en host.
- Licencia: Apache 2.0, lo que permite uso comercial, pero deben respetarse las atribuciones y el NOTICE del modelo base.
- Proyecto independiente: no afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de esa empresa.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; el repositorio se creo el 14 de diciembre de 2026 y se actualizo el 24 de diciembre de 2026.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de herramientas de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa en la informacion disponible)
