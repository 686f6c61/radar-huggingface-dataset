# Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-4bpw es una cuantizacion de 4 bits por peso (4bpw) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por Xylolabs. El modelo base es un transformer MoE (mixture of experts) disperso con aproximadamente 31.000 millones de parametros totales, disenado por Qwen para inferencia eficiente y aplicaciones agenticas de largo horizonte. Esta version cuantizada emplea la tecnica propietaria Sushi STQ (una variante de cuantizacion post-entrenamiento con LDLQ Full-Hessian por experto) y esta pensada especificamente para ejecutarse en Apple Silicon con memoria unificada de 32 GB o mas.

El problema que resuelve esta ficha es el de permitir ejecutar localmente un modelo de ~31B parametros con torre de vision y capacidad de razonamiento multimodal en hardware de consumo Apple, manteniendo una fidelidad alta respecto al modelo BF16 original (KL estandar de 0,0266 y 93,76 % de acuerdo top-1 en el prompt de referencia). El repositorio incluye el backbone completo, la torre de vision, un drafter MTP para decodificacion especulativa y una tabla n-gram por capa en BF16 sin perdida.

La relevancia actual radica en que el ecosistema Qwen4 apuesta por arquitecturas hibridas de atencion lineal y dispersa con ventana de contexto nativa de 1.000.000 de tokens, y esta cuantizacion demuestra que es posible llevar ese modelo a un portatil Apple sin renunciar a la multimodalidad ni al razonamiento multi-paso. La licencia Apache 2.0 facilita su uso comercial, aunque la herramienta de inferencia requerida (sushi) limita de momento el despliegue a macOS sobre Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal y dispersa (Qwen4) |
| Parametros totales | 30.937.951.635 (~31B) |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | 1.000.000 de tokens (nativo, modelo base) |
| Tipos de cuantizacion | 4bpw STQ (PAIR1 K=4.0 para expertos enrutados, SPEC1 K=6.0 para densas, 8-bit group_size=64 para embeddings/LM head/router) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con shards por capa y tabla n-gram BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE dispersa construida sobre una hibrida de atencion lineal y atencion dispersa, lo que reduce drasticamente la huella de cache KV en secuencias largas y permite una ventana de contexto nativa de 1.000.000 de tokens. Incorpora ademas embeddings n-gram, un drafter MTP (multi-token prediction) para decodificacion especulativa y una torre de vision para entrada image-text-to-text. Los detalles exactos del dataset de entrenamiento, numero de tokens y proceso de alineacion (RLHF/DPO) no estan disponibles en la informacion proporcionada.

Esta version cuantizada aplica tecnicas de compresion por clase de tensor: los expertos enrutados usan PAIR1 con K=4.0 y ventana 16; las proyecciones densas (atencion, DeltaNet, expertos compartidos, PLE) usan SPEC1 con K=6.0; los embeddings, LM head, router y proyecciones pequenas se mantienen en 8 bits con group_size=64 mediante Block-OBS Full-Hessian; y las normas, conv1d, torre de vision y tabla n-gram se conservan en BF16/FP32. El proceso incluye refit ponderado por Hessiana (svh) y alineacion de escala KL de extremo a extremo, con una divergencia KL media de 0,0443 y un acuerdo top-1 del 93,76 % en el prompt estandar-4.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con soporte de modo thinking (etiquetas think) heredado del modelo base.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text), gracias a la torre de vision incluida en el repo.
- Generacion de codigo y matematicas, coherente con el perfil de los modelos Qwen4.
- Tool calling y function calling, segun las capacidades del modelo base.
- Razonamiento agentico de largo horizonte, favorecido por la ventana de 1M tokens.
- Decodificacion especulativa mediante el drafter MTP incluido.
- Capacidades multilingues: no disponible el detalle de idiomas soportados.
- Tabla n-gram por capa en BF16 sin perdida para mejorar la fidelidad de la cuantizacion.

## Casos de uso

- Asistente local en Mac: ejecutar el modelo en un Mac con 32 GB o mas de memoria unificada mediante `sushi serve`, permitiendo conversaciones multimodales sin conexion a la nube ni coste por token.
- Analisis de documentos largos: aprovechar la ventana de 1M tokens para resumir contratos, informes o bases de codigo completas en una sola pasada, con la ventaja de la atencion lineal para reducir el coste de cache.
- Agente de codigo en local: usar tool calling y razonamiento multi-paso para tareas de refactorizacion, generacion de tests o revision de PRs integradas en un flujo de trabajo de escritorio.
- Procesamiento de imagenes y texto: extraer informacion de capturas, diagramas o documentos escaneados combinando la torre de vision con el backbone de lenguaje.
- Prototipado de investigacion en IA: experimentar con un modelo de ~31B en hardware de consumo para validar pipelines de agentes o evaluaciones multimodales antes de escalar a GPU.
- Educacion y demostraciones: desplegar un asistente docente o demo interactiva en un portatil Apple sin depender de infraestructura externa.
- Desarrollo de asistentes privados: al ejecutarse en local, facilita el cumplimiento de requisitos de privacidad en sectores regulados.

## Benchmarks y rendimiento

Los datos disponibles son de fidelidad de cuantizacion frente al modelo BF16 original, no de benchmarks de tarea (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de tarea en la informacion disponible.

| Metrica | 4bpw | 3bpw | 2.25bpw |
|---|---:|---:|---:|
| Pesos en GPU | 18,671 GiB | 14,919 GiB | 12,106 GiB |
| Shards enrutados | 16,263 GB | 12,235 GB | 9,215 GB |
| KL media | 0,044292 | 0,072025 | 0,130726 |
| WikiText-2 KL / top-1 | 0,053673 / 90,27 % | 0,089854 / 87,72 % | 0,161252 / 83,91 % |
| Chat KL / top-1 | 0,025427 / 92,50 % | 0,042563 / 90,48 % | 0,084552 / 87,54 % |
| Held-out KL / top-1 | 0,053775 / 88,80 % | 0,083656 / 86,00 % | 0,146374 / 80,66 % |

## Requisitos de hardware

- Memoria unificada: 32 GB o mas en Apple Silicon (18,671 GiB de pesos en GPU residentes y 40,6 GiB de tabla n-gram transmitida por streaming).
- Tamano total del repositorio: 61,0 GB (56,82 GiB en descarga completa).
- GPU: no aplica a GPU dedicadas en esta version; el runtime `sushi` esta disenado para Apple Silicon macOS. Para GPU NVIDIA habria que usar el modelo base Qwen4-35B-A3B con vLLM, SGLang o TokenSpeed.
- Cabe en consumer GPU: no en el sentido tradicional; esta pensado para Mac con memoria unificada de 32 GB o superior.
- Opciones de despliegue: `sushi serve` (beamivalice/sushi) en macOS Apple Silicon. El modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sushi-STQ-4bpw | ~31B (3B activos) | 1M | 4bpw STQ | Apache 2.0 | HF, runtime sushi |
| Qwen4-35B-A3B-Sushi-STQ-3bpw | ~31B (3B activos) | 1M | 3bpw STQ | Apache 2.0 | HF, runtime sushi |
| Qwen4-35B-A3B-Sushi-STQ-2.25bpw | ~31B (3B activos) | 1M | 2,25bpw STQ | Apache 2.0 | HF, runtime sushi |
| Qwen4-35B-A3B (base) | ~31B (3B activos) | 1M | BF16 | Apache 2.0 | HF, vLLM, SGLang |

La comparativa directa con modelos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad respecto al BF16: KL media de 0,0443 y acuerdo top-1 del 93,76 % en el prompt de referencia, con degradacion mayor en texto held-out (88,80 % top-1).
- El runtime `sushi` solo esta disponible para Apple Silicon macOS, lo que limita el despliegue en servidores Linux o GPUs NVIDIA.
- La tabla n-gram de 40,6 GiB se transmite por streaming, lo que puede afectar la latencia en discos lentos o con poca memoria disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de sesgo en la informacion disponible.
- Idiomas soportados no especificados; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- Aunque la licencia es Apache 2.0, la herramienta de inferencia (`sushi`) puede tener sus propias condiciones que conviene revisar.
- El modelo base esta orientado a inferencia eficiente y agentes; sus capacidades exactas de tool calling y vision deben validarse empiricamente en el caso de uso concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion 3bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Cuantizacion 2.25bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw
- Runtime sushi: https://github.com/beamivalice/sushi (referenciado como `beamivalice/sushi`)
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
