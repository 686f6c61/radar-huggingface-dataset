# pvxdev/Qwark4-35B-A3B-GGUF

## Resumen

Qwark4-35B-A3B-GGUF es una distribucion cuantizada en 4 bits de precision mixta del modelo Qwen4-35B-A3B, publicada por el usuario pvxdev (equipo Qwark). Se trata de un modelo MoE (Mixture of Experts) multimodal de tipo image-text-to-text con capacidad de razonamiento, afinado especificamente para mejorar el rendimiento en matematicas, codigo y conocimiento tras la cuantizacion. El modelo base completo en BF16 pesa 114 GB, mientras que esta version Q4_K_M ocupa 35,78 GiB, es decir, 3,2 veces menos.

La relevancia de esta ficha radica en que el autor afirma que la version cuantizada a 4 bits supera al original BF16 en 4 de 5 benchmarks externos (AIME 2025, AIME 2026, MMLU-Pro y HumanEval+), algo poco habitual al comprimir un modelo de razonamiento. Ademas, incluye vision nativa mediante un proyector mmproj-BF16.gguf y control de esfuerzo de razonamiento (reasoning_effort) con modos low, high, xhigh y no-thinking. El modelo esta orientado a un publico bilingue ingles-ruso y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, con Per-Layer Engram de 20B parametros segun la model card |
| Parametros totales | 55.518.065.792 (metadatos del Hub); la model card indica 35B MoE + 20B Per-Layer Engram |
| Parametros activos | 3B por token (A3B) |
| Longitud de contexto | No disponible de forma explicita; los benchmarks se ejecutan con contextos de 16K, 64K y 96K |
| Tipos de cuantizacion | GGUF Q4_K_M (precision mixta, 35,78 GiB); proyector de vision mmproj-BF16.gguf; KV cache Q8_0 |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura MoE con 35B parametros totales y 3B activos por token, a la que se anade un componente Per-Layer Engram de 20B parametros que eleva el total a aproximadamente 55,5B. Qwark4 aplica un post-entrenamiento orientado a razonamiento sobre ese base y despues una cuantizacion de precision mixta a 4 bits (Q4_K_M) con tecnicas de imatrix, segun las etiquetas del repositorio. La model card menciona mejoras en chat real en ruso e ingles, sintesis de investigacion multi-fuente y menos bloqueos en etiquetas think ante prompts analiticos densos.

La innovacion principal declarada es que la cuantizacion a 4 bits no degrada el rendimiento de razonamiento, sino que lo mejora respecto al BF16 original en varios benchmarks, atribuido a la combinacion de post-entrenamiento especifico y cuantizacion de precision mixta. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con control de esfuerzo mediante reasoning_effort (low, high, xhigh) y modo sin razonamiento instantaneo.
- Razonamiento matematico avanzado: resultados de 100,0% en AIME 2025 y 96,7% en AIME 2026 y HMMT Feb 2025.
- Generacion de codigo: 87,2% en HumanEval+.
- Conocimiento general y profesional: 87,0% en MMLU-Pro y 84,3% en GPQA Diamond.
- Capacidad multimodal de vision nativa (image-text-to-text) mediante el proyector mmproj-BF16.gguf incluido.
- Soporte bilingue ingles-ruso, con mejoras declaradas en calidad de chat y ausencia de fugas de tokens entre alfabetos.
- Compatibilidad con llama.cpp y runners basados en llama.cpp, con soporte de formato de razonamiento deepseek y plantillas jinja.
- No se menciona soporte explicito de tool calling, function calling ni uso como agente en la informacion disponible.

## Casos de uso

- Razonamiento matematico y resolucion de problemas: el modelo obtiene 100,0% en AIME 2025 y 96,7% en AIME 2026, por lo que es adecuado para tutoria matematica avanzada, generacion de soluciones paso a paso y verificacion de problemas de competicion con contextos de hasta 64K-96K tokens.
- Generacion de codigo en produccion: con 87,2% en HumanEval+ y soporte en llama.cpp, puede integrarse en pipelines de CI/CD para autocompletado, revision de codigo y generacion de tests en entornos con GPU unica de 48 GB.
- Atencion al cliente bilingue ingles-ruso: el modelo esta afinado para chat natural en ambos idiomas sin fugas entre alfabetos, lo que lo hace util para soporte multi-turno en mercados rusohablantes con despliegue local.
- Analisis de documentos e imagenes: al incluir vision nativa via mmproj-BF16.gguf, puede procesar capturas, diagramas o documentos escaneados junto con texto para extraccion de informacion y resumenes.
- Investigacion y sintesis multi-fuente: la model card destaca mejoras en deep research y estructura de sintesis, adecuado para resumir informes largos dentro de ventanas de 64K tokens.
- Despliegue en hardware de consumo: al ocupar 35,78 GiB en Q4_K_M y permitir offload del Per-Layer Engram a RAM del sistema, puede ejecutarse en GPUs de 24-32 GB para prototipado local y aplicaciones de escritorio.
- Evaluacion comparativa de modelos: util como referencia de que una cuantizacion a 4 bits bien construida puede igualar o superar al BF16 original, para equipos que necesitan reducir costes de inferencia.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, evaluados en local con llama.cpp (Q4_K_M, 35,78 GiB, pass@1, sin herramientas externas). La columna Qwen4-35B-A3B corresponde a BF16 completo (114 GB) en AIME 2025/2026, GPQA Diamond, MMLU-Pro y HumanEval+, y a Q4_K_M emparejado en HMMT Feb 2025 y RuMMLU.

| Benchmark | Protocolo | Ctx | Qwark 4 (Q4_K_M) | Qwen4-35B-A3B | GigaChat 3.5 (432B-A28B) | DeepSeek-V4.1 Flash (552B) | Gemini 3.1 Pro | GPT-5.4-mini |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| AIME 2025 | Full 30, pass@1 | 64K | 100,0% | 96,9% (BF16) | 89,0% | 99,0% | 93,3% | 85,3% |
| AIME 2026 | Full 30, pass@1 | 96K | 96,7% | 94,0% (BF16) | 92,0% | 100,0% | 98,1% | no disponible |
| HMMT Feb 2025 | Full 30, SymPy | 64K | 96,7% | 93,3% (Q4) | 83,1% | 91,9% | 94,7% | no disponible |
| GPQA Diamond | Full 197, pass@1 | 64K | 84,3% | 86,9% (BF16) | 82,3% | 90,9% | 94,3% | 86,9% |
| MMLU-Pro | 200 estrat., pass@1 | 16K | 87,0% | 84,9% (BF16) | 75,7% | 74,1% | 91,0% | no disponible |
| HumanEval+ | Full 164, pass@1 | 16K | 87,2% | 86,0% (BF16) | 75,6% | 79,4% (HE) | 90,5% | no disponible |
| RuMMLU | Full 100, pass@1 | 16K | 87,0% | 86,0% (Q4) | no disponible | no disponible | no disponible | no disponible |

Segun el autor, Qwark 4 supera al BF16 original en 4 de 5 benchmarks externos y gana 6 de 6 frente a GigaChat 3.5 Ultra Reasoning (432B-A28B) con 9 veces menos parametros activos y 12 veces menos parametros totales. Estos datos son declaraciones del autor y no se han verificado de forma independiente en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 35,78 GiB en Q4_K_M para los pesos del modelo, mas KV cache en Q8_0 y el proyector de vision mmproj-BF16.gguf.
- GPU recomendadas: RTX PRO 5000 (48 GB) segun el autor, con aproximadamente 238 tok/s en un unico stream con llama.cpp, KV cache Q8_0 y flash attention.
- Cabe en GPU de consumo: si, en GPUs de 24-32 GB haciendo offload de la tabla Per-Layer Engram de 20B a la RAM del sistema.
- Opciones de despliegue: llama.cpp y runners basados en llama.cpp (formato GGUF). No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: aproximadamente 238 tok/s por stream en RTX PRO 5000 con las condiciones indicadas; no se proporcionan datos de latencia ni de throughput en otros hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Rendimiento destacado | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwark4-35B-A3B-GGUF | 55,5B (35B MoE + 20B Engram) | 3B | hasta 96K en benchmarks | Apache 2.0 | AIME 2025 100,0%; MMLU-Pro 87,0%; HumanEval+ 87,2% | GGUF en Hugging Face |
| Qwen4-35B-A3B (BF16) | 35B MoE + 20B Engram | 3B | no disponible | Apache 2.0 | AIME 2025 96,9%; MMLU-Pro 84,9%; HumanEval+ 86,0% | BF16 (114 GB) en Hugging Face |
| GigaChat 3.5 Ultra Reasoning | 432B (A28B) | 28B | no disponible | no disponible | AIME 2025 89,0%; MMLU-Pro 75,7%; HumanEval+ 75,6% | no disponible |
| DeepSeek-V4.1 Flash | 552B | no disponible | no disponible | no disponible | AIME 2025 99,0%; GPQA Diamond 90,9%; MMLU-Pro 74,1% | no disponible |

Qwark4 destaca por ofrecer rendimiento competitivo con un modelo de 3B parametros activos y un peso de 35,78 GiB, frente a alternativas de cientos de miles de millones de parametros. La comparativa se basa en datos de la model card del autor y de las fichas oficiales de los proveedores.

## Limitaciones y advertencias

- Los resultados de benchmarks son declaraciones del autor y no se han verificado de forma independiente en la informacion disponible.
- El modelo esta afinado principalmente para ingles y ruso; el rendimiento en otros idiomas no esta documentado.
- La cuantizacion a 4 bits puede introducir degradaciones en tareas no cubiertas por los benchmarks reportados.
- En GPQA Diamond el modelo obtiene 84,3%, por debajo del BF16 original (86,9%), lo que indica que la cuantizacion no es uniformemente superior.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen4-35B-A3B.
- Requiere hardware con al menos 24-32 GB de VRAM o offload a RAM del sistema para el Per-Layer Engram, lo que puede afectar al rendimiento.
- No se menciona soporte de tool calling ni de agentes, lo que limita su uso en pipelines que dependan de function calling.
- La model card menciona etiquetas think; el autor reporta menos bloqueos en prompts analiticos densos, pero no se cuantifica la tasa.

## Enlaces

- Hugging Face: https://huggingface.co/pvxdev/Qwark4-35B-A3B-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Telegram del equipo Qwark: https://t.me/qwarkai
- Aplicacion web: https://askqwark.com
