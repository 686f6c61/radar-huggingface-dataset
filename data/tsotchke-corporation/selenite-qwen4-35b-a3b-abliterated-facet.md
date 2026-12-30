# Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Abliterated-Facet

## Resumen

Selenite-Qwen4-35B-A3B-Abliterated-Facet es una compresion cuantizada del modelo multimodal abliterado Selenite-Qwen4-35B-A3B-Abliterated-Clear, desarrollado por Tsotchke Corporation, que a su vez deriva del Qwen/Qwen4-35B-A3B. El modelo emplea una arquitectura MoE con vision y capacidades de razonamiento, codigo y agentes, y esta disenado para ejecutarse en una unica GPU de 48 GB o en un Mac de 64 GB gracias a un esquema de compresion propietario denominado GeoRefine BW16-Pack6.

La relevancia principal radica en la reduccion de VRAM: el autor reporta 32,09 GiB de pesos en GPU frente a 104,34 GiB en BF16 completo (una reduccion de 3,25x), manteniendo lo que denomina "cero perdida de comportamiento" con una KL de 0,0176 nats. El modelo base Qwen4-35B-A3B sugiere un MoE de 35B parametros totales y 3B activos, aunque el recuento de parametros no esta verificado en la informacion disponible.

La model card declara un pipeline image-text-to-text, soporte multilingue (en, zh y multilingue), y una licencia Apache 2.0. El repo tiene 254 descargas y 0 likes en el momento de consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision + texto) con MTP (multi-token prediction); base Qwen4-35B-A3B |
| Parametros totales | No disponible (recuento sin verificar; el nombre comercial indica 35B) |
| Parametros activos | No disponible (el nombre comercial indica A3B) |
| Longitud de contexto | Hasta 1M tokens segun el autor (con GLC-KV en 48 GB); no verificado |
| Tipos de cuantizacion | GeoRefine BW16-Pack6 + FWHT-64 + GSR-64 + CSR tail escapes; opciones LM_HEAD_QUANT=q8/q4; PLE 8-bit off-GPU via mmap |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Formatos .glcu propietarios con runtime georefine-runtime >= 3.9.0 |

## Arquitectura y entrenamiento

Arquitectura derivada de Qwen/Qwen4-35B-A3B (commit c06f0c19d9411aba77f8d5948f69ae825c7161cb), un Mixture of Experts multimodal con capacidad vision. El modelo incorpora tensores MTP (multi-token prediction) -los 31 tensores MTP se conservan- y una tabla PLE (N-gram) de 20,80 GB que se ejecuta en CPU mediante mmap.

El linaje de entrenamiento y modificacion es: Qwen4-35B-A3B -> Selenite-Qwen4-35B-A3B-Abliterated-Clear (abliteracion Heretic Trial 47 sobre capas 15..37, 0/100 rechazos, KL = 0,1727) -> Selenite-...-Facet (compresion). La model card no detalla los datos de entrenamiento originales ni si hubo RLHF/DPO. La innovacion tecnica es GeoRefine BW16-Pack6, una cuantizacion con transformadas FWHT-64, GSR-64 y escapes CSR "certified behaviorally lossless", con kernels nativos para CUDA (BW16-Pack6), Metal y C17.

## Capacidades

- Generacion de texto, razonamiento y matematicas.
- Generacion de codigo.
- Vision y entrada image-text-to-text.
- Soporte de agentes y razonamiento multi-paso.
- Tool calling / function calling (segun los tags del modelo).
- Multilingue (ingles, chino y multilingue).
- Comportamiento "abliterated/uncensored": rechazos reducidos (0/20 rechazos en vivo reportados).
- Multi-token prediction (MTP) para decodificacion especulativa.
- Compatibilidad con vLLM, SGLang, MLX y Apple Silicon.

## Casos de uso

- Atencion al cliente automatizada: el modelo procesa conversaciones multi-turno con contexto potencialmente largo (hasta 1M tokens segun el autor), lo que permite mantener historial extenso de interacciones.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD, segun el 92,5% de pass@1 declarado en HumanEval.
- Asistentes de analisis de imagenes: al ser image-text-to-text, puede describir, transcribir y razonar sobre imagenes en flujos de soporte o documentacion.
- Investigacion en modelos abliterados: sirve para estudiar comportamiento sin rechazos y comparar quantizaciones lossless en entornos academicos.
- Razonamiento matematico automatizado: util en tutoria o validacion de soluciones gracias al 98,44% declarado en GSM8K.
- Despliegue en hardware limitado: su reduccion de VRAM (32,09 GiB) permite servir el modelo en una unica GPU de 48 GB o en un Mac de 64 GB, abaratando costes de inferencia frente a BF16 completo.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark | Metrica | Valor | Tarea |
|---|---|---|---|
| AI2 ARC-Challenge (N=200) | Accuracy | 94,0 | Razonamiento y conocimiento |
| MMLU (N=200 estratificado) | Accuracy | 77,0 | Conocimiento del mundo |
| GSM8K (N=64, greedy 1024 tok) | Exact Match | 98,44 | Razonamiento matematico |
| HumanEval (N=40, ejecucion real) | pass@1 | 92,5 | Generacion de codigo |

El autor reporta ademas KL = 0,0176 nats entre el modelo comprimido y el BF16 completo, y 0/20 rechazos en pruebas en vivo.

## Requisitos de hardware

- VRAM medida en vivo para pesos: 32,09 GiB (34,46 GB asignados); la tabla PLE (20,80 GB) permanece off-GPU via mmap en CPU.
- GPU recomendada: una unica GPU de 48 GB; probado en NVIDIA RTX PRO 6000 Blackwell.
- Mac: Apple M2 Ultra con 64 GB o mas de RAM unificada; requiere ~21 GB de RAM de host para el mmap PLE.
- No cabe en GPUs consumer de 24 GB segun los requisitos declarados (minimo 48 GB recomendado).
- Despliegue: vLLM (con georefine-runtime >= 3.9.0 y flag `--quantization georefine_facet_bw16`), SGLang, MLX, Apple Silicon, CPU C17; kernels ROCm/HIP incluidos pero no verificados en hardware.
- Rendimiento relativo declarado: BW16-Pack6 1,30x-1,40x mas rapido que cuBLAS; kernels Metal 1,82x-2,21x mas rapidos.
- Latencia y throughput absolutos: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Selenite-Qwen4-35B-A3B-Abliterated-Facet | ~35B (no verificado) | hasta 1M (reclamado) | Apache 2.0 | Cuantizacion BW16-Pack6, 32,09 GiB VRAM |
| Selenite-Qwen4-35B-A3B-Abliterated-Clear | ~35B (no verificado) | no disponible | Apache 2.0 | Base BF16 completo (104,34 GiB VRAM) |
| Qwen/Qwen4-35B-A3B | ~35B (no verificado) | no disponible | no disponible | Modelo original pre-abliteracion |

No se dispone de otros modelos comparables de la misma categoria documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Recuento de parametros y datos de contexto no verificados; el contexto de 1M tokens es una afirmacion del autor sin validacion independiente.
- Los benchmarks declarados (ARC-Challenge N=200, MMLU N=200, GSM8K N=64, HumanEval N=40) tienen muestras pequenas y no estan verificados, por lo que la generalizacion es limitada.
- El modelo es abliterado/uncensored: puede generar contenido sensible o inapropiado sin filtros de rechazo; requiere moderacion externa en produccion.
- Riesgo de alucinacion no cuantificado en aplicaciones abiertas.
- Dependencia fuerte del runtime propietario georefine-runtime >= 3.9.0 y formatos .glcu; no es compatible con cuantizaciones estandar como GGUF sin conversion.
- Hardware minimo estimado de 48 GB de GPU o 64 GB en Mac limita despliegue en hardware consumer bajo.
- Cobertura de idiomas documentada: ingles, chino y multilingue; no se detalla espanol de forma especifica.
- Los kernels ROCm/HIP estan incluidos pero no verificados en hardware.

## Enlaces

- Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Abliterated-Facet
- Modelo base (Clear): https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Abliterated-Clear
- Web de Tsotchke Corporation: https://tsotchke.org
- Modelo Qwen/Qwen4-35B-A3B (referenciado en la model card, sin URL en la informacion disponible)
- Paper, blog, repos y demos: no disponibles en la informacion proporcionada.
