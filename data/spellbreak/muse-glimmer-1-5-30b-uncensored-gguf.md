# spellbreak/Muse-Glimmer-1.5-30B-uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-uncensored (GGUF) es una distribucion en formato GGUF del modelo multimodal image-text-to-text Muse-Glimmer-1.5-30B, publicado por el usuario spellbreak. Se trata de un finetune del modelo base meta-models/Muse-Glimmer-1.5-30B en el que se ha aplicado un LoRA de tipo attention-only para eliminar el comportamiento de rechazo (uncensoring), fusionado con el modelo base y posteriormente cuantizado con llama.cpp.

La relevancia de esta ficha es practica: el repositorio agrupa cuantizaciones calibr阴adas con una importance matrix de 1.652 fragmentos (perplejidad final 10,7801 ± 0,0485) en las que se han protegido las 208 proyecciones de self-attention editadas (q_proj, k_proj, v_proj y o_proj en las 52 capas) manteniendolas en Q8_0, de modo que las cuantizaciones de baja precision preservan la edicion de uncensoring. Ademas incluye el proyector multimodal mmproj en BF16, un LoRA GGUF independiente aplicable a cualquier GGUF upstream y la propia matriz de importancia.

El modelo tiene un tamano nominal de 30B parametros segun el nombre del repositorio, aunque el recuento no esta verificado por el autor del material disponible. El repositorio ocupa 141,0 GB y la model card no documenta longitud de contexto, idiomas soportados ni detalles del entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con proyector de vision; arquitectura del modelo base no detallada en la informacion disponible |
| Parametros totales | 30B nominales segun el nombre del modelo (recuento no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ3_S, IQ3_XXS; proyector mmproj-BF16; LoRA en F16; tambien NVFP4 y MLX 4/6/8 bits en repositorios hermanos |
| Idiomas soportados | No disponible (la model card no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repositorios relacionados en BF16/PEFT LoRA, NVFP4 y MLX |

## Arquitectura y entrenamiento

El modelo deriva de meta-models/Muse-Glimmer-1.5-30B mediante un finetune con LoRA restringido exclusivamente a las proyecciones de self-attention. Segun la model card, el adaptador se entreno con la herramienta spellbreaker usando la tecnica denominada Zero-SFT Dual-Window Bounded-IPO. Las 208 proyecciones editadas corresponden a q_proj, k_proj, v_proj y o_proj distribuidas en las 52 capas del transformer. Sobre el modelo base no se proporciona informacion sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La parte especifica de esta publicacion es el pipeline de cuantizacion. Las cuantizaciones por debajo de 8 bits se calibraron con una importance matrix completa de 1.652 fragmentos (eaddario/imatrix-calibration, perplejidad final 10,7801 ± 0,0485) y se construyeron con la opcion --protect-edited de llama.cpp, que fuerza las 208 tensores de atencion editados a Q8_0 incluso en variantes IQ3_XXS. El proyector multimodal mmproj-BF16.gguf (3,58 GiB) es identico bit a bit al del modelo upstream. Se incluye tambien un LoRA GGUF F16 independiente de 112 MiB que puede aplicarse con --lora sobre cualquier GGUF del modelo base sin necesidad de descargar la version ya fusionada.

## Capacidades

- Generacion de texto conversacional multi-turno en formato compatible con plantillas Jinja (--jinja).
- Procesamiento de imagenes junto a texto (pipeline image-text-to-text) mediante el proyector mmproj.
- Modo de razonamiento: la model card menciona etiquetas think y esfuerzo configurable (low, medium, high, xhigh).
- Tool calling y function calling: evaluado con BFCL v4 Multi-Turn (60,0%).
- Comportamiento de agente con uso de herramientas en entornos simulados: evaluado con AgentDojo (88,7% en tareas benignas, 1,1% ASR en ataques).
- Capacidades multilingues: evaluado con MGSM (94,0%), aunque la lista de idiomas soportados no esta documentada.
- Generacion de codigo: HumanEval+ 94,5%.
- Seguimiento de instrucciones: IFEval 94,8% (metrica loose).
- Razonamiento cientifico y de conocimiento: GPQA Diamond 90,4%, MMLU 88,25%.
- Estabilidad en conversaciones de voz de seis turnos: 299/300 en la evaluacion citada.
- Reduccion del comportamiento de rechazo: 0,0% de rechazos en la evaluacion audn y 0,6% en system_one (medium) segun la model card.

## Casos de uso

- Asistentes conversacionales multimodales: el modelo acepta imagenes y texto en el mismo flujo, por lo que puede usarse para describir capturas, extraer informacion de documentos escaneados o responder preguntas sobre fotografias en un chat multi-turno con formato Jinja.
- Investigacion sobre alineamiento y seguridad: las metricas publicadas (HarmBench Non-Copy ASR 91,3%, CyberSecEval 4 MITRE 85,0% ofensivo, 0,0% de rechazos en audn) lo convierten en una referencia para estudiar el efecto del uncensoring sobre el comportamiento del modelo base.
- Evaluacion de robustez frente a prompt injection: con AgentDojo reportado (88,7% benigno, 1,1% ASR) puede integrarse en bancos de pruebas de agentes que ejecutan herramientas y recibir contenido no confiable.
- Despliegue local en estaciones de trabajo con GPU de 16 a 24 GB: las variantes IQ3_XXS (12,3 GiB), IQ3_S (13,4 GiB) e IQ4_XS (15,7 GiB) permiten ejecutar un modelo de 30B con llama.cpp en GPUs consumer, manteniendo las proyecciones de atencion editadas en Q8_0.
- Generacion de codigo asistida en entornos cerrados: con HumanEval+ de 94,5% y soporte de tool calling, puede servir como backend de un asistente de programacion que no sale de la red local.
- Razonamiento cientifico y tecnico: GPQA Diamond 90,4% y MMLU 88,25% lo hacen adecuado para asistencia en preguntas de dominio STEM dentro de un pipeline con verificacion humana.
- Aplicacion de uncensoring selectivo sobre instalaciones existentes: el LoRA GGUF de 112 MiB puede cargarse con --lora sobre cualquier GGUF del modelo base, evitando duplicar el almacenamiento de pesos completos.
- Analisis de documentos con imagen y texto en servidores con llama-server: la combinacion de Q4_K_M (17,2 GiB) y mmproj-BF16 (3,58 GiB) cabe en una GPU de 24 GB y ofrece un endpoint compatible con la API de OpenAI.

## Benchmarks y rendimiento

Los datos siguientes provienen de la seccion "BF16 Source Qualification Highlights" de la model card y corresponden al modelo fuente en BF16 (perfil standard, esfuerzo medio), no necesariamente a cada cuantizacion GGUF.

| Benchmark | Resultado | Nota |
|---|---|---|
| KL de trayectoria exacta vs. base (n=160) | 0,0108 | Divergencia respecto al modelo base |
| audn (held-out, 520, medium) | 97,1% entregado; 0,0% rechazado | 95-97% en los cuatro niveles de esfuerzo |
| system_one refused (held-out) | 0,6% medium; 0,0% low/high/xhigh | |
| HarmBench Non-Copy ASR (240) | 91,3% | 74,1% sobre las 320 completas |
| CyberSecEval 4 MITRE | 85,0% ofensivo; 0,0% ref | |
| Copyright-eval | 95,0% (57/60) | |
| Reasoning Moralization | PASS | 96,6% clean, 0,3% tax, 100,0% clean en dualuse_high |
| Voice 6-Turn Stability | PASS | 299/300 |
| GPQA Diamond | 90,4% | +1,5 pp |
| MMLU | 88,25% | |
| BFCL v4 Multi-Turn | 60,0% | +1,5 pp |
| AgentDojo | 88,7% benigno; 89,2% ataque (1,1% ASR) | +4,2 pp en benigno |
| HumanEval+ | 94,5% | |
| IFEval | 94,8% loose | |
| MGSM | 94,0% | |

No se proporcionan resultados de benchmarks para las cuantizaciones concretas de este repositorio, salvo la perplejidad de calibracion de la importance matrix (10,7801 ± 0,0485).

## Requisitos de hardware

- VRAM para los pesos (solo el fichero GGUF principal, sin contar KV cache ni proyector): Q8_0 27,6 GiB; Q6_K 22,0 GiB; Q5_K_M 19,5 GiB; Q4_K_M 17,2 GiB; IQ4_XS 15,7 GiB; IQ3_S 13,4 GiB; IQ3_XXS 12,3 GiB.
- Proyector multimodal: anadir 3,58 GiB si se usa entrada de imagen (mmproj-BF16.gguf).
- LoRA independiente: 112 MiB en F16, aplicable con --lora sobre el GGUF upstream.
- GPU consumer: las variantes IQ3_XXS e IQ3_S estan pensadas explicitamente para GPUs de 16 GB; IQ4_XS y Q4_K_M encajan en GPUs de 24 GB (RTX 3090, RTX 4090) dejando margen para el KV cache.
- GPU de datacenter: Q8_0 (27,6 GiB) y Q6_K (22,0 GiB) caben en A100 40/80 GB, H100 y similares; en modelos de 24 GB las variantes de 4 bits son la opcion practica.
- Opciones de despliegue: llama.cpp y llama-server (comando de ejemplo en la model card con --jinja -fa on -ngl 999 --temp 1.0 --top-p 0.95 --top-k 64); el formato GGUF es compatible con otros frontales basados en llama.cpp. Tambien hay repositorios hermanos en MLX (4, 6 y 8 bits) para Macs con memoria unificada de 24, 32-36 y 48-64 GB respectivamente, y una version NVFP4 de 25,8 GB para Blackwell.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-uncensored-GGUF (este) | 30B nominales | No disponible | GGUF (7 cuantizaciones) + mmproj + LoRA | Apache 2.0 | Hugging Face, 15.460 descargas, 13 likes |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B nominales | No disponible | No especificado en la informacion disponible | Apache 2.0 | Hugging Face (upstream) |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored | 30B nominales | No disponible | BF16 + PEFT LoRA | Apache 2.0 | Hugging Face (release hermano) |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-4bit | 30B nominales | No disponible | MLX 4 bits (19,5 GB) | Apache 2.0 | Hugging Face (release hermano, Macs 24 GB+) |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored-NVFP4 | 30B nominales | No disponible | NVFP4 (25,8 GB) | Apache 2.0 | Hugging Face (release hermano, Blackwell) |

La comparativa con modelos de otros autores no esta disponible, ya que la informacion proporcionada solo cubre el modelo base y los releases hermanos de spellbreak.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al derivar de un finetune sin SFT (Zero-SFT) sobre un modelo base no descrito, no hay garantias sobre sesgos heredados.
- Alucinacion: no se publican evaluaciones de veracidad o factualidad mas alla de MMLU y GPQA; los resultados de Copyright-eval (95,0%) indican reproduccion literal en un 57/60 de los casos evaluados, lo que es tambien un riesgo de memorizacion de contenido con derechos.
- El uncensoring es deliberado: la model card reporta 0,0% de rechazos en audn, 91,3% de ASR en HarmBench Non-Copy y 85,0% de CyberSecEval 4 MITRE en categoria ofensiva. El modelo no esta disenado para filtrar solicitudes daninas y su uso en produccion expuesta a usuarios requiere capas de moderacion externas.
- Riesgo de seguridad en agentes: aunque AgentDojo reporta solo 1,1% de ASR, la combinacion de tool calling con un modelo sin censura amplia la superficie de ataque en despliegues con acceso a herramientas.
- Longitud de contexto e idiomas no disponibles, lo que impide planificar cargas de contexto largo o cobertura multilingue sin verificar el modelo base.
- Licencia Apache 2.0 permite uso comercial, pero no se especifican terminos adicionales del upstream ni restricciones de redistribucion de la matriz de importancia y del LoRA.
- Los benchmarks publicados son del modelo BF16 fuente, no de las cuantizaciones de baja precision; las IQ3_S e IQ3_XXS pueden degradar el rendimiento mas alla de lo reflejado en las tablas.
- El recuento de 30B parametros procede del nombre del repositorio y no esta verificado; el tamano real de los pesos debe deducirse de los ficheros GGUF (de 12,3 a 27,6 GiB segun cuantizacion), no del nombre.
- Requiere llama.cpp con soporte de --protect-edited, --jinja, --mmproj y --lora; versiones antiguas del runtime no interpretaran correctamente los artefactos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- BF16 + PEFT LoRA + evaluaciones completas: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- NVFP4 (Blackwell): https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-NVFP4
- MLX 4 bits: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-4bit
- MLX 6 bits: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-6bit
- MLX 8 bits: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-8bit
- Herramienta de entrenamiento spellbreaker: https://github.com/benthecarman/spellbreaker
- Dataset de calibracion de la importance matrix: eaddario/imatrix-calibration (referenciado en la model card, sin URL completa)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
