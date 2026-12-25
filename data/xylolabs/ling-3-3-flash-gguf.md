# Xylolabs/Ling-3.3-flash-GGUF

## Resumen

Ling-3.3-flash-GGUF es la versión cuantizada en formato GGUF de Ling-3.3-flash, un modelo de mezcla de expertos (MoE) multimodal nativo desarrollado por inclusionAI. El modelo original cuenta con 560.000 millones de parámetros totales y 25.000 millones de parámetros activos por token, y está diseñado para procesar texto, imágenes y vídeo dentro de una ventana de contexto de 1 millón de tokens.

Esta ficha cubre la conversión a GGUF publicada por Xylolabs, pensada para ejecutarse con llama.cpp. La cuantización disponible, Q4_K_M, ocupa 336,9 GB y mantiene una divergencia KL de 0,0575 frente a los pesos FP8 originales en chat, con un 93,1% de coincidencia top-1 en la selección de token.

Su relevancia radica en que combina razonamiento, multimodalidad y contexto muy largo en una arquitectura MoE eficiente, con una licencia MIT que permite uso comercial. Eso sí, el tamaño del fichero exige infraestructura de servidor y una bifurcación específica de llama.cpp para funcionar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal nativa con atención dispersa (sparse attention) |
| Parámetros totales | 564.013.730.368 (560B en la model card) |
| Parámetros activos | 25B por token |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantización | Q4_K_M (único publicado; repo de 337,8 GB) |
| Idiomas soportados | Inglés y chino (en, zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado desde pesos FP8 con imatrix) |

## Arquitectura y entrenamiento

Ling-3.3-flash es un modelo MoE multimodal nativo que entiende entradas de texto, imagen y vídeo. La model card menciona atención dispersa (sparse attention) como mecanismo clave para soportar el contexto de 1 millón de tokens; la versión oficial de llama.cpp no reconoce todavía esa atención y rechaza los ficheros con un error de "wrong number of tensors" (probado con b13710). Por eso la ejecución requiere compilar la bifurcación `ling-3.3` del repositorio de Xylolabs.

La cuantización a Q4_K_M se realizó desde los pesos FP8 originales usando imatrix. Según la model card del cuantizador, el fichero Q4_K_M presenta una divergencia KL de 0,0575 en chat, 0,0278 en WikiText-2 y 0,0248 en conjunto held-out, con top-1 del 93,1% en chat y KL de 0,0238 a 32.768 tokens de contexto. No se dispone de detalle sobre el número de tokens de entrenamiento, composición del dataset ni si hubo etapas de RLHF o DPO.

Respecto a mejoras frente a Ling-3.2-flash (mismo número de parámetros), la model card destaca incrementos en: Artificial Analysis Intelligence Index v5.1.1 de 30 a 41; Terminal-Bench-Science 0.1 de 19,1% a 39,0%; HLE Diamond de 18,5 a 37,1; AutomationBench-AA de 64,4 a 78,7; GDP.pdf (tareas totalmente resueltas) de 24,8% a 38,0%; y AA-Omniscience con reducción de alucinación del 34,7% al 20,8% y mejora de precisión del 31,8% al 34,0%.

## Capacidades

- Generación de texto en inglés y chino con razonamiento en modo think (las etiquetas think pueden desactivarse con `--chat-template-kwargs '{"enable_thinking": false}'`).
- Comprensión de imágenes y vídeo (pipeline image-text-to-text).
- Contexto de hasta 1 millón de tokens en el modelo original (en la práctica, el despliegue en llama.cpp se limita a lo que quepa en memoria; el ejemplo de la model card usa `-c 32768`).
- Razonamiento científico y resolución de problemas complejos (referidos en resultados de Terminal-Bench-Science y HLE Diamond).
- Automatización de flujos multi-paso (AutomationBench-AA).
- Comprensión de documentos profesionales y fiabilidad factual (GDP.pdf, AA-Omniscience).
- Evaluaciones de agente y uso de herramientas reportadas en la model card (Toolathlon, SkillsBench, BrowseComp, entre otras), aunque no se detalla en la información disponible el soporte nativo de function calling o tool calling en la sintaxis del modelo.

## Casos de uso

- Análisis de documentos extensos con imágenes integradas: el contexto de 1M tokens y la multimodalidad permiten procesar informes, PDFs y presentaciones completas; el cuantizador reporta mejoras en GDP.pdf, lo que lo hace adecuado para verificación de requisitos documentales.
- Razonamiento científico y técnico asistido: los resultados en Terminal-Bench-Science y HLE Diamond indican utilidad para pipelines de apoyo a investigación donde el modelo debe operar sobre problemáticas de varios pasos.
- Automatización de flujos de agente: las puntuaciones en AutomationBench-AA y Toolathlon sugieren uso como planificador en tareas multi-paso con herramientas, siempre que se valide el soporte de tool calling en el stack.
- Asistentes bilingües inglés-chino: para atención al cliente o documentación interna en contextos donde el chino sea idioma primario o secundario, limitando el uso a esos dos idiomas.
- Revisión de código y proyectos a gran escala: con la ventana extendida y perfiles de agente reportados (ProgramBench, FrontierCode, SWE-Marathon), puede integrarse en pipelines de CI/CD para tareas de resolución de bugs con contexto de repositorio amplio.
- Investigación sobre cuantización de MoE grandes: el repositorio sirve como material de estudio de imatrix y de cuantización Q4_K_M sobre un MoE de 560B, con datos de KL reproducibles.
- Experimentos de refinamiento con etiquetas think: la activación y desactivación del modo razonamiento permite comparar calidad y coste de latencia en tareas concretas.

## Benchmarks y rendimiento

Resultados del modelo base reportados en la model card (ft), sin comparativa numérica directa con modelos competidores en la información disponible:

| Benchmark | Ling-3.2-flash | Ling-3.3-flash |
|---|---:|---:|
| Artificial Analysis Intelligence Index v5.1.1 | 30 | 41 |
| Terminal-Bench-Science 0.1 | 19,1% | 39,0% |
| HLE Diamond | 18,5 | 37,1 |
| AutomationBench-AA | 64,4 | 78,7 |
| GDP.pdf (tareas completas) | 24,8% | 38,0% |
| AA-Omniscience (tasa de alucinación) | 34,7% | 20,8% |
| AA-Omniscience (precisión) | 31,8% | 34,0% |

Métricas de fidelidad de la cuantización publicadas por Xylolabs:

| Cuantización | Tamaño | KL chat | KL WikiText-2 | KL held-out | Top-1 | KL a 32K tokens |
|---|---:|---:|---:|---:|---:|---:|
| Q4_K_M | 336,9 GB | 0,0575 | 0,0278 | 0,0248 | 93,1% | 0,0238 |

No se han publicado resultados de benchmarks adicionales de MMLU, HumanEval, GSM8K o similares en la información disponible.

## Requisitos de hardware

- El fichero Q4_K_M ocupa 336,9 GB (repo de 337,8 GB), fuera del alcance de cualquier GPU de consumo individual y de configuraciones de escritorio típicas.
- La ejecución requiere un conjunto de GPUs de datacenter o de gran VRAM sumada; el ejemplo de la model card pasa `-fitt 4096` para reservar 4 GB libres en cada GPU y desviar a RAM lo que no quepa, así que la capacidad conjunta debe cubrir el fichero y la caché KV.
- GPU recomendadas: no se ofrecen modelos concretos en la información disponible; resulta necesaria la suma de VRAM de varias GPU profesionales o de datacenter para alojar 337 GB (por ejemplo, configuraciones de varios aceleradores de gama H100/A100).
- Opciones de despliegue: rama `ling-3.3` de llama.cpp (bifurcación de Xylolabs), compilando `llama-server` con soporte CUDA (`-DGGML_CUDA=ON`). Otros motores (vLLM, TGI, Ollama) no están confirmados como compatibles.
- Latencia y throughput: no disponible. Los cálculos de activación (25B por token) y el coste de la cuantización Q4_K_M no permiten inferir valores fiables sin datos de ejecución reales.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Uso de la licencia | Disponibilidad | Peculiaridad |
|---|---|---|---|---|---|
| Ling-3.3-flash (original inclusionAI) | 560B / 25B | 1M | MIT | Hugging Face, ModelScope | Pesos FP8, no GGUF |
| Ling-3.2-flash | 560B / 25B | no disponible | no disponible | Hugging Face | Puntuaciones inferiores en AA Intelligence Index v5.1.1 (30 frente a 41) |
| Esta cuantización (Xylolabs) | 564.013.730.368 | 1M (cortado por configuración) | MIT | Hugging Face | Q4_K_M, 336,9 GB, requiere bifurcación de llama.cpp |

Las alternativas en otros formatos cuantizados y en la misma gama de tamaño no se detallan en la información disponible.

## Limitaciones y advertencias

- El formato GGUF solo está listado como Q4_K_M en el repositorio; no hay cuantizaciones menores que reduzcan su huella de 337 GB.
- llama.cpp oficial no es compatible: hace falta la bifurcación `ling-3.3` de Xylolabs, lo que implica mantener y actualizar un código no oficial.
- Solo inglés y chino están declarados; no se garantiza el rendimiento en castellano ni en otros idiomas.
- El despliegue aconseja `-c 32768`, muy lejos del contexto máximo de 1M tokens del modelo original; en la práctica se reduce la ventana según el hardware.
- El modo think incrementa latencia y consumo de tokens; debe desactivarse explícitamente en aplicaciones sensibles a tiempos de respuesta.
- Riesgo de alucinación: incluso con la mejora reportada (20,8% en AA-Omniscience), persiste.
- Licencia MIT en modelo y cuantización, sin restricciones comerciales conocidas; conviene consultar NOTICE y las condiciones del autor original.
- Repositorio muy reciente (creado y actualizado el 2026-12-25) y sin descargas ni likes; no hay evidencia de un historial maduro de mantenimiento.
- La evaluación de agentes (BrowseComp, ProgramBench, SWE-Marathon, entre otros) viene del autor del modelo base y con protocolos propios; los números no son directamente comparables con evaluaciones independientes.

## Enlaces

- Hugging Face del cuantizador: https://huggingface.co/Xylolabs/Ling-3.3-flash-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- ModelScope del modelo base: https://modelscope.cn/models/inclusionAI/Ling-3.3-flash
- Hugging Face del autor inclusionAI: https://huggingface.co/inclusionAI
- Bifurcación de llama.cpp: https://github.com/XylolabsInc/llama.cpp (rama `ling-3.3`)
- Referencia Ling-3.2-flash: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Benchmarks y CSV referenciados en la model card: `./BENCHMARKS.md` y `./accuracy-by-size.csv` del repositorio de Xylolabs
