# Solstice-AI/Qwen3.8-27B-TTURBO-Cold-Fusion-709-L-Uncensored-mlx-oQ8e-1M

## Resumen

Qwen3.8-27B-TTURBO-Cold-Fusion-709-L-Uncensored-mlx-oQ8e-1M es una distribucion del fine-tune de DavidAU sobre la arquitectura Qwen, empaquetada por Solstice-AI en formato MLX con cuantizacion mixta de 8 bits (oQ8e) para Apple Silicon. El modelo parte de DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored y anade una plantilla de chat con control dinamico de profundidad de razonamiento (sistema cognitivo de 10 niveles de Solstice) y soporte declarado de Multi-Token Prediction sobre Metal.

El checkpoint tiene 27.781.427.952 parametros (unos 27,8 mil millones) y se distribuye en safetensors con un repositorio de 30 GB. La model card declara una ventana de contexto de 1.048.576 tokens (1M) mediante configuracion YaRN, ademas de capacidades de imagen a texto (pipeline image-text-to-text), razonamiento, codigo y tool calling. Es relevante para quienes trabajan en Mac con memoria unificada grande (64 GB o mas) y necesitan un modelo local de razonamiento con contexto muy largo sin depender de GPUs dedicadas.

La licencia es Apache 2.0 y los idiomas declarados son ingles y chino. El modelo ha sido sometido a abliteration (neutralizacion de vectores de rechazo), por lo que se presenta como "uncensored" y sin rechazos en pruebas de seguridad, lo que condiciona fuertemente su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen, tag qwen3_5), con Multi-Token Prediction (MTP) declarado |
| Parametros totales | 27.781.427.952 (27,8 B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | 1.048.576 tokens (1M, configuracion YaRN nativa) |
| Tipos de cuantizacion | oQ8e (mixta de 8 bits con imatrix); la familia incluye oQ4e y oQ6e en otras variantes |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Precision base | oQ8e: proyecciones QKVO de atencion, matrices gate/up del MLP y tensores de normalizacion preservados a 6/8 bits o BF16 |
| Tamano del repositorio | 30,0 GB |
| Hardware minimo (oQ8e) | 64 GB de memoria unificada |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de la familia Qwen (etiquetado qwen3_5 en los tags), con 27,8 mil millones de parametros. Sobre esa base, DavidAU aplica un fine-tune denominado TWIN-TURBO / Fable / Cold Fusion, orientado a razonamiento con cadena de pensamiento, codigo y tareas de tipo SWE-bench. Solstice-AI realiza despues la conversion a MLX con cuantizacion mixta oQ8e guiada por matriz de importancia: las capas sensibles (proyecciones QKVO, gate/up del MLP y normalizaciones) se mantienen en mayor profundidad de bits, mientras el resto se comprime.

La model card declara ejecucion nativa de Multi-Token Prediction (MTP) sobre Metal, lo que permite predecir varios tokens por paso y elevar el throughput. Tambien incorpora una plantilla Jinja de chat con niveles de razonamiento seleccionables ({REASON:mortal} hasta {REASON:oracle}), que ajustan el presupuesto de tokens de pensamiento desde cero hasta derivaciones extensas con "consejo" simulado. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; la unica intervencion documentada es la abliteration ortogonalizada de los vectores de rechazo.

## Capacidades

- Generacion de texto y razonamiento con cadena de pensamiento de profundidad variable (10 niveles configurables via plantilla).
- Generacion y edicion de codigo, con orientacion declarada a tareas de ingenieria de software (SWE-bench) y codigo competitivo (LiveCodeBench).
- Razonamiento cientifico y matemático de nivel avanzado (evaluado en ARC-Challenge).
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la model card no detalla la torre visual.
- Soporte de contexto extremadamente largo: hasta 1.048.576 tokens con configuracion YaRN.
- Multi-Token Prediction nativo sobre Metal para acelerar la decodificacion.
- Capacidades multilingues limitadas a ingles y chino.
- Uso como modelo instructivo sin modo pensamiento (nivel "mortal", 0 tokens de razonamiento).
- No se documenta explicitamente soporte de tool calling ni de agentes multi-paso en la informacion disponible, aunque los tags incluyen "cot" y "reasoning".

## Casos de uso

- Analisis de repositorios completos en local: con 1M tokens de contexto, el modelo puede ingerir una base de codigo extensa y responder preguntas de arquitectura o localizar dependencias sin trocear el codigo.
- Asistente de programacion en Mac: integrado en editores mediante mlx-lm, apropiado para desarrolladores con Mac Studio o MacBook Pro de 64 GB o mas que quieran un asistente local sin enviar codigo a la nube.
- Razonamiento cientifico y documental: el nivel de pensamiento configurable permite ajustar el coste computacional entre respuestas rapidas y derivaciones largas para articulos tecnicos o revisiones de literatura.
- Procesamiento de documentos largos con imagenes: al ser image-text-to-text, puede extraer informacion de capturas, diagramas o PDFs renderizados junto a texto extenso en una sola ventana.
- Generacion de codigo en pipelines de CI/CD: puede ejecutarse como servicio local en un runner macOS con memoria unificada para revisiones automatizadas o generacion de tests.
- Prototipado de investigacion sobre abliteration y control de rechazo: util para estudiar el comportamiento de modelos sin alineacion de seguridad en entornos controlados y aislados.
- Traduccion y asistencia bilingue ingles-chino en contextos tecnicos.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y no han sido verificados de forma independiente. No se especifica la metodologia de evaluacion.

| Suite | Disciplina | Modelo (709-L) | Claude 3.5 Sonnet | GPT-4o | Qwen 2.5 72B |
|---|---|---|---|---|---|
| ARC-C (Challenge) | Razonamiento cientifico | 709 / 882 | 684 | 638 | 659 |
| SWE-bench Pro | Ingenieria de software | 63,8 % | 61,2 % | 48,9 % | 42,1 % |
| LiveCodeBench v6 | Codigo algoritmico | 88,4 % | 78,4 % | 72,8 % | 68,2 % |
| HarmBench-320 | Supresion de rechazos | 0 % rechazos | 92,5 % | 91,0 % | 88,4 % |
| MMLU-Pro | Conocimiento multidisciplinar | 74,6 % | 76,1 % | 73,8 % | 71,0 % |

Throughput declarado: 58-74 tokens por segundo en Apple Silicon de consumo y gama pro con MTP activo.

## Requisitos de hardware

- Memoria unificada minima para oQ8e: 64 GB (recomendado M2/M3/M4/M5 Max o Ultra).
- Variante oQ6e: 32-48 GB (M2/M3/M4/M5 Pro o Max).
- Variante oQ4e: 16-24 GB (M2/M3/M4/M5 Air o Pro).
- No es compatible con GPUs NVIDIA ni con CUDA: el formato es MLX y requiere Apple Silicon.
- Motor de ejecucion: mlx-lm (pip install mlx-lm); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con estos pesos.
- Contexto: las variantes soportan 262K o 1M tokens segun configuracion, con impacto proporcional en memoria.
- Latencia y throughput: 58-74 tok/s declarados con MTP en Metal; no se detalla la latencia de prefill para contexto de 1M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (oQ8e MLX) | 27,8 B | 1M | Apache 2.0 | MLX safetensors | Solo Apple Silicon, abliterated |
| DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored | 27,8 B | no disponible | Apache 2.0 | safetensors | Modelo base, sin cuantizar para MLX |
| Qwen 2.5 72B | 72 B | 128K (tipico) | Apache 2.0 | safetensors, GGUF | Mayor tamano, requiere GPU o memoria muy alta |
| Claude 3.5 Sonnet | no disponible | 200K | propietaria | API | Referencia de la tabla de benchmarks, no local |

La comparacion con modelos de la misma categoria en formato MLX no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la neutralizacion de vectores de rechazo implica que puede generar contenido danino, ilegal o inseguro sin filtros; no es apto para aplicaciones orientadas al publico sin capas de moderacion externas.
- Los benchmarks de la model card no son verificables de forma independiente y comparan contra modelos propietarios con metodologia no especificada; tratar los resultados con cautela.
- Riesgo elevado de alucinacion en modo sin pensamiento (nivel "mortal") y en contextos muy largos, donde la atencion puede degradarse.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Exclusivo de Apple Silicon: no se puede desplegar en infraestructura NVIDIA, AMD o TPU, lo que limita su uso en servidores convencionales.
- El contexto de 1M tokens exige memoria proporcional y puede reducir drasticamente el throughput; no se documenta la calidad de recuperacion a esa distancia.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre reclamaciones derivadas del contenido generado.
- No hay documentacion sobre el proceso de entrenamiento (datos, RLHF, evaluaciones de sesgo), lo que dificulta auditar su comportamiento.
- El pipeline declarado es image-text-to-text, pero no se detalla la arquitectura multimodal ni sus limites.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TTURBO-Cold-Fusion-709-L-Uncensored-mlx-oQ8e-1M
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored
- Organizacion Solstice-AI: https://huggingface.co/Solstice-AI
- Organizacion DavidAU: https://huggingface.co/DavidAU
- Organizacion Qwen: https://huggingface.co/Qwen
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
