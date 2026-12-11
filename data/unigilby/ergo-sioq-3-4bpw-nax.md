# unigilby/Ergo-SiOQ-3.4bpw-nax

## Resumen

Ergo-SiOQ-3.4bpw-nax es una cuantizacion del modelo Amazon-FMR/Ergo, un transformer de tipo mixture-of-experts (MoE) con 1,1056 billones de parametros totales desarrollado por Amazon FMR. El autor de esta ficha, unigilby, lo publica en formato SiOQ (Silicon-Optimized Quantization), un contenedor de pesos de precision mixta disenado especificamente para maximizar el ancho de banda de memoria en Apple Silicon. El modelo resuelve el problema de servir un MoE de mas de un billon de parametros en hardware de consumo profesional de Apple, algo inviable con pesos en BF16.

La relevancia de esta release es doble. Por un lado, demuestra que un MoE de 1,1 T de parametros puede comprimirse a 3,43 bits por peso (441,69 GiB) manteniendo una fidelidad numerica alta: divergencia KL de 0,034176 y 95,26 % de acuerdo en top-1 frente al modelo BF16 de referencia. Por otro, introduce una pila de ejecucion (TensorFold con el motor mlx_tf) que aprovecha Metal 4.1 NAX, reparte carga entre ANE y GPU y usa decodificacion especulativa con el drafter upstream Ergo-dspark.

El modelo esta pensado para Apple M5 Ultra con 512 GB de memoria unificada, con un contexto maximo configurado de 65.536 tokens. No es una release portable: depende de un formato propietario, de un runtime concreto y de un hardware especifico, lo que limita su uso a entornos macOS con ese chip.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con 63 capas y 256 expertos por capa; pesos en formato SiOQ de precision mixta |
| Parametros totales | 1,1056 T (1.1056 billones) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configurado con `--max-context 65536`) |
| Tipos de cuantizacion | SiOQ a 3,43 bpw efectivos: denso/atencion/embed/lm_head en `SIOQ0001` v0.8.0; `down_proj` enrutado en `SIOQ7DN1` con `Q4_aff_g128`/`Q3_aff_g128`; `up_proj` enrutado en `TFP6` (trellis INT8 nativo, 2,5-4,0 bpw); KV cache en int8 (`--ergo-kv i8`) |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license (license: other) |
| Formato de pesos | SiOQ: 127 shards alineados a 16 KiB, 0 ficheros `.safetensors`; `non_moe.sioq` (47,505 GiB), 63 x `moe_L01..L63_dn.sioq7` (217,353 GiB), 63 x `moe_L01..L63_up.tffp6` (176,834 GiB) |

## Arquitectura y entrenamiento

El modelo base Amazon-FMR/Ergo es un transformer MoE con 63 capas y 256 expertos por capa. La release SiOQ no reentrena el modelo: aplica una receta de cuantizacion de precision mixta sobre los pesos BF16 originales (revision `6c3135eb42c8ef2ae46eb693e1a503f57432ff26`). Los tensores densos, de atencion, embeddings y `lm_head` se empaquetan en `SIOQ0001` v0.8.0 con layout ABI `APPLE_NAX` y se sirven con cuantizacion densa q6. Las proyecciones `down_proj` enrutadas de los expertos usan `SIOQ7DN1` con cuantizacion afina por grupo (`Q4_aff_g128`/`Q3_aff_g128`) y transformada FWHT-128 en la salida, con distribucion neuron-major. Las `up_proj` enrutadas usan `TFP6`, un esquema trellis INT8 nativo con cero tablas de busqueda (pure-ALU) entre 2,5 y 4,0 bpw.

La innovacion tecnica principal esta en el runtime TensorFold (motor `mlx_tf`): prefill directo a registros NAX, reparto hibrido ANE/GPU con chunk de 4096, correccion del EOS `<ctrl100>` para evitar fugas de tokens de control, borrador especulativo `SamLookup` basado en automata de sufijos y cache de prefijo asincrono en NVMe con formato `.sioq-kv`. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y finalizacion de codigo, con rendimiento medido en cargas de trabajo de codigo y chat.
- Razonamiento de multiples pasos y resolucion de problemas matematicos: la suite de calidad reporta 93/100 en gsm8k.
- Conocimiento general y respuesta a preguntas tipo MMLU: 84/100 en la suite interna.
- Seguimiento de instrucciones: 20/20 en el conjunto de instrucciones de la suite de calidad.
- Manejo de contexto largo: 8/8 en el conjunto de contexto largo, con pruebas needle superadas a 31,3K, 58,7K y 61K tokens.
- Salida JSON estructurada validada dentro de la suite de calidad (carga `json` con PASS_0B).
- Decodificacion especulativa con el drafter Ergo-dspark, con paridad greedy de 0 bytes frente a la generacion sin borrador.
- Filtrado limpio de tokens de control: 0 fugas de `<ctrl100>` y `<ctrl2>` en las pruebas reportadas.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling, function calling y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat y codigo en estacion de trabajo Apple: el modelo se sirve con TensorFold en un M5 Ultra y ofrece 28-31 tok/s en decodificacion a temperatura 1,0, suficiente para asistentes interactivos de un solo usuario con contexto de hasta 65.536 tokens.
- Generacion de codigo asistida en local: con 31,41 tok/s en cargas de codigo y soporte de salida JSON validada, puede integrarse en editores o pipelines internos que requieran privacidad total de los datos sin salir del equipo.
- Razonamiento matematico y analisis de documentos largos: los 93/100 en gsm8k y las pruebas needle a 61K tokens lo hacen util para resumir contratos, informes o articulos extensos que no caben en modelos de contexto corto.
- Evaluacion de calidad de cuantizaciones: la release incluye digest de la suite de calidad, divergencia KL y acuerdos top-1/top-5, lo que permite usarla como referencia reproducible para comparar recetas de cuantizacion sobre el mismo modelo base.
- Despliegue con cache de prefijo en NVMe: el formato `.sioq-kv` permite recargar prefijos de 4K en 3,42-4,84 ms, adecuado para aplicaciones con prompts de sistema largos y reutilizados entre peticiones.
- Procesamiento por lotes concurrente moderado: con `c=4` y decodificacion especulativa se alcanzan 72,46 tok/s agregados, util para tareas de generacion por lotes en un solo equipo.
- Investigacion sobre formatos de pesos y kernels: el codigo de TensorFold y la especificacion SiOQ sirven como base para estudiar empaquetado zero-copy, alineacion a 16 KiB y kernels Metal NAX.

## Benchmarks y rendimiento

Medidos en Apple M5 Ultra (512 GB, Metal 4.1 NAX) con `--ergo-dense q6 --ergo-kv i8 --max-context 65536`, ANE activado y drafter Ergo-dspark a confianza 0,4:

| Metrica | Resultado | Notas |
|---|---:|---|
| Decodificacion T=1.0, c=1 (codigo / chat) | 31,41 / 28,28 tok/s | 3 semillas, top_p=0,99, 0 fugas de `<ctrl100>` |
| Decodificacion greedy T=0, c=1 con DSpark | 46,67 tok/s | Media de 4 cargas, 4/4 PASS_0B |
| Decodificacion greedy T=0, c=1 sin drafter | 23,32 tok/s | Referencia |
| Concurrente c=4 con drafter / sin drafter | 72,46 / 22,03 tok/s | +21,7 % de speedup, 4/4 PASS_0B |
| Prefill en frio pp2K / pp4K | 532,6 / 594,1 tok/s | +11,6 % / +22,0 % con prefill NAX y reparto ANE/GPU |
| Recarga de prefijo NVMe `.sioq-kv` 4K | 3,42-4,84 ms | Snapshot de 24,0 MiB |
| Suite de calidad de 228 items | 205/228 (89,9 %) | T=0, 591,4 s |
| gsm8k / mmlu / instrucciones / contexto largo | 93/100 / 84/100 / 20/20 / 8/8 | — |
| Divergencia KL / acuerdo top-1 | 0,034176 / 95,26 % | Frente a BF16 gold en 65.472 tokens; top-5 99,86 % |

## Requisitos de hardware

- VRAM/memoria unificada: 441,69 GiB de pesos, mas overhead de KV cache y runtime; el objetivo declarado es un equipo con 512 GB de memoria unificada.
- GPU recomendada: Apple M5 Ultra con Metal 4.1 NAX. No hay soporte documentado para otras GPU.
- GPU de consumo: no cabe en ninguna GPU de consumo discreta por tamano; en Apple Silicon requiere el chip M5 Ultra de 512 GB.
- Despliegue: exclusivamente mediante TensorFold (`engines/mlx_tf`, rama `sioq`), compilado con Zig 0.17.0. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Drafter: requiere descargar Amazon-FMR/Ergo-dspark (6,032 GiB) por separado desde el repositorio upstream.
- Latencia y throughput: 28-31 tok/s en decodificacion interactiva, 46,67 tok/s en greedy con drafter, 72,46 tok/s agregados con c=4, y 532-594 tok/s de prefill en frio.
- Almacenamiento: el repositorio ocupa 474,3 GB; conviene disco NVMe rapido por la cache de prefijo asincrona.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La comparativa se limita a aspectos estructurales frente al modelo base sin cuantizar:

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Ergo-SiOQ-3.4bpw-nax | 1,1056 T (MoE) | 65.536 | SiOQ (3,43 bpw) | amazon-ergo-open-weight-license | Apple M5 Ultra 512 GB |
| Amazon-FMR/Ergo (BF16) | 1,1056 T (MoE) | no disponible | safetensors | amazon-ergo-open-weight-license | no disponible |
| Amazon-FMR/Ergo-dspark | 6,032 GiB (drafter) | no disponible | no disponible | Amazon Ergo Open-Weights License | complementario |

## Limitaciones y advertencias

- Dependencia total de hardware: solo funciona en Apple M5 Ultra con Metal 4.1 NAX; no hay ruta de ejecucion en GPU NVIDIA, AMD ni en CPU.
- Dependencia de software: requiere compilar TensorFold desde la rama `sioq` con Zig 0.17.0; no es compatible con ecosistemas estandar como transformers, vLLM o llama.cpp.
- Formato propietario: los pesos no estan en safetensors ni GGUF, lo que dificulta la portabilidad y la integracion con herramientas existentes.
- Licencia restrictiva: la amazon-ergo-open-weight-license no es una licencia open source aprobada por OSI; hay que revisar `LICENSE.md` antes de cualquier uso comercial.
- Calidad no perfecta: la suite interna de 228 items da 205 aciertos (89,9 %), con 35 fallos potenciales en escenarios no cubiertos por gsm8k, mmlu, instrucciones y contexto largo.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de sesgos en la informacion disponible.
- Idiomas: no se especifican los idiomas soportados, por lo que el rendimiento fuera del ingles es desconocido.
- Contexto: el limite practico es 65.536 tokens configurados, aunque las pruebas needle solo llegan a 61K; mas alla no hay garantias.
- Reproducibilidad: los resultados dependen de flags concretos (`MLX_TF_ERGO_ANE=1`, `MLX_TF_ERGO_CHUNK=4096`, `--dspark-confidence 0.4`); variaciones en la configuracion pueden alterar throughput y calidad.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la release es de diciembre de 2026; conviene validar la integridad con `SHA256SUMS` antes de usarla en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/unigilby/Ergo-SiOQ-3.4bpw-nax
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Drafter especulativo: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Runtime TensorFold: https://github.com/gilby/TensorFold
- Licencia: LICENSE.md en el repositorio de Hugging Face
