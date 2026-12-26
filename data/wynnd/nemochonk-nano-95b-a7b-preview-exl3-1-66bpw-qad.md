# WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.66bpw-QAD

## Resumen

NemoChonk-Nano-95B-A7B-Preview-exl3-1.66bpw-QAD es una cuantización de ExLlamaV3 creada por WynnD sobre el modelo base proprio de Mistral, `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo Mixture-of-Experts híbrido de 95,2B parámetros totales con 6,7B activos y 1M de contexto nativo. La cuantización emplea una asignación global por experto mediante MCKP (Multiple-Choice Knapsack Problem) a 1,6600 bpw en los expertos enrutados, un backbone denso a 5,0 bpw, el `lm_head` a 5,0 bpw y los embeddings en BF16 sin pérdida.

El objetivo es conseguir un despliegue de un solo nodo tensorial paralelo (TP1) en una única RTX 3090 de 24 GiB, dejando 2,96 GiB para la caché KV de Flare y el runtime, con los embeddings BF16 de 1,50 GiB mapeados en RAM del host. El modelo conserva la torre de visión Pixtral (encoder a 6,0 bpw) y la cabeza de decodificación especulativa MTP-3 (2,0 bpw), por lo que mantiene capacidades multimodales imagen-texto y aceleración por decodificación especulativa.

La relevancia de esta ficha radica en que documenta una receta de cuantización con QAD (Quantization-Aware Distillation) y re-cuantización post-QAD, con mediciones explícitas de divergencia KL frente a la versión anterior de 1,78 bpw, y con presupuesto de memoria y throughput verificados en hardware consumer (RTX 3090).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (8 DSA + 32 GDP + 4 Dense FFN, según la model card), transformer multimodal con torre Pixtral |
| Parametros totales | 95,2B (según model card del modelo base) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens nativo (188.416 KV en VRAM + 811.584 KV en RAM del host en la configuración de referencia) |
| Tipos de cuantizacion | ExLlamaV3: routed MoE 1,66 bpw MCKP; dense 5,0 bpw; lm_head 5,0 bpw; MTP-3 2,0 bpw; vision 6,0 bpw; embed_tokens BF16 |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | safetensors (librería exllamav3, custom_code) |

Datos adicionales del repositorio: tamaño en disco de 23,73 GiB y 25,6 GB de tamaño del repositorio. El recuento de parámetros no está verificado por el autor y no debe usarse para inferir tamaño de pesos ni VRAM.

## Arquitectura y entrenamiento

El modelo base es una MoE híbrida de 95,2B parámetros totales y 6,7B activos, con 28 capas MoE y 512 expertos por capa (14.336 expertos enrutados en total), junto con un backbone denso compuesto por 8 bloques DSA, 32 GDP y 4 FFN densas. Incorpora una torre de visión Pixtral, que permite entrada imagen-texto, y una cabeza de decodificación especulativa MTP-3 con nueve campos `mtp_*` en la configuración.

El proceso de cuantización consta de tres fases. Primero, una cuantización post-entrenamiento (PTQ) con ExLlamaV3 v1.7.5 en modo `mul1`, con Hessians ponderados por afinidad (`-mae 0.01`) y una guarda monotónica de `refit_scales` (`max_scale_ratio=8.0`), asignando bits por experto mediante MCKP: 3.065 expertos a 1,25 bpw, 4.854 a 1,50 bpw, 594 a 1,75 bpw y 5.823 a 2,00 bpw, con medias por capa de L3=1,866 y L37=1,844. Segundo, una QAD de una época sobre backbone BF16 con 20,97M de tokens reales, 316 pasos y cero omisiones. Tercero, una re-cuantización post-QAD de dense y `lm_head` a 5,0/5,0 bpw usando Hessians FP64 de 64 secuencias. El coste de esa re-cuantización es de apenas +0,00126 nats de KLD (de 0,02886 a 0,03012).

## Capacidades

- Generación de texto y razonamiento en conversaciones multi-turno con ventana nativa de 1M tokens.
- Capacidad multimodal imagen-texto mediante la torre Pixtral conservada a 6,0 bpw.
- Razonamiento de cadena larga: en GPQA Diamond el modelo consume del orden de 7.728 tokens de media por pregunta, con cola p99 de 64.817 tokens.
- Generación de código: la model card reporta KLD de asistente en código de 0,01964 nats (-22,5% frente a la versión V5).
- Razonamiento matemático y de conocimiento experto (ciencias de graduado en el conjunto GPQA).
- Multilingüe en diez idiomas: inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso y chino.
- Decodificación especulativa integrada mediante la cabeza MTP-3 preservada (0,81 GiB a 2,0 bpw).
- Compatible con pipelines de generación `text-generation` y con el runtime ExLlamaV3 v1.7.5 o superior y Hyperflare (NVIDIA Ampere `sm_86` hasta Blackwell `sm_120`).
- No hay información disponible sobre soporte explícito de tool calling, function calling ni uso de agentes en la información proporcionada.

## Casos de uso

- Despliegue local en una única RTX 3090 de 24 GiB: la receta TP1 encaja 21,04 GiB de tronco en VRAM y deja 2,96 GiB para la caché KV de Flare y el runtime, con los embeddings en RAM del host, permitiendo servir el modelo en estaciones de trabajo consumer.
- Tareas de análisis sobre documentos extensos (hasta ~136K tokens): cadenas de razonamiento de múltiples saltos verificadas con 30/30 aciertos en el test "Estonia" a 30 ejecuciones y concurrencia 2.
- Consistencia contable sobre ledgers largos (48K caracteres): verificación exacta de consistencia con 10/10 aciertos en el test LAVD, usando generaciones de unos 15.513 tokens a 109,8 tok/s.
- Evaluación científica de nivel graduado: respuesta a preguntas de biología, química y física de doctorado (GPQA Diamond, 86,87% de acierto en 198 preguntas).
- Asistencia de programación con contexto largo: la menor KLD en respuestas de código (-22,5% respecto a la versión V5) la hace adecuada para tareas de completado y revisión de código dentro de ventanas de contexto de decenas de miles de tokens.
- Análisis de imágenes con texto: la torre Pixtral conservada permite describir, etiquetar o responder preguntas sobre imágenes en aplicaciones de documentación técnica o soporte.
- Generación de texto multilingüe para diez idiomas, sin recalibración por idioma.

## Benchmarks y rendimiento

Las métricas publicadas son de fidelidad de cuantización (KLD frente al modelo de referencia) y downstream en RTX 3090. La comparación de KLD se hace frente a la versión anterior 1.78bpw-QAD (V5) del mismo autor:

| Metrica | Valor V6 (1.66 bpw) | V5 (1.78 bpw) | Variacion |
|---|---:|---:|---:|
| KLD asistente 8K (dominio igual) | 0,03012 nats | 0,03543 nats | -15,0% |
| Retencion de probabilidad 8K | 97,03% | 93,98% | +3,05 pp |
| Acuerdo Top-1 asistente 8K | 94,68% | no disponible | no disponible |
| KLD tokens duros (top 20,7% entropia) | 0,08611 | 0,10363 | -16,9% |
| Top-1 en tokens duros | 81,25% | 78,58% | +2,67 pp |
| KLD todos los tokens 8K | 0,10138 nats | 0,12220 nats | -17,0% |
| KLD asistente 4K-8K (cola) | 0,02349 nats (97,68%) | no disponible | no disponible |
| KLD asistente en codigo | 0,01964 | no disponible | -22,5% |
| KLD asistente en razonamiento | 0,02127 | no disponible | -16,0% |
| KLD respuesta final | 0,01166 (98,84%) | no disponible | no disponible |
| p90 / p99 / p99.9 todos los tokens | 0,179 / 1,824 / 5,207 | 0,235 / 2,062 / 5,311 | mejor en todas |
| Coste re-cuantizacion post-QAD | +0,00126 nats | no disponible | no disponible |

Downstream verificado en RTX 3090 (TP1, 21,68 GiB GPU + 1,50 GiB embeddings en RAM del host, 188.416 KV en VRAM + 811.584 en RAM, 1M de contexto):

| Benchmark | Resultado | Detalles |
|---|---|---|
| Estonia (~136K tokens, 6 saltos) | 100% (30/30) | 1.496 tokens de media, 0,067 s TTFT cacheada, 94,8 tok/s |
| LAVD (ledger 48K caracteres) | 100% exacto (10/10) | 15.513 tokens de media, 109,8 tok/s |
| GPQA Diamond | 86,87% (172/198) | Biologia 68,4% (13/19), Quimica 86,0% (80/93), Fisica 91,9% (79/86) |
| Throughput caliente | 144,3 tok/s | C=1 |
| Prefill frio | 2.080–2.272 tok/s | hasta 145,6K tokens |

Nota de McNemar: la diferencia de GPQA Diamond frente a V5 (180/198, 90,91%) tiene p=0,0768; la model card atribuye la pérdida a los expertos raros del tramo MCKP a 1,25 bpw.

## Requisitos de hardware

- VRAM estimada para inferencia: 21,04 GiB de tronco en GPU (sin embeddings ni visión) en la receta TP1, dejando 2,96 GiB para caché KV y runtime; 21,68 GiB en el despliegue verificado con Flare.
- Suma de componentes: expertos enrutados 17,69 GiB, backbone denso 1,93 GiB, `lm_head` 0,47 GiB, MTP-3 0,81 GiB, routers/indexadores/normas 0,14 GiB; la torre de visión añade 1,19 GiB.
- Embeddings BF16: 1,50 GiB servidos desde RAM del host fijada (0,00 GiB de VRAM).
- GPU recomendadas: RTX 3090 (24 GiB) como objetivo principal; se declara compatibilidad con NVIDIA Ampere `sm_86` hasta Blackwell `sm_120`, compatible con GPUs de mayor VRAM como A100 o H100 (no verificadas en la model card).
- Cabe en GPU consumer de 24 GiB (RTX 3090) con la configuración descrita.
- Opciones de despliegue: ExLlamaV3 (>=1.7.5) y Hyperflare; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput verificados: 144,3 tok/s en decodificación caliente a C=1, prefill frío de 2.080–2.272 tok/s hasta 145,6K tokens, TTFT cacheada de 0,067 s en el caso Estonia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-exl3-1.66bpw-QAD | 95,2B totales / 6,7B activos | 1M | ExLlamaV3 safetensors | mistral-5-ecosystem-open-weight-license | Hugging Face (0 descargas) |
| NemoChonk-Nano-95B-A7B-Preview-exl3-1.78bpw-QAD (V5) | 95,2B / 6,7B activos | 1M | ExLlamaV3 safetensors | Mistral (misma familia) | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / 6,7B activos | 1M | safetensors | mistral-5-ecosystem-open-weight-license | Hugging Face |
| mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF (MXFP4) | 95,2B / 6,7B activos | 1M | safetensors | no disponible | Hugging Face |

La versión V6 mejora a V5 en todas las métricas de KLD publicadas (8K asistente -15,0%, tokens duros -16,9%, código -22,5%) ocupando menos bits por peso enroutado (1,66 frente a 1,78 bpw) y menos VRAM. Frente al modelo base y la versión MXFP4, la cuantización ExLlamaV3 está orientada a un despliegue TP1 en una sola RTX 3090.

## Limitaciones y advertencias

- La model card no publica análisis de sesgos ni evaluación de alucinación; el riesgo de alucinación es el propio de modelos de 95B con razonamiento extenso (hasta 64.817 tokens en la cola p99 de GPQA).
- La cuantización a 1,66 bpw introduce degradación medible: KLD de 0,03012 nats en el dominio asistente y 0,10138 en todos los tokens a 8K; en tokens de alta entropía el KLD sube a 0,08611.
- La asignación MCKP a 1,25 bpw en expertos raros se asocia en la model card a una posible pérdida de acierto en preguntas expertas de biología y química (GPQA Diamond baja de 90,91% a 86,87% frente a V5, con p=0,0768).
- La licencia `mistral-5-ecosystem-open-weight-license` impone restricciones que no están detalladas en la información disponible; es necesario revisar `LICENSE.md` antes de un uso comercial.
- Las cuantizaciones ExLlamaV3 solo son compatibles con el runtime ExLlamaV3/Hyperflare; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- El contexto de 1M depende de caché KV dividida entre VRAM y RAM del host en un entorno TP1; no está garantizado en GPUs con menos de 24 GiB.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente más allá de las mediciones del autor.
- El despliegue multimodal requiere cargar adicionalmente el encoder de visión Pixtral de 1,19 GiB; el presupuesto de 21,04 GiB de tronco no lo incluye.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.66bpw-QAD
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Versión cuantizada anterior (V5, 1.78bpw-QAD): https://huggingface.co/WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.78bpw-QAD
- Fuente docente MXFP4: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF
- Archivo de telemetría QAD: https://qad.wynndrahorad.com/nemochonk-v6/
- Receta Hyperflare para RTX 3090: https://github.com/local-inference-lab/hyperflare-ampere-ada-recipes/pull/6
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
