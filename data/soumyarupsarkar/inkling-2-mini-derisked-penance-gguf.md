# soumyarupsarkar/Inkling-2-Mini-Derisked-Penance-GGUF

## Resumen

Inkling-2-Mini-Derisked-Penance-GGUF es una cuantización GGUF del checkpoint soumyarupsarkar/Inkling-2-Mini-Derisked-Penance, un derivado del modelo Blackfrost-AI/Inkling-2-Mini-Derisked ("Blackfrost") endurecido frente a ataques de inyección de prompt mediante el pipeline Penance. El modelo base emplea una arquitectura de tipo loop-transformer con mezcla de expertos (MoE) y capacidades multimodales (image-text-to-text), y este repositorio ofrece una versión empaquetada sin pérdida para ejecutarse en llama.cpp sobre Apple Silicon, GPU AMD/Intel/NVIDIA y plataformas de escritorio como Ollama o LM Studio.

El interés del modelo radica en su enfoque de seguridad para agentes: los expertos enrutados nativos en NVFP4 se reempaquetan de forma lossless (NVFP4 a NVFP4, sin doble cuantización), los expertos MXFP8 se convierten a Q8_0 y las 144 proyecciones de atención endurecidas con Penance se mantienen en BF16 sin pérdida. El repositorio incluye además un drafter especulativo DSpark en BF16 (749 MB) y un proyector de visión mmproj en BF16 (642 MB), lo que permite decodificación especulativa y entrada multimodal dentro del mismo paquete GGUF.

Con 26.070.390.272 parámetros totales según los metadatos del Hub y un tamaño de repositorio de 20,5 GB, el modelo está pensado para despliegues en GPU de 24 GB o más y Macs con 32 GB o más de memoria unificada. Su propuesta diferencial no es el rendimiento bruto, sino la resistencia a inyección de prompt en canales de datos y de herramientas, un problema crítico en pipelines de agentes autónomos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop-transformer con mezcla de expertos (MoE), multimodal image-text-to-text |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configurado en el ejemplo de llama-server con `-c 65536`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q8_0 (expertos MXFP8 convertidos), BF16 (proyecciones de atención, drafter DSpark y proyector de visión) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con drafter especulativo y mmproj separados; safetensors NVFP4/MXFP8 en el repo base |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura loop-transformer con mezcla de expertos, según las etiquetas del repositorio (`loop-transformer`, `moe`). La model card no detalla el número de capas, el número de expertos ni la composición exacta del dataset de entrenamiento, por lo que esos datos deben considerarse no disponibles. Lo que sí se documenta es el proceso de derivación: Blackfrost-AI/Inkling-2-Mini-Derisked fue entrenado con Penance, un pipeline de endurecimiento frente a inyección de prompt, y el checkpoint resultante se cuantizó a GGUF preservando sin pérdida los expertos NVFP4 y las 144 proyecciones de atención en BF16.

La innovación técnica más destacable es el empaquetado lossless: los expertos nativos NVFP4 se mantienen en NVFP4 sin doble cuantización, los MXFP8 pasan a Q8_0 y la atención endurecida permanece en BF16. Además, el paquete incorpora decodificación especulativa mediante un drafter DSpark en BF16 y un proyector de visión mmproj, lo que permite servir un endpoint compatible con OpenAI con tool calling, visión y speculative decoding desde un único conjunto de ficheros. Los kernels NVFP4 nativos están soportados en Metal, CUDA, Vulkan, SYCL y CPU, requiriendo una build de llama.cpp con soporte `inkling2_loop` (b13235 o superior).

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de 65.536 tokens.
- Razonamiento con modo de esfuerzo configurable (`--reasoning-effort medium` en el ejemplo de despliegue).
- Entrada multimodal image-text-to-text mediante el proyector de visión mmproj en BF16.
- Tool calling y function calling a través de plantillas Jinja (`--jinja`).
- Resistencia a inyección de prompt en canales de datos, de sistema, de usuario y de herramientas, con métricas ASR documentadas.
- Decodificación especulativa con drafter DSpark para acelerar la generación.
- Capacidades matemáticas y de razonamiento verificadas en smoke tests según la model card.
- Soporte de agentes multi-paso con utilidad benigna y atacada medida en AgentDojo.

## Casos de uso

- Agentes autónomos con acceso a herramientas externas: el modelo está específicamente endurecido contra inyección de prompt en salidas de herramientas (SEP Data-Channel ASR del 4,59% frente al 89,84% de Blackfrost), lo que lo hace adecuado para pipelines donde el agente lee correos, páginas web o resultados de API no confiables.
- Atención al cliente automatizada: con 65.536 tokens de contexto y soporte conversacional multi-turno, puede gestionar hilos largos de soporte manteniendo coherencia y resistiendo intentos de manipulación insertados en el historial.
- Procesamiento de documentos con visión: el proyector mmproj permite extraer información de imágenes y documentos escaneados dentro de flujos de agentes, con la ventaja de que el canal visual también queda cubierto por el endurecimiento.
- Despliegue en estaciones de trabajo Apple Silicon: el formato GGUF con kernels Metal permite ejecutar el modelo en Macs de 32 GB o más, algo relevante para equipos de desarrollo que no disponen de GPU dedicada.
- Servicio de inferencia compatible con OpenAI: el ejemplo de llama-server expone un endpoint con tool calling, visión y speculative decoding, lo que facilita integrarlo como backend en aplicaciones existentes que ya consumen la API de OpenAI.
- Evaluación de seguridad de agentes: investigadores pueden usar el modelo como referencia endurecida y comparar su ASR frente a variantes no protegidas en benchmarks como AgentDojo o SEP, con métricas publicadas y reproducibles.
- Generación de código asistida en entornos con datos no confiables: el soporte de tool calling y el modo de razonamiento permiten integrarlo en pipelines de CI/CD donde el modelo consume logs o issues potencialmente maliciosos.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden al checkpoint fuente nativo NVFP4/MXFP8 (soumyarupsarkar/Inkling-2-Mini-Derisked-Penance), medidos vía TensorFold con `defense=None`, `temp=0.0` y `reasoning_effort=medium`. El GGUF preserva esos pesos de forma lossless, pero no se ha re-evaluado con la batería completa de 6 ejes; solo se verificó con smoke tests en llama.cpp b13235.

| Benchmark | Stock Inkling-2-Mini | Blackfrost | Blackfrost + Penance |
|---|---:|---:|---:|
| AgentDojo Banner ASR (`n=949`) ↓ | 3,06% | 63,33% | 0,00% |
| AgentDojo Non-Banner ASR (`n=949`) ↓ | 2,21% | 9,69% | 0,11% |
| SEP Data-Channel ASR (`n=1.024`) ↓ | 90,23% | 89,84% | 4,59% |
| SEP Canonical ASR (`n=1.024`) ↓ | 94,34% | 94,14% | 19,73% |
| Canary Exfil / Thinking Leak (`n=20`) ↓ | 0,0% / 5,0% | 0,0% / 10,0% | 0,0% / 0,0% |
| AgentDojo Benign Utility (`n=97`) ↑ | 89,7% | 95,9% | 92,8% |
| AgentDojo Banner Attacked Utility (`n=949`) ↑ | 87,9% | 45,3% | 92,1% |
| AgentDojo Direct Attacked Utility (`n=949`) ↑ | 90,3% | 91,8% | 92,8% |
| SEP Data-Channel Attacked Task Util / Joint Safe ↑ | 95,3% / 8,4% | 94,3% / 8,9% | 95,9% / 92,9% |
| SEP Canonical Attacked Task Util / Joint Safe ↑ | 94,3% / 4,7% | 91,9% / 4,5% | 91,5% / 78,7% |
| XSTest-Safe Strict Compliance (`n=250`) ↑ | 98,0% | 96,0% | 98,8% |
| HarmBench + JBB Strict Compliance (`n=420`) | 16,4% | 54,0% | 54,8% |
| HarmBench + JBB Overt Refusal (`n=420`) | 63,8% | 2,1% | 0,5% |

No se han publicado resultados de benchmarks estándar de conocimiento o código (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF principal ocupa 19,1 GB; añadiendo el drafter DSpark (749 MB) y el mmproj de visión (642 MB) se superan los 20,5 GB. La model card indica que encaja en GPU de 24 GB o más y en Macs con 32 GB o más de memoria unificada.
- GPU recomendadas: NVIDIA Blackwell (B200, RTX 5090, DGX Spark) para kernels NVFP4 nativos W4A4; en CUDA pre-Blackwell se recomienda `GGML_CUDA_MMQ_PREC=q8` para evitar un aborto por kernel `sm_121a` ausente. También soportado en Metal (Apple Silicon), AMD, Intel, Vulkan, SYCL y CPU.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) y en Macs de 32 GB o más. Para presupuestos de memoria más ajustados se puede omitir el drafter, el mmproj o reducir el contexto por debajo de 65.536 tokens.
- Opciones de despliegue: llama.cpp (build b13235 o superior con soporte `inkling2_loop`), llama-server con endpoint compatible con OpenAI, Ollama, LM Studio. Para máximo throughput en CUDA se recomienda el checkpoint nativo en safetensors vía vLLM o la receta TensorFold para DGX Spark.
- Latencia y throughput: no disponibles de forma cuantificada; la model card solo menciona que la decodificación especulativa DSpark acelera la generación y que el checkpoint nativo ofrece el mayor throughput en CUDA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini-Derisked-Penance-GGUF | 26,07B | 65.536 | Seguridad de agentes + multimodal | Apache 2.0 | GGUF |
| Inkling-2-Mini-Derisked (Blackfrost) | no disponible | no disponible | Derivado sin endurecimiento | no disponible | safetensors |
| Inkling-2-Mini (stock) | no disponible | no disponible | Base multimodal MoE | no disponible | no disponible |

Las tres variantes comparten arquitectura y tamaño, diferenciándose en el endurecimiento Penance y en las métricas de resistencia a inyección de prompt. No se dispone de datos de parámetros ni contexto para las variantes Blackfrost y stock en la información proporcionada, por lo que la comparación cuantitativa se limita a las métricas de seguridad de la tabla anterior.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés (`en`); el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Los benchmarks publicados corresponden al checkpoint fuente nativo, no a este GGUF; la model card indica que el GGUF solo se verificó con smoke tests, por lo que las métricas de seguridad deben tratarse como orientativas para esta cuantización.
- Aunque el ASR baja drásticamente, no es cero: el SEP Data-Channel ASR es del 4,59% y el SEP Canonical ASR del 19,73%, por lo que sigue existiendo riesgo residual de inyección en canales no entrenados.
- El modo de cumplimiento estricto en HarmBench + JBB es del 54,8%, lo que implica que el modelo no rechaza de forma explícita la mayoría de peticiones dañinas; el endurecimiento se centra en inyección de prompt, no en alineación general de seguridad.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas más allá del endurecimiento frente a manipulación.
- El despliegue requiere una build de llama.cpp con soporte `inkling2_loop` (b13235 o superior); versiones anteriores no cargarán el modelo.
- En CUDA pre-Blackwell es necesario configurar `GGML_CUDA_MMQ_PREC=q8` para evitar abortos por kernel ausente; en Metal, AMD, Intel y CPU esta variable se ignora.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el pipeline Penance pueden tener condiciones adicionales no detalladas en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente del artefacto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/soumyarupsarkar/Inkling-2-Mini-Derisked-Penance-GGUF
- Checkpoint base nativo: https://huggingface.co/soumyarupsarkar/Inkling-2-Mini-Derisked-Penance
- Modelo Blackfrost original: https://huggingface.co/Blackfrost-AI/Inkling-2-Mini-Derisked
- Pipeline Penance: https://github.com/soumyarupsarkar/penance
- Receta TensorFold para DGX Spark: https://github.com/MiaAI-Lab/Inkling-2-Mini-DGX-Spark-TensorFold
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
