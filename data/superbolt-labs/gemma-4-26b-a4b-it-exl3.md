# superbolt-labs/gemma-4-26B-A4B-it-EXL3

## Resumen

SuperBolt EXL3-SC es una cuantización de precisión mixta del modelo multimodal `google/gemma-4-26B-A4B-it`, publicada por SuperBolt Labs el 25 de diciembre de 2026. Se trata de un modelo de arquitectura Mixture-of-Experts (128 expertos enrutados, 8 activos por token, 30 capas) con capacidad de visión, orientado a conversación e instrucciones, que Google libera bajo los Gemma Terms of Use.

El problema que resuelve esta versión es el de desplegar un MoE multimodal de ~26B parámetros totales (7.833.212.110 parámetros en los tensores publicados) en GPUs de consumo y semiprofesionales. La cuantización EXL3-SC con perfil `hq2` reduce el peso a 13,64 GiB en la rama `main` (4,00 bpw), frente a 50,90 GiB en BF16, con una divergencia KLD media de 0,00712 nats y un 98,22% de coincidencia en Top-1 respecto al modelo de referencia. Hay además ramas de 3,50, 3,00 y 2,50 bpw con huellas de 11,99, 10,54 y 8,90 GiB.

Es relevante porque demuestra que es posible servir un MoE multimodal con contexto nativo de 256K en una RTX 3090 o 5090 sin perder apenas calidad perceptible, usando formatos ExLlamaV3 y plugins de vLLM y SGLang. La versión cuantizada preserva en 6 bits los embeddings, el `lm_head` y la torre de visión, lo que mantiene intacta la ruta multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts multimodal (30 capas, 128 expertos enrutados, 8 activos) |
| Parametros totales | 26B segun el nombre comercial; 7.833.212.110 parametros en los pesos publicados (metadatos del Hub) |
| Parametros activos | 4B (segun la nomenclatura A4B del modelo base) |
| Longitud de contexto | 256K nativos por peticion; 5 capas de atencion global completa y 25 capas de atencion con ventana deslizante de 1024 tokens |
| Tipos de cuantizacion | EXL3-SC (`hq2`) en ramas de 4,00 bpw (main), 3,50 bpw, 3,00 bpw y 2,50 bpw; embeddings, `lm_head` y torre de vision en 6 bits; KV cache soportada en Q8_0, BF16 y Q4_0 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | safetensors con formato EXL3 de ExLlamaV3 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del `google/gemma-4-26B-A4B-it`, un Mixture-of-Experts multimodal con 30 capas y 128 expertos enrutados de los que se activan 8 por token (A4B indica aproximadamente 4B parametros activos). La atencion combina 5 capas de atencion global completa con 25 capas de atencion de ventana deslizante limitada a 1024 tokens, lo que reduce el coste de atencion a largo contexto y permite un limite nativo de 256K tokens por peticion. El modelo incluye torre de vision para entrada `image-text-to-text`.

El trabajo de SuperBolt Labs es exclusivamente de cuantizacion: aplica asignacion convexa-optima mediante sensibilidad KLD por tensor calculada con LDLQ (flujo `sc_trace` → `sc_measure --shaped` → `sc_optimize --alpha 2.0`) y verifica la calidad frente a una referencia BF16 con ruido de medida de 0,00075 KLD y 99,43% de Top-1. Los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se detallan en la informacion proporcionada.

| Rama | Peso en VRAM | PPL | KLD medio (nats) | Coincidencia Top-1 | KV disponible en 3090 / 5090 (Q8) | GPU minima |
|---|---:|---:|---:|---:|---|---|
| main (4,00 bpw) | 13,64 GiB | 1,1856 | 0,00712 | 98,22% | 8,9G (838K) / 16,9G (1,65M) | 16 GiB |
| 3,50 bpw | 11,99 GiB | 1,1924 | 0,01330 | 97,76% | 10,5G (1,02M) / 18,5G (1,81M) | 16 GiB |
| 3,00 bpw | 10,54 GiB | 1,2054 | 0,02411 | 96,82% | 12,0G (1,16M) / 20,0G (1,95M) | 12 GiB |
| 2,50 bpw | 8,90 GiB | 1,2360 | 0,04814 | 95,42% | 13,6G (1,33M) / 21,6G (2,12M) | 12 GiB |
| BF16 (referencia) | 50,90 GiB | 1,1776 | 0,00075 (ruido) | 99,43% | - | - |

## Capacidades

- Generacion de texto conversacional e instrucciones, con perfil `it` (instruction-tuned).
- Razonamiento multimodal: la pipeline declarada es `image-text-to-text`, con torre de vision preservada en 6 bits.
- Razonamiento multi-paso y tareas de codigo, matematicas y conocimiento general, heredadas del modelo base (sin benchmarks publicados en esta ficha).
- Contexto largo de hasta 256K tokens nativos por peticion, util para documentos extensos o codigo de repositorio.
- Despliegue en servidores compatibles con OpenAI mediante TabbyAPI, vLLM (plugin `yeasah/vllm-exl3-plugin`) y SGLang (`sybil-solutions/trellis-serve`).
- Soporte de KV cache cuantizada (Q8_0, Q4_0) para maximizar el numero de tokens concurrentes en memoria.
- Capacidad de tool calling, agentes o modo «thinking»: no disponible en la informacion proporcionada para esta version; figura en el modelo base, pero no se detalla aqui.

## Casos de uso

- Atencion al cliente multimodal: el modelo procesa conversaciones multi-turno con imagenes adjuntas (capturas, fotos de productos) gracias a la entrada `image-text-to-text` y a la ventana de 256K tokens, y con 13,64 GiB de pesos cabe en una RTX 4090 o 5090.
- Analisis de documentos extensos en local: informes de 100K-200K tokens pueden cargarse en la KV cache Q8_0, que consume 10,62 KiB/token, haciendo viable el resumen o la extraccion de entidades sin depender de la nube.
- Asistente de codigo en estaciones de trabajo: la rama 3,00 bpw (10,54 GiB) deja espacio en una GPU de 12 GiB para KV cache y se puede servir con TabbyAPI o vLLM exponiendo una API compatible con OpenAI para plugins de IDE.
- Evaluacion e investigacion de cuantizacion: las cuatro ramas con KLD y coincidencia Top-1 medidas permiten estudiar la degradacion calidad/memoria de un MoE multimodal de forma reproducible.
- Procesado de imagenes y texto en pipelines de clasificacion: el modelo puede generar descripciones, extraer campos de formularios escaneados o responder preguntas sobre imagenes en lotes usando SGLang con KV cache `fp8_e4m3`.
- Despliegue en entornos con GPU de 12-16 GiB: con la rama 2,50 bpw (8,90 GiB) y KV cache Q4_0 (5,62 KiB/token) se puede atender un servicio interno con contexto amplio y varias sesiones concurrentes.
- Servidor multi-cliente con contexto agregado: la suma de KV cache en 3090/5090 (hasta 21,6G tokens en Q8 para la rama 2,50 bpw) permite multiples flujos simultaneos aunque cada peticion individual no supere 256K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de calidad proporcionados son las metricas de fidelidad de la cuantizacion frente a BF16 (PPL, KLD medio y coincidencia Top-1), recogidas en la tabla de la seccion de arquitectura.

## Requisitos de hardware

- VRAM de pesos: 13,64 GiB (4,00 bpw), 11,99 GiB (3,50 bpw), 10,54 GiB (3,00 bpw) y 8,90 GiB (2,50 bpw).
- KV cache: 10,62 KiB/token en Q8_0, 5,62 KiB/token en Q4_0 y 20,00 KiB/token en BF16.
- GPU minima declarada: 16 GiB para las ramas de 4,00 y 3,50 bpw; 12 GiB para las de 3,00 y 2,50 bpw.
- Cabe en GPU de consumo: RTX 3090 (24 GiB) y RTX 5090 (32 GiB), con KV cache Q8 disponible de 8,9G y 16,9G tokens respectivamente en la rama `main`. En tarjetas de 12 GiB se recomienda la rama de 3,00 o 2,50 bpw.
- Opciones de despliegue: ExLlamaV3 / TabbyAPI, vLLM con `yeasah/vllm-exl3-plugin` (NVIDIA sm_80 o superior) y SGLang con `sybil-solutions/trellis-serve` (`--quantization exl3`).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `superbolt-labs/gemma-4-26B-A4B-it-EXL3` (esta ficha) | 26B totales / 4B activos | 256K | EXL3, 2,5-4,0 bpw | Gemma Terms of Use | Hugging Face, 33 descargas |
| `google/gemma-4-26B-A4B-it` (BF16) | 26B totales / 4B activos | 256K | safetensors BF16, 50,90 GiB VRAM | Gemma Terms of Use | Hugging Face |
| Otras ramas de cuantizacion del mismo modelo base | 4B activos | 256K | EXL3-SC 3,5 / 3,0 / 2,5 bpw | Gemma Terms of Use | Mismo repositorio, ramas `3.50bpw`, `3.00bpw`, `2.50bpw` |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no disponible en la informacion proporcionada; hereda los posibles sesgos del modelo base de Google.
- Alucinacion: el modelo base puede alucinar; la cuantizacion introduce una divergencia adicional medible (KLD de 0,00712 nats en la rama `main` y hasta 0,04814 en 2,50 bpw, con caida de coincidencia Top-1 del 99,43% al 95,42%).
- Contexto: el limite nativo es de 256K tokens por peticion; los totales mayores de la tabla de KV se refieren a capacidad agregada entre flujos concurrentes, no a una sola peticion.
- Ventana deslizante: 25 de las 30 capas usan atencion con ventana de 1024 tokens, por lo que el recuperacion de informacion lejana depende de las 5 capas globales.
- Licencia: Gemma Terms of Use, con las restricciones de uso de la politica de uso prohibido de Google; revisar antes de desplegar en produccion o comercialmente.
- Formato propietario: los pesos EXL3 solo funcionan con ExLlamaV3 y con plugins especificos de vLLM (`yeasah/vllm-exl3-plugin`, NVIDIA sm_80+) o SGLang (`sybil-solutions/trellis-serve`); no son cargables en llama.cpp, Ollama ni TGI.
- Idioma: los idiomas soportados no se especifican en la informacion disponible.
- Repositorio joven: creado el 25 de diciembre de 2026, 33 descargas y 0 likes; la verificacion comunitaria de la calidad es limitada.
- El repo ocupa 52,6 GB al incluir todas las ramas; descargar solo la revision necesaria con `--revision`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superbolt-labs/gemma-4-26B-A4B-it-EXL3
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Coleccion SuperBolt Labs `gemma-4-26B-A4B-it`: https://huggingface.co/collections/superbolt-labs/gemma-4-26b-a4b-it-6b2ebaa67ab2b278c1abc60b
- Recetas y lanzadores: https://github.com/superbolt-labs/recipes/tree/main/models/google/gemma-4-26b-a4b-it
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Imagenes del release: https://huggingface.co/superbolt-labs/gemma-4-26B-A4B-it-EXL3/resolve/main/assets/overview_light.png
- Frontera de calidad (KLD y Top-1): https://huggingface.co/superbolt-labs/gemma-4-26B-A4B-it-EXL3/resolve/main/assets/quality_frontier_light.png
- Huella de pesos y KV cache: https://huggingface.co/superbolt-labs/gemma-4-26B-A4B-it-EXL3/resolve/main/assets/vram_kv_light.png
