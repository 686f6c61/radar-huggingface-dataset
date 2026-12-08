# Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-1.7B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Qwen3-1.7B de Alibaba Qwen, publicada por Xylolabs y optimizada para su ejecucion en aceleradores Tenstorrent Tensix mediante el stack tt-metal y la libreria ttnn. El modelo conserva la arquitectura transformer densa del original, pero sustituye parte de sus pesos por formatos de coma flotante por bloques (block floating point) bfloat4_b y bfloat8_b, que son los formatos nativos que el hardware Tensix procesa de forma eficiente en sus unidades de computo tensorial.

La relevancia de esta ficha radica en que no se trata de una cuantizacion generica para GPU, sino de un artefacto especifico de plataforma: los pesos se empaquetan para que ttnn los cargue directamente en DRAM del dispositivo Tensix con layout TILE_LAYOUT. Esto permite desplegar un modelo de 1.700 millones de parametros en hardware de inferencia de bajo consumo sin recurrir a GPUs dedicadas, algo interesante para entornos de borde, servidores de bajo TDP y prototipos sobre tarjetas Tenstorrent.

El repositorio incluye dos variantes, BFP4 y BFP8, con tamanos empaquetados de 1,768 GB y 2,120 GB respectivamente, y ofrece scripts de empaquetado y verificacion. La licencia es Apache 2.0, heredada del modelo base, lo que facilita su uso comercial. El modelo conserva las capacidades del Qwen3 original: modo thinking, soporte multilingue amplio y generacion de texto y codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado en formatos block floating point para Tensix |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del Qwen3-1.7B base) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en MLP gate/up, bfloat8_b en atencion y MLP down, resto bf16); BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | en, ko (segun metadatos del repo); el modelo base Qwen3 soporta mas de 100 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con empaquetado adicional para ttnn (TILE_LAYOUT, bfloat4_b/bfloat8_b) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B: un transformer denso con atencion multi-cabeza, normalizacion RMSNorm y las innovaciones propias de la familia Qwen3, como el cambio seamless entre modo thinking y modo no-thinking dentro del mismo modelo. No se trata de un modelo MoE ni de una arquitectura hibrida SSM. El entrenamiento original corre a cargo de Alibaba Qwen; esta publicacion no reentrena el modelo, sino que aplica una cuantizacion post-entrenamiento con un procedimiento de tipo GPTQ adaptado a formatos block floating point (el repositorio de codigo se llama tensix-bfp-gptq).

La innovacion tecnica de esta ficha es el esquema de cuantizacion por bloques. En la variante BFP4, las capas gate y up del MLP usan bfloat4_b (4 bits por bloque con exponente compartido), mientras que la atencion y la capa down del MLP usan bfloat8_b, y el resto de pesos permanece en bf16. La variante BFP8 aplica bfloat8_b a toda la atencion y el MLP. El autor reporta una divergencia KL media respecto a BF16 de 0,04263 para BFP4 y 0,0016 para BFP8, medida sobre 16.240 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). El repo incluye scripts pack_tensix.py y verify_grid.py para empaquetar matrices y verificar la ida y vuelta de valores contra el tensor original.

## Capacidades

- Generacion de texto en modo conversacional y en modo thinking, con bloque de razonamiento previo a la respuesta por defecto, igual que el modelo base.
- Razonamiento logico, matematicas y generacion de codigo, heredados de Qwen3.
- Soporte de tool calling y function calling, segun las capacidades declaradas del modelo base Qwen3.
- Capacidades de agente y razonamiento multi-paso, en linea con la familia Qwen3.
- Multilingue: los metadatos del repo declaran ingles y coreano; el modelo base soporta mas de 100 idiomas y dialectos.
- Ejecucion nativa en hardware Tenstorrent Tensix mediante ttnn, con carga directa de pesos en DRAM del dispositivo.
- No se declaran capacidades de vision ni audio en esta publicacion.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: el caso principal. Se descargan los pesos empaquetados y se cargan en el dispositivo Tensix con ttnn.as_tensor usando bfloat4_b o bfloat8_b, aprovechando el formato nativo del hardware sin conversion en tiempo de ejecucion.
- Servidores de bajo consumo o edge: al ocupar 1,768 GB en BFP4, el modelo cabe en la memoria de tarjetas Tensix de gama baja y permite desplegar un LLM de 1.700 millones de parametros con un presupuesto de memoria reducido.
- Prototipado de pipelines de cuantizacion: los scripts pack_tensix.py y verify_grid.py sirven para validar el empaquetado de matrices y comprobar la fidelidad numerica antes de llevar un modelo a produccion en Tensix.
- Asistente conversacional multilingue: con soporte de ingles y coreano declarado y herencia multilingue del base, encaja en chatbots de atencion al cliente para esos mercados, aunque conviene validar el idioma concreto en produccion.
- Generacion de codigo asistida: el modelo base Qwen3 rinde bien en tareas de programacion; esta variante permite ejecutar esa carga en hardware Tensix cuando el objetivo es eficiencia energetica.
- Evaluacion comparativa de formatos: al ofrecer BFP4 y BFP8 en el mismo repo con metricas KL publicadas, permite medir el compromiso entre tamano, fidelidad y latencia en un despliegue Tensix concreto.
- Educacion e investigacion: util para estudiar el impacto de la cuantizacion block floating point en la calidad de un modelo pequeno, con una referencia KL concreta frente a BF16.

## Benchmarks y rendimiento

El autor publica metricas de divergencia KL respecto a BF16, no benchmarks de tareas estandar:

| Variante | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| BFP4 | bfloat4_b en MLP gate/up, bfloat8_b en atencion y MLP down, resto bf16 | 1,768 | 0,04263 |
| BFP8 | bfloat8_b en atencion y MLP, resto bf16 | 2,120 | 0,0016 |

La KL de BFP4 se mide sobre 16.240 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible; para esos datos habria que consultar la model card del Qwen3-1.7B base.

## Requisitos de hardware

- VRAM o memoria de dispositivo estimada: aproximadamente 1,8 GB para BFP4 y 2,1 GB para BFP8 en pesos empaquetados, mas el espacio de activaciones y cache KV segun la longitud de contexto.
- GPU dedicadas: el artefacto esta pensado para aceleradores Tenstorrent Tensix, no para GPU convencionales. La carga en transformers con dtype bfloat16 y device_map auto es posible, pero no aprovecha el formato block floating point.
- Consumer GPU: al ser un modelo de 1,7B, en bf16 cabria en GPUs consumer con 6-8 GB de VRAM; en BFP4 el peso baja a unos 1,8 GB, por lo que cabria en tarjetas de 4 GB o incluso integradas, aunque sin aceleracion nativa del formato.
- Despliegue: ttnn y tt-metal para Tensix; transformers para carga en bf16; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma objetivo |
|---|---|---|---|---|---|
| Qwen3-1.7B-Tenstorrent-Tensix-BFP4 (este) | 2.031.739.904 | no disponible | BFP4 / BFP8 | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible en la informacion | bf16 | Apache 2.0 | GPU / CPU genericas |
| Otras cuantizaciones de Qwen3-1.7B (GPTQ, AWQ, GGUF) | 1,7B | no disponible | 4-8 bits enteros | Apache 2.0 | GPU y CPU |

La diferencia clave frente al base y frente a cuantizaciones enteras convencionales es el formato block floating point y el empaquetado para ttnn, que no son portables a otros stacks sin conversion. No se dispone de datos de rendimiento comparativo en tareas estandar en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,04263 frente a BF16, notablemente superior a la de BFP8 (0,0016); puede degradar tareas sensibles a precision, como matematicas o generacion de codigo larga.
- El artefacto esta acoplado al ecosistema Tenstorrent (tt-metal, ttnn); fuera de ese hardware pierde su ventaja principal y requiere conversion o carga en bf16.
- Riesgo de alucinacion inherente a un modelo de 1,7B, mayor que en modelos de mayor tamano de la misma familia.
- Idiomas declarados en el repo limitados a ingles y coreano; la cobertura multilingue del base no esta garantizada tras la cuantizacion y conviene validarla.
- La longitud de contexto no se especifica en esta publicacion; debe tomarse de la model card del Qwen3-1.7B base y verificarse en el despliegue Tensix.
- Licencia Apache 2.0 permite uso comercial, pero los cambios deben documentarse segun el NOTICE del repo; conviene revisar las condiciones de los scripts incluidos.
- No hay benchmarks de tareas publicados para esta variante, por lo que la evaluacion de calidad en produccion corre por cuenta del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix-BFP4
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Paper de Qwen3 (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
- Chat de Qwen: https://chat.qwen.ai/
- Benchmarks del autor: BENCHMARKS.md dentro del repositorio de Hugging Face
