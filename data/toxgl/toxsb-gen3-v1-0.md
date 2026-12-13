# ToxGl/ToxSB-Gen3-v1.0

## Resumen

ToxSB Gen3 v1.0 es un modelo multimodal de generacion de interfaces (image-text-to-text) publicado por ToxGl, construido como un fine-tune modular sobre el tronco congelado de Qwen/Qwen3.5-4B. Su propuesta central es el "zero-forgetting": el autor afirma que los 426 tensores de texto, 297 de vision y los tensores de las generaciones anteriores se preservan bit-exactos por SHA-256, de modo que las capacidades del modelo base no se degradan mientras se anaden modulos nuevos para tareas de frontend y Vision UI.

El modelo declara 7.947.272.944 parametros totales en safetensors (unos 7,95B), con un rango de parametros activos estimado por el autor entre 4,5B y 6,5B, lo que sugiere una topologia de mezcla de expertos (MoE) sobre el tronco denso de 4B. El repo ocupa 15,9 GB, coherente con pesos en BF16.

Es relevante para desarrolladores que necesitan generar UI accesible y "anti-slop" a partir de capturas de pantalla, con un consumo de VRAM que el autor situa entre 5,7 GB y 15,9 GB segun la cuantizacion, lo que permite ejecutarlo en GPUs de consumo. La contrapartida es que requiere un runtime propio (`toxsb`) o `transformers` con `trust_remote_code=True`, y no es compatible con llama.cpp, GGUF u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal modular sobre tronco Qwen3.5-4B con modulos de enrutamiento tipo MoE (etiqueta `moe`, `modular-llm`); requiere `custom_code` |
| Parametros totales | 7.947.272.944 (~7,95B) |
| Parametros activos | ~4,5B–6,5B segun el autor (no verificado de forma independiente) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, INT8 (W8A16 nativo), INT4 g64, INT4 g32, INT4 mixto (tronco INT8 + enrutados INT4), NF4 (GPUs legacy `sm < 8.0`) |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, `trust_remote_code=True`) |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamano del repositorio | 15,9 GB |
| Modalidades de entrada | Texto e imagen (pipeline `image-text-to-text`) |
| Plataformas verificadas | NVIDIA CUDA (Windows nativo y Linux); AMD ROCm y Apple MPS experimentales |

## Arquitectura y entrenamiento

El modelo parte de un tronco Qwen3.5-4B que el autor congela de forma bit-exacta y sobre el que anade modulos nuevos para generacion de frontend y Vision UI. La model card describe la familia ToxSB v1.0 (de 5,34B a 9,08B) como una construccion secuencial donde cada generacion preserva los tensores de las anteriores; Gen3 incorpora los tensores de Gen1 y Gen2 ademas de los 426 de texto y 297 de vision del tronco. Las etiquetas `moe` y `modular-llm`, junto con el rango de parametros activos declarado, apuntan a una mezcla de expertos con enrutamiento parcial sobre una base densa.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. El autor publica un script de verificacion (`verify/verify_integrity.py`) para comprobar la preservacion SHA-256 de los tensores congelados frente al modelo base, y menciona un modo de pensamiento activable mediante `enable_thinking=True` en la plantilla de chat. El motor de inferencia propio (`toxsb`) implementa seleccion automatica de cuantizacion segun la VRAM de la GPU y un servidor compatible con la API de OpenAI.

## Capacidades

- Generacion de interfaces a partir de capturas de pantalla (screenshot-to-UI), con un resultado declarado de 23/24 en el conjunto de evaluacion del autor.
- Generacion de codigo frontend en HTML semantico, Tailwind CSS y navegacion por teclado, orientada a accesibilidad WCAG.
- Razonamiento visual y respuesta a preguntas sobre imagenes (VQA), con un conjunto de guarda de 40 tareas que el autor reporta al 100%.
- Generacion de codigo general y resolucion de problemas de programacion (evaluado con HumanEval+ y McEval-C).
- Capacidades multilingues limitadas a ingles y ruso, segun la model card.
- Modo de pensamiento (thinking) activable en la plantilla de chat mediante `enable_thinking=True`.
- Integracion con arneses de agentes y editores (Hermes, OpenCode, Cline, Roo, Continue, Aider) a traves del servidor local compatible con OpenAI.
- Soporte de tool calling: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Conversion de capturas de pantalla a maquetacion: a partir de una imagen de una interfaz existente, el modelo genera HTML y Tailwind equivalente; es adecuado por su entrenamiento especifico en screenshot-to-UI y su entrada multimodal.
- Auditoria de accesibilidad en pipelines de frontend: el modelo puede generar variantes de componentes con atributos ARIA, orden de foco y contraste revisados, apoyandose en su evaluacion WCAG declarada (51,0% frente al 36,5% del base).
- Migracion de disenos a codigo en equipos de producto: dado un mockup, produce componentes semanticos listos para revision humana, reduciendo el trabajo inicial de maquetacion.
- Asistente de codigo integrado en el editor: mediante `toxsb config` se conecta a Cline, Continue o Aider como backend local compatible con la API de OpenAI, sin salir a la nube.
- Generacion de codigo en produccion con requisitos de privacidad: al ejecutarse en local en una GPU de 10-12 GB con cuantizacion INT4 mixta, permite procesar capturas y prompts internos sin enviar datos a terceros.
- Prototipado rapido de interfaces en entornos con GPU de consumo: con 5,7 GB en INT4 cabe en una RTX 3060 o 4050 Laptop, lo que facilita pruebas en estaciones de trabajo modestas.
- Evaluacion comparativa de calidad de UI: el modo de cuantizacion BF16 en GPUs de 24 GB o mas permite reproducir la precision de referencia para auditorias internas.

## Benchmarks y rendimiento

Datos declarados por el autor, medidos en BF16 con los mismos arneses y presupuestos de tokens que el modelo base. No se han verificado de forma independiente.

| Benchmark | Qwen3.5-4B (congelado) | ToxSB Gen3 v1.0 | Delta |
|---|---:|---:|---|
| Screenshot-to-UI (24 tareas) | 14/24 (58,3%) | 23/24 (95,8%) | +9 / -0 (p = 0,0039) |
| Frontend Anti-Slop (auditoria Playwright) | 51,0% | 62,5% | +16 / -5 (p = 0,0266) |
| WCAG Accessibility (auditoria DOM Playwright) | 36,5% | 51,0% | +20 / -6 (p = 0,0094) |
| General Vision 40 (VQA) | 40/40 (100%) | 40/40 (100%) | 0% de olvido multimodal |
| HumanEval+ (4096 tokens) | 136/164 | 141/164 (86,0%) | sin olvido de generaciones previas |
| McEval-C (4096 tokens) | 22/50 | 31/50 (62,0%) | sin olvido de generaciones previas |

Rendimiento de decodificacion declarado por el autor en una RTX 3080 de 10 GB (Windows nativo, HTTP SSE), medido sobre el modelo Gen4, que segun el autor es igual o mas lento que Gen3:

| VRAM de GPU | Modo automatico | Huella de pesos (Gen3) | Velocidad de referencia |
|---|---|---:|---|
| 6 GB | int4 (INT4 g64 + INT8 lm_head) | ~5,7 GB (con `--quant-vision`: ~5,1 GB) | 86,5–97,8+ tok/s |
| 8 GB | int4_g32 | ~6,1 GB | ~80–90+ tok/s |
| 10–12 GB | int4_mixed | ~6,7 GB | 70,3–75,2+ tok/s |
| 16 GB | int8 (W8A16) | ~9,3 GB | ~55–75+ tok/s |
| 24+ GB | bf16 | ~15,9 GB | throughput BF16 nativo con CUDA Graphs |

## Requisitos de hardware

- VRAM estimada para inferencia: de ~5,1 GB a ~5,7 GB en INT4 con vision cuantizada, ~6,1 GB en INT4 g32, ~6,7 GB en INT4 mixto, ~9,3 GB en INT8 y ~15,9 GB en BF16.
- GPUs recomendadas: RTX 3090, RTX 4090, RTX 5090 o A100 para BF16 sin perdida; RTX 4060 Ti 16G, 4080 o 5080 para INT8; RTX 3080 10G, 3060 12G o 4070 12G para INT4 mixto.
- Cabe en GPU de consumo: si, desde una RTX 3060 o 4050 Laptop de 6 GB en INT4, hasta una RTX 4090 en BF16. En GPUs legacy `sm < 8.0` (RTX 20xx) se requiere `pip install 'toxsb[legacy-gpu]'` para NF4.
- Opciones de despliegue: `toxsb serve gen3` (servidor local compatible con OpenAI) o `transformers` con `trust_remote_code=True`. No es compatible con llama.cpp, GGUF, Ollama ni TGI de forma nativa.
- Latencia y throughput: el autor reporta 86,5–97,8+ tok/s en RTX 3080 10GB con INT4 y 70,3–75,2+ tok/s con INT4 mixto; no se dispone de mediciones independientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ToxSB Gen3 v1.0 | ~7,95B totales, ~4,5–6,5B activos | no disponible | Multimodal screenshot-to-UI con tronco congelado | Apache 2.0 | Hugging Face, runtime propio |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | LLM multimodal generalista | no disponible en la informacion | Hugging Face |
| ToxSB Gen4 (misma familia) | hasta 9,08B segun el autor | no disponible | Generacion posterior de la familia, mayor huella de VRAM | Apache 2.0 | Hugging Face (ToxGl) |
| ToxSB Gen1 / Gen2 | 5,34B en adelante segun el autor | no disponible | Generaciones previas de la familia | Apache 2.0 | Hugging Face (ToxGl) |

No se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa se limita al modelo base y a las generaciones de la propia familia.

## Limitaciones y advertencias

- Techo de conocimiento general: al mantener el tronco congelado, el conocimiento del mundo no relacionado con programacion equivale al de Qwen3.5-4B; no mejora por el fine-tune.
- Compatibilidad de runtime: los modulos de enrutamiento personalizados no funcionan en GGUF, llama.cpp ni Ollama; obliga a usar `toxsb` o `transformers` con `trust_remote_code=True`, lo que implica ejecutar codigo del autor.
- Cobertura de idiomas limitada a ingles y ruso; el castellano no figura como idioma soportado.
- Los benchmarks son declarados por el autor, con conjuntos de evaluacion propios (24 tareas en screenshot-to-UI, 40 en VQA) y sin verificacion independiente; los tamanos muestrales son pequenos.
- Riesgo de alucinacion en la generacion de codigo y en la interpretacion de capturas ambiguas: no se documentan tasas de error fuera de los conjuntos del autor.
- El numero de parametros activos (~4,5B–6,5B) es un rango amplio declarado por el autor, no un dato verificado.
- Plataformas AMD ROCm y Apple Silicon MPS marcadas como experimentales; solo CUDA esta verificado fisicamente.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en produccion por terceros.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen3.5-4B antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ToxGl/ToxSB-Gen3-v1.0
- Familia de modelos ToxGl: https://huggingface.co/ToxGl
- Repositorio del motor de inferencia, benchmarks y script de verificacion: https://github.com/GL1NoMe5/toxsb
- Logs de evaluacion por tarea: https://github.com/GL1NoMe5/toxsb/tree/main/benchmarks
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
