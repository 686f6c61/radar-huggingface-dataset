# thelogicalgate/Qwen4-35B-A3B-WSQ-Cal-T1

## Resumen

Qwen4-35B-A3B-WSQ-Cal-T1 es una cuantización calibrada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario thelogicalgate. Se trata de un empaquetado orientado exclusivamente a Apple Silicon que emplea el método WSQ-Cal (Weight-Sparsity Quantization con calibración de activaciones) para comprimir los bancos de expertos del bloque MoE a 2,65 bits, manteniendo el tronco denso, la atención, los expertos compartidos, el cabezal de borrador MTP y el codificador de visión en 8 bits y BF16 respectivamente. El resultado es un artefacto de 29,4 GB que ocupa unos 16,9 GiB de RAM activa con contexto de 64K, lo que permite ejecutar un modelo de 35B parámetros totales en Macs de 24 GB.

La relevancia de esta ficha radica en que no es un modelo entrenado desde cero, sino un derivado cuantizado de un modelo base que no está documentado en la información proporcionada. El autor declara una retención de calidad del 101,4 % frente a una referencia MLX de 8 bits y una divergencia KL media de 0,119 en 40 capas retenidas, con una mejora del 17,9 % respecto a la variante WSQ sin calibración. Todo ello sin cambios en el formato de pesos ni sobrecoste en tiempo de ejecución, siempre que se instale el plugin nativo `wsq.dylib`.

El modelo hereda la licencia Apache-2.0 del modelo base y se distribuye con la librería MLX para macOS arm64. Es importante señalar que el plugin necesario para decodificar los pesos es un binario precompilado de código cerrado, lo que introduce un riesgo de cadena de suministro que el propio autor advierte explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con vision encoder Qwen3-VL ViT y cabezal MTP |
| Parametros totales | 35B (según nombre; recuento no verificado) |
| Parametros activos | A3B (aproximadamente 3B activos, según nombre; no verificado) |
| Longitud de contexto | 64K (medido en RAM activa); máximo nativo no disponible |
| Tipos de cuantizacion | WSQ-Cal 2,65 bits en bancos MoE enrutados; 8 bits g64 en tronco denso, atención, GDN, expertos compartidos, lm_head y MTP; BF16 en visión, embeddings, routers y norms; 4 bits g32 en tabla n-gram |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería MLX; requiere plugin `wsq.dylib` para decodificar) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 120 bancos de expertos enrutados, según se deduce de la model card del derivado. La cuantización WSQ-Cal comprime esos 120 bancos a 2,65 bits mediante optimización de pesos calibrada con activaciones, mientras que las capas sensibles (atención densa, GDN, expertos compartidos, lm_head y el cabezal MTP) se mantienen en 8 bits con grupo de 64, y el codificador de visión, embeddings, routers y normas permanecen en BF16. El tronco efectivo resultante es de 3,59 bits por peso.

La innovación principal es la calibración de activaciones: frente a la variante WSQ sin datos, WSQ-Cal reduce la divergencia KL media en 40 capas retenidas entre un 13 % y un 23 %, manteniendo compatibilidad total con el mismo plugin `wsq.dylib` y sin cambios de formato ni sobrecoste en tiempo de ejecución. El paquete incluye además una tabla n-gram de 4 bits (12,8 GB) mapeada en CPU bajo demanda, que no consume VRAM de GPU salvo que se active la opción de PLE en GPU. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline declarado es image-text-to-text, con codificador de visión BF16 completo.
- Procesamiento de imágenes: incluye el ViT Qwen3-VL en BF16 (0,89 GB, más 0,83 GiB de RAM activa), desactivable con `--no-vision`.
- Tool calling: el autor reporta un 100 % de éxito en ToolCall en su conjunto de 376 ítems.
- Decodificación especulativa nativa: incorpora un cabezal MTP en 8 bits g64 para decodificación especulativa exacta en MLX-Serve.
- Razonamiento multi-paso y uso como agente: no documentado explícitamente en la información disponible, aunque el soporte de tool calling lo hace viable.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible en la información proporcionada; la model card no menciona etiquetas think.

## Casos de uso

- Asistente local en Mac con 24 GB de RAM: el modelo cabe con 16,9 GiB de RAM activa a 64K de contexto, lo que permite mantener conversaciones largas y multimodales en un equipo de sobremesa sin GPU dedicada.
- Análisis de documentos con imágenes: al incluir un codificador de visión BF16, puede procesar capturas, diagramas o páginas escaneadas junto con texto en un mismo prompt, útil para extracción de información estructurada.
- Automatización de tareas con tool calling: el 100 % reportado en ToolCall permite integrarlo en flujos donde el modelo debe invocar funciones externas, como consultas a APIs o ejecución de comandos controlados.
- Generación de código asistida en local: un modelo de 35B con aproximadamente 3B activos ofrece un equilibrio entre calidad y velocidad (191 t/s en decodificación con MTP en M5 Max) adecuado para autocompletado y revisión en el editor.
- Prototipado de agentes multimodales: la combinación de visión, tool calling y contexto de 64K permite construir agentes que razonan sobre pantallas, imágenes y texto en entornos de investigación.
- Inferencia de bajo consumo en Apple Silicon: con 2.831 t/s de prefill a 16K y 191 t/s de decode, es adecuado para servir peticiones interactivas en un Mac Studio o MacBook Pro de gama alta.
- Evaluación de técnicas de cuantización: el paquete incluye métricas de KL y retención de calidad, lo que lo convierte en un caso de estudio para investigadores que comparan WSQ-Cal con otras cuantizaciones.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor y comparan las tres variantes WSQ-Cal entre sí y con una referencia MLX de 8 bits. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | WSQ-Cal-T2 | WSQ-Cal-T1 | WSQ-Cal-T0 |
|---|---|---|---|
| Precision MoE | 3,15 bits | 2,65 bits | 2,15 bits |
| bpw efectivo del tronco | 4,05 | 3,59 | 3,13 |
| Tamano en disco | 31,5 GB | 29,4 GB | 27,4 GB |
| RAM activa a 64K | 19,5 GiB | 16,9 GiB | 15,5 GiB |
| KL media (40 capas) | 0,071 | 0,119 | 0,197 |
| Calidad retenida | 102,8 % | 101,4 % | 100,5 % |
| Prefill 16K (v1.0.3) | 2.896 t/s | 2.831 t/s | 2.732 t/s |

Datos adicionales del autor para T1: 191 t/s en decodificación a 16K con MTP en un M5 Max de 40 GPU, 99 % en ARC y 100 % en ToolCall sobre 376 ítems en vivo.

## Requisitos de hardware

- RAM activa estimada: 16,9 GiB con contexto de 64K sin visión; añadir 0,83 GiB si se carga el codificador de visión.
- Almacenamiento: 29,4 GB en disco (15,8 GB de tronco LM, 0,89 GB de visión BF16, 12,8 GB de tabla n-gram).
- GPU compatibles: Apple Silicon M1 a M5; el autor reporta pruebas en M5 Max de 40 GPU. No se mencionan GPU NVIDIA ni AMD.
- Cabe en Macs de 24 GB de RAM según el autor; en equipos de 16 GB se recomienda `--no-vision` para recuperar 0,83 GiB.
- Despliegue: MLX-Serve v26.12.4 o v26.12.2 con el plugin `wsq.dylib v1.0.3` instalado; sin el plugin, MLX-Serve no puede decodificar los bancos de expertos WSQ.
- Latencia y throughput: 2.831 t/s de prefill a 16K y 191 t/s de decode a 16K con MTP en M5 Max de 40 GPU.
- La tabla n-gram de 4 bits se mapea en CPU bajo demanda y no consume VRAM de GPU salvo que se active `--ple-gpu`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-WSQ-Cal-T1 | 35B totales / ~3B activos | 64K medido | 2,65 bits MoE / 8 bits tronco | Apache-2.0 | Hugging Face, requiere plugin |
| Qwen4-35B-A3B-WSQ-Cal-T2 | 35B totales / ~3B activos | 64K medido | 3,15 bits MoE / 8 bits tronco | Apache-2.0 | Hugging Face, requiere plugin |
| Qwen4-35B-A3B-WSQ-Cal-T0 | 35B totales / ~3B activos | 64K medido | 2,15 bits MoE / 8 bits tronco | Apache-2.0 | Hugging Face, requiere plugin |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | BF16 | Apache-2.0 | Hugging Face |

No se dispone de información sobre modelos comparables de otros fabricantes con el mismo tamaño y tarea en la documentación proporcionada.

## Limitaciones y advertencias

- El plugin `wsq.dylib` es un binario nativo precompilado de código cerrado, no construido desde fuentes; el autor advierte que se instala y ejecuta bajo el propio riesgo del usuario.
- Sin el plugin con la versión exacta de MLX-Serve, el modelo no puede cargarse; la compatibilidad está limitada a v26.12.4 y v26.12.2 en macOS arm64.
- La cuantización a 2,65 bits en los bancos MoE introduce pérdida de calidad medible: KL media de 0,119 frente a la referencia de 8 bits, aunque el autor reporta una retención del 101,4 % en su conjunto de evaluación.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación específico del modelo base.
- El modelo base Qwen4-35B-A3B no está documentado en la información proporcionada, por lo que se desconocen sus datos de entrenamiento y limitaciones originales.
- Uso comercial permitido por la licencia Apache-2.0, pero la dependencia de un binario cerrado puede ser incompatible con políticas de seguridad corporativas.
- El rendimiento reportado corresponde a un M5 Max de 40 GPU; en equipos inferiores el throughput será menor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-Cal-T1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante T2: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-Cal-T2
- Variante T0: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-Cal-T0
- Variante WSQ sin calibración: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-T1
- Variante Swift: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T1
- Repositorio del plugin: https://github.com/thelogicalgate/wsq-mlx-serve
- Release v1.0.3 para MLX-Serve 26.12.4: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.4
- Release v1.0.3 para MLX-Serve 26.12.2: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.2
- Guía de instalación para agentes: https://github.com/thelogicalgate/wsq-mlx-serve/blob/main/AGENT_INSTALL.md
- MLX-Serve: https://github.com/ddalcu/mlx-serve
- Analisis VirusTotal del plugin v1.0.0: https://www.virustotal.com/gui/file/78f805b8476de41a19bdf8fe527afc3cdcfb3cc464ce355aa42ffb4362ab1c15
