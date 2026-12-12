# saimcodes/Inkling-2-Mini-LA-Quant-GGUF

## Resumen

Inkling-2-Mini-LA-Quant-GGUF es una cuantizacion de precision mixta del modelo thinkingmachines/Inkling-2-Mini, un Mixture-of-Experts (MoE) con 128 expertos, 26.070.390.272 parametros totales y aproximadamente 1.600 millones de parametros activos. El modelo base emplea una arquitectura de bucle (Loop Core) con 24 capas fisicas que se ejecutan como 48 capas virtuales a lo largo de tres pasadas. Esta version, desarrollada por Muhammad Saim (saimcodes) y publicada bajo licencia Apache-2.0, aplica una tecnica propia denominada LA-Quant (Loop-Aware Compression), que combina poda estratificada por pasada de expertos y destilacion diferenciable de escalas de bloque GGUF anclada en L2.

El problema que resuelve es el de ejecutar un MoE multimodal de 26.000 millones de parametros con vision y decodificacion especulativa en una unica GPU de consumo de 12 GB de VRAM (RTX 3060) con menos de 2 GB de RAM de host. Para ello se ofrecen dos cuantizaciones: 2.4 bpw (7,74 GB) y 2.6 bpw (8,44 GB), acompanadas de un proyector de vision en F16 (0,64 GB) y un drafter especulativo DSpark en Q8_0 (0,50 GB).

La relevancia actual reside en que mantiene el 100% de los 128 expertos del modelo original (no se podan expertos en el artefacto final, solo se cuantizan), conserva capacidades multimodales de grounding sobre capturas de pantalla y ofrece velocidades de 55 a 62 tokens por segundo mediante decodificacion especulativa en hardware de gama media. Todo el pipeline es reproducible gracias a la matriz de importancia imatrix incluida y al codigo publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con Loop Core (24 capas fisicas / 48 virtuales en 3 pasadas), vision-language |
| Parametros totales | 26.070.390.272 (26,1B) |
| Parametros activos | ~1,6B (128 expertos, todos conservados) |
| Longitud de contexto | 64K tokens (probado a 64K con 10.396 MiB de VRAM en 2.4 bpw); configuracion de ejemplo a 16K |
| Tipos de cuantizacion | GGUF 2.4 bpw y 2.6 bpw (precision mixta LA-Quant); proyector de vision F16; drafter Q8_0; imatrix incluida |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp b12818+) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 128 expertos y un diseno de bucle: 24 capas fisicas se reutilizan a lo largo de tres pasadas para producir el equivalente funcional a 48 capas virtuales, con aproximadamente 1,6B de parametros activos por token sobre un total de 26,1B. Esta estructura de bucle es la que motiva la tecnica LA-Quant: la compresion se estratifica por pasada del bucle en lugar de tratar todas las capas por igual, y las escalas de bloque GGUF se ajustan mediante destilacion forward-KL diferenciable anclada en L2. El resultado son dos variantes de precision mixta (2.4 y 2.6 bits por peso) que preservan los 128 expertos originales.

El proceso de cuantizacion se documenta en un preprint de Zenodo (DOI 10.5281/zenodo.25058774) de 18 paginas y en el repositorio saim-x/inkling-prune, que incluye cuantizador y benchmarks bajo Apache-2.0. Se emplea una imatrix de 618 fragmentos con decontaminacion de 13 gramos (imatrix_rich_v200.gguf) para la re-cuantizacion reproducible. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO; esos datos corresponden a thinkingmachines/Inkling-2-Mini y no se detallan en la informacion proporcionada. La innovacion destacable anadida por esta version es la decodificacion especulativa mediante el drafter DSpark en Q8_0, que eleva el throughput hasta 61,8 tok/s en una RTX 3060.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de hasta 64K tokens.
- Razonamiento y modo thinking (la model card menciona etiquetas think en el modelo base).
- Generacion de codigo: evaluado en HumanEval y MBPP.
- Razonamiento matematico: evaluado en GSM8K.
- Vision y grounding multimodal: procesa capturas de pantalla e imagenes mediante mmproj-F16.gguf, con soporte de prediccion de coordenadas en pixeles crudos (raw-pixel coords) para automatizacion de GUI.
- Tool calling / function calling: retiene el 100% en el benchmark Tool-100.
- Uso como agente con Playwright: mejor resultado de la categoria en tareas de automatizacion de navegador (5/5 en 2,62 s con 2.4 bpw).
- Decodificacion especulativa integrada mediante drafter DSpark (n=2) en llama.cpp.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de navegador con agentes: el modelo alcanza 5/5 en tareas Playwright en 2,62 s con la variante 2.4 bpw, lo que lo hace adecuado para pipelines de testing end-to-end y scraping guiado por instrucciones en lenguaje natural.
- Grounding sobre capturas de pantalla: con el proyector de vision y la prediccion de coordenadas en pixeles crudos, puede localizar elementos de interfaz para RPA (automatizacion robotica de procesos) en escritorios y aplicaciones web.
- Asistente de codigo en local: sus resultados de HumanEval (85,4%) y MBPP (82-83%) permiten integrarlo en entornos de desarrollo con GPU de 12 GB, sin enviar codigo a servicios externos.
- Razonamiento matematico y tutoria: GSM8K al 93,3% en 2.4 bpw lo habilita para resolver problemas aritmeticos paso a paso en aplicaciones educativas autoalojadas.
- Agentes con tool calling: la retencion del 100% en Tool-100 permite construir flujos multi-paso que invocan APIs y funciones externas con el modelo sirviendo como planificador.
- Despliegue en estaciones de trabajo con una sola GPU: al caber en 12 GB de VRAM con menos de 2 GB de RAM de host, es viable para prototipos y demos en equipos de desarrollo convencionales con llama.cpp.
- Procesamiento de documentos con imagen y texto: la pipeline image-text-to-text permite extraer y razonar sobre contenido de capturas, formularios o diagramas en flujos de back-office.

## Benchmarks y rendimiento

Resultados publicados en la model card para las dos cuantizaciones, comparados contra Q8_0 como referencia de retencion:

| Benchmark | 2.4 bpw | 2.6 bpw | Notas |
|---|---:|---:|---|
| HumanEval | 85,4% | 85,4% | Retencion global 4 suites: 98,0% (2.4) / 96,9% (2.6) vs Q8_0 |
| MBPP-100 | 82,0% | 83,0% | 2.6 bpw es el mejor resultado global de MBPP-100 |
| GSM8K | 93,3% | 88,3% | |
| Tool-100 | 100% | 100% | |
| ARC-C | 90,4% | 92,4% | |
| MMLU-Pro | 41,5% | 41,0% | 2.4 bpw lidera en esta metrica |
| Playwright (SoM) | 5/5 en 2,62 s | 5/5 en 4,78 s (raw-pixel coords) | Mejor velocidad en 2.4 bpw; mejor grounding raw-pixel en 2.6 bpw |
| Throughput (RTX 3060, DSpark n=2) | 61,8 tok/s (62,2% aceptacion, 11.172 MiB VRAM) | 55,2 tok/s (11.837 MiB VRAM) | Contexto de 64K: 10.396 MiB en 2.4 bpw |

No se han publicado en la informacion disponible resultados del modelo base sin cuantizar para comparacion directa, salvo la referencia Q8_0 usada para calcular la retencion.

## Requisitos de hardware

- VRAM estimada: 11.172 MiB para 2.4 bpw con DSpark n=2; 11.837 MiB para 2.6 bpw; 10.396 MiB a contexto de 64K con 2.4 bpw. Sumar 0,64 GB del proyector de vision y 0,50 GB del drafter.
- RAM de host: menos de 2 GB segun la model card.
- GPU recomendada: RTX 3060 de 12 GB como objetivo de diseno; cualquier GPU con 12 GB o mas de VRAM (RTX 4070 Ti, RTX 4080, A100, H100) puede ejecutarlo con mayor margen.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o superiores.
- Opciones de despliegue: llama.cpp b12818+ (llama-server con --mmproj, --spec-type draft-dspark, -fa on, ctk/ctv q8_0); compatible con endpoints; no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: 61,8 tok/s (2.4 bpw) y 55,2 tok/s (2.6 bpw) en RTX 3060 con decodificacion especulativa DSpark n=2 y 62,2% de tasa de aceptacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-LA-Quant 2.4/2.6 bpw | 26,1B totales / ~1,6B activos | 64K | Apache-2.0 | GGUF en HF | Vision + tool calling + drafter especulativo; 12 GB VRAM |
| thinkingmachines/Inkling-2-Mini (base) | 26,1B totales / ~1,6B activos | no disponible | Apache-2.0 | HF | Modelo sin cuantizar; referencia Q8_0 usada para medir retencion |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos comparables en la informacion disponible |

## Limitaciones y advertencias

- La cuantizacion a 2.4 bpw introduce perdida medible: la retencion global frente a Q8_0 es del 98,0% (2.4 bpw) y del 96,9% (2.6 bpw), con caidas notables en MMLU-Pro (41,5%) y en GSM8K para 2.6 bpw (88,3% frente a 93,3%).
- No se dispone de informacion sobre sesgos del modelo base ni sobre su comportamiento en idiomas distintos del ingles; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinacion inherente a los modelos generativos; los resultados de benchmarks no garantizan fiabilidad en dominios especializados.
- Requiere llama.cpp b12818+ sin parches; versiones anteriores pueden no cargar los GGUF de precision mixta.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones del modelo base (thinkingmachines/Inkling-2-Mini) deben verificarse por separado.
- El rendimiento medido corresponde a una RTX 3060 de 12 GB; en GPUs con menos VRAM no cabria la configuracion completa con vision y drafter.
- La model card no detalla el dataset de entrenamiento del modelo base ni los procesos de alineacion, por lo que no es posible evaluar sesgos de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-Quant-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper (Zenodo, DOI): https://doi.org/10.5281/zenodo.25058774
- PDF del paper en GitHub: https://github.com/saim-x/inkling-prune/blob/main/paper/saim2026_loop_aware_moe_compression.pdf
- Codigo y benchmarks: https://github.com/saim-x/inkling-prune
- Informe tecnico: https://github.com/saim-x/inkling-prune/blob/main/docs/TECHNICAL_REPORT.md
- Perfil del autor en X: https://x.com/saimcodes
- ORCID del autor: https://orcid.org/0009-0002-0077-6012
