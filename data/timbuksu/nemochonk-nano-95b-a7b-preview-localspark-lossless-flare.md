# timbuksu/NemoChonk-Nano-95B-A7B-Preview-LocalSpark-Lossless-FLARE

## Resumen

NemoChonk-Nano-95B-A7B-Preview-LocalSpark-Lossless-FLARE es un paquete de pesos y kernels nativos de runtime publicados por el usuario timbuksu (Timothy Su) para el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. No se trata de un modelo entrenado desde cero, sino de una reconstruccion bit-exacta de los pesos del target (backbone BF16 Gated DeltaProduct, torre de vision Pixtral y cabeza LM BF12+CSR sin perdida) junto con un drafter especulativo LocalSpark Mode B y megakernels persistentes de decodificacion/MTP para SM120.

El paquete esta orientado a un unico acelerador NVIDIA Blackwell gb202 con 96 GiB de VRAM, con TP=1 y residencia total en GPU. La arquitectura del modelo base es un MoE de 95B de parametros totales con 7B activos, segun la nomenclatura A7B, con contexto declarado de 1.048.576 tokens y soporte de entrada imagen-texto.

Su relevancia practica reside en las optimizaciones de despliegue: decodificacion especulativa con ventana local de 256 tokens, cabeza de borrador cuantizada en NVFP4, y una cabeza LM de destino sin perdida que ahorra 382,31 MiB, lo que permite servir hasta 7.299.072 tokens de KV en 96 GiB y 16 peticiones concurrentes. El repo pesa 207,8 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido: 32 capas Gated DeltaProduct (BF16), 8 capas NoPE Sparse MQA, 4 FFN densas, torre de vision Pixtral, MTP para decodificacion especulativa |
| Parametros totales | 95B (segun la nomenclatura 95B del modelo base) |
| Parametros activos | 7B (segun la nomenclatura A7B del modelo base) |
| Longitud de contexto | 1.048.576 tokens (chunk de prefill de 4.096 tokens) |
| Tipos de cuantizacion | MXFP4 con escalas CSF en expertos (stock), NVFP4 en cabeza de borrador, MXFP8 en ramas archivadas v2, BF12+CSR sin perdida en cabeza LM, variante Compact-Sparse C2 de 6 bits (ramas e4m1) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (2026, Mistral), etiquetada como "other" en metadatos |
| Formato de pesos | Pesos y kernels nativos de Flare, safetensors no confirmado; repo de 207,8 GB |

| Parametro adicional | Valor |
|---|---|
| Pipeline declarado | image-text-to-text |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview (revision 9cd610c3f4de49ebdaed5ca745acee74757713d6) y brandonmusic/NemoChonk-Nano-95B-LocalSpark-FLARE |
| Runtime requerido | Flare (NVIDIA/hyperflare-inference@73a95ac8c2 o compatible) |
| Hardware objetivo | NVIDIA Blackwell gb202 / SM120, 96 GiB, TP=1 |
| VRAM cargada | 57,95 GiB (rama gb202); 67,25 GiB (gb202-e4m1) |
| Concurrencia maxima | 16 peticiones; 4 concurrentes de imagen; 32 en ramas v2 |
| Muestreo | temperature=1.0, top_p=1.0, top_k=-1, min_p=0.005 fijo, seed por peticion |
| Firma | Ed25519 SHA-256 05eccfc726b6877c0d7fdcefacd3fb041650754753fabc00aceb1526c9cf1e09 |

## Arquitectura y entrenamiento

El modelo base combina 32 capas Gated DeltaProduct (una familia de modelos de estado con decaimiento recurrente) en BF16 con 8 capas de atencion MQA dispersa sin codificacion posicional (NoPE), 4 capas FFN densas y una torre de vision Pixtral, lo que configura un hibrido MoE con atencion dispersa y estado recurrente. La cabeza LM se sustituye por una representacion BF12+CSR sin perdida, verificada con bit_diff = 0 sobre los 805.306.368 elementos BF16 (ahorro de 382,31 MiB). No se documentan ondas de entrenamiento, corpus, numero de tokens, ni uso de RLHF o DPO para este checkpoint; el paquete es una reconstruccion y optimizacion de inferencia, no un entrenamiento nuevo.

Las innovaciones documentadas son de despliegue: decodificacion especulativa LocalSpark Mode B con GlobalKVTap y buffer de continuacion de ventana local de 256 tokens; MTP adaptativo con anchuras de especulacion 1, 2, 4 y 8 (reducible en runtime a 3 borradores); cabeza de borrador cuantizada en NVFP4 con importancia por canal y sin efecto en los logits del target; megakernels persistentes de decodificacion y MTP para SM120; y escalas CSF en expertos. La configuracion excluye grafos No-MTP, sidecar de steering, offload a CPU y cuantizacion con perdida del target. Las ramas e4m1 introducen cuantizacion Compact-Sparse C2 de 6 bits en el peso w2, con 27 de 29 capas MoE bit-exactas y 1.593 de 46,7B subdesbordamientos de w2 por debajo de 1,9e-6 (rel_l2 <= 2,43e-9).

## Capacidades

- Generacion de texto, razonamiento y codigo estructurado con decodificacion especulativa MTP.
- Aritmetica y resolucion de problemas de matematicas; la rama gb202-e4m1 declara 99/100 en GSM8K.
- Vision: torre Pixtral nativa y pipeline image-text-to-text con hasta 4 peticiones de imagen concurrentes.
- Contexto largo: ventana de 1.048.576 tokens con chunk de prefill de 4.096 y 7,30M tokens de KV en GPU.
- Decodificacion especulativa con LocalSpark Mode B, ventana local de 256 tokens y anchuras adaptativas 1/2/4/8.
- Concurrencia de hasta 16 peticiones en la rama por defecto (32 en las ramas v2).
- Muestreo determinista con seed controlado por peticion y min_p fijo de 0,005.
- No se documenta soporte de tool calling, function calling ni uso de agentes; "no disponible".

## Casos de uso

- Procesamiento de documentos extensos con contexto muy largo: gracias a la ventana de 1.048.576 tokens y a los 7,30M tokens de KV residentes en GPU, el modelo puede analizar libros completos o expedientes juridicos en una sola pasada sin chunking agresivo, con 4.096 tokens por chunk de prefill.
- Batching de 55 contextos de 128K simultaneos: la rama gb202 declara capacidad para 55 contextos de 128K en 96 GiB, lo que lo hace adecuado para un analizador de contratos o codigo a gran escala con aislamiento por peticion.
- Generacion de codigo estructurado de alta velocidad: con 254,5 tok/s en codigo estructurado C=1 a MTP-7 y 269,6 tok/s con MTP-3 en runtime, es apropiado para asistencia de codigo en IDE o generacion de tests con latencia por debajo de 0,5 s en continuo.
- Servicio de chat multimodal: el pipeline image-text-to-text con torre Pixtral y 4 peticiones de imagen concurrentes permite triaje de imagenes de soporte tecnico acompanadas de texto, sin cambiar de modelo.
- Evaluacion de modelos y reproducibilidad: la reconstruccion bit-exacta con 0 diffs sobre 805.306.368 elementos BF16 sirve como referencia para validar cuantizaciones o comparar tasas de acierto con KLD de 0,00567 nats frente a BF16 stock.
- Prototipado de decodificacion especulativa: al vivir en Flare nativo con megakernels SM120, es util para experimentar con LocalSpark Mode B y con anchuras MTP variables (1/2/4/8) en un entorno real de 96 GiB.
- Inferencia de throughput elevado con batching de 16: los documentos reportan 1.392 tok/s en decodificacion con C=16 a 0K y 1.324,4 tok/s a 128K, adecuado para procesos batch de resumen o extraccion estructurada.

## Benchmarks y rendimiento

Los datos publicados en la model card son de rendimiento de runtime, no de benchmarks de calidad estandar. Se recogen tal cual:

| Metrica | gb202 (default) | gb202-e4m1 | gb202-v2 (arch.) |
|---|---|---|---|
| VRAM cargada | 57,95 GiB | 67,25 GiB | 59,05 GiB |
| Tokens KV usables (96 GiB) | 7.299.072 (+46,3%) | 5.406.720 (+8,4%) | 6.963.200 (+39,6%) |
| Prefill en frio 32K / 64K / 128K | 19,8K / 19,3K / 18,6K tok/s | 17,4K / 17,1K / 16,5K tok/s | 19,5K / 19,0K / 18,4K tok/s |
| Codigo C=1, MTP-7 / MTP-3 | 254,5 / 269,6 tok/s | 283,2 (pico 298,6) / 267,7 tok/s | 232,2 / 236,6 tok/s |
| Decode 0K, C=1 / C=16 | 184,5 / 1.392,0 tok/s | 199,0 / 1.552,6 tok/s | 186,1 / 1.386,4 tok/s |
| Decode 128K, C=1 / C=16 | 181,0 / 1.324,4 tok/s | 197,5 / 1.431,6 tok/s | 182,8 / 1.315,6 tok/s (C32: 2.023 / 1.896) |
| Precisión del target | 100% bit-exacta (0 diffs) | 27/29 capas MoE bit-exactas; 1.593/46,7B subdesbordamientos w2 (rel_l2 <= 2,43e-9) | 100% bit-exacta |
| GSM8K | no disponible | 99/100 | no disponible |
| KLD frente a BF16 stock (No-MTP) | 0,00567 nats | 0,00567 nats | no disponible |

No se han publicado resultados de MMLU, HumanEval u otros benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM: 57,95 GiB para la rama gb202, 67,25 GiB para gb202-e4m1, 59,05 GiB para gb202-v2 y 68,36 GiB para gb202-e4m1-v2, siempre sobre 96 GiB totales para permitir el cache KV indicado.
- GPU objetivo: una unica NVIDIA Blackwell gb202/SM120 de 96 GiB, TP=1, con residencia completa en GPU y solo 4 KiB de host mapeado; no hay offload a CPU.
- GPU de consumo: no aplicable; los kernels SM120 y el requisito de 96 GiB descartan RTX 4090 (24 GiB) y cualquier consumer GPU al uso.
- Despliegue: runtime Flare nativo, comando `flare run timbuksu/NemoChonk-Nano-95B-A7B-Preview-LocalSpark-Lossless-FLARE@gb202 --gpus 0`; no se documentan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencias y throughput: prefill en frio de 18,6K a 19,8K tok/s en 128K; decodificacion de 181,0 a 199,0 tok/s con C=1 y de 1.324,4 a 1.552,6 tok/s con C=16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-LocalSpark-Lossless-FLARE (gb202) | 95B totales / 7B activos | 1.048.576 | 100% bit-exacto; 254,5 tok/s codigo C=1; 1.392 tok/s C=16 | Mistral 5 Ecosystem Open-Weight License | Hugging Face (timbuksu), 0 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B | no disponible en la informacion | no disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face (mistralai) |
| brandonmusic/NemoChonk-Nano-95B-LocalSpark-FLARE | 95B / 7B | no disponible en la informacion | no disponible | licencia no disponible | Hugging Face (brandonmusic) |
| Eidonix TP1 (referencia citada en la model card) | no disponible | no disponible | Base de comparacion: el paquete declara +6,17% geomean en decode | no disponible | no disponible |

No hay datos suficientes para comparar con alternativas de otros proveedores (Llama, Qwen, DeepSeek) en parametros o contexto; "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al ser una reconstruccion del modelo base, hereda los sesgos de mistralai/NemoChonk-Nano-95B-A7B-Preview, no evaluados aqui.
- Alucinacion: no se han publicado metricas de fidelidad o tasa de alucinacion; la ausencia de RLHF/DPO documentado en este checkpoint implica que no hay garantias adicionales.
- Acoplamiento a hardware y runtime: solo funciona en SM120/gb202 de 96 GiB con Flare nativo; no hay soporte documentado para GPUs no Blackwell ni para otros servidores.
- Concurrencia limitada: 16 peticiones en las ramas por defecto y 32 solo en v2, con 4 peticiones de imagen; workloads multi-tenant mayores requeriran varios nodos.
- Cuantizacion: la rama e4m1 no es estrictamente bit-exacta (1.593 subdesbordamientos de w2 por debajo de 1,9e-6), lo que puede afectar a aplicaciones con requisitos de reproducibilidad exacta; para eso debe usarse gb202.
- Licencia: Mistral 5 Ecosystem Open-Weight License con terminos adicionales (etiquetada "other"); hay que revisar LICENSE.md antes de uso comercial o redistribucion.
- Adopcion: 0 descargas y 0 likes; creado el 23 de diciembre de 2026 y actualizado el 29 de diciembre de 2026, con lo que no hay validación externa de la comunidad.
- Semilla de muestreo: min_p fijo en 0,005 y parametros de muestreo contratados, lo que limita el ajuste fino del estilo de generacion.
- Idiomas: no disponibles; no se puede confirmar cobertura multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/timbuksu/NemoChonk-Nano-95B-A7B-Preview-LocalSpark-Lossless-FLARE
- Modelo base mistralai: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelo base brandonmusic: https://huggingface.co/brandonmusic/NemoChonk-Nano-95B-LocalSpark-FLARE
- Runtime Flare (referencia en model card): NVIDIA/hyperflare-inference@73a95ac8c2 (repositorio y URL exacta no disponible en la informacion proporcionada)
- Licencia: LICENSE.md en el repositorio de Hugging Face
