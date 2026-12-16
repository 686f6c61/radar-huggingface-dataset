# Xylolabs/Qwen3.5-2B-DEEPX

## Resumen

Qwen3.5-2B-DEEPX es una conversión del decodificador de texto de Qwen/Qwen3.5-2B a grafos DXNN para la NPU DEEPX DX-M1, publicada por Xylolabs. No es un modelo nuevo ni un ajuste fino: es un empaquetado de inferencia cuantizado (6 bits en las capas feed-forward y en la LM head, INT8 en atención y proyecciones DeltaNet) pensado para ejecutarse en hardware de borde mediante el runtime abierto dx-open-runtime.

El paquete resuelve un problema muy concreto: llevar un modelo de 2B parámetros a una NPU de bajo consumo (tarjeta M.2 DX-M1 sobre PCIe Gen3 x4) manteniendo una calidad cercana a FP32. El host se encarga de embeddings, normalizaciones, la recurrencia DeltaNet, la atención y el muestreo, mientras que la NPU ejecuta los grafos de feed-forward, LM head y proyecciones.

Es relevante porque demuestra que un modelo de la familia Qwen3.5 con componentes híbridos (DeltaNet) puede desplegarse en aceleradores de borde con 2,72 GiB de grafos en tarjeta y 21,2 tokens/s de decodificación, con una pérdida de calidad medida de KL 0,0102 frente a FP32 en WikiText-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador transformer de Qwen3.5 con capas DeltaNet (híbrida); grafos DXNN para NPU DX-M1 |
| Parametros totales | 2B (heredados de Qwen/Qwen3.5-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens en el ejemplo de uso del runtime (contexto nativo del modelo base: no disponible) |
| Tipos de cuantizacion | 6 bits en feed-forward y LM head; INT8 en atención y proyecciones DeltaNet |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (pack con `ffn.txt`, `prefill.txt`, `tokenizer.json` y carpeta `graphs/`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-2B es un decodificador de 2B parámetros con componentes DeltaNet (recurrencia lineal) combinados con atención. Esta conversión no entrena nada: reempaqueta el decodificador de texto en grafos DXNN para la NPU DX-M1. La partición de cómputo es explícita: la NPU ejecuta los grafos de feed-forward (6 bits), la LM head (6 bits) y las proyecciones de atención y DeltaNet (INT8), incluyendo grafos de prompt que procesan 16 tokens a la vez; el host calcula embeddings, normas, la recurrencia DeltaNet, la atención y el muestreo.

La cuantización se realizó con la herramienta tensix-bfp-gptq de Xylolabs (repo público en GitHub). El pack ocupa 2,72 GiB en tarjeta (104 grafos de decodificación y 96 de prompt) y el repositorio completo pesa 5,4 GB. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si el modelo base usó RLHF o DPO; esos datos corresponden al modelo original de Qwen y no se detallan en esta ficha.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy (el ejemplo usa 128 tokens nuevos).
- Procesamiento de prompt por lotes de 16 tokens mediante grafos de prefill (opción `--prefill`); sin ella, el prompt se procesa token a token por los grafos de decodificación.
- Razonamiento y código heredados del modelo base Qwen3.5-2B (capacidades específicas del base no detalladas en la información disponible).
- Ejecución en NPU de borde DX-M1 con runtime abierto dx-open-runtime (Rust, compilación con Cargo).
- Control de contexto y longitud de generación por parámetros del runtime (`--ctx`, `--max-new`).
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido en esta conversión.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia en dispositivos de borde con NPU DX-M1: el paquete está diseñado para ejecutarse en tarjetas M.2 DX-M1 con driver dxm1-open, lo que permite desplegar un modelo de 2B en equipos con restricciones de consumo y espacio.
- Asistentes locales de texto en embebidos: con 21,2 tokens/s de decodificación y 828 ms de tiempo al primer token, es viable para chat de baja latencia en un host modesto (Ryzen 5 9600X en las pruebas).
- Prototipado de pipelines de cuantización: sirve como referencia reproducible de cuantización 6 bits/INT8 con GPTQ para NPUs, útil para investigadores que quieran replicar el flujo con tensix-bfp-gptq.
- Evaluación de calidad de cuantización: los datos de KL frente a FP32 (0,0102 en WikiText-2, 0,0077 en chat) permiten usarlo como banco de pruebas para comparar esquemas de cuantización en hardware de borde.
- Generación de texto offline en entornos industriales o de automoción donde no se quiere depender de la nube y se dispone de una NPU DEEPX.
- Investigación en arquitecturas híbridas DeltaNet: al separar la recurrencia en el host y el feed-forward en la NPU, es un caso de estudio de partición host-acelerador para modelos híbridos.

## Benchmarks y rendimiento

Medidos en una tarjeta DX-M1 M.2 (PCIe Gen3 x4) con host Ryzen 5 9600X y driver `dxm1-open 3.2.2`, prompt de 128 tokens de WikiText-2 por los grafos de prompt y 128 tokens greedy de salida, media de 5 ejecuciones con temperatura inicial ≤ 70 °C. KL evaluado en los tokens posteriores al prompt.

| Metrica | Valor |
|---|---|
| Decodificacion | 21,2 tokens/s (47,25 ms por token) |
| Tiempo al primer token | 828 ms |
| Grafos en tarjeta | 2,72 GiB (104 de decodificacion, 96 de prompt) |
| WikiText-2 KL / top-1 vs FP32 (tras el prompt) | 0,0102 / 94,8 % |
| Chat KL / top-1 vs FP32 (tras el prompt) | 0,0077 / 96,8 % |
| Answer check | 21/33 (BF16: 21/33, sin pérdidas) |

La model card indica que hay comparativas con llama.cpp `Q4_K_M`, la build INT8 y los números publicados por DEEPX en `BENCHMARKS.md`, pero esos valores no están incluidos en la información disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 en tarjeta M.2 (PCIe Gen3 x4) con driver `dxm1-open` cargado en un host Linux.
- Memoria en tarjeta: 2,72 GiB de grafos DXNN (104 de decodificación + 96 de prompt).
- Host de referencia en las pruebas: Ryzen 5 9600X; el host ejecuta embeddings, normas, recurrencia DeltaNet, atención y muestreo, por lo que necesita CPU con suficiente rendimiento single-core.
- No cabe en GPU consumer: el formato es específico de NPU DX-M1 (grafos DXNN), no safetensors ni GGUF.
- Despliegue: runtime `dx_open_vlm` de dx-open-runtime (Rust, `cargo build --release`), con opciones `--pack`, `--graphs`, `--ids`, `--ctx`, `--max-new`, `--prefill`, `--fast`, `--spin-us`, `--output`.
- Sin `--prefill`, un prompt de 128 tokens tarda aproximadamente 6 s procesado token a token por los grafos de decodificación.
- Latencia y throughput: 47,25 ms/token y 828 ms de TTFT en la configuración medida.
- Requiere una versión del runtime igual o posterior a `a1d6ce1`; versiones anteriores fallan al cargar porque el pack no tiene grafos separados de decodificación `gate_up` y `down`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-DEEPX | 2B | 1024 en el ejemplo del runtime (nativo: no disponible) | Grafos DXNN para NPU DX-M1 | Apache 2.0 | Hugging Face (0 descargas, 0 likes en la informacion disponible) |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Safetensors, GPU/CPU | Apache 2.0 | Hugging Face |
| Build INT8 mencionada en la model card | 2B | no disponible | No disponible | Apache 2.0 (heredada) | No disponible |
| llama.cpp `Q4_K_M` del mismo base | 2B | no disponible | GGUF, CPU/GPU | Apache 2.0 (heredada) | No disponible |

La model card afirma que existen comparativas frente a llama.cpp `Q4_K_M`, la build INT8 y los números de DEEPX, pero los resultados no están en la información proporcionada. No se dispone de otros modelos comparables en la misma categoría de NPU de borde con datos verificables.

## Limitaciones y advertencias

- Es un artefacto de inferencia, no un modelo entrenado: no mejora ni modifica las capacidades del base Qwen3.5-2B.
- Dependencia fuerte de hardware y software: solo funciona en NPU DEEPX DX-M1 con el driver `dxm1-open` y el runtime dx-open-runtime en una versión concreta (≥ `a1d6ce1`).
- El contexto del ejemplo está limitado a 1024 tokens (`--ctx 1024`); el contexto máximo real del modelo base no está documentado en esta ficha.
- La cuantización a 6 bits en feed-forward y LM head introduce una pérdida medible frente a FP32 (KL 0,0102 en WikiText-2, top-1 94,8 %), aunque el answer check no pierde aciertos frente a BF16.
- El host asume parte del cómputo (recurrencia DeltaNet, atención, muestreo), por lo que el rendimiento depende también de la CPU del host.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible; se heredan los del modelo base.
- Idiomas soportados: no disponibles en la información proporcionada.
- Licencia Apache 2.0 heredada de Qwen/Qwen3.5-2B; se debe consultar el archivo NOTICE del repositorio para obligaciones de atribución.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- El repositorio tiene 0 descargas y 0 likes en la información disponible, por lo que no hay validación comunitaria extensa.
- El pipeline no está declarado en Hugging Face (`Pipeline: no disponible`), lo que puede complicar el uso con herramientas estándar del ecosistema.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-DEEPX
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Herramienta de cuantización tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (referenciado en la model card): `BENCHMARKS.md` en el repositorio
- Licencia: `LICENSE` en el repositorio
- Aviso de atribución: `NOTICE` en el repositorio
