# ThakiCloud/Qwen3.8-27B-Human-KO-MerchantDesk-v0.1-NVFP4

## Resumen

Qwen3.8-27B-Human-KO-MerchantDesk-v0.1-NVFP4 es la compilación de servicio en 4 bits (NVFP4) de un modelo ajustado para propietarios de pequenos negocios coreanos, desarrollado por ThakiCloud sobre su propio modelo base Qwen3.8-27B-Human-KO-MerchantDesk-v0.1. Su proposito es resolver consultas y pedidos de clientes en coreano dentro de flujos de atencion al cliente, extrayendo intencion y slots que el codigo de la aplicacion transforma despues en respuestas.

El modelo deriva de la familia Qwen (etiquetada como `qwen3_5` en los metadatos) con 27.000 millones de parametros en el nombre y una ventana de contexto de 8.192 tokens configurada en la evaluacion. La cuantizacion NVFP4 reduce el peso de los pesos de aproximadamente 55,6 GB a unos 22 GB, lo que permite servirlo en una sola GPU Blackwell como la B200.

Es relevante ahora porque combina un ajuste vertical de dominio (coreano, pequeno comercio) con un formato de precision mixta (`compressed-tensors`) que vLLM lee de forma nativa y que aprovecha los kernels NVFP4 de la generacion Blackwell, manteniendo casi todo el rendimiento del original BF16 (0,700 frente a 0,708 en la tasa de resolucion IID).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen (etiqueta `qwen3_5` en los metadatos), modelo denso segun la informacion disponible |
| Parametros totales | 27B (segun el nombre del modelo; recuento de parametros no verificado) |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | 8.192 tokens (configuracion usada en la evaluacion; `--max-model-len 8192`) |
| Tipos de cuantizacion | NVFP4 en pesos y activaciones, FP8 en la familia de atencion (`self_attn`, `linear_attn`), formato `compressed-tensors` de precision mixta |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato `compressed-tensors`), ~22 GB de pesos frente a ~55,6 GB en BF16 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base mas alla de la etiqueta `qwen3_5` y del pipeline `image-text-to-text` declarado en los metadatos de Hugging Face, mientras que el pipeline activo es `text-generation`. No se especifican numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron etapas de RLHF o DPO.

La cuantizacion se realizo con llm-compressor mediante GPTQ, con pesos y activaciones en NVFP4 y FP8 para los modulos de atencion (`self_attn` y `linear_attn`). La calibracion empleo 1.024 muestras de texto general de 2.048 tokens cada una, sin datos de servicios de tienda. El ajuste de dominio proviene del modelo original, entrenado con el dataset de AI Hub «소상공인 고객 주문 질의-응답 텍스트» (small-business customer order Q&A text, AI Hub 102), financiado por el Ministerio de Ciencia y TIC y apoyado por la NIA; este repositorio no contiene datos originales ni derivados, y el dataset no es redistribuible.

## Capacidades

- Generacion de texto conversacional en coreano orientada a atencion al cliente de pequenos comercios.
- Extraccion de intencion y slots a partir de consultas y pedidos de clientes (el uso previsto es que el codigo de la aplicacion construya la respuesta con los valores del perfil de la tienda).
- Resolucion de consultas de clientes en un flujo con compilador de reglas (prompt v1.2) y contexto de 8.192 tokens.
- Modo de pensamiento desactivable mediante `chat_template_kwargs={"enable_thinking": false}` (etiquetas think en el template de chat).
- Comprension de imagen-texto declarada en los metadatos (`image-text-to-text`), aunque la model card no documenta capacidades de vision.
- Soporte de tool calling, function calling y agentes: no documentado en la informacion disponible.
- Capacidades multilingues: solo coreano declarado.

## Casos de uso

- Atencion al cliente automatizada en pequenos comercios coreanos: el modelo analiza la consulta del cliente, identifica la intencion y los slots (producto, cantidad, fecha, direccion) y el codigo de la aplicacion redacta la respuesta con los datos reales del perfil de la tienda. Sustituye la generacion directa de oraciones, algo que la model card prohibe explicitamente.
- Gestion de pedidos y cambios en tiendas de barrio: las consultas de tipo «quiero cambiar la hora de recogida» se clasifican en intenciones con parametros extraidos, que alimentan el sistema de gestion de pedidos.
- Enrutamiento de tickets de soporte: el modelo clasifica cada mensaje entrante y enruta al area correspondiente (envios, devoluciones, horarios) usando el prompt v1.2 y el compilador de reglas.
- Extraccion estructurada de entidades en mensajes de clientes: poblacion de campos de un formulario o de la base de datos con los slots extraidos, sin generar texto visible al usuario.
- Respuestas FAQ sobre negocio local: con contexto de 8.192 tokens, el modelo puede recibir el catalogo y las politicas del negocio y responder consultas sobre disponibilidad o condiciones.
- Despliegue en una sola GPU Blackwell: con ~22 GB de pesos en NVFP4 puede servirse en vLLM 0.28 en una B200 y atender un servicio de atencion al cliente de baja/media concurrencia sin cluster multi-GPU.
- Evaluacion A/B de calidad de agente: su tasa de resolucion medida (0,700 en IID de 6.000 elementos, 0,550 en Hard de 600 elementos) permite comparar recetas de prompt y reglas frente al original BF16.

## Benchmarks y rendimiento

Resultados publicados por el autor con el compilador de reglas aplicado y prompt v1.2:

| Metrica | Modelo baseline | Original BF16 | Este modelo (NVFP4) |
|---|---|---|---|
| Tasa de resolucion, IID 6.000 elementos | 0,609 | 0,708 | 0,700 |
| Tasa de resolucion, Hard 600 elementos | 0,473 | 0,557 | 0,550 |
| Hechos no soportados | 0 | 0 | 0 |

Frente al baseline, el modelo mejora +9,1 puntos porcentuales en IID (intervalo 8,1 a 10,1) y +7,7 pp en Hard (3,7 a 11,9). Frente al original BF16, la caida es de 0,9 pp en IID (intervalo −1,4 a −0,4) y en Hard la diferencia cae dentro del intervalo (−0,7 pp, −2,2 a +0,9). El original BF16 se midio en H200 y este modelo en B200, por lo que las diferencias incluyen el cambio de hardware; en una prueba lado a lado en la misma B200 con 400 elementos de calibracion, los resultados fueron BF16 0,698 y NVFP4 0,713. No se midio el ruido de reconstruccion entre dos ejecuciones de cuantizacion con la misma receta.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible; las tablas de capacidad general y seguridad estan en la model card del original BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos NVFP4 ocupan unos 22 GB (frente a ~55,6 GB en BF16); con KV cache y overhead de servicio para 8.192 tokens de contexto, el requisito practico es de 26-30 GB de VRAM.
- GPU recomendadas: Blackwell, una B200 es la configuracion de referencia evaluada (kernels NVFP4 nativos). La generacion anterior (H100/H200) no ejecutara los kernels NVFP4 nativos y no se reportan resultados.
- GPU de consumo: no cabe en RTX 4090 (24 GB) con 8.192 tokens de contexto de forma comoda, dado el tamano de pesos y el KV cache; queda al limite y fuera de lo validado.
- Opciones de despliegue: vLLM 0.28 con `--max-model-len 8192`, `greedy`, `chat_template_kwargs={"enable_thinking": false}`. El formato `compressed-tensors` lo lee vLLM directamente. No se documentan llama.cpp, Ollama ni TGI para esta variante NVFP4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Human-KO-MerchantDesk-v0.1-NVFP4 (este) | 27B | 8.192 tokens | IID 0,700 / Hard 0,550 | Apache 2.0 | Hugging Face, ~22 GB |
| Qwen3.8-27B-Human-KO-MerchantDesk-v0.1 (original BF16) | 27B | 8.192 tokens | IID 0,708 / Hard 0,557 | Apache 2.0 | Hugging Face, ~55,6 GB |
| Modelo baseline de la comparativa | no disponible | no disponible | IID 0,609 / Hard 0,473 | no disponible | no disponible |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No enviar directamente a clientes las frases escritas por el modelo: los resultados publicados asumen que solo se extraen intencion y slots y que la oracion se construye en codigo con los valores del perfil de la tienda.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: la metrica «Unsupported facts» es 0 en las pruebas del autor, pero solo cubre el conjunto de evaluacion del dominio; no hay datos para entradas fuera de dominio.
- Limitacion de idioma: solo coreano declarado; no hay evaluacion en castellano ni en otros idiomas.
- Limitacion de contexto: la evaluacion usa 8.192 tokens; no se documento comportamiento con contextos mas largos.
- Restriccion de licencia: el modelo se distribuye bajo Apache 2.0, pero el dataset de entrenamiento (AI Hub 102) no es redistribuible y este repositorio no contiene ni datos originales ni derivados.
- Dependencia de hardware: los kernels NVFP4 requieren la generacion Blackwell; en GPUs anteriores no hay resultados validados.
- Incertidumbre de medicion: el ruido de reconstruccion entre dos ejecuciones de cuantizacion con la misma receta no se ha medido, y las diferencias frente al BF16 incluyen el cambio de H200 a B200.
- Adopcion: 16 descargas y 0 likes en el momento de la consulta; el modelo lleva publicado desde el 28 de septiembre de 2026.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO-MerchantDesk-v0.1-NVFP4
- Modelo base (BF16): https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO-MerchantDesk-v0.1
- Model card en coreano: https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO-MerchantDesk-v0.1-NVFP4/blob/main/MODEL_CARD.ko.md
- AI Hub (dataset de origen): https://aihub.or.kr
