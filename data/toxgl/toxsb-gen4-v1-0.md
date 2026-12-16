# ToxGl/ToxSB-Gen4-v1.0

## Resumen

ToxSB Gen 4 v1.0 es un modelo multimodal de codigo y agentes de repositorio, publicado por el usuario ToxGl bajo licencia Apache 2.0. Se construye de forma secuencial sobre un tronco congelado de Qwen/Qwen3.5-4B, al que se anaden modulos especializados de dominio (C de sistemas, backend y SQL, frontend y vision UI, y agente de repositorio/SWE). El resultado es un modelo modular de tipo MoE con 9,08 mil millones de parametros totales y entre 5,3 y 6,5 mil millones activos, segun el autor.

La propuesta principal es el concepto de "zero-forgetting": el autor afirma que los tensores del tronco base y de las generaciones previas se conservan con SHA-256 bit-exacto (426/426 de texto, 297/297 de vision y 1.251/1.251 de generaciones anteriores), de modo que las capacidades del modelo base no se degradan al anadir dominios. Es relevante ahora porque combina vision, generacion de codigo en varios lenguajes y razonamiento multi-turno sobre repositorios en un unico checkpoint de ~9B, con cuantizacion nativa por tramos de VRAM y soporte de servidor compatible con OpenAI.

El modelo esta orientado a entornos de desarrollo asistido: reparacion de repositorios en varios turnos, generacion de interfaces a partir de capturas, auditorias de accesibilidad y tareas de C algoritmico. Su ventana de contexto, sus datos de entrenamiento y su composicion exacta de expertos no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer modular con mezcla de expertos (MoE), tronco congelado Qwen/Qwen3.5-4B mas modulos de dominio; multimodal (texto e imagen) |
| Parametros totales | 9.082.400.576 (~9,08B) |
| Parametros activos | ~5,3B–6,5B (segun el autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, INT8 (W8A16 nativo), int4_mixed (tronco INT8 + enrutados INT4 g64 + lm_head INT8), int4_g32, int4 (g64 + lm_head INT8), NF4 (GPU legacy sm < 8.0) |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere custom_code) |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal con mezcla de expertos y diseno modular. El autor indica que el modelo se construye "secuencialmente" sobre un tronco Qwen/Qwen3.5-4B congelado, al que se incorporan cuatro modulos de dominio correspondientes a cuatro generaciones: Gen 1 (C de sistemas y algoritmos, ISO C17/C23), Gen 2 (backend Python, TypeScript/Node y SQLite), Gen 3 (frontend HTML/CSS/Tailwind, React TSX y vision UI) y Gen 4 (agente de repositorio y CLI multi-turno). El pipeline declarado en el Hub es image-text-to-text, por lo que el modelo procesa entradas de imagen y texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni el detalle de la implementacion de los expertos enrutados. La innovacion tecnica declarada es la preservacion bit-exacta de los tensores del tronco y de las generaciones previas (verificacion SHA-256), presentada como garantia de "zero-forgetting". El autor tambien menciona decodificacion con modo de pensamiento activado (`enable_thinking=True`), etiquetas think en la evaluacion, y una implementacion de cuantizacion W8A16 en Triton compatible con CUDA Graph.

## Capacidades

- Generacion de texto y razonamiento multi-turno, con modo de pensamiento (etiquetas think) activable.
- Generacion y reparacion de codigo en C (ISO C17/C23), Python, TypeScript/Node y SQL.
- Generacion de interfaces frontend: HTML/CSS/Tailwind y React TSX a partir de descripciones o capturas de pantalla.
- Vision multimodal: interpretacion de capturas de pantalla y tareas de VQA (el autor reporta 40/40 en su conjunto General Vision 40).
- Razonamiento sobre repositorios y agentes SWE: resolucion de incidencias en varios turnos y uso de CLI.
- Soporte de conversacion multi-turno con contexto persistente entre turnos.
- Capacidades multilingues limitadas a ingles y ruso.
- No se documenta explicitamente soporte de tool calling o function calling en la informacion disponible.

## Casos de uso

- Reparacion automatica de incidencias en repositorios: el modelo puede encadenar hasta diez turnos de lectura, edicion y verificacion sobre un arbol de codigo, lo que lo hace adecuado para integrarse en pipelines de agentes SWE que abren pull requests a partir de un issue.
- Generacion de interfaces a partir de capturas: con una imagen de referencia, el modelo produce HTML/CSS/Tailwind o componentes React TSX; el autor reporta 23/24 en su conjunto Screenshot-to-UI, lo que lo situa como candidato para prototipado rapido de UI.
- Auditoria de accesibilidad y calidad frontend: el modelo puede revisar DOM y estilos para detectar problemas WCAG y patrones de "anti-slop" en Playwright, util en revisiones automatizadas de frontend.
- Asistente de programacion en C de sistemas: para tareas de algoritmia y codigo ISO C17/C23, con resultados declarados de 64,0% en McEval-C y 37,5% en xCodeEval-C, adecuado como copiloto en entornos embebidos o de sistemas.
- Generacion de backend y consultas SQL: cubre Python, TypeScript/Node y SQLite, por lo que puede emplearse en la generacion de endpoints, scripts de migracion y consultas dentro de un flujo de desarrollo asistido.
- Agente de linea de comandos en local: el autor distribuye un servidor compatible con OpenAI (`toxsb serve gen4`) que funciona con Hermes, OpenCode, Cline, Roo Code, Continue y Aider, lo que permite desplegarlo como backend local de un asistente de codigo en estacion de trabajo.
- Analisis de imagenes tecnicas: al soportar entrada de imagen y texto, puede usarse para extraer informacion de diagramas, capturas de error o interfaces en tareas de soporte tecnico.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y se midieron, segun indica, en BF16 puro con decodificacion greedy (`temp=0.0`, `enable_thinking=True`) y el mismo arnes para los tres modelos.

| Benchmark | Qwen3.5-4B congelado | Qwen3.5-9B denso (BF16) | ToxSB Gen 4 v1.0 (~5,3B activos) |
|---|---:|---:|---:|
| SWE-Verified-Real-48 (10 turnos, Django+SymPy) | 5/48 (10,4%) | 10/48 (20,8%) | 14/48 (29,2%) |
| RepoCLI-48 (10 turnos, Py/TS/C/CLI) | 25/48 (52,1%) | 29/48 (60,4%) | 26/48 (54,2%) |
| Screenshot-to-UI (24) | 14/24 (58,3%) | 7/24 (29,2%) | 23/24 (95,8%) |
| Frontend Anti-Slop (auditoria Playwright) | 51,0% | 37,5% | 62,5% |
| WCAG Accessibility (auditoria DOM Playwright) | 36,5% | 36,5% | 51,0% |
| General Vision 40 (VQA) | 40/40 (100,0%) | 40/40 (100,0%) | 40/40 (100,0%) |
| McEval-C (50, ISO C17, BF16) | 22/50 (44,0%) | 31/50 (62,0%) | 32/50 (64,0%) |
| xCodeEval-C (120, C algoritmico) | 35/120 (29,2%) | 12/120 (10,0%) | 45/120 (37,5%) |
| HumanEval+ (164, EvalPlus) | 136/164 (82,9%) | 144/164 (87,8%) | 142/164 (86,6% BF16; 87,8% int4_mixed) |
| MultiPL-E TS (159) | 130/159 (81,8%) | 142/159 (89,3%) | 133/159 (83,6%) |
| BigCodeBench-Hard (148, Instruct) | 25/148 (16,9%) | 35/148 (23,6%) | 32/148 (21,6%) |

El autor tambien reporta 62,0% en McEval-C con cuantizacion `int4_g32` frente al 60,0% de Qwen3.5-9B en Q4. No se han publicado en la informacion disponible resultados de MMLU, GSM8K ni otros benchmarks generales fuera de los listados.

## Requisitos de hardware

- Huella de pesos por cuantizacion (segun el autor): ~6,1 GB en `int4` (g64 + lm_head INT8), ~6,6 GB en `int4_g32`, 7,32 GB en `int4_mixed` (pico de 8,92 GB con escritorio de Windows a 16K de contexto), ~10,4 GB en `int8` y ~18,2 GB en BF16.
- GPU de 6 GB (por ejemplo, RTX 3060 o RTX 4050 Laptop): modo `int4`, con 86,5–97,8 tok/s medidos en RTX 3080 10GB; el autor recomienda anadir `--quant-vision` para dejar margen de KV cache.
- GPU de 8 GB (RTX 3070, RTX 4060 8G): modo `int4_g32`, con ~80–90 tok/s esperados.
- GPU de 10–12 GB (RTX 3080 10G, RTX 3060 12G, RTX 4070 12G): modo `int4_mixed`, con 70,3–75,2 tok/s medidos; el autor lo presenta como calidad cercana a BF16.
- GPU de 16 GB (RTX 4060 Ti 16G, RTX 4080, RTX 5080): modo `int8` con W8A16 nativo en Triton, ~55–75 tok/s.
- GPU de 24 GB o mas (RTX 3090, RTX 4090, RTX 5090, A100): BF16 puro, ~18,2 GB de pesos, precision de referencia sin perdida.
- GPU legacy (sm < 8.0, RTX 20xx): requiere `pip install 'toxsb[legacy-gpu]'` y modo `--quant nf4` (~6,6 GB).
- Despliegue: el autor proporciona el paquete `toxsb` con `toxsb serve gen4` (servidor compatible con OpenAI y streaming SSE) y un motor de inferencia propio en github.com/ToxGL/toxsb. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Plataformas verificadas: NVIDIA CUDA en Windows nativo (sin WSL) y Linux. AMD ROCm y Apple Silicon MPS estan marcados como experimentales.
- Latencia y throughput: las cifras anteriores corresponden a una RTX 3080 10GB en Windows nativo con HTTP SSE en vivo; no se publican mediciones en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ToxSB Gen 4 v1.0 | 9,08B totales, ~5,3B–6,5B activos | no disponible | SWE-Verified-Real-48 29,2%; Screenshot-to-UI 95,8%; HumanEval+ 86,6% | Apache 2.0 | Hugging Face (42 descargas) |
| Qwen/Qwen3.5-4B (base congelado) | ~4B densos | no disponible | SWE-Verified-Real-48 10,4%; HumanEval+ 82,9%; General Vision 40/40 | no disponible en la informacion | Hugging Face |
| Qwen/Qwen3.5-9B | ~9B densos | no disponible | SWE-Verified-Real-48 20,8%; HumanEval+ 87,8%; MultiPL-E TS 89,3% | no disponible en la informacion | Hugging Face |

Frente a los dos modelos de referencia, ToxSB Gen 4 v1.0 destaca en tareas de vision UI y agentes de repositorio, mientras que el denso Qwen3.5-9B mantiene ventaja en HumanEval+, MultiPL-E TS, BigCodeBench-Hard y RepoCLI-48. Los datos de contexto y licencia de los modelos de referencia no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks publicados son conjuntos propios o de evaluacion definidos por el autor (SWE-Verified-Real-48, RepoCLI-48, Screenshot-to-UI, General Vision 40, Frontend Anti-Slop, WCAG Accessibility), no benchmarks independientes estandar; conviene tratarlos como indicativos.
- No se documenta la longitud de contexto, lo que impide planificar tareas de repositorio con arboles de codigo extensos sin pruebas previas.
- El soporte multilingue se limita a ingles y ruso; el castellano no figura entre los idiomas declarados.
- El modelo requiere `custom_code` y la libreria `toxsb` para su ejecucion; no se documenta compatibilidad con motores estandar como vLLM, llama.cpp, Ollama o TGI, lo que limita la integracion en infraestructuras existentes.
- La cuantizacion reduce la huella de forma agresiva en GPUs de 6–8 GB; el autor reporta degradacion en McEval-C (62,0% en `int4_g32` frente a 64,0% en BF16), por lo que en produccion conviene validar la precision del tramo elegido.
- AMD ROCm y Apple Silicon MPS estan marcados como experimentales; solo CUDA en Windows nativo y Linux esta verificado fisicamente.
- El modelo es un fine-tune de Qwen/Qwen3.5-4B con licencia Apache 2.0; no se detallan restricciones adicionales del autor, pero conviene revisar la licencia del modelo base antes de uso comercial.
- Riesgo de alucinacion y sesgos: no se publica informacion sobre evaluaciones de sesgo, seguridad o tasas de alucinacion; al tratarse de un modelo orientado a codigo, la generacion de APIs o dependencias inexistentes es un riesgo a mitigar con verificacion automatica.
- El repositorio es pequeno en adopcion (42 descargas, 0 likes) y reciente (creado en diciembre de 2026), por lo que la validacion de la comunidad es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ToxGl/ToxSB-Gen4-v1.0
- Familia de modelos ToxSB (Gen 1 – Gen 4): https://huggingface.co/ToxGl
- Motor de inferencia, benchmarks y scripts de verificacion: https://github.com/ToxGL/toxsb
- Logs de evaluacion por tarea: https://github.com/ToxGL/toxsb/tree/main/benchmarks
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
