# unigilby/Ergo-SiOQ-3.4bpw-nax

## Resumen

Ergo-SiOQ-3.4bpw-nax es una cuantizacion del modelo base Amazon-FMR/Ergo, un transformer de tipo mezcla de expertos (MoE) con 1,1056 billones de parametros totales desarrollado por Amazon FMR. Esta version concreta, publicada por el usuario unigilby, aplica SiOQ (Silicon-Optimized Quantization), un formato de pesos de tipo mmap sin copia y un stack de empaquetado y kernels de precision mixta disenado para maximizar la eficiencia de ancho de banda de memoria y la fidelidad numerica por generacion de ISA de silicio. El resultado es un checkpoint de 441,69 GiB de pesos con una precision efectiva de 3,43 bits por peso (bpw).

El modelo esta especificamente dirigido al Apple M5 Ultra con 512 GB de memoria unificada y Metal 4.1 NAX, y se sirve mediante el motor TensorFold (rama sioq, modulo engines/mlx_tf). No emplea ficheros safetensors: el payload se distribuye en 127 shards alineados a 16 KiB con formatos propietarios SIOQ0001, SIOQ7DN1 y TFP6. Esto lo convierte en una pieza muy especializada, orientada a despliegue local en hardware Apple de gama alta mas que a infraestructura GPU convencional.

Su relevancia actual radica en que demuestra que un MoE de mas de un billon de parametros puede servirse en un unico equipo de sobremesa con memoria unificada, manteniendo una divergencia KL de solo 0,034176 frente al modelo BF16 sin cuantizar y un 95,26% de acuerdo top-1. Es, por tanto, un experimento de compresion agresiva y optimizacion por silicio, no un modelo nuevo entrenado desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos, 256 expertos por capa, 63 capas MoE) |
| Parametros totales | 1,1056 billones (1.1056T) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (flag `--max-context 65536`; validado con needle tests hasta 61K) |
| Tipos de cuantizacion | SiOQ mixta: 3,43 bpw efectivos; dense/attention/embed/lm_head en q6, KV en i8, routed down_proj en Q4_aff_g128 / Q3_aff_g128, routed up_proj en TFP6 trellis (2,5-4,0 bpw) |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | SiOQ: `SIOQ0001` (non_moe), `SIOQ7DN1` (down_proj), `TFP6` (up_proj); 127 shards alineados a 16 KiB; 0 ficheros safetensors |

## Arquitectura y entrenamiento

El modelo base Amazon-FMR/Ergo es un transformer de mezcla de expertos con 1,1056 billones de parametros totales y 63 capas con enrutamiento MoE, cada una con 256 expertos. La cuantizacion SiOQ separa el modelo en tres bloques: un fichero denso `non_moe.sioq` de 47,505 GiB que agrupa atencion, embeddings y lm_head (1.023 tensores) en formato SIOQ0001 v0.8.0 con layout ABI APPLE_NAX; 63 shards `moe_L01..L63_dn.sioq7` de 217,353 GiB en total con las proyecciones down en precision mixta Q4/Q3 con grupos de 128 y transformada FWHT-128 neuron-major; y 63 shards `moe_L01..L63_up.tffp6` de 176,834 GiB con las proyecciones up en trellis nativo INT8 puro ALU sin tablas de busqueda (zero-LUT), entre 2,5 y 4,0 bpw.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta release no esta en el entrenamiento sino en el empaquetado y el runtime: prefill directo a registros NAX, reparto hibrido entre Neural Engine y GPU (`MLX_TF_ERGO_ANE=1`, chunk de 4096), filtrado de parada EOS con `<ctrl100>`, borrador especulativo `SamLookup` basado en automata de sufijos y cache de prefijo asincrono en NVMe `.sioq-kv`. Ademas se apoya en el drafter especulativo upstream Amazon-FMR/Ergo-dspark (6,032 GiB) sin modificar.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto largo de hasta 65.536 tokens.
- Razonamiento y matematicas: la suite de calidad reporta 93/100 en gsm8k y 84/100 en mmlu.
- Generacion de codigo: evaluado en el conjunto `code` de la suite de calidad y en el test de decodificacion T=1.0.
- Seguimiento de instrucciones: 20/20 en el bloque `instructions` de quality_suite.
- Contexto largo: 8/8 en el bloque `long_context`, con needle tests superados a 31,3K, 58,7K y 61K.
- Salida JSON estructurada: incluida como workload en las pruebas de decodificacion especulativa.
- Decodificacion especulativa mediante el drafter DSpark, con paridad greedy de 0 bytes frente a la generacion plana.
- Cache de prefijo persistente en NVMe (`.sioq-kv`) para reutilizacion entre peticiones.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Despliegue local de un MoE de mas de un billon de parametros en un unico Apple M5 Ultra: el formato SiOQ y el motor TensorFold permiten cargar los 441,69 GiB de pesos en 512 GB de memoria unificada, algo inviable en GPU de consumo convencionales.
- Asistente de codigo en estacion de trabajo: con 31,41 tok/s en decodificacion T=1.0 y capacidad de generar JSON y codigo, el modelo puede integrarse en un IDE local sin enviar codigo a la nube.
- Razonamiento matematico asistido: los 93/100 en gsm8k lo hacen util para resolver problemas paso a paso en entornos educativos o de analisis, siempre con verificacion humana.
- Procesamiento de documentos largos: la ventana de 65.536 tokens y el rendimiento validado en needle tests hasta 61K permiten resumir contratos, informes o bases de codigo extensas en una sola pasada.
- Servicio de chat multi-usuario en local: la decodificacion concurrente c=4 con drafter alcanza 72,46 tok/s, adecuada para un pequeno equipo que comparta el equipo mediante el servidor HTTP del motor.
- Cache de prefijo para cargas repetitivas: el `.sioq-kv` recarga snapshots de 4K en 3,42-4,84 ms, lo que acelera escenarios con system prompts largos y repetidos, como agentes o asistentes con instrucciones fijas.
- Evaluacion de tecnicas de cuantizacion extrema: investigadores pueden reproducir el experimento de 3,43 bpw y medir la divergencia KL (0,034176) frente al BF16 de referencia para estudiar el impacto de la compresion en MoE.

## Benchmarks y rendimiento

Resultados verificados por el autor en Apple M5 Ultra (512 GB, Metal 4.1 NAX) con `--ergo-dense q6 --ergo-kv i8 --max-context 65536`, ANE activado y chunk de 4096, usando el drafter upstream DSpark:

| Metrica | Resultado | Protocolo / notas |
|---|---:|---|
| Decodificacion T=1.0 c=1 (code / chat) | 31,41 / 28,28 tok/s | 3 semillas (101, 202, 303), top_p=0.99, e2e 28,96 / 26,69 tok/s, 0 fugas de `<ctrl100>` |
| Decodificacion greedy T=0 c=1 con DSpark | 46,67 tok/s | Media de 4 workloads, 4/4 PASS_0B frente a 23,32 tok/s en plano |
| Decodificacion greedy T=0 concurrente c=4 (drafted / plain) | 72,46 / 22,03 tok/s | +21,7% de mejora con drafter, 4/4 PASS_0B |
| Prefill en frio pp2K / pp4K | 532,6 / 594,1 tok/s | +11,6% / +22,0% con prefill directo a NAX y reparto ANE/GPU |
| Recarga de prefijo `.sioq-kv` en frio (4K) | 3,42-4,84 ms | Snapshot de 24,0 MiB, crc32cx ARMv8 |
| quality_suite.py (228 items, digest cb6d38c977a7) | 205/228 (89,9%) | T=0, 591,4 s, 0 fugas de tokens de control |
| — gsm8k / mmlu / instructions / long_context | 93/100 / 84/100 / 20/20 / 8/8 | 100% en instrucciones y contexto largo |
| Divergencia KL / acuerdo top-1 | 0,034176 / 95,26% | KL exacta FP64 frente a BF16 gold en 65.472 tokens; 99,86% acuerdo top-5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K completos) del modelo base en la informacion disponible; los datos anteriores corresponden a la suite propia del autor de la cuantizacion.

## Requisitos de hardware

- Memoria: el payload de pesos ocupa 441,69 GiB (474,26 GB); se requiere un equipo con al menos 512 GB de memoria unificada para cargar el modelo completo junto con la cache KV y el drafter.
- Hardware objetivo: Apple M5 Ultra con 512 GB de memoria unificada y Metal 4.1 NAX. No hay soporte declarado para GPU NVIDIA o AMD.
- GPU de consumo: no cabe en ninguna GPU consumer actual (RTX 4090 con 24 GB, etc.); el modelo excede por dos ordenes de magnitud la VRAM tipica.
- Aceleradores: reparto hibrido entre Neural Engine (ANE) y GPU mediante `MLX_TF_ERGO_ANE=1` y `MLX_TF_ERGO_CHUNK=4096`.
- Motor de despliegue: TensorFold (`engines/mlx_tf`, rama sioq), compilado con Zig 0.17.0 (`zig build --release=fast`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato SiOQ es propietario.
- Almacenamiento: 127 shards que suman 474,3 GB en el repositorio; se recomienda NVMe para aprovechar la cache de prefijo `.sioq-kv`.
- Rendimiento observado: 28-31 tok/s en decodificacion interactiva, hasta 72,46 tok/s en concurrencia c=4 con drafter, y prefill de 532-594 tok/s en pp2K-pp4K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Ergo-SiOQ-3.4bpw-nax (esta ficha) | 1,1056T totales | 65.536 | 3,43 bpw SiOQ mixta | amazon-ergo-open-weight-license | Apple M5 Ultra 512 GB |
| Amazon-FMR/Ergo (base) | 1,1056T totales | no disponible | BF16 safetensors | amazon-ergo-open-weight-license | GPU de centro de datos |
| Amazon-FMR/Ergo-dspark | 6,032 GiB de drafter | no disponible | BF16 | amazon-ergo-open-weight-license | Complemento del base |

No se dispone de informacion sobre otros modelos comparables de la misma categoria (MoE de escala billon) en la documentacion proporcionada, por lo que la comparativa se limita al modelo base y su drafter oficial.

## Limitaciones y advertencias

- Hardware extremadamente restringido: solo funciona en Apple M5 Ultra con 512 GB; no hay ruta de despliegue en GPU NVIDIA, AMD ni en equipos Apple de menor memoria.
- Formato propietario: los pesos no son safetensors ni GGUF, y el unico motor compatible es TensorFold en la rama sioq, lo que limita la portabilidad y la integracion con herramientas estandar.
- Licencia `amazon-ergo-open-weight-license`: es necesario revisar el texto completo (LICENSE.md) antes de cualquier uso comercial, ya que las condiciones no se detallan en la informacion disponible.
- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido falso; la suite de calidad reporta 205/228 (89,9%), lo que implica un 10,1% de fallos en tareas controladas.
- Idiomas soportados no documentados: no hay garantia de calidad fuera del ingles ni lista oficial de lenguas.
- Perdida de fidelidad por cuantizacion: aunque la divergencia KL es baja (0,034176), existe una degradacion medible frente al BF16 y un 4,74% de desacuerdo top-1.
- Capacidades de tool calling y agentes no confirmadas en la informacion proporcionada.
- Dependencia de un drafter externo (Ergo-dspark) para alcanzar el maximo throughput; sin el, la decodificacion cae a unos 22-23 tok/s en greedy.
- Proyecto de autor individual (unigilby) con 66 descargas y 0 likes en el momento de la consulta: soporte y mantenimiento comunitario limitados.
- Fechas del repositorio (creado 2026-12-10) posteriores a la fecha habitual de referencia; verificar la integridad con `SHA256SUMS` antes de usar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unigilby/Ergo-SiOQ-3.4bpw-nax
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Drafter especulativo: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Repositorio del motor TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
