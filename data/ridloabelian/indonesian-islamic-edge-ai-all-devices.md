# ridloabelian/Indonesian-Islamic-Edge-AI-All-Devices

## Resumen

`ridloabelian/Indonesian-Islamic-Edge-AI-All-Devices` no es un modelo unico, sino un hub de despliegue publicado en Hugging Face que agrupa una suite de modelos, convertidores, contenedores y benchmarks de IA neuro-simbolica orientada a cumplimiento regulatorio indonesio (RegTech) e Islamic compliance. Lo desarrolla el usuario `ridloabelian` en colaboracion con organizaciones comunitarias de Hugging Face (`litert-community`, `mlx-community`, `onnx-community`, `hugging-science`).

El repositorio funciona como punto de entrada para ejecutar localmente, sin dependencias de APIs en la nube, distintos artefactos adaptados por hardware: modelos en formato ONNX para navegador y CPU, `.litertlm` para Android e iOS, mlx 4-bit para Apple Silicon y un contenedor Docker con un REST API de guards deterministicos. La propuesta tecnica central es un enfoque neuro-simbolico: combinar un LLM generalista con validadores deterministicos (HalalGuard, MuamalahGuard, HisabGuard, LembagaGuard) para tareas de cumplimiento donde el LLM puro obtiene resultados bajos.

La relevancia de este hub es que documenta y hace reproducibles baselines medidos localmente en Apple M4 sobre cuatro benchmarks propios (800 items JSONL), mostrando una brecha de rendimiento entre LLM generalistas y guards deterministicos en dominio regulatorio indonesio. La licencia es Apache 2.0 y el hub esta etiquetado con la libreria `mlx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hub con artefactos heterogeneos: transformers, ONNX, LiteRT-LM y MLX) |
| Parametros totales | no disponible (no hay un unico modelo en el repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); INT4 (LiteRT-LM); ONNX (precision no especificada) |
| Idiomas soportados | id (indonesio), en (ingles), ar (arabe) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX, ONNX, LiteRT-LM (`.litertlm`), contenedor Docker (`cr.hf.co`), JSONL de benchmarks |

## Arquitectura y entrenamiento

El hub no describe una arquitectura unica. Los artefactos enlazados son modelos de terceros reconvertidos y, segun la model card, verificados por el autor: `TamengNusa mmBERT Guard ONNX` (basado en mmBERT), `TamengNusa Qwen3-4B Guard INT4` en LiteRT-LM (sobre Qwen3-4B), `Qur'anic Arabic Whisper Base MLX` (Whisper base adaptado a arabe coranico), `Gemma-SEA-LION-v5-E2B-MLX-4bit`, `Nemotron-SEA-LION-v5-E4B-MLX-4bit` y `Qwen-SEA-LION-v5-9B-MLX-4bit`, todos estos derivados de la familia SEA-LION v5 cuantizados a 4 bits en MLX.

El enfoque del hub es neuro-simbolico: los guards deterministicos (`HalalGuard`, `MuamalahGuard`, `HisabGuard`, `LembagaGuard`) se combinan con modelos de lenguaje para validar reglas regulatorias y religiosas. La model card no detalla los datos de entrenamiento (token counts, composicion del dataset), ni si hubo RLHF o DPO. Tampoco se especifica que la evaluacion del LLM corresponda a un fine-tuning propio: los resultados mostrados usan `mlx-community/Qwen3-8B-4bit` como baseline general, sin ajuste, frente a los guards probabilisticos/deterministicos. Los articulos asociados (arXiv:2612.31735 y arXiv:2612.34617) describen NusaStack v2.4/NusaBench 1.0 y Turath-Nusantara v0.2, pero el hub no detalla su contenido tecnico.

## Capacidades

- Generacion de texto, razonamiento y codigo con modelos de lenguaje de la familia SEA-LION v5 y Qwen3 (en los artefactos correspondientes).
- Clasificacion y validacion de cumplimiento religioso y regulatorio mediante guards deterministicos: Halal (BPJPH y fatwa MUI), Finanzas Syariah (DSN-MUI y OJK DES), Ilmu Falak y Qibla (HisabGuard) y proteccion de datos (UU PDP y PP 33/2026).
- Procesamiento de audio en arabe coranico con Whisper base MLX.
- Capacidad multimodal en los artefactos que usan `mlx-vlm` (Gemma-SEA-LION-v5-E2B y Qwen-SEA-LION-v5-9B).
- Ejecucion 100% local en dispositivo, sin llamadas a API en la nube, con soporte para navegador, movil Android/iOS, Apple Silicon y contenedor Docker.
- Multilingue en indonesio, ingles y arabe, con foco en vocabulario regulatorio y religioso indonesio.
- API HTTP REST con `islamic-guards-api` en contenedor (~55 MB, 256 MB+ RAM).
- Playground web de 9 pestanas con ejecucion estatica en navegador (0 MB de instalacion).
- Tamano de los modelos de guardrail: mmBERT Guard ONNX (300,8 MB), Qwen3-4B Guard INT4 (2,19 GB), Whisper Arabic MLX (137 MB), Gemma-SEA-LION E2B MLX (3,31 GB), Nemotron-SEA-LION E4B MLX (3,91 GB), Qwen-SEA-LION 9B MLX (5,54 GB).

## Casos de uso

- Verificacion de certificacion halal: usar `HalalGuard` para validar productos y establecimientos frente a BPJPH y fatwa MUI a traves del contenedor REST API, ya que el LLM general obtiene 55,5% en HalalBench-ID mientras que el guard alcanza el 100,0%.
- Revision de operaciones financieras syariah: aplicar `MuamalahGuard` a contratos y transacciones para validar cumplimiento con DSN-MUI y OJK DES, donde el LLM aislado cae al 51,0%.
- Calculo de fechas y direccion de Qibla: emplear `HisabGuard` en aplicaciones de culto con `FalakBench-ID`, donde el LLM tan solo resuelve el 44,0% de los casos.
- Cumplimiento de proteccion de datos personales (UU PDP): usar `LembagaGuard` en flujos de privacy compliance regulatorio indonesio, dado que el LLM general obtiene 18,0% en IndoRegBench-PDP y el guard lo eleva al 100,0%.
- Despliegue en movil a traves de LiteRT-LM: empacar `TamengNusa Qwen3-4B Guard INT4` en una app Android/iOS de 2,19 GB para guardrails sin conexion y latencia local.
- Transcripcion de contenido arabe coranico: usar `Qur'anic Arabic Whisper Base MLX` (137 MB) en Mac y aplicaciones de audio para transcripcion de recitacion.
- Investigacion reproducible de benchmarks: consumir los 800 items JSONL del Storage Bucket (`hf buckets sync`) para reproducir los resultados en Apple M4 u otro hardware.
- Despliegue ligero en VPS: levantar `cr.hf.co/ridloabelian/islamic-guards-api` con `docker run` en una maquina de 256 MB+ de RAM para exponer un endpoint de validacion.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados localmente en Apple M4 con `mlx-community/Qwen3-8B-4bit`, `n = 200` items por suite y `0` errores de parseo en Halal, SyariahFin y Falak:

| Benchmark | LLM puro (Qwen3-8B-4bit) | Guard deterministico | Dataset |
|---|---|---|---|
| HalalBench-ID v0.1 (BPJPH y fatwa MUI) | 55,5% (111/200) | 100,0% (`HalalGuard`) | [halalbench-id](https://huggingface.co/datasets/ridloabelian/halalbench-id) |
| SyariahFin-Bench ID v0.1 (DSN-MUI y OJK DES) | 51,0% (102/200) | 100,0% (`MuamalahGuard`) | [syariahfin-bench-id](https://huggingface.co/datasets/ridloabelian/syariahfin-bench-id) |
| FalakBench-ID v0.1 (Ilmu Falak y Qibla) | 44,0% (88/200) | 100,0% (`HisabGuard`) | [falakbench-id](https://huggingface.co/datasets/hugging-science/falakbench-id) |
| IndoRegBench-PDP v0.1 (UU PDP y PP 33/2026) | 18,0% (36/200) | 100,0% (`LembagaGuard`) | [indoregbench-pdp](https://huggingface.co/datasets/ridloabelian/indoregbench-pdp) |
| Macro average (800 items) | 42,1% | 100,0% | [Hub Space](https://huggingface.co/spaces/ridloabelian/islamic-guards-benchmark-hub) |

No se han publicado resultados de benchmarks para los modelos SEA-LION v5 en el hub mas alla de lo anterior, ni para los artefactos individuales en sentido aislado.

## Requisitos de hardware

- Navegador (0 GB de instalacion): playground estatico de 9 pestanas con HTML y JS.
- CPU o edge en navegador: 2-4 GB de RAM para `TamengNusa mmBERT Guard ONNX` (300,8 MB) con ONNX Runtime.
- Movil Android e iOS: 4-6 GB de RAM para `TamengNusa Qwen3-4B Guard INT4` en LiteRT-LM (2,19 GB).
- Apple Silicon Mac con 8 GB de RAM: Whisper Arabic MLX (137 MB) y `Gemma-SEA-LION-v5-E2B-MLX-4bit` (3,31 GB) via `mlx-vlm`.
- Apple Silicon Mac con 16-24 GB de RAM: `Nemotron-SEA-LION-v5-E4B-MLX-4bit` (3,91 GB) via `mlx-lm` y `Qwen-SEA-LION-v5-9B-MLX-4bit` (5,54 GB) via `mlx-vlm`.
- VPS o Docker: 256 MB+ de RAM para `islamic-guards-api` (~55 MB) con `docker run -p 8080:8080`.
- GPU dedicadas (A100, H100, RTX 4090) y despliegue con vLLM, llama.cpp, Ollama o TGI: no disponible en la documentacion; el hub no publica rutas para GPU NVIDIA ni para esos runtimes.
- Latencia y throughput: no disponibles; la model card solo menciona evaluacion local en Apple M4 sin porcentajes de throughput ni latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Uso en dominio |
|---|---|---|---|---|---|
| `Indonesian-Islamic-Edge-AI-All-Devices` (este hub) | Hub con guards deterministicos y LLMs reconvertidos | No unico (artefactos de 2B a 9B y guards) | no disponible | Apache 2.0 | 100,0% macro en 4 benchmarks propios (guards) |
| `mlx-community/Qwen3-8B-4bit` | LLM general cuantizado 4-bit | 8B | no disponible | Apache 2.0 | 42,1% macro en los mismos benchmarks |
| `Qwen-SEA-LION-v5-9B-MLX-4bit` | LLM regional SEA-LION | 9B aprox. | no disponible | no disponible en la info | no disponible en el hub mas alla de la lista de artefactos |
| `TamengNusa Qwen3-4B Guard INT4` | Guardrail derivado de Qwen3-4B | 4B | no disponible | parte del hub Apache 2.0 | no disponible en benchmarks separados |

Comparativas con modelos de cumplimiento regulatorio indonesio externos: no disponible.

## Limitaciones y advertencias

- El hub no es un unico modelo entrenado de cero: contiene artefactos de terceros reconvertidos y validados por el autor, por lo que la calidad depende del modelo base y del proceso de cuantizacion.
- No se detallan datos de entrenamiento, procesos de RLHF/DPO ni composicion del dataset en la model card. La evaluacion del LLM base no indica fine-tuning especifico para los dominios regulatorios.
- Los benchmarks los define y publica el propio autor; los guards deterministicos alcanzan 100,0% por construccion sobre reglas explicitas, lo que hace la comparativa estructuralmente favorable a los guards y no necesariamente generalizable a casos no vistos.
- Los LLM generalistas muestran bajo rendimiento en el dominio regulatorio (macro 42,1%), con especial debilidad en UU PDP (18,0%). No usar LLM puros en produccion para validacion regulatoria sin guardrail adicional.
- Las restricciones de los guards no implican cobertura total de las normativas BPJPH, fatwa MUI, DSN-MUI, OJK DES, UU PDP ni PP 33/2026; no se documenta la exhaustividad de las reglas.
- La cuantizacion 4-bit e INT4 reduce precision frente a pesos completos; no hay evaluaciones de degradacion en el hub.
- Cobertura idiomatica limitada a indonesio, ingles y arabe; puede bajar el rendimiento en otros idiomas o variantes dialectales.
- No hay rutas publicadas para GPU NVIDIA (vLLM, TGI, llama.cpp); el despliegue esta orientado a Apple Silicon, movil y Docker CPU, con 256 MB de RAM como minimo del contenedor.
- Riesgo de alucinacion no medido en los LLM del hub; los parametros de decodificacion recomendados no estan documentados.
- La licencia Apache 2.0 permite uso comercial de los artefactos del hub, pero cada modelo base (Qwen, Gemma, Nemotron, Whisper, mmBERT) tiene sus propias condiciones; no se detallan en la model card.

## Enlaces

- Repo del hub: https://huggingface.co/ridloabelian/Indonesian-Islamic-Edge-AI-All-Devices
- Perfil del autor: https://huggingface.co/ridloabelian
- Coleccion: https://huggingface.co/collections/ridloabelian/indonesian-regtech-and-islamic-neuro-symbolic-ai-suite-6b29a96cdb19b869525be46d
- Space playground: https://huggingface.co/spaces/ridloabelian/mizan-takhrij-playground
- Space hub de benchmarks: https://huggingface.co/spaces/ridloabelian/islamic-guards-benchmark-hub
- Artefacto ONNX (mmBERT Guard): https://huggingface.co/onnx-community/tamengnusa-mmbert-guard-ONNX
- Artefacto LiteRT-LM (Qwen3-4B Guard INT4): https://huggingface.co/litert-community/tamengnusa-qwen3-4b-guard-litert-lm
- Artefacto MLX (Whisper arabe coranico): https://huggingface.co/mlx-community/whisper-base-ar-quran-mlx
- Artefacto MLX (Gemma-SEA-LION-v5-E2B): https://huggingface.co/ridloabelian/Gemma-SEA-LION-v5-E2B-MLX-4bit
- Artefacto MLX (Nemotron-SEA-LION-v5-E4B): https://huggingface.co/ridloabelian/Nemotron-SEA-LION-v5-E4B-MLX-4bit
- Artefacto MLX (Qwen-SEA-LION-v5-9B): https://huggingface.co/ridloabelian/Qwen-SEA-LION-v5-9B-MLX-4bit
- Contenedor: https://huggingface.co/containers/ridloabelian/islamic-guards-api
- Bucket de benchmarks: https://huggingface.co/buckets/ridloabelian/islamic-ai-benchmarks
- Dataset HalalBench-ID: https://huggingface.co/datasets/ridloabelian/halalbench-id
- Dataset SyariahFin-Bench ID: https://huggingface.co/datasets/ridloabelian/syariahfin-bench-id
- Dataset FalakBench-ID: https://huggingface.co/datasets/hugging-science/falakbench-id
- Dataset IndoRegBench-PDP: https://huggingface.co/datasets/ridloabelian/indoregbench-pdp
- Paper NusaStack v2.4 y NusaBench 1.0: https://arxiv.org/abs/2612.31735
- Paper Turath-Nusantara v0.2: https://arxiv.org/abs/2612.34617
- Blog tecnico: https://huggingface.co/blog/ridloabelian/islamic-indonesian-neuro-symbolic-benchmarks-mlx
