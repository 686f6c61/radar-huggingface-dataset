# pvxdev/Qwark4-35B-A3B-GGUF

## Resumen

Qwark4-35B-A3B es un ajuste fino (post-entrenamiento orientado a razonamiento) del modelo Qwen/Qwen4-35B-A3B, distribuido como GGUF listo para ejecutar por el equipo Qwark (pvxdev). Se trata de un modelo de mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token, al que el autor anade una tabla "Per-Layer Engram" de 20B parametros, resultando en 55.518.065.792 parametros reales segun safetensors. El objetivo declarado es comprimir el modelo base en BF16 (unos 110 GB) hasta un unico GGUF de 35,78 GiB mediante cuantizacion de precision mixta, manteniendo o mejorando el rendimiento en matematicas de competicion, codigo, conocimiento en ruso e ingles y sintesis de investigacion.

El modelo es multimodal (pipeline image-text-to-text) e incluye un proyector de vision `mmproj-BF16.gguf`. Soporta modo de razonamiento con control de `reasoning_effort` (low, high, xhigh) y modo sin razonamiento instantaneo. La licencia es Apache 2.0 y los idiomas declarados son ingles y ruso. Es relevante ahora porque permite ejecutar en una sola GPU de 48 GB (o en GPUs de consumo de 24-32 GB con offload de la tabla Engram a RAM del sistema) un modelo que en BF16 requeriria servidores multi-GPU.

El autor reporta resultados notables en benchmarks externos (AIME 2025 al 100%, HumanEval+ al 87,2%, RuMMLU al 87,0%) y una comparacion favorable frente a GigaChat 3.5 Ultra Reasoning (432B-A28B). Estos datos proceden de la model card del autor y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con tabla Per-Layer Engram de 20B; multimodal con proyector de vision |
| Parametros totales | 55.518.065.792 (35B MoE + 20B Per-Layer Engram) |
| Parametros activos | 3B por token |
| Longitud de contexto | No disponible como cifra unica; los benchmarks se ejecutan a 16K, 64K y 96K |
| Tipos de cuantizacion | GGUF Q4_K_M de precision mixta (release principal); KV cache Q8_0 en las mediciones |
| Idiomas soportados | Ingles (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye `mmproj-BF16.gguf` para vision) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token. Qwark4 anade una tabla Per-Layer Engram de 20B parametros, lo que eleva el total a 55.518.065.792 parametros. La distribucion se realiza en GGUF con cuantizacion de precision mixta Q4_K_M, que comprime los aproximadamente 110 GB en BF16 hasta 35,78 GiB (una reduccion de aproximadamente 3x). El proyector de vision se mantiene en BF16.

Segun la model card, el ajuste fino esta orientado a razonamiento ("reasoning post-train") y mejora la fluidez bilingue ruso/ingles, la sintesis de investigacion multi-fuente, la calidad de chat cotidiano y el razonamiento aplicado en codigo y STEM. El autor menciona el uso de tecnicas de cuantizacion con imatrix (tag `imatrix`) y precision mixta. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento controlable (`reasoning_effort`: low, high, xhigh) y modo sin razonamiento instantaneo.
- Razonamiento matematico de competicion (AIME, HMMT).
- Generacion de codigo (HumanEval+).
- Vision multimodal nativa mediante el proyector `mmproj-BF16.gguf` incluido (pipeline image-text-to-text).
- Capacidades bilingues en ingles y ruso, con especial enfasis declarado en evitar filtraciones de tokens entre alfabetos (cross-script token leakage).
- Sintesis de investigacion multi-fuente y estructura de respuestas analiticas densas.
- Compatibilidad con endpoints (`endpoints_compatible`) y con runners basados en llama.cpp.
- Soporte de plantilla Jinja y formato de razonamiento deepseek (`--reasoning-format deepseek --jinja`).

## Casos de uso

- Razonamiento matematico y STEM en produccion: el modelo alcanza el 100% en AIME 2025 y el 96,7% en HMMT Feb 2025 segun el autor, por lo que es adecuado para tutoria automatica, verificacion de soluciones y generacion de problemas con solucion.
- Generacion y revision de codigo: con 87,2% en HumanEval+ y soporte de plantillas Jinja, puede integrarse en pipelines de CI/CD para revision de parches y generacion de tests.
- Atencion al cliente bilingue ruso/ingles: la mejora declarada en fluidez y ausencia de filtraciones entre alfabetos lo hace apto para conversaciones multi-turno en ambos idiomas.
- Analisis de documentos e imagenes: gracias al proyector de vision incluido, puede procesar capturas, diagramas y documentos escaneados junto con texto.
- Investigacion y sintesis multi-fuente: el ajuste declarado en "deep-research synthesis" lo orienta a resumir y estructurar informacion de varias fuentes.
- Despliegue en hardware limitado: al caber en una GPU de 48 GB o en GPUs de consumo de 24-32 GB con offload de la tabla Engram a RAM, permite servir un modelo de 55B parametros en infraestructura asequible.
- Asistentes con razonamiento controlable: el control de `reasoning_effort` permite ajustar coste y latencia segun la tarea (low para chat, xhigh para analisis denso).

## Benchmarks y rendimiento

Datos de la model card del autor (evaluacion local en llama.cpp, `pass@1`, sin herramientas externas). No verificados de forma independiente.

| Benchmark | Protocolo | Ctx | Qwark4 (Q4_K_M) | Qwen4-35B-A3B (Q4_K_M) | GigaChat 3.5 (432B-A28B) | DeepSeek-V4.1 Flash (552B) | Gemini 3.1 Pro | GPT-5.4-mini |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| AIME 2025 | 30 completos, pass@1 | 64K | 100,0% | 96,7% | 89,0% (mean@32) | 99,0% | 93,3% | 85,3% |
| AIME 2026 | 30 completos, pass@1 | 96K / 64K | 96,7% (96K) | 93,3% (64K) | 92,0% (mean@32) | 100,0% | 98,1% | no disponible |
| HMMT Feb 2025 | 30 completos, SymPy | 64K | 96,7% | 93,3% | 83,1% (mean@8) | 91,9% | 94,7% | no disponible |
| GPQA Diamond | 197 completos, pass@1 | 64K | 84,3% | 86,9% (BF16) | 82,3% | 90,9% | 94,3% | 86,9% |
| MMLU-Pro | 200 estratificados, pass@1 | 16K | 87,0% | 87,0% | 75,7% | 74,1% | 91,0% | no disponible |
| HumanEval+ | 164 completos, pass@1 | 16K | 87,2% | 84,8% | 75,6% | 79,4% (HE) | 90,5% | no disponible |
| RuMMLU | 100 completos, pass@1 | 16K | 87,0% | 86,0% | no disponible | no disponible | no disponible | no disponible |

El autor reporta 6 de 6 victorias frente a GigaChat 3.5 Ultra Reasoning (432B-A28B) en benchmarks compartidos, con media del 92,0% frente al 83,0% y una reduccion de errores del 53%, con 9x menos parametros activos (3B frente a 28B).

## Requisitos de hardware

- VRAM estimada: el GGUF principal ocupa 35,78 GiB; el proyector de vision `mmproj-BF16.gguf` anade espacio adicional.
- GPU recomendadas: una sola GPU de 48 GB (el autor mide en RTX PRO 5000) para ejecucion completa en VRAM.
- GPU de consumo: cabe en GPUs de 24-32 GB si se hace offload de la tabla Per-Layer Engram de 20B a la RAM del sistema.
- Despliegue: llama.cpp y runners basados en llama.cpp; KV cache Q8_0 y flash attention en las mediciones del autor.
- Throughput medido: aproximadamente 238 tok/s en un solo stream (RTX PRO 5000, llama.cpp, Q8_0 KV cache, flash attention).
- No se dispone de datos de latencia para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwark4-35B-A3B | 55,5B / 3B | Hasta 96K en benchmarks | AIME 2025 100%, HumanEval+ 87,2%, RuMMLU 87,0% | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | 35B / 3B | No disponible como cifra unica | AIME 2025 96,7%, HumanEval+ 84,8% (Q4_K_M) | Apache 2.0 | Hugging Face (BF16 y cuantizaciones) |
| GigaChat 3.5 Ultra Reasoning | 432B / 28B | No disponible | AIME 2025 89,0%, MMLU-Pro 75,7% | No disponible | Modelo propietario ruso |
| DeepSeek-V4.1 Flash | 552B | No disponible | AIME 2025 99,0%, GPQA 90,9% | No disponible | No disponible |

## Limitaciones y advertencias

- Los benchmarks proceden de la model card del autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- Solo se declaran idiomas ingles y ruso; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion inherente a los modelos de razonamiento; el modo de pensamiento puede producir "stalls" en prompts analiticos densos segun el autor (aunque afirma haberlos reducido).
- El modelo base es Qwen4-35B-A3B; los sesgos de ese modelo base pueden persistir pese al ajuste fino.
- La cuantizacion Q4_K_M introduce perdida de precision; el autor reporta cero regresiones frente al base cuantizado, pero no frente al BF16 en todos los benchmarks (GPQA muestra 84,3% frente a 86,9% BF16 del base).
- El offload de la tabla Engram a RAM del sistema en GPUs de 24-32 GB puede degradar el throughput respecto a la medicion de 238 tok/s.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base Qwen4-35B-A3B para uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un release muy reciente (creado el 2026-12-13) sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/pvxdev/Qwark4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Telegram del equipo: https://t.me/qwarkai
- Aplicacion web: https://askqwark.com
