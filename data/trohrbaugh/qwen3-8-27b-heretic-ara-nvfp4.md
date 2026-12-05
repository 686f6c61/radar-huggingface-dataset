# trohrbaugh/Qwen3.8-27B-heretic-ara-NVFP4

## Resumen

Qwen3.8-27B-heretic-ara-NVFP4 es una cuantizacion NVFP4 del modelo trohrbaugh/Qwen3.8-27B-heretic-ara, que a su vez es una version "decensored" (mediante la tecnica Heretic con Arbitrary-Rank Ablation) del modelo Qwen/Qwen3.8-27B. El autor de la cuantizacion es el usuario trohrbaugh, y el modelo base original procede de Qwen (Alibaba). El objetivo de esta version es reducir el peso del checkpoint desde 55,6 GB en BF16 hasta 32,9 GB manteniendo la mayor fidelidad posible respecto al modelo BF16 de referencia, medida mediante divergencia KL a nivel de token.

La receta de cuantizacion es mixta: pesos NVFP4 (E2M1 con escalas FP8 por cada 16 elementos y escala global FP32) en las capas MLP de 48 de las 64 capas, FP8 en bloque [128,128] en las 16 capas MLP mas sensibles, y BF16 en atencion, Gated DeltaNet, embeddings, LM head, encoder de vision y cabeza MTP. Las activaciones se mantienen en BF16 (esquema W4A16), lo que en Blackwell implica usar el kernel Marlin weight-only de vLLM en lugar de los tensor cores FP4 nativos.

El modelo esta pensado para servirse con vLLM en una unica GPU Blackwell de 96 GB (probado en RTX PRO 6000 Blackwell Max-Q). Es relevante por dos motivos: por un lado, demuestra una metodologia de cuantizacion guiada por sensibilidad por capa con metricas objetivas de fidelidad (KL 0,0060 frente a BF16, 97,4% de acuerdo top-1); por otro, al estar "abliterated" elimina los rechazos del modelo original (0/100 frente a 99/100), lo que condiciona fuertemente su uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion "gated" y Gated DeltaNet (atencion lineal), cabeza MTP (multi-token prediction) y encoder de vision |
| Parametros totales | 21.364.142.832 (dato real de safetensors; el nombre comercial "27B" no coincide con el recuento) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (con opcion de extension mediante YaRN) |
| Tipos de cuantizacion | NVFP4 W4A16 con GPTQ en MLP de 48 capas; FP8 bloque [128,128] con activaciones FP8 dinamicas por token en 16 capas MLP; BF16 en atencion, Gated DeltaNet, embeddings, LM head, vision y MTP |
| Idiomas soportados | no disponible (la model card menciona prompts en chino e ingles en el conjunto de calibracion) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato compressed-tensors `mixed-precision` (libreria vllm) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura hibrida que combina atencion "gated" con Gated DeltaNet (atencion lineal), lo que reduce el coste computacional en contextos largos frente a un transformer de atencion completa. Incluye ademas una cabeza MTP (multi-token prediction) utilizable para decodificacion especulativa, y un encoder de vision que habilita la entrada image-text-to-text. El checkpoint cuantizado mantiene en BF16 todas las capas sensibles (atencion, DeltaNet, embeddings, LM head, vision y MTP) y solo aplica 4 bits a las MLP.

El proceso de cuantizacion se guio por divergencia KL exacta a nivel de token frente al modelo BF16, con evaluacion teacher-forced sobre 157.241 tokens de respuestas en modo thinking del propio modelo BF16 (razonamiento, matematicas, codigo, chino, agentes y creatividad). Los Hessianos GPTQ y los rangos de activacion se obtuvieron de un conjunto de calibracion independiente de 178 respuestas thinking-mode, incluyendo turnos de tool calling, sin solapamiento con el texto de evaluacion. Se compararon seis recetas: la elegida (W4A16 GPTQ en MLP con las 16 capas mas sensibles en FP8) alcanza KL 0,0060 y 97,4% de acuerdo top-1, frente a 0,0429 y 92,6% de la peor candidata. El analisis de sensibilidad por capa mostro que las capas 0-22 apenas importan, las 23-62 importan de forma creciente y la capa 63 es la mas critica. El modelo BF16 subyacente se obtuvo aplicando Heretic con Arbitrary-Rank Ablation entre las capas 26 y 56, con pesos de preservacion de comportamiento bueno de 0,9432 y de direccionamiento del mal comportamiento de 0,0009.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo thinking controlable mediante `chat_template_kwargs.enable_thinking`.
- Razonamiento matematico y generacion de codigo (el conjunto de evaluacion incluye prompts de matematicas y codigo).
- Entrada de imagen y video a traves del encoder de vision en BF16 (pipeline image-text-to-text), aunque el autor indica que no se ha probado con esta build.
- Tool calling y function calling: compatible con `--enable-auto-tool-choice` y parser `qwen3_xml` en vLLM.
- Capacidades agenticas: el conjunto de calibracion incluye turnos de tool calling y prompts agenticos.
- Decodificacion especulativa mediante la cabeza MTP en BF16 (hasta 3 tokens especulativos en la configuracion probada).
- Capacidades multilingues: se mencionan prompts en chino e ingles; el resto de idiomas no esta documentado.
- Comportamiento "decensored": el modelo BF16 base reduce los rechazos de 99/100 a 0/100 frente al Qwen original.

## Casos de uso

- Razonamiento agentico con tool calling: el modelo soporta el parser `qwen3_xml` y modo thinking, lo que permite construir agentes que planifican, invocan funciones y encadenan pasos con contexto de hasta 262.144 tokens.
- Analisis de documentos largos: la ventana de 262.144 tokens y la atencion lineal Gated DeltaNet permiten procesar informes, expedientes o bases de codigo extensas en una sola pasada sin truncar.
- Asistencia a la programacion en produccion: el soporte de tool calling y la cabeza MTP para decodificacion especulativa lo hacen apto para integrarse en pipelines de CI/CD y asistentes de IDE con baja latencia de generacion.
- Procesamiento de imagenes y video con texto asociado: el encoder de vision en BF16 permite tareas de image-text-to-text como descripcion, extraccion de informacion o respuesta a preguntas sobre contenido visual (siempre que se valide esta build, no probada por el autor con vision).
- Investigacion sobre cuantizacion: la receta documentada con metricas KL y sensibilidad por capa sirve como referencia reproducible para estudiar el impacto de NVFP4 y FP8 mixtos en modelos hibridos.
- Generacion creativa sin filtros: el caracter abliterated lo hace adecuado para entornos de investigacion que requieren respuestas sin rechazos, siempre con supervision humana y en contextos controlados.
- Despliegue en una unica GPU de 96 GB: con unos 30 GiB de pesos y una cache KV de 875.964 tokens al 0,92 de utilizacion, permite servir hasta 3,3 peticiones concurrentes a contexto completo en una RTX PRO 6000 Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La unica metrica de rendimiento publicada es la fidelidad de la cuantizacion respecto al modelo BF16:

| Receta | KL vs BF16 | Acuerdo top-1 |
|---|---|---|
| NVFP4 W4A4 en todas las lineales, round-to-nearest | 0,0429 | 92,6% |
| NVFP4 W4A16 en todas las lineales, GPTQ | 0,0129 | 96,2% |
| NVFP4 W4A4 solo en MLP, GPTQ | 0,0198 | 95,0% |
| NVFP4 W4A16 solo en MLP, round-to-nearest | 0,0121 | 96,1% |
| NVFP4 W4A16 solo en MLP, GPTQ | 0,0089 | 96,8% |
| Este modelo (MLP W4A16 GPTQ + 16 capas MLP en FP8) | 0,0060 | 97,4% |

Ademas, el modelo BF16 base presenta KL 0,0535 frente a Qwen/Qwen3.8-27B y 0/100 rechazos frente a 99/100 del original. El autor advierte que esta KL no es directamente comparable con la KL de la cuantizacion, que se mide contra el modelo Heretic.

## Requisitos de hardware

- VRAM estimada: unos 30 GiB de pesos en GPU; el repo ocupa 32,9 GB en disco.
- GPU probada: una RTX PRO 6000 Blackwell Max-Q (sm_120, 96 GB). El autor indica que otras GPU NVIDIA compatibles con los kernels Marlin FP4 y CUTLASS FP8 block de vLLM deberian funcionar, pero solo se ha validado esa.
- No cabe en GPU de consumo de 24 GB; requiere al menos una GPU profesional de 48-96 GB para el checkpoint completo con cache KV razonable.
- Despliegue: vLLM 0.33.0 es la opcion probada; no se ha probado la carga con Transformers. No se menciona soporte de llama.cpp, Ollama ni TGI para este formato compressed-tensors.
- Cache KV: 875.964 tokens con el 0,92 de utilizacion de memoria por defecto, suficiente para 3,3 peticiones concurrentes a 262.144 tokens.
- Latencia y throughput: no disponibles como cifras; el autor senala que la decodificacion esta limitada por memoria y se beneficia del ahorro de ancho de banda de 4 bits, mientras que lotes muy grandes o prefills largos son mas lentos que con matematica FP4 nativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-heretic-ara-NVFP4 (este) | 21.364.142.832 | 262.144 | NVFP4/FP8 mixto, BF16 activaciones | apache-2.0 | Hugging Face, vLLM |
| trohrbaugh/Qwen3.8-27B-heretic-ara (BF16) | no disponible | 262.144 (heredado) | BF16 | apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (original) | no disponible | 262.144 (heredado) | BF16 | apache-2.0 | Hugging Face |

La comparativa se limita a las tres variantes documentadas en la informacion disponible; no se aportan datos de benchmarks que permitan comparar rendimiento con modelos de otros fabricantes.

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": elimina deliberadamente los rechazos (0/100), por lo que puede producir contenido inapropiado, danino o ilegal sin filtros. Requiere moderacion externa y supervision humana en produccion.
- La licencia apache-2.0 permite uso comercial, pero el comportamiento decensored puede incumplir politicas de plataformas o normativas sectoriales; la responsabilidad recae en el desplegador.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion anade una divergencia KL de 0,0060 y un 2,6% de desacuerdo top-1 respecto al BF16.
- La cuantizacion solo se ha probado en una GPU (RTX PRO 6000 Blackwell); el soporte en otras GPU es teorico.
- La entrada de imagen y video usa el encoder de vision sin cuantizar pero no se ha probado con esta build; la carga con Transformers tampoco se ha validado.
- vLLM emite el aviso "Your GPU does not have native support for FP4 computation" al cargar; es un mensaje del kernel Marlin que no comprueba la GPU y no indica un fallo.
- YaRN es estatico en vLLM y se aplica a todas las peticiones; activarlo solo cuando se necesite contexto superior a 262.144 tokens.
- Idiomas soportados no documentados formalmente; solo se evidencia chino e ingles en el material de calibracion.
- La carpeta `reproduce/` reconstruye el modelo BF16, no esta cuantizacion; sus sumas SHA256 corresponden a los pesos BF16.
- El nombre comercial "27B" no coincide con los 21.364.142.832 parametros reales del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara-NVFP4
- Modelo base BF16: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Heretic (repositorio): https://github.com/p-e-w/heretic
- Heretic Arbitrary-Rank Ablation (PR): https://github.com/p-e-w/heretic/pull/211
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
