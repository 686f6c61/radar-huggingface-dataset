# paragonX/Qwen4-35B-A3B-HRNAX-S1

## Resumen

Qwen4-35B-A3B-HRNAX-S1 es una cuantización experimental del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario paragonX bajo el formato propietario `hrnax-v6`. El modelo base es un transformer MoE multimodal de Qwen con 40 capas que combina GatedDeltaNet (atención lineal) en 30 capas y Sparse Attention (QSA) en 10 capas, con 256 expertos enrutados (top-k = 8) más un experto compartido, y un codificador visual de 27 capas. La cuantización empaqueta el modelo completo en 20,397 GiB para inferencia en Apple Silicon mediante el runtime Ferro.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización asimétrica (`SplitT8T6T4`) orientada a Metal 4 y a memorias unificadas de 32 GiB; por otro, advierte de que se trata de un build "experimental / work in progress" con cero descargas y cero likes en el momento de la consulta. El autor reporta métricas concretas (77,78 % en GPQA Diamond, 75,33 % en BFCL) medidas sobre un Apple M5 Max, pero no hay validación independiente.

El nombre comercial del modelo base ("35B-A3B") no coincide con el recuento real de parámetros del repositorio: los safetensors suman 21.008.124.784 parámetros (aproximadamente 21,0 B), presumiblemente porque el empaquetado excluye la tabla PLE externa que se sirve desde disco. Esta discrepancia debe tenerse en cuenta al planificar despliegues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal híbrido: 40 capas (30 GatedDeltaNet + 10 QSA Sparse Attention), Manifold-Constrained Hyper-Connections, Per-Layer Embeddings, 256 expertos enrutados (top-k = 8) + 1 experto compartido, codificador visual de 27 capas |
| Parametros totales | 21.008.124.784 (según safetensors del repo); el nombre del modelo base indica 35B-A3B |
| Parametros activos | top-k = 8 de 256 expertos enrutados más 1 experto compartido (no se publica el recuento exacto de parámetros activos) |
| Longitud de contexto | 131.072 tokens (configuraciones KV Q8 citadas: 1 × 131.072 = 23,11 GiB; 2 × 131.072 = 24,52 GiB) |
| Tipos de cuantizacion | `hrnax-v6`: expertos enrutados `SplitT8T6T4` asimétrico (4,453 bpw), DeltaNet/QSA/experto compartido en T8, cabeza de unembedding Zipf (16K T8 / 232K T4), embeddings INT8 block_128, torre visual BF16 nativa, caché KV Q8, activaciones lineales BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (7 shards, 2.063 tensores, 21.900.877.104 bytes exactos); formato de empaquetado `hrnax-v6` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con una arquitectura híbrida poco habitual: 30 de sus 40 capas usan GatedDeltaNet (atención lineal con estado recurrente) y las 10 restantes usan QSA Sparse Attention. Incorpora Manifold-Constrained Hyper-Connections y Per-Layer Embeddings (PLE). El enrutamiento MoE activa 8 de 256 expertos por token más un experto compartido, y el modelo incluye una torre visual de 27 capas para entrada image-text-to-text.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible: no se indican tokens de entrenamiento, composición del dataset ni si hubo RLHF, DPO u otras fases de alineamiento. Lo que sí se documenta es el proceso de cuantización: un pipeline de PTQ secuencial (`calib_512`) seguido de un refinamiento de escalas "Step 3A" solo continuo, con guarda `>= T6` (cero expertos en 4 bits) en las capas críticas L38–L39. El autor reporta que el refinamiento no introduce bit-flips (`max_logit_delta = 0.000000`, `kl_delta = 0.000000`) y reduce la KL mediana un 19,5 % respecto al PTQ inicial. La torre visual se copia bit-exacta en BF16 desde el modelo original.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Razonamiento de alto esfuerzo (`effort=high`) validado en GPQA Diamond con 77,78 %.
- Tool calling y function calling: BFCL con 75,33 %, 148/150 respuestas terminadas en `tool_calls` y cero truncamientos ni bucles de herramientas.
- Entrada multimodal image-text-to-text mediante la torre visual BF16 de 27 capas.
- Razonamiento multi-paso y uso en agentes (validado con `inspect_ai` sobre endpoint compatible con OpenAI).
- Decodificación especulativa opcional con el drafter `RadixArk/Qwen4-35B-A3B-Dflash2` (no incluido; +0,49 GiB cuantizado a INT8 en carga).
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Modo "thinking": no disponible en la documentación proporcionada.

## Casos de uso

- Evaluación de cuantizaciones en Apple Silicon: el pack está diseñado para correr en Macs de 32 GiB con `--ple-mode mmap` (0,000 GiB de RAM GPU cableada), lo que permite validar recetas de cuantización sobre hardware de consumo sin GPUs dedicadas.
- Asistente conversacional con contexto largo: la ventana de 131.072 tokens y la caché KV Q8 permiten mantener conversaciones o documentos extensos en memoria unificada de 32 GiB.
- Agentes con tool calling: el rendimiento reportado en BFCL (75,33 %, cero bucles) lo hace apto para prototipos de agentes que invocan APIs y funciones Python.
- Razonamiento científico de alta exigencia: GPQA Diamond al 77,78 % sugiere utilidad en preguntas de nivel posgrado de física, química y biología, con `effort=high`.
- Procesamiento de documentos con imágenes: la pipeline image-text-to-text permite extraer y razonar sobre contenido de capturas, diagramas o páginas escaneadas.
- Desarrollo y depuración del runtime Ferro: al ser un build experimental, sirve como banco de pruebas para los kernels Metal 4 NAX y el formato `hrnax-v6`.
- Inferencia de bajo consumo en estación de trabajo: con decodificación especulativa reportada de hasta 257,1 tok/s en M5 Max, es viable para generación interactiva local.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado | RAM pico | Notas |
|---|---|---:|---:|---|
| GPQA Diamond | n = 198, effort=high, 8 × 32K | 77,78 % (154/198 ± 2,96 %) | 27,44 GiB | 0 errores/bucles; 91,1 % en no truncados; 248,5 tok/s medio, 386,0 tok/s pico |
| BFCL | simple_python, live_simple, multiple; n = 150, effort=low, 4 × 32K | 75,33 % (113/150 ± 3,5 %) | 22,48 GiB | 1 m 58 s; 148/150 finish=tool_calls; 0 truncamientos, 0 bucles |
| KL vs referencia FP64 | prose natural, 53 secuencias, PLE Q8 | 0,02843 nats (media) | — | Continuaciones retenidas de prosa y código |
| KL vs referencia FP64 | sealed_256, 131.072 tokens, PLE Q8 | 0,15846 media / 0,01148 mediana; top-1 87,01 %; PPL 21,15 | — | Mejora del 19,5 % en KL mediana frente al PTQ |
| Paridad CPU TwinModel | `hrnax_parity.rs` | KL ~ 2e-5; 100 % argmax | — | Oracle de paridad interno |

No se han publicado resultados de benchmarks del modelo base Qwen4-35B-A3B en la información disponible, por lo que no es posible comparar directamente contra el original.

## Requisitos de hardware

- VRAM/RAM unificada: 20,397 GiB de pesos (21,9 GB en disco) más caché KV Q8; configuraciones de 1 × 131.072 tokens requieren 23,11 GiB y 2 × 131.072 tokens 24,52 GiB.
- La tabla PLE n-gram se sirve desde NVMe (38,148 GiB en BF16 o 19,37 GiB en Q8 opcional) mediante `pread` paralelo con `--ple-mode mmap`, sin ocupar RAM GPU cableada.
- Hardware objetivo: Apple Silicon con Metal 4; el autor reporta pruebas en Apple M5 Max. No se documenta soporte para GPUs NVIDIA, AMD ni ROCm.
- Cabe en Macs de 32 GiB de memoria unificada según el autor; no se indica compatibilidad con equipos de 16 GiB.
- Despliegue: exclusivamente mediante el runtime Ferro (repositorio `paragontasx/ferro`), que expone un endpoint compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Decodificación especulativa opcional con `RadixArk/Qwen4-35B-A3B-Dflash2` (+0,49 GiB en INT8).
- Rendimiento reportado: hasta 257,1 tok/s en decodificación especulativa; 248,5 tok/s medios y 386,0 tok/s pico agregados en GPQA con batching 8 × 32K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HRNAX-S1 | 21,0 B (repo); 35B-A3B nominal | 131.072 | GPQA 77,78 %; BFCL 75,33 % (reportado por el autor) | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B nominal | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | Apache-2.0 (heredada) | no disponible |

No se dispone de datos de benchmarks del modelo base ni de cuantizaciones alternativas en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Build experimental y work in progress: el autor advierte de que las recetas de cuantización, las pasadas de calibración/QAD y las revisiones del pack siguen evolucionando y pueden quedar obsoletas.
- Cero descargas y cero likes en el momento de la consulta: sin validación independiente de las métricas reportadas.
- Dependencia total del runtime Ferro: el formato `hrnax-v6` no es estándar y no se indica compatibilidad con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Discrepancia entre el nombre del modelo (35B-A3B) y el recuento real de parámetros del repo (21,0 B): verificar antes de dimensionar hardware.
- Requiere descargar por separado la tabla PLE (38,148 GiB en BF16 o 19,37 GiB en Q8) desde el release original de Qwen, lo que añade dependencia de red y almacenamiento.
- Idiomas soportados no declarados: riesgo de comportamiento irregular fuera del inglés y el chino.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de factualidad ni de sesgos.
- Las cifras de GPQA y BFCL provienen de `inspect_ai` sobre un único equipo (M5 Max) con temperatura 0 y configuraciones concretas; no son directamente extrapolables a otros entornos.
- Licencia Apache-2.0 permite uso comercial, pero al derivar de un modelo base cuyas condiciones de entrenamiento y datos no se documentan aquí, conviene revisar la licencia y los términos del modelo original antes de producción.
- No se especifican limitaciones de contexto más allá de los 131.072 tokens ni comportamiento en ventanas superiores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paragonX/Qwen4-35B-A3B-HRNAX-S1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Ferro: https://github.com/paragontasx/ferro
- Drafter especulativo opcional: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Inspect AI: https://inspect.ai-safety-institute.org.uk/
- METODOLOGÍA del formato `hrnax-v6`: `METHODOLOGY.md` dentro del repositorio del modelo (https://huggingface.co/paragonX/Qwen4-35B-A3B-HRNAX-S1/blob/main/METHODOLOGY.md)
