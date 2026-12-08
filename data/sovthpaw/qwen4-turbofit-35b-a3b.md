# sovthpaw/Qwen4-TurboFit-35B-A3B

## Resumen

Qwen4-TurboFit-35B-A3B es una distribucion empaquetada del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario sovthpaw bajo el paraguas del proyecto TurboFit. No se trata de un modelo entrenado desde cero, sino de un paquete de despliegue que incluye pesos cuantizados en GGUF, adaptadores LoRA, un motor de inferencia en Rust y un instalador de un solo comando. El objetivo declarado es que un usuario pueda descargar un unico repositorio y ejecutar el modelo en su maquina sin tener que ensamblar piezas por separado.

La arquitectura subyacente es un transformer hibrido tipo MoE con 40 capas, de las cuales 30 son Gated DeltaNet (atencion lineal con estado recurrente de tamano fijo) y 10 son atencion completa. El modelo base es de tipo MoE con 35B de parametros totales y 3B activos por token, aunque el dato de parametros en safetensors del repo (6.881.280) corresponde a los tensores del adaptador, no al modelo completo. El contexto minimo garantizado es de 65.536 tokens, escalando hasta 1.048.576 en configuraciones de 48 GB de VRAM.

La relevancia de esta ficha es doble: por un lado documenta una propuesta de empaquetado orientada a inferencia local en hardware modesto (desde tarjetas de 2-3 GB de VRAM o equipos solo con RAM); por otro, advierte de que el paquete no incluye el motor C para esta familia y de que ciertos artefactos solo funcionan en la via vLLM. Es un ejemplo de distribucion "todo en uno" con decisiones de ingenieria concretas y mediciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 40 capas (30 Gated DeltaNet + 10 atencion completa) |
| Parametros totales | 35B (modelo base); 6.881.280 en safetensors del repo (adaptador) |
| Parametros activos | 3B (topk=8 expertos por capa) |
| Longitud de contexto | 65.536 minimo garantizado; hasta 1.048.576 en 48 GB VRAM |
| Tipos de cuantizacion | IQ2_XXS (23,4 GB), IQ3_XXS (27,9 GB), UD-Q4_K_M (35,2 GB); int8 y nvfp4 en el banco de expertos del motor Rust |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos y adaptador harness), safetensors (adaptador loop) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina 30 capas de Gated DeltaNet (atencion lineal con estado recurrente de tamano fijo) con 10 capas de atencion completa. Esta mezcla reduce el coste de KV cache: solo 10 de las 40 capas almacenan KV, lo que se traduce en 25,28 KiB por token a q8. El modelo es de tipo Mixture of Experts con 35B de parametros totales y 3B activos por token, con topk=8 expertos activados por capa. Los expertos se almacenan fusionados como `mlp.experts.gate_up_proj` y `mlp.experts.down_proj`, y el conversor del motor Rust los reempaqueta en shards por experto.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens procesados ni las tecnicas de alineacion (RLHF, DPO) empleadas en el modelo base. El paquete TurboFit anade un adaptador LoRA de tipo peft con r=32 sobre q/k/v/o_proj (80 tensores = 10 capas de atencion completa x 4 proyecciones x a/b), derivado de `harness-hub/Qwen4-35B-A3B-hermes-adapted-xhigh-preview` y convertido a GGUF para su uso con `--lora` en llama.cpp. Tambien incluye un adaptador opcional de profundidad recurrente (`loop-adapter.safetensors`) que solo funciona en la via vLLM/strata, no en GGUF. La innovacion destacable es el motor Rust `engine/coli`, que permite streaming disco→RAM con conversion a contenedor por experto: 33 shards, 156,6 GB en int8, 735 s de conversion, con 35 tensores no clasificables (una tabla ngram de 10 millones de entradas) omitidos en lugar de abortar.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Soporte de tool calling y function calling a traves del adaptador Hermes incluido (`adapters/harness-lora.gguf`).
- Capacidad de agentes y razonamiento multi-paso mediante el adaptador harness y, opcionalmente, el adaptador de profundidad recurrente en la via vLLM.
- Capacidades multilingues: no disponible (la model card no detalla idiomas).
- Modo thinking: la model card no menciona etiquetas think de forma explicita para este paquete.
- Vision y audio: no disponible.
- Inferencia local en hardware muy limitado: desde tarjetas de 2-3 GB de VRAM o equipos solo con RAM (32 GB) gracias a las cuantizaciones IQ2_XXS e IQ3_XXS.
- Contexto largo: ventana minima de 65.536 tokens en todos los niveles, escalable a 262.144 en 24 GB y 1.048.576 en 48 GB.

## Casos de uso

- Asistente local en equipos sin GPU: con 32 GB de RAM y la cuantizacion IQ2_XXS, el modelo se sirve a 4,46 tok/s con 65.536 tokens de contexto, suficiente para tareas de resumen y Q&A sobre documentos en un portatil de gama media.
- Despliegue en tarjetas de 4 GB: el rung de 4 GB sirve 65.536 tokens a 18,36 tok/s con 3.659 MiB de VRAM, adecuado para chatbots de soporte con contexto medio en estaciones de trabajo de bajo coste.
- Generacion de codigo con tool calling: el adaptador Hermes permite integrar el modelo en pipelines de CI/CD o asistentes de IDE que necesiten invocar funciones externas, con la ventaja de ejecutarse en local sin enviar codigo a terceros.
- Procesamiento de documentos largos: la ventana de 262.144 tokens en 24 GB (102,33 tok/s) permite analizar contratos, informes o bases de codigo extensas en una sola pasada sin fragmentacion.
- Agentes multi-paso en vLLM: el adaptador loop-adapter.safetensors, aunque no funciona en GGUF, habilita razonamiento iterativo en despliegues vLLM para tareas de planificacion y resolucion de problemas encadenados.
- Prototipado e investigacion en hardware de consumo: con UD-Q4_K_M en 16 GB de VRAM (48,10 tok/s), sirve como banco de pruebas para evaluar el comportamiento de un MoE hibrido sin acceso a cluster.
- Servicio de inferencia en CPU con streaming: el motor Rust `engine/coli` permite servir el modelo desde disco en equipos sin GPU, con un banco de expertos de 15 GB a nvfp4 y solo topk=8 expertos tocados por token.

## Benchmarks y rendimiento

La model card publica mediciones de throughput y contexto por nivel de hardware, no benchmarks de calidad (MMLU, HumanEval, GSM8K). Se presentan los datos disponibles:

| Hardware | Contexto servido | Rendimiento medido |
|---|---|---|
| Tarjeta 4 GB | 65.536 | 18,36 tok/s a 3.659 MiB |
| Tarjeta 8 GB | 65.536 | 21,56 tok/s |
| Tarjeta 16 GB | 65.536 | 48,10 tok/s |
| Tarjeta 24 GB | 262.144 | 102,33 tok/s |
| 48 GB (2x24) | 1.048.576 | 104,58 tok/s decode, 278,67 prefill |
| Solo RAM, sin GPU (32 GB) | 65.536 | 4,46 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 2-3 GB con IQ2_XXS (23,4 GB en disco), 4-8 GB con IQ3_XXS (27,9 GB), 16 GB o mas con UD-Q4_K_M (35,2 GB).
- GPU recomendadas: tarjetas consumer de 4, 8, 16 y 24 GB; configuraciones multi-GPU de 2x24 GB para contexto de 1M tokens. No se especifican modelos concretos (RTX 4090, A100, H100) en la informacion disponible.
- Cabe en GPU consumer: si, desde una tarjeta de 4 GB con IQ3_XXS; en 16 GB con UD-Q4_K_M se obtienen 48,10 tok/s.
- Opciones de despliegue: llama.cpp con `--lora` para el adaptador Hermes; motor Rust `engine/coli` (x86_64 Linux) para la via disco→RAM sin GPU; vLLM para el adaptador de profundidad recurrente. El instalador `./install.sh` y el script `turbofit-up` automatizan la deteccion y configuracion.
- Latencia y throughput: ver tabla de benchmarks. El prefill en 48 GB alcanza 278,67 tok/s y el decode 104,58 tok/s; en solo RAM el decode cae a 4,46 tok/s.
- Limitacion de motor: el motor C `colibri` para esta familia no se incluye porque espera un tensor fusionado `attn_qkv.weight` y el checkpoint entrega `attn_qkv_a`/`attn_qkv_b` para las 30 capas Gated DeltaNet; el binario abortaria al arrancar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-TurboFit-35B-A3B | 35B totales / 3B activos | 65.536-1.048.576 | Apache 2.0 | GGUF, safetensors, motor Rust |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Pesos base en Hugging Face |
| Flash-Next | no disponible | no disponible | no disponible | Mencionado como alternativa en hardware superior |
| DeepSeek | no disponible | no disponible | no disponible | Mencionado como alternativa en hardware superior |

La model card cita Flash-Next y DeepSeek como modelos que desplazan a TurboFit solo en hardware capaz de servirlos, pero no aporta parametros, contexto ni licencia de esos modelos. No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un paquete reciente (creado el 2026-12-07) sin validacion comunitaria amplia.
- El motor C `colibri` no se incluye y fallaria al arrancar con este checkpoint por el esquema de tensores `attn_qkv_a`/`attn_qkv_b`; solo el motor Rust esta verificado.
- El adaptador de profundidad recurrente (`loop-adapter.safetensors`) no funciona en la via GGUF; requiere vLLM/strata.
- El dato de parametros en safetensors (6.881.280) corresponde a los tensores del adaptador, no al modelo completo; no debe interpretarse como el tamano real del modelo.
- La conversion a int8 del banco de expertos es la unica que emite `quantize()`; la cifra de 15 GB a nvfp4 requiere una fuente FP8/NVFP4, no una bandera.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni resultados de benchmarks de calidad del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el paquete incluye artefactos derivados de terceros (`harness-hub/Qwen4-35B-A3B-hermes-adapted-xhigh-preview`) cuyas condiciones no se detallan.
- El contexto de 1M tokens requiere 25,9 GiB de KV cache a q8 y 48 GB de VRAM; en configuraciones menores el contexto se reduce proporcionalmente.
- La ausencia de benchmarks de calidad impide evaluar la degradacion de las cuantizaciones IQ2_XXS e IQ3_XXS frente a UD-Q4_K_M.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sovthpaw/Qwen4-TurboFit-35B-A3B
- Proyecto TurboFit en GitHub: https://github.com/SouthpawIN/turbofit
- Script de instalacion remota: https://raw.githubusercontent.com/SouthpawIN/turbofit/main/scripts/turbofit-up
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador Hermes de origen: `harness-hub/Qwen4-35B-A3B-hermes-adapted-xhigh-preview` (referenciado en la model card, sin URL directa disponible)
