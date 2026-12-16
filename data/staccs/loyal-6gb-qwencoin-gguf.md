# staccs/Loyal-6GB-Qwencoin-GGUF

## Resumen

`staccs/Loyal-6GB-Qwencoin-GGUF` es un repositorio de cuantizacion en formato GGUF del modelo `LoyalAI/loyal-6gb`, un modelo ternario de 27B de parametros construido sobre `Qwen/Qwen3.8-27B`. Lo publica el usuario `staccs` bajo licencia Apache 2.0 y esta pensado para ejecutarse con llama.cpp en equipos de consumo, ya que el archivo principal ocupa 5,74 GiB gracias a la cuantizacion ternaria del decodificador (TQ1_0) combinada con cabeza Q3_K y embeddings Q2_K.

El repositorio no es una simple conversion: anade un "companion stack" Qwencoin formado por sidecars en safetensors (circuitos SHA-256, matrices QWork/1 INT16 y warrants Leanify/1), plantillas de chat, runtimes auxiliares y un GGUF con circuitos inyectados en el directorio de tensores. El propio autor declara que el "bake" esta abierto: los circuitos no estan probados en los pesos que se ejecutan y llama.cpp estandar no lee esas tensores inyectadas.

Su relevancia es acotada pero tecnica: muestra una via poco comun de cuantizacion ternaria agresiva para llevar un modelo de 27B a menos de 6 GiB, junto con un experimento de inyeccion de tensores auxiliares en GGUF. No es un modelo nuevo ni un fine-tuning, sino un artefacto de distribucion y empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen (metadato GGUF: `qwen35`), decodificador ternario |
| Parametros totales | 26.895.998.464 (aprox. 26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Decodificador ternario TQ1_0 + cabeza Q3_K + embeddings Q2_K |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); sidecars en safetensors |

## Arquitectura y entrenamiento

El modelo base es `LoyalAI/loyal-6gb`, construido sobre `Qwen/Qwen3.8-27B`, con arquitectura transformer de tipo Qwen (etiqueta `qwen35` en los metadatos GGUF) y 26.895.998.464 parametros. La variante distribuida aqui aplica una cuantizacion ternaria al decodificador (tipo de tensor TQ1_0), manteniendo la cabeza de salida en Q3_K y los embeddings en Q2_K, lo que reduce el archivo a 5,74 GiB (6.163.839.520 bytes) frente a los ~27B de parametros del modelo original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. El autor indica que el modelo no esta abliterado. La innovacion tecnica del repositorio no esta en el entrenamiento sino en el empaquetado: un GGUF con circuitos inyectados (`qwencoin/loyal-6gb-qwencoin-circuits.gguf`, 6.693.326.208 bytes, 1087 tensores: 851 base + 164 `sha256.*` + 72 `qwork.v1.*`, 73 entradas KV, alineacion 32) y sidecars externos que no se cargan en la inferencia estandar. Para ejecutar el GGUF base se requiere llama.cpp en el commit `1f1e6cb26a478c772d8d1c1d456f62ecd1a3be6c` mas un parche (`runtime/llama-cpp-explicit-post.patch`) para pesos ternarios de base rotada; no hay loader estandar de safetensors/transformers.

## Capacidades

- Generacion de texto conversacional en ingles (`pipeline_tag: text-generation`).
- Razonamiento y codigo heredados del modelo base Qwen3.8-27B, aunque no se documentan evaluaciones especificas tras la cuantizacion ternaria.
- Soporte de plantilla de chat Qwen3.8 con herramientas: el repositorio incluye `chat_template.jinja` como sidecar (el GGUF conserva su plantilla embebida y puede forzarse la del sidecar con `--chat-template-file`).
- Tool calling a traves de la plantilla de chat y catalogos de herramientas incluidos en el stack companion.
- Contexto largo de hasta 262.144 tokens.
- Capacidades multilingues: solo ingles declarado.
- Modo "circuits": tensores SHA-256 y QWork/1 inyectados en el GGUF, pero no ejecutados por el forward pass estandar de llama.cpp (estado "pending bake").

## Casos de uso

- Inferencia local en GPU de consumo: el archivo ternario de 5,74 GiB cabe en GPUs de 8-12 GB VRAM, permitiendo ejecutar un modelo de ~27B en equipos domesticos con llama.cpp y el parche de pesos ternarios.
- Asistentes conversacionales en ingles con contexto largo: los 262.144 tokens de ventana permiten mantener conversaciones multi-turno o procesar documentos extensos sin truncado agresivo.
- Despliegue en hardware con memoria unificada: el autor valida explicitamente 24 GB, 36 GB y 128 GB Strix Halo, lo que lo hace apto para mini-PCs y estaciones con APU AMD.
- Integracion en pipelines de generacion de texto con plantilla de herramientas: el `chat_template.jinja` sidecar y los catalogos de herramientas permiten montar un servidor `llama-server` compatible con endpoints de chat.
- Experimentacion con cuantizacion ternaria: util para investigadores que quieran medir la degradacion de calidad de TQ1_0 frente a Q4_K/Q8_0 en un modelo de 27B.
- Auditoria de inyeccion de tensores GGUF: el GGUF con circuitos (`qwencoin/loyal-6gb-qwencoin-circuits.gguf`) y los recibos `inspect-gguf` sirven como caso de estudio de extension del directorio de tensores sin alterar la seccion de datos base.
- Evaluacion de sidecars de verificacion: los circuitos SHA-256 y las matrices QWork/1 pueden usarse en pruebas de verificación de integridad de pesos, aunque no se ejecuten en el forward pass.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,74 GiB de pesos en el GGUF ternario; con overhead de contexto y KV cache, el autor confirma que cabe en 24 GB, 36 GB y 128 GB (Strix Halo).
- GPU recomendadas: no se especifican modelos concretos; el autor valida configuraciones de 24 GB, 36 GB y 128 GB de memoria unificada. Por tamano, cabria en RTX 3090/4090 (24 GB), A6000 (48 GB), A100/H100 (80 GB) y APUs Strix Halo.
- Cabe en GPU de consumo: si, en cualquier GPU con >= 8 GB VRAM para el archivo base, aunque el contexto de 262.144 tokens exige mas memoria para la KV cache.
- Opciones de despliegue: llama.cpp en el commit `1f1e6cb26a478c772d8d1c1d456f62ecd1a3be6c` con `runtime/llama-cpp-explicit-post.patch`; `llama-server` con `--chat-template-file chat_template.jinja` para usar la plantilla sidecar. Loaders TensorFold para ROCm, MLX y MPS estan en PRs abiertos (#4, #5, #6) y aun no han generado tokens.
- Latencia y throughput: no disponible.
- Espacio en disco: 15,9 GB de repo total; el GGUF ternario ocupa 5,74 GiB, el GGUF con circuitos 6,23 GiB y los sidecars anaden 2,83 GiB que llama.cpp nunca carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `staccs/Loyal-6GB-Qwencoin-GGUF` | 26,9B | 262.144 | GGUF ternario (TQ1_0) | Apache 2.0 | Requiere llama.cpp parcheado; solo ingles |
| `LoyalAI/loyal-6gb` (base) | 26,9B | 262.144 | safetensors/GGUF | no disponible en la informacion | Modelo original del que deriva esta cuantizacion |
| `Qwen/Qwen3.8-27B` | ~27B | no disponible en la informacion | safetensors | no disponible en la informacion | Modelo base de la familia Qwen3.8 |
| `staccs/Qwen3.8-27B-Qwencoin` | ~27B | no disponible en la informacion | safetensors + sidecars | no disponible en la informacion | Origen byte a byte del stack companion |

La comparativa se limita a los modelos citados en la model card; no hay datos de benchmarks ni de otros modelos ternarios comparables en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- La cuantizacion ternaria del decodificador (TQ1_0) implica una perdida de calidad no cuantificada: no se publican benchmarks que comparen contra el modelo base en FP16/BF16.
- Requiere una version concreta de llama.cpp y un parche no estandar; no funciona con loaders safetensors/transformers habituales ni con llama.cpp sin parchear.
- El "bake" esta abierto: el autor indica que el circuito no esta probado en los pesos que se ejecutan y que ningun forward pass de llama.cpp lee las tensores de circuito inyectadas.
- Los sidecars Qwencoin y Leanify/1 (2,83 GiB) no participan en la inferencia; su presencia no aporta capacidades al modelo.
- Los loaders TensorFold para ROCm, MLX y MPS estan en PRs abiertos y aun no han generado tokens desde ningun checkpoint.
- Riesgo de alucinacion: no evaluado en la informacion disponible; aplica el riesgo habitual de modelos conversacionales sin datos de calibracion.
- Sesgos: no documentados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base (`Qwen/Qwen3.8-27B`) puede tener condiciones propias no detalladas aqui; conviene verificar la licencia upstream antes de produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni soporte.
- El nombre del repositorio incluye "Qwencoin", pero el autor aclara explicitamente que el artefacto "no es Qwencoin ni Leanify" mientras el gate siga abierto.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Loyal-6GB-Qwencoin-GGUF
- Modelo base: https://huggingface.co/LoyalAI/loyal-6gb
- Modelo Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Origen del stack companion: https://huggingface.co/staccs/Qwen3.8-27B-Qwencoin
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
