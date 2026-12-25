# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Basalt

## Resumen
NemoChonk-Nano-95B-A7B-Preview-Basalt es un paquete cuantizado de un solo archivo (formato Basalt v8) del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por Xylolabs el 20 de diciembre de 2026. El modelo base es un mixto de expertos (MoE) de Mistral 5 Nano con 95,2B parametros totales y 6,7B activos, desarrollado conjuntamente por Mistral y NVIDIA dentro de la Nemotron Coalition. El paquete Basalt preserva los expertos enrutados en MXFP4 nativo, el codificador de vision Pixtral y el drafter MTP, y cuantiza a OBS MXFP8 (type 46) la atencion densa, GDP, SDSA, expertos compartidos y lm_head. La ventaja diferencial de esta variante es su empaquetado optimizado para GPUs NVIDIA Blackwell (sm_120/sm_121), con un archivo de 59,21 GB que reporta un KL medio de 0,003638 y un 97,46% de Top-1 frente al checkpoint original MXFP4+BF16. Es relevante ahora porque permite desplegar un modelo multimodal frontier de 95B en un unico equipo Blackwell (H200 o DGX Spark), con ventana de 1M tokens y un throughput medido de 46,1 tok/s con MTP en GB10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixto de expertos (MoE) con encoder de vision Pixtral y drafter MTP |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP4 nativo (expertos enrutados), OBS MXFP8 type 46 (atencion densa, GDP, SDSA, expertos compartidos, lm_head); existentes tambien GGUF, NVFP4, MLX 4/3/2-bit, Sushi y Strata |
| Idiomas soportados | Aproximadamente 50 (segun la model card del modelo base); no se detalla la lista |
| Licencia | Mistral 5 Ecosystem Open-Weight License (other) |
| Formato de pesos | Basalt v8 (.basalt); tamanos alternativos en GGUF, NVFP4, MLX y Sushi |

## Arquitectura y entrenamiento
El modelo base es un transformer Mixto de Expertos (MoE) de 95,2B parametros con 6,7B activos por token, que combina atencion densa, atencion dispersa SDSA, GDP, expertos compartidos y expertos enrutados. Incluye un encoder de vision Pixtral que habilita modalidad image-text-to-text, un vocabulario de tokenizador n4-v6 de aproximadamente 262k entradas y un drafter MTP (Multi-Token Prediction) para decodificacion especulativa. La cuantizacion Basalt es obra de Xylolabs: mantiene los expertos enrutados en MXFP4 y aplica una cuantizacion OBS MXFP8 solo a los pesos densos y de cabecera, lo que explica el poco degradamiento de la distribucion de predicciones reportado.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Si se informa que Mistral 5 Nano Preview es el primer modelo preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition. La variante Basalt no modifica la arquitectura: solo reempaqueta los pesos usando el runtime basalt (repo github.com/jesdga95/basalt) que se sirve por CLI.

## Capacidades
- Generacion de texto multilingue en aproximadamente 50 idiomas.
- Razonamiento de multiples pasos con esfuerzo configurable (low, high, max; por defecto high).
- Entrada multimodal: imagenes y texto como entrada, salida solo texto (encoder Pixtral).
- Contexto extendido de 1M tokens para documentos largos y sesiones agenticas prolongadas.
- Modo de decodificacion especulativa via drafter MTP opcional (flag --spec).
- Vision dinamica configurable al servir (--vision dynamic).
- Generacion de codigo y tareas de copiloto (uso recomendado por el autor).
- No se menciona explicitamente soporte de tool calling, function calling ni razonamiento agentico con herramientas en la informacion disponible, aunque si se recomienda para flujos agenticos por la ventana de 1M tokens.

## Casos de uso
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con historial muy largo gracias a su ventana de 1M tokens, manteniendo contexto de incidencias previas sin resumir.
- Copilotos de codigo en produccion: con 6,7B activos y soporte de esfuerzo max para tareas complejas, puede integrarse en asistentes de IDE o revisiones de codigo en un unico servidor H100/H200.
- Resumen de documentos extensos: informes anuales, expedientes o libros completos caben en una unica pasada de 1M tokens, con esfuerzo high por defecto.
- Analisis de imagenes tecnicas: al combinar Pixtral con el encoder MXFP4 preservado, puede usarse en extraccion de texto y descripcion de capturas en flujos de produccion.
- Traduccion y localizacion: el modelo cubre aproximadamente 50 idiomas con un tokenizador n4-v6 de ~262k entradas, util para pipelines multilingues.
- Investigacion local con fine-tuning: el paquete Basalt, junto a las variantes MLX 4/3/2-bit y GGUF, permite experimentar en equipos Blackwell o Apple Silicon sin acceso a cluster.
- Servicios de alto volumen con coste controlado: la relacion de 95,2B totales / 6,7B activos reduce el coste por token frente a modelos densos del mismo convergente, y el throughput de 46,1 tok/s con MTP en GB10 hace viable el despliegue en edge.

## Benchmarks y rendimiento
La informacion disponible no incluye benchmarks clasicos tipo MMLU, HumanEval o GSM8K. Se ofrecen metricas de fidelidad de la cuantizacion frente al checkpoint original MXFP4+BF16 (medidas en H200 sobre ventanas de 512 tokens):

| Metrica | Valor |
|---|---|
| Tamanio en disco | 59,21 GB |
| KL WikiText-2 | 0,003459 |
| KL Mistral v15 chat | 0,002565 |
| KL held-out text | 0,004891 |
| KL medio | 0,003638 |
| Top-1 coincidencia | 97,46% |
| Checks greedy (DGX Spark GB10) | 7/7 |
| Throughput sin especulacion (GB10, sm_121) | 27,5 tok/s |
| Throughput con MTP (GB10, sm_121) | 46,1 tok/s |

El autor remite a BENCHMARKS.md y accuracy-by-size.csv del repositorio para comparaciones frente a RTN MXFP8.

## Requisitos de hardware
- VRAM estimada: el archivo Basalt ocupa 59,21 GB; se recomienda GPU Blackwell con 64 GB+ de VRAM o memoria unificada.
- GPU recomendadas: NVIDIA H100 o H200 (mejor H200 para medir fidelidad) segun la model card base; NVIDIA DGX Spark con GB10 sm_121 para edge.
- Consumer GPU: no cabe en RTX 4090 (24 GB). Las variantes MLX 4/3/2-bit y Sushi/Strata permiten reducir huella en Apple Silicon y GPUs consumer con menos memoria.
- Opciones de despliegue: runtime basalt (`basalt serve NemoChonk-Nano-95B-A7B-Preview-MXFP4.basalt --vision dynamic`); variantes GGUF para llama.cpp/Ollama, NVFP4 para CUDA Blackwell, MLX 4/3/2-bit para Apple Silicon y Sushi/Strata como alternativas de empaquetado.
- Latencia y throughput medidos: 27,5 tok/s sin especulacion y 46,1 tok/s con MTP en GB10; no se reportan cifras en H100/H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Basalt (este) | 95,2B / 6,7B activos | 1M | Texto e imagen | Mistral 5 Ecosystem Open-Weight | Empaquetado Basalt MXFP8 para Blackwell, 59,21 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / 6,7B activos | 1M | Texto e imagen | Mistral 5 Ecosystem Open-Weight | Checkpoint original MXFP4+BF16 |
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GGUF | 95,2B / 6,7B activos | 1M | Texto e imagen | Mistral 5 Ecosystem Open-Weight | Variante para llama.cpp/Ollama |
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-NVFP4 | 95,2B / 6,7B activos | 1M | Texto e imagen | Mistral 5 Ecosystem Open-Weight | Variante NVFP4 para CUDA Blackwell |

## Limitaciones y advertencias
- Licencia restrictiva: Mistral 5 Ecosystem Open-Weight License, con obligaciones de atribucion en NOTICE; revisar terminos antes de uso comercial en produccion.
- No orientado a decisiones de alto riesgo sin revision humana: la model card excluye explicitamente diagnostico medico, asesoramiento legal y decisiones criticas.
- Solo salida de texto: el modelo acepta imagenes, pero no genera imagen ni audio.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el alto ratio de parametros activos (6,7B de 95,2B) implica capacidad latente muy superior al coste, pero el comportamiento real depende del esfuerzo de razonamiento configurado.
- Fidelidad cuantizada: aunque el Top-1 reportado es 97,46%, existe una deriva residual (KL medio 0,003638) frente al checkpoint original.
- Rendimiento medido solo en H200 y GB10; no hay datos de latencia en H100 ni de, por ejemplo, throughput con batch alto.
- No se enumeran los 50 idiomas soportados; no hay garantia de cobertura uniforme.
- Formato Basalt dependiente del runtime basalt; no se ha validado integracion con vLLM, TGI u otros servidores.
- Repositorio oficial con pocos enlaces externos y solo 2 "likes"; modelo en fase Preview, por lo que la API puede cambiar entre revisiones.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante GGUF: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-NVFP4
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit
- Variante MLX 2-bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit
- Variante Sushi: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi
- Variante Sushi-STQ-1.75bpw: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw
- Variante Strata: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Strata-tt-model
- Runtime Basalt: https://github.com/jesdga95/basalt
- Repo Tensix BFP GPTQ (autores): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: LICENSE.md dentro del repositorio Hugging Face
- Modelo de Mistral en Hugging Face: https://huggingface.co/mistralai
