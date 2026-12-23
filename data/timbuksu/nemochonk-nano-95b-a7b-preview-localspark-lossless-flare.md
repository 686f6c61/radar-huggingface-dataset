# timbuksu/NemoChonk-Nano-95B-A7B-Preview-LocalSpark-Lossless-FLARE

## Resumen

NemoChonk-Nano-95B-A7B-Preview-LocalSpark-Lossless-FLARE es un paquete de despliegue firmado y empaquetado por el usuario timbuksu (Timothy Su) sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, en su revision 9cd610c3f4de49ebdaed5ca745acee74757713d6. No es un modelo entrenado desde cero, sino una distribucion de inferencia lista para produccion que combina el modelo base (arquitectura MoE con atencion Gated DeltaProduct y vision Pixtral) con un drafter especulativo LocalSpark Mode B y una cabeza LM sin perdida (BF12+CSR) orientada a una unica GPU NVIDIA Blackwell de 96 GiB (SM120 / gb202).

El paquete esta disenado para ejecutarse integramente en VRAM con el runtime Flare (NVIDIA/hyperflare-inference), sin offload a CPU y con verificacion criptografica de pesos (SHA-256 y firma Ed25519 del publicador). Su relevancia inmediata es que demuestra una configuracion de 100 % lossless respecto al modelo base (bit_diff = 0 en los 805.306.368 elementos de la cabeza LM) con un consumo de 61,31 GiB de VRAM y una capacidad de KV cache de 6.504.448 tokens sobre 96 GiB, lo que habilita contextos de hasta 1.048.576 tokens en una sola GPU.

El modelo es multimodal (image-text-to-text), soporta decodificacion especulativa adaptativa con MTP-7 y esta publicado bajo la Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion Gated DeltaProduct (GDP), vision Pixtral, MTP (multi-token prediction) y drafter especulativo LocalSpark Mode B |
| Parametros totales | 95B (segun el nombre del modelo; no se detalla desglose en la informacion disponible) |
| Parametros activos | 7B (A7B, segun el nombre del modelo) |
| Longitud de contexto | 1.048.576 tokens (envelope de servicio); chunk de prefill de 4.096 tokens |
| Tipos de cuantizacion | MXFP4 (expertos MoE), MXFP8 (cabeza draft), BF12+CSR lossless (cabeza LM objetivo), BF16 (Gated DeltaProduct) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (other) |
| Formato de pesos | safetensors (overlay localspark_reconstructed.safetensors, 30 tensores) empaquetado para runtime Flare; tamano del repo 62,5 GB |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture-of-Experts con atencion Gated DeltaProduct (GDP) en BF16 y expertos MoE en MXFP4. Sobre esa base, este paquete anade un drafter especulativo LocalSpark Mode B que utiliza GlobalKVTap y un ring buffer de continuacion con ventana local W=256, junto con MTP adaptativo de 7 cabezas (anchuras de especulacion 1, 2, 4 y 8) y capacidad de tokens especulativos de 128. La cabeza LM objetivo se sustituye por una implementacion BF12+CSR sin perdida que reproduce bit a bit la salida del modelo original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El overlay del drafter fue reconstruido mediante recover_localspark.py a partir de jcartu/WARMIND-NemoChonk-Nano-95B-LocalSpark-DUO-FLARE-gb202, extrayendo unicamente tensores Mode B sin steering. La verificacion independiente confirma coincidencia bit a bit con el core firmado de brandonmusic (116.827.264 bytes en 6 slices) y round-trip exacto de las 10 matrices MXFP8, con similitud coseno de 0,998585 a 1,000000 frente al modelo base stock.

## Capacidades

- Generacion de texto y razonamiento en contextos muy largos (hasta 1.048.576 tokens).
- Procesamiento multimodal image-text-to-text mediante vision Pixtral nativa (image_concurrency = 4).
- Decodificacion especulativa adaptativa con MTP-7 y drafter LocalSpark Mode B para reducir latencia.
- Cabeza LM sin perdida (BF12+CSR) con bit_diff = 0 respecto al modelo base.
- Soporte de concurrencia de hasta 32 peticiones simultaneas.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos en una sola GPU: el modelo puede procesar hasta 1.048.576 tokens de contexto con 6.504.448 tokens de capacidad KV cache en 96 GiB, adecuado para revision de contratos, expedientes o bases de codigo completas sin fragmentacion.
- Asistencia multimodal sobre imagenes tecnicas: con vision Pixtral y concurrencia de imagenes de 4, puede emplearse para extraccion de informacion de diagramas, capturas o documentacion escaneada en pipelines de digitalizacion.
- Servicio de inferencia de baja latencia: la decodificacion especulativa con MTP-7 y anchuras adaptativas 1/2/4/8 reduce el coste por token en despliegues interactivos con hasta 32 peticiones concurrentes.
- Evaluacion reproducible de modelos: el paquete incluye firma Ed25519, SHA-256 de pesos y manifiesto inspeccionable con flare inspect, lo que permite auditoria criptografica en entornos de investigacion.
- Despliegue on-premise con requisitos de soberania de datos: al ejecutarse 100 % en VRAM sin offload a CPU, encaja en entornos aislados donde no se permite salida a servicios externos.
- Benchmarking de tecnicas de especulacion: al ser una configuracion lossless verificada bit a bit, sirve como referencia para medir el impacto de LocalSpark Mode B frente a decodificacion autoregresiva estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 61,31 GiB cargados (61,22 GiB de asignacion fija, 58,2 GiB de pesos) en la configuracion gb202-tp1.
- GPU recomendada: una unica NVIDIA Blackwell SM120 / gb202 de 96 GiB (TP=1, 100 % residente en GPU, 8 KiB mapeados en host, cero offload a CPU).
- Cabe en GPU consumer: no disponible; el envelope requiere 96 GiB de VRAM, por encima de las GPU consumer actuales.
- Opciones de despliegue: runtime Flare (NVIDIA/hyperflare-inference@11149c2cb2 o compatible) mediante el comando flare run; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; se documenta la configuracion de muestreo fija (temperature = 1.0, top_p = 1.0, top_k = -1, min_p = 0.005, seed controlado por peticion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-LocalSpark-Lossless-FLARE (este) | 95B totales / 7B activos | 1.048.576 | Mistral 5 Ecosystem Open-Weight | Hugging Face, runtime Flare, GPU gb202 96 GiB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | no disponible | Hugging Face (modelo base) |
| brandonmusic/NemoChonk-Nano-95B-LocalSpark-FLARE | 95B totales / 7B activos | no disponible | no disponible | Hugging Face (core TP2 compilado) |
| jcartu/WARMIND-NemoChonk-Nano-95B-LocalSpark-DUO-FLARE-gb202 | 95B totales / 7B activos | no disponible | no disponible | Hugging Face (incluye tensores de steering) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta restringido a una unica GPU NVIDIA Blackwell SM120 / gb202 de 96 GiB; no es desplegable en hardware consumer ni en GPU de generaciones anteriores.
- El overlay del drafter es experimental y su digest difiere del overlay BF16 original de jcartu porque recover_localspark.py dequantiza MXFP8 a BF16 y ignition export lo recuantiza a MXFP8.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones de uso comercial que deben revisarse en LICENSE.md antes de produccion.
- No se declaran idiomas soportados, lo que impide garantizar cobertura multilingue.
- No hay datos publicados de benchmarks, sesgos ni tasas de alucinacion; cualquier evaluacion de calidad debe realizarse de forma independiente.
- El arranque desatendido requiere aceptar explicitamente el publicador timbuksu y su huella Ed25519, lo que introduce una dependencia de confianza en el firmante.
- La configuracion de muestreo esta fijada (min_p = 0.005), lo que limita el ajuste fino de la generacion en algunos casos de uso.
- El modelo base no incluye informacion sobre datos de entrenamiento ni sobre procesos de alineacion (RLHF/DPO), lo que dificulta evaluar riesgos de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/timbuksu/NemoChonk-Nano-95B-A7B-Preview-LocalSpark-Lossless-FLARE
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Core LocalSpark FLARE: https://huggingface.co/brandonmusic/NemoChonk-Nano-95B-LocalSpark-FLARE
- Overlay de origen: https://huggingface.co/jcartu/WARMIND-NemoChonk-Nano-95B-LocalSpark-DUO-FLARE-gb202
- Repositorio LocalSpark: https://github.com/brandonmmusic-max/LocalSpark
- Runtime Flare: NVIDIA/hyperflare-inference@11149c2cb2 (referencia citada en la model card)
- Licencia: LICENSE.md (incluido en el repositorio de Hugging Face)
