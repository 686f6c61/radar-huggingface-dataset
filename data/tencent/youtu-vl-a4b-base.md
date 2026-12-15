# tencent/Youtu-VL-A4B-Base

## Resumen

Youtu-VL-A4B-Base es un modelo multimodal nativo de tipo MoE (mixture of experts) desarrollado por Tencent, publicado en Hugging Face bajo el identificador `tencent/Youtu-VL-A4B-Base`. La model card lo presenta como el checkpoint base de la familia Youtu-VL 2.0, con el nombre interno `Youtu-VL2.0-32B-A4B-Base`: 32.000 millones de parametros totales y aproximadamente 4.000 millones activados por token, preentrenado sobre 15,2 billones de tokens con un curriculo de contexto que se extiende hasta 256K.

El modelo integra un codificador visual Qwen3-VL ViT con un decoder MoE de 48 capas, atencion hibrida (3 KDA por cada gated DSA) y una memoria parametrica denominada Text-selective Engram de unos 8.000 millones de valores de consulta. Su interes radica en combinar capacidades de texto y vision en un unico modelo de 32B totales con coste de inferencia cercano al de un modelo de 4B activos, lo que lo hace competitivo en benchmarks de codigo y matematicas frente a modelos mucho mayores.

Al tratarse de un checkpoint base, no esta alineado para chat ni instrucciones: esta pensado para continuacion de texto y evaluacion few-shot, aunque se incluye una plantilla `chat_template.jinja`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `YoutuVLMoEForConditionalGeneration` (transformer MoE multimodal) |
| Parametros totales | 32B (metadatos del Hub: 40.452.449.392) |
| Parametros activos | ~4B por token |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; no se listan cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | `youtu-vl` (categoria `other`, con LICENSE.txt propio) |
| Formato de pesos | safetensors, con codigo de modelado personalizado (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

El decoder consta de 48 capas con tamano oculto de 2.048 y vocabulario de 129.280 tokens. La atencion es hibrida: tres capas KDA (kernelized/linear attention) por cada capa con gated DSA, junto con un Gated Residual de cuatro flujos. La primera capa usa un FFN denso; las posteriores enrutan cada token a 8 de 128 expertos y seleccionan expertos compartidos segun la modalidad. El modulo MMoE mantiene el pool de expertos enrutados compartido entre modalidades, pero particiona los expertos compartidos siempre activos por modalidad, y el Modality-aware Quantile Balancing mantiene estados de bias e histogramas separados para texto y vision sin perdidas auxiliares. La memoria Text-selective Engram anade memoria de n-gramas hasheados solo en posiciones de texto (unos 8B de valores de consulta) y anula su residual en posiciones visuales. El codificador visual es un Qwen3-VL ViT preentrenado con un patch merger 2x2.

El preentrenamiento emplea 15,2 billones de tokens con un curriculo multi-etapa y extension progresiva de contexto hasta 256K. No se indica en la informacion disponible si hubo RLHF, DPO u otras fases de alineacion; al ser un modelo base, lo esperable es que no las incluya.

## Capacidades

- Generacion de texto y continuacion few-shot en modo base (sin alineacion conversacional).
- Comprension de imagen y texto (pipeline `image-text-to-text`): descripcion, VQA, OCR, graficos, diagramas y razonamiento visual.
- Razonamiento matematico y cientifico en texto y en multimodal (GSM8K, MATH, WeMath, MathVista).
- Generacion de codigo y comprension de repositorios (HumanEval+, MBPP+, LiveCodeBench, CRUXEval, RepoBench).
- Contexto largo real de hasta 256K tokens, con rendimiento medido en RULER, LongBench v2 y MRCR v2.
- Capacidades multilingues parciales: hay benchmarks en chino (MMBench-CN, OCRBench v2 CN, MGSM), pero no se publica lista oficial de idiomas.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada (es un modelo base).
- Capacidades de vision, audio o modo de razonamiento explicito: vision si; audio y thinking mode no disponibles.

## Casos de uso

- Extraccion de informacion de documentos escaneados: el modelo combina OCR (50,48 en OCRBench v2 EN, 59,33 en CN) con comprension de layout y contexto de 256K para procesar expedientes completos en una sola pasada.
- Analisis de graficos y tablas financieras: con 87,44 en ChartQA y 58,30 en CharXiv-RQ, es adecuado para responder preguntas sobre informes con figuras y series temporales.
- Asistente de codigo sobre repositorios: su ventana de 256K y los resultados en RepoBench (30,98) y CRUXEval (77,13) permiten tareas de continuacion y comprension de codigo en proyectos grandes, siempre con ajuste fino o few-shot.
- Razonamiento matematico asistido por imagen: problemas de geometria o diagramas (WeMath 50,00, AI2D 88,89) en entornos educativos, con la advertencia de que al ser base requiere prompting few-shot.
- Analisis de imagenes medicas o industriales como base para fine-tuning: el checkpoint base sirve de punto de partida para especializacion supervisada en dominios con datos propietarios.
- Procesamiento de corpus largos para investigacion: evaluacion de recuperacion y razonamiento sobre 128K-256K tokens (MRCR v2 28,58 en el tramo 128K-256K) para tareas de sintesis documental.
- Base para destilacion o investigacion en arquitecturas MoE multimodales: sus innovaciones (MMoE, Quantile Balancing, Engram) son relevantes para equipos que estudian enrutamiento eficiente.

## Benchmarks y rendimiento

Resultados de texto (checkpoints base, protocolo comun del informe tecnico):

| Benchmark | Shots | Qwen3.5 35B-A3B | MiMo-V2.5 310B-A15B | DeepSeek-V4-Pro 1.6T-A49B | Youtu-VL 2.0 32B-A4B |
|---|---:|---:|---:|---:|---:|
| MMLU-Pro | 5 | 65,01 | 66,26 | 67,11 | 72,06 |
| MMLU | 5 | 82,83 | 86,22 | 90,06 | 84,93 |
| MMMLU | 5 | 74,54 | 79,09 | 86,48 | 77,16 |
| GPQA | 5 | 47,10 | 47,99 | 55,36 | 47,32 |
| GSM8K | 8 | 86,13 | 91,74 | 91,96 | 86,50 |
| MATH | 4 | 52,18 | 53,98 | 63,22 | 56,32 |
| HumanEval+ | 0 | 54,88 | 26,83 | 61,00 | 71,34 |
| MBPP+ | 3 | 80,95 | 83,07 | 84,13 | 88,10 |
| LiveCodeBench v6 | 3 | 11,43 | 10,29 | 12,00 | 14,86 |
| CRUXEval | 1 | 71,94 | 72,63 | 69,88 | 77,13 |
| Media (20 benchmarks) | | 59,91 | 60,03 | 66,52 | 61,96 |

Resultados multimodales (seleccion):

| Benchmark | Qwen3.5 35B-A3B | InternVL3.5 241B-A28B | MiMo-V2.5 310B-A15B | Youtu-VL 2.0 32B-A4B |
|---|---:|---:|---:|---:|
| AI2D | 88,08 | 86,69 | 85,23 | 88,89 |
| WeMath | 41,33 | 39,81 | 45,14 | 50,00 |
| MMMU | 64,06 | 59,56 | 65,56 | 60,06 |
| MathVista | 69,50 | 71,60 | 70,00 | 68,20 |
| ChartQA | 86,96 | 73,88 | 87,80 | 87,44 |
| RealWorldQA | 77,12 | 74,77 | 78,56 | 79,61 |
| OCRBench v2 (EN) | 50,74 | 55,13 | 52,00 | 50,48 |
| Media | 63,77 | 60,10 | 63,33 | 63,16 |

Contexto largo:

| Benchmark | Grupo | Qwen3.5 35B-A3B | DeepSeek-V4-Pro 1.6T-A49B | Kimi-K2 1T-A32B | Youtu-VL 2.0 32B-A4B |
|---|---|---:|---:|---:|---:|
| RULER | <=32K | 88,33 | 93,04 | 95,53 | 94,55 |
| RULER | 128K | 87,53 | 93,91 | 90,63 | 88,58 |
| RULER | 256K | 84,70 | 92,78 | 89,76 | 83,94 |
| LongBench v2 | Medium | 32,56 | 40,93 | 38,14 | 43,72 |
| MRCR v2 | 128K-256K | 15,94 | 22,77 | 25,02 | 28,58 |
| Media (9 grupos) | | 55,09 | 61,44 | 62,29 | 61,46 |

## Requisitos de hardware

- Pesos en bfloat16: ~64 GB solo de pesos (el repositorio ocupa 73,7 GB), por lo que se requiere un nodo multi-GPU o una GPU de memoria muy alta.
- Inferencia en BF16: al menos 2x H100 80GB o 2x A100 80GB con tensor parallelism; con cuantizacion a 8 bits cabria en una H100 80GB; en 4 bits (si se generan cuantizaciones GGUF/AWQ) el peso baja a ~16-20 GB y podria caber en una RTX 4090 24GB, aunque no hay cuantizaciones oficiales publicadas.
- En consumer GPU: no cabe en BF16 en ninguna GPU de consumo; solo con cuantizacion agresiva y a costa de perdida de calidad no medida.
- Opciones de despliegue: la model card indica `transformers` con `trust_remote_code=True`; no se mencionan vLLM, TGI, llama.cpp ni Ollama, y la arquitectura personalizada (`youtu_vl_moe`) probablemente requiera soporte especifico.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros (total/activo) | Contexto | Media texto (20 bench) | Media multimodal | Licencia |
|---|---|---|---|---:|---|
| Youtu-VL 2.0 32B-A4B | 32B / ~4B | 256K | 61,96 | 63,16 | youtu-vl (other) |
| Qwen3.5 35B-A3B | 35B / ~3B | no disponible | 59,91 | 63,77 | no disponible |
| MiMo-V2.5 310B-A15B | 310B / 15B | no disponible | 60,03 | 63,33 | no disponible |
| DeepSeek-V4-Pro 1.6T-A49B | 1,6T / 49B | no disponible | 66,52 | no disponible | no disponible |
| InternVL3.5 241B-A28B | 241B / 28B | no disponible | no disponible | 60,10 | no disponible |

Youtu-VL destaca en codigo (HumanEval+ 71,34 frente a 54,88 de Qwen3.5 y 61,00 de DeepSeek-V4-Pro) y en MMLU-Pro (72,06), mientras que queda por detras en conocimiento factual (SimpleQA 10,80) y en razonamiento cientifico de alto nivel (SuperGPQA 34,58). En multimodal se situa en la media del grupo, con ventaja en WeMath y AI2D.

## Limitaciones y advertencias

- Es un modelo base: no esta alineado para seguir instrucciones ni para uso conversacional directo; requiere few-shot, ajuste fino o una fase de alineacion propia.
- Riesgo de alucinacion elevado en conocimiento factual: SimpleQA-Verified 10,80 y SimpleQA interno 25,25, por debajo de todos los comparadores.
- Razonamiento cientifico avanzado limitado: SuperGPQA 34,58 y AGIEval 60,30, claramente inferiores a modelos mayores.
- El contexto de 256K degrada su rendimiento en el tramo mas largo (RULER 256K: 83,94; MRCR 128K-256K: 28,58).
- Licencia `youtu-vl` con terminos propios: es necesario revisar LICENSE.txt antes de cualquier uso comercial; no es una licencia open source estandar.
- Requiere `trust_remote_code=True` y codigo de modelado personalizado, lo que implica revisar el codigo antes de ejecutarlo y verificar compatibilidad con la version de `transformers`.
- No se publica lista de idiomas soportados; el soporte multilingue se infiere de benchmarks en chino e ingles.
- El nombre del repositorio (`A4B`) no coincide con el nombre del informe (`32B-A4B`) y los metadatos del Hub reportan 40.452.449.392 parametros, por encima de los 32B declarados; conviene verificar el conteo real al cargar el modelo.
- No hay cuantizaciones oficiales publicadas ni datos de latencia/throughput.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/Youtu-VL-A4B-Base
- Licencia: https://huggingface.co/tencent/Youtu-VL-A4B-Base/blob/main/LICENSE.txt
- arXiv (referencia citada en los tags): arxiv:2611.40926
- Web de Tencent: https://www.tencent.com/
- No se han encontrado en la busqueda web enlaces adicionales especificos del modelo (paper, blog o demo).
