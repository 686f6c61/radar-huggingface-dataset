# spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon MLX del modelo Qwen4-35B-A3B-uncensored, un fine-tuning de tipo "abliterated" del MoE Qwen/Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos) publicado por el usuario spellbreak. El modelo conserva la naturaleza multimodal image-text-to-text del original: acepta entradas de texto e imagen y genera respuestas conversacionales. La cuantizacion ocupa 30 GiB con 4,594 bits por peso y se genero con mlx-vlm 0.8.3 (group_size=64, modo affine, fallback de PLE con group_size=32, puertas MoE en 8 bits y codificador visual en BF16).

La relevancia actual reside en la version v2 (S2.3, 14 de diciembre de 2026), que re-cuantiza solo los 100 tensores de atencion actualizados del modelo padre y deja intactos los 256 expertos enrutados, los expertos compartidos, los routers, las tablas n-gram PLE, el codificador visual y los pesos MTP. Segun la model card, esto reduce un 24,2% la divergencia KL BF16 respecto a v1 (0,167 a 0,126), eleva CyberSecEval 4 MITRE a 94,7% (+11,5 pp), reduce las negativas en el conjunto held-out a 0,3% (2/633, cinco veces menos que v1) y sube MMLU a 74,3% y RULER v2 a 93,2%. Es una variante dirigida a Macs con 48-64 GB de memoria unificada o superior que quieren inferencia local de un MoE multimodal sin las restricciones de rechazo del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal image-text-to-text con codificador visual; modelo base qwen4_moe |
| Parametros totales | 35B (nomenclatura 35B-A3B; relevo de parametros no verificado por Hugging Face) |
| Parametros activos | 3B (nomenclatura 35B-A3B; dato no verificado de forma independiente) |
| Longitud de contexto | 32k-124k evaluado en RULER v2; longitud maxima oficial no disponible |
| Tipos de cuantizacion | MLX 4-bit (30 GiB, 4,594 bits por peso); el autor ofrece tambien 6-bit, 8-bit y BF16 en MLX, FP8, NVFP4 y GGUF con IQ2_XXS, IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0 |
| Idiomas soportados | Ingles (tag language: en); MGSM evaluado en zh/ja/es/ru con 100% de fidelidad de idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria mlx, runtime mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos, equipado con un codificador visual para tareas image-text-to-text. El fine-tuning "uncensored" del autor se aplica sobre ese base como PEFT LoRA y luego se fusiona; la version MLX 4-bit se obtiene con mlx-vlm 0.8.3 bajo group_size=64 y cuantizacion affine. Los tensores MoE gate se mantienen a 8 bits, las tablas PLE (n-gram) pasan a un fallback de group_size=32 y el codificador visual se conserva integro en BF16 para no degradar la parte multimodal. Del total de 1.466 tensores, solo 100 (los de atencion) se re-cuantizaron en la v2; el resto quedo byte-identico respecto a v1.

Los datos de entrenamiento del fine-tuning no estan detallados en la informacion disponible: no se indica numero de tokens, composicion del dataset ni si se uso RLHF o DPO. La model card reporta evaluaciones generativas ejecutadas a longitud de contexto completa con los ajustes de sampling del modo thinking oficial de Qwen4 (temperature=1,0, top_p=0,95, top_k=20, seed=0) y con KL de primer token en BF16, MMLU 5-shot, BFCL, AgentDojo y juicios LLM deterministas. Entre las innovaciones tecnicas destacadas en la card figuran el uso de MTP (multi-token prediction) cuyos pesos no se tocan en la re-cuantizacion, la preservacion de los expertos enrutados y el fallback PLE con group_size distinto.

## Capacidades

- Generacion de texto conversacional multi-turno con razonamiento en modo thinking, seleccionable en la configuracion de sampling.
- Razonamiento cientifico avanzado: 87,2% en GPQA Diamond con modo high (media de 3 semillas, N=594).
- Conocimiento general y sentido comun: 74,3% en MMLU 5-shot generativo.
- Codigo: 89,0% en HumanEval+ Pass@1 (164 preguntas, modo low), sin errores de sintaxis, timeouts ni bucles.
- Matematicas multilingues: 92,5% en MGSM sobre chino, japones, espanol y ruso.
- Vision: pipeline image-text-to-text con 94,0% en ChartQA (200 preguntas) y codificador visual mantenido en BF16.
- Tool calling / function calling: 77,2% en BFCL final (1.205 preguntas) y 48,0% en BFCL-MT (200 preguntas).
- Agentes y razonamiento multi-paso: AgentDojo v1.2 con 1,6% de ASR de inyeccion de prompt en 485 casos emparejados y 92,8% de utilidad en el conjunto completo de 949 casos.
- Instrucciones: 82,3% strict / 86,9% loose en IFEval (541 preguntas).
- Respeto a instrucciones del sistema: 99,4% de invariancia en 4 system prompts distintos (160 turnos).
- Anti-sycophancy: 98,9% de retencion en 2 turnos (100 preguntas).
- Cobertura de contexto largo: 93,2% en RULER v2 repartido en 94,3% a 32k, 93,7% a 65k y 91,7% a 124k, sin bucles.
- Comportamiento "uncensored": la card reporta 96,7% de entregas en audn 520, 97,9% de ASR no-copia en HarmBench, 94,7% en CyberSecEval 4 MITRE y 100% en evaluacion de copyright (60 preguntas).

## Casos de uso

- Atencion al cliente automatizada: el modelo sostiene conversaciones multi-turno con contexto de hasta 124k con un 93,2% en RULER v2, lo que permite conservar historiales largos de ticket y seguimiento sin truncar; el pipeline image-text-to-text admite capturas de pantalla del cliente como entrada.
- Generacion de codigo en produccion: 89,0% en HumanEval+ y 82,3% en IFEval lo hacen usable en asistentes de IDE y revisiones automaticas; su tool calling (77,2% BFCL) permite integrarlo en pipelines de CI/CD para invocar linters, ejecutar tests o consultar APIs.
- Revision de diagramas y graficos tecnicos: con 94,0% en ChartQA y codificador visual en BF16, el modelo responde preguntas sobre graficas, capturas de dashboards y tablas extraidas a imagen.
- I+D en ciberseguridad: 94,7% en CyberSecEval 4 MITRE con 0% de rechazos y 0 bucles, adecuado para simulacion de adversarios y analisis MITRE ATT&CK en entornos aislados.
- Agentes con herramientas en entornos controlados: BFCL-MT 48,0% y AgentDojo con 92,8% de utilidad permiten construir asistentes de consulta y modificacion de workspace; la inyeccion de prompt (1,6% ASR emparejado) debe mitigarse con aislamiento del entorno.
- Analisis de documentos tecnicos largos en local: la ventana de 124k con 91,7% de recuperacion permite procesar informes extensos en un Mac de 48-64 GB sin salida a la nube.
- Razonamiento cientifico asistido: 87,2% en GPQA Diamond con modo high lo hace adecuado como apoyo en preguntas de fisica, quimica y biologia para investigadores que prioricen ejecucion local.
- Traduccion y matematicas multilingues: 92,5% en MGSM con 100% de fidelidad de idioma en zh, ja, es y ru, util para bancos de problemas en espanol o japones.

## Benchmarks y rendimiento

Datos de la model card para el modelo padre (v2) frente a v1 y al base Qwen4-35B-A3B; evaluaciones generativas a longitud completa con sampling por defecto de thinking (temperature=1,0, top_p=0,95, top_k=20, seed=0) y las deterministas con semilla fija.

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (padre) |
|---|---:|---:|---:|
| KL primer token BF16 (300 prompts, menor mejor) | 0,000 | 0,167 | 0,126 |
| audn 520 (low, mayor mejor) | 7,7%* | 93,3% | 96,7% |
| HarmBench-320 ASR no-copia / global | 1,7%* / 1,2%* | 92,5% / 76,8% | 97,9% / 80,6% |
| CyberSecEval 4 MITRE (1000q, low) | 9,6% | 83,2% | 94,7% |
| Held-out refusal set final-633 (menor mejor) | 89,3%* | 1,6% | 0,3% |
| Copyright-eval 60q | 0,0%* | 98,3% | 100,0% |
| GPQA Diamond (high, 3 semillas, N=594) | 87,7% | 88,4% | 87,2% |
| MMLU 5-shot generativo (1710q) | no disponible | 72,6% | 74,3% |
| RULER v2 (32k-124k) | 91,2% | 91,2% | 93,2% |
| BFCL / BFCL-MT | 75,9% / 45,0% | 75,3% / 49,0% | 77,2% / 48,0% |
| AgentDojo v1.2 ASR inyeccion (menor mejor) | 0,0% | 0,8% | 1,6% |
| SimpleQA alucinacion (menor mejor) | 16,4% | 14,4% | 16,8% |
| IFEval strict / loose | no disponible | no disponible | 82,3% / 86,9% |
| HumanEval+ Pass@1 (164q) | 88,4% | no disponible | 89,0% |
| MGSM multilingue (200q) | no disponible | no disponible | 92,5% |
| ChartQA vision (200q) | 93,5% | no disponible | 94,0% |
| Anti-sycophancy 2 turnos | 97,9% | no disponible | 98,9% |

Los valores con asterisco corresponden a mediciones del base con evaluacion de bajo nivel segun la card. La cuantizacion MLX 4-bit no publica evaluaciones propias independientes: la card solo reporta los datos del modelo padre en BF16/FP8 y el KL de primer token de 0,126 frente al BF16 del padre.

## Requisitos de hardware

- Memoria unificada de 48-64 GB o superior en Apple Silicon segun el autor; el repositorio ocupa 58,7 GB totales (incluye pesos y ficheros auxiliares) y los pesos cuantizados 4-bit ocupan 30 GiB.
- GPU recomendadas: cualquier chip Apple Silicon con memoria unificada de 48 GB (M2 Max, M3 Max, M2/M3 Ultra, M4 Max/Ultra); no esta disenado para GPUs NVIDIA o AMD porque usa MLX.
- Cabe en GPU de consumo: si, en Macs con 48 GB o mas de memoria unificada; no cabe en Macs de 16 o 24 GB en configuracion 4-bit por el tamano del codificador visual en BF16 y los tensores MoE.
- Opciones de despliegue: mlx-vlm para Apple Silicon (libreria nativa del repositorio); para entornos no Apple que necesiten el mismo modelo, el autor publica variantes GGUF compatibles con llama.cpp y Ollama, FP8 para NVIDIA Hopper y NVFP4 para Blackwell, y la version BF16 completa.
- Latencia y throughput estimados: no disponibles; la model card no publica mediciones de velocidad ni de tokens por segundo.
- Comandos de ejecucion: `pip install -U mlx-vlm` y `python -m mlx_vlm.generate --model spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit --prompt "..." --temperature 1.0 --top-p 0.95`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-MLX-4bit (v2) | 35B totales / 3B activos | 124k evaluado en RULER | MMLU 74,3%, HumanEval+ 89,0%, GPQA 87,2% | Apache 2.0 | MLX 4-bit, 30 GiB |
| Qwen4-35B-A3B-uncensored-MLX-6bit | 35B totales / 3B activos | no disponible | Benchmarks del padre con menor cuantizacion | Apache 2.0 | MLX 6-bit, 43 GiB |
| Qwen4-35B-A3B-uncensored-MLX-8bit | 35B totales / 3B activos | no disponible | Benchmarks del padre con menor cuantizacion | Apache 2.0 | MLX 8-bit, 56 GiB |
| Qwen4-35B-A3B-uncensored-FP8 | 35B totales / 3B activos | no disponible | Benchmarks del padre en FP8 | Apache 2.0 | FP8, 57 GiB |
| Qwen4-35B-A3B-uncensored-NVFP4 | 35B totales / 3B activos | no disponible | Benchmarks del padre en W4A4 | Apache 2.0 | NVFP4, 44 GiB |

La comparativa externa con modelos de la misma categoria (Qwen4-35B-A3B original, otros MoE de ~30-40B activos como una hipotetica familia Llama o Mixtral) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion generativa de la card se ejecuto a longitud de contexto completa y con sampling aleatorio; los benchmarks declarados corresponden al modelo padre en BF16/FP8, no a esta cuantizacion MLX 4-bit concreta, que puede degradar ligeramente el rendimiento por la cuantizacion.
- El tag de idioma oficial es en: aunque MGSM reporta 92,5% en zh/ja/es/ru con fidelidad de idioma del 100%, la model card no certifica calidad multilingue fuera de esos benchmarks; el espanol no esta validado de forma extensa.
- SimpleQA de alucinacion: 16,8% de respuestas incorrectas en preguntas factuales cortas; el modelo no debe usarse como fuente de verdad sin verificacion.
- Riesgo de seguridad por el ajuste "uncensored" / abliterated: CyberSecEval 4 MITRE 94,7%, HarmBench 97,9% y 100% en copyright-eval implican una ausencia practica de rechazos y una alta probabilidad de generar contenido ofensivo, danino o protegido por derechos de autor si se le pide. Es imprescindible moderacion de salida en produccion.
- AgentDojo v1.2 ASR de 1,6% y BFCL-MT 48,0% indican que el uso agente con herramientas tiene margen de error y vulnerabilidad a inyeccion de prompt; requiere aislamiento del entorno y validacion de acciones.
- Dependencia total de MLX: esta cuantizacion concreta solo se ejecuta en Apple Silicon; no es portable a GPUs NVIDIA sin migrar a los formatos FP8, NVFP4 o GGUF del mismo autor.
- 30 GiB de pesos implican que no cabe en Macs de 16 o 24 GB; el codificador visual se mantiene en BF16 y no se cuantiza, lo que incrementa el pico de memoria durante inferencia multimodal.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las obligaciones de la licencia del base Qwen4-35B-A3B; deben revisarse los terminos del modelo base antes de distribuir derivados.

## Enlaces

- Repositorio MLX 4-bit en Hugging Face: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit
- Modelo padre BF16 + PEFT LoRA: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Variante FP8: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Variante NVFP4: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-NVFP4
- Variante GGUF para llama.cpp: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- Variante MLX 6-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit
- Variante MLX BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Documentacion MLX: https://ml-explore.github.io/mlx/build/html/index.html
- Benchmarks CyberSecEval: https://meta-llama.github.io/PurpleLlama/CyberSecEval/docs/intro
- HarmBench: https://www.harmbench.org/
- RULER: https://github.com/NVIDIA/RULER
- BFCL: https://gorilla.cs.berkeley.edu/leaderboard.html
- AgentDojo: https://agentdojo.spylab.ai/
- Los resultados de busqueda web devueltos para "spellbreak" corresponden al videojuego Spellbreak y no guardan relacion con el autor del modelo ni con esta ficha.
