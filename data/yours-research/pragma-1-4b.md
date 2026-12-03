# yours-research/Pragma-1-4B

## Resumen

Pragma-1-4B es un modelo de lenguaje de pesos abiertos de 3.780 millones de parámetros desarrollado por Yours Research, obtenido por ajuste fino del modelo base Qwen/Qwen3.5-4B. Está diseñado específicamente para ejecución en el navegador mediante WebGPU, con cuantizaciones optimizadas que permiten su despliegue en Chromium a velocidades superiores a 63 tok/s, además de razonamiento matemático, lectura con base documental, generación de código y tool calling estructurado.

El modelo emplea una arquitectura híbrida de atención lineal y atención completa (Gated DeltaNet + grouped-query attention), con 32 capas de las cuales 24 son de atención lineal y 8 de atención completa. Incorpora un vocabulario podado de 81.920 tokens con embeddings atados, lo que reduce el total de parámetros respecto a su base (4,66B) manteniendo una ventana de contexto nativa de 262.144 tokens.

Su relevancia actual radica en la combinación de un tamaño compacto, contexto largo, capacidades de razonamiento y tool calling, y un conjunto de cuantizaciones WGSL publicadas para ejecución local en navegador, algo poco habitual en modelos de esta categoría. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForCausalLM` (`qwen3_5_text`), híbrida: 24 capas de atención lineal Gated DeltaNet + 8 capas de atención completa GQA (`full_attention_interval=4`) |
| Parametros totales | 3.779.767.296 (3,78B, embeddings atados) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | BF16 (pesos originales); Q4 WGSL (desktop, 2,37 GB); Q3_B128 WGSL con embeddings 4-bit (móvil, 1,48 GB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); cuantizaciones WGSL empaquetadas en shards de ≤128 MiB para WebGPU |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal híbrido de 32 capas que intercala 24 capas de atención lineal Gated DeltaNet con 8 capas de atención completa con grouped-query attention (16 cabezas de consulta, 4 de clave/valor, `head_dim=256`). El tamaño oculto es de 2.560 y el intermedio de 9.216. El vocabulario está podado a 81.920 tokens con embeddings atados, lo que reduce el total de parámetros de los 4,66B del modelo base a 3,78B.

El modelo se obtiene por ajuste fino del base Qwen/Qwen3.5-4B. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se documenta el entrenamiento para razonamiento matemático, lectura con base documental, código y tool calling estructurado, así como un modo de pensamiento adaptativo ("adaptive thinking mode selection"). Las cuantizaciones WGSL incluyen una cabeza especulativa de borrador Q4 (35,4 MB) para decodificación especulativa en navegador, con una media de τ = 2,61 tokens por paso (2,75 en matemáticas, 3,64 en tool calling).

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento matemático: 86,0% en GSM8K (BF16) y 62,0% en MATH-500 (BF16).
- Conocimiento general y razonamiento multidisciplinar: 34,0% en MMLU-Pro (BF16).
- Generación de código y tareas de sandbox (pilar "Coding and sandbox" con 79,0% en YBI-100 BF16).
- Tool calling / function calling estructurado: 100,0% de adherencia al esquema en las pruebas del autor.
- Modo de pensamiento adaptativo: 75,0% de selección correcta del modo (frente al 25,0% del base).
- Lectura con base documental ("grounded reading"): 86,5% BF16 y 91,7% en Q4 según YBI-100.
- Contexto largo: recuperación de passkey NIAH al 100% en 4K y 32K.
- Ejecución nativa en navegador Chromium vía WebGPU, con cuantizaciones Q4 (escritorio) y Q3 (móvil).
- Decodificación especulativa mediante cabeza de borrador incluida en el paquete WGSL.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Asistente en navegador sin servidor: el modelo se ejecuta íntegramente en Chromium mediante WebGPU con las cuantizaciones WGSL publicadas (2,26 GiB de VRAM estimada, 63,25 tok/s y 101,8 ms de TTFT), lo que permite ofrecer un asistente local sin costes de inferencia en servidor ni envío de datos a terceros.
- Automatización de herramientas del navegador: con un 100% de adherencia al esquema de tool calling y un pilar "Browser tools" del 73,4% en YBI-100, es adecuado para orquestar acciones como navegación, extracción de datos o rellenado de formularios en extensiones y agentes web.
- Lectura y resumen con base documental: el 86,5% (BF16) y 91,7% (Q4) en "grounded reading", junto con contexto de 262.144 tokens y recuperación NIAH del 100% a 32K, lo permiten resumir y responder preguntas sobre documentos largos sin truncar.
- Tutoría y resolución de problemas matemáticos: GSM8K del 86,0% y MATH-500 del 62,0% en BF16 lo hacen viable para asistentes educativos que resuelven y explican problemas paso a paso, con modo de pensamiento adaptativo para alternar entre respuesta directa y razonamiento extendido.
- Generación de código en entornos de sandbox: el 79,0% en el pilar de código de YBI-100 y el soporte de tool calling permiten integrarlo en entornos de ejecución aislados para generar, ejecutar y corregir fragmentos de código en el propio navegador.
- Despliegue en dispositivos móviles: la cuantización Q3_B128 de 1,48 GB (1.511 MiB de pesos) permite ejecutar el modelo en smartphones compatibles con WebGPU, habilitando asistentes locales sin conexión.
- Prototipado e investigación en IA de cliente: la combinación de pesos BF16 en safetensors, cuantizaciones WGSL y una cabeza especulativa facilita experimentar con decodificación especulativa y atención híbrida en entornos de navegador.

## Benchmarks y rendimiento

Resultados publicados por el autor bajo un arnés zero-shot de una sola pasada (`gsm8k_100`, `math500_50`, `mmlu_pro_100`, `ifeval_100` con 78 prompts estrictos, más NIAH 4K/32K):

| Modelo | Params | GSM8K | MATH-500 | MMLU-Pro | IFEval (estricto) | NIAH 4K / 32K |
|---|---:|---:|---:|---:|---:|:---:|
| Pragma-1-4B (BF16) | 3,78B | 86,0% | 62,0% | 34,0% | 57,7% | 100% / 100% |
| Pragma-1-4B (WGSL Q4) | 3,78B | 89,0% | 60,0% | 36,0% | 61,5% | 100% / 100% |
| microsoft/Phi-4-mini-instruct (BF16) | 3,84B | 90,0% | 52,0% | 15,0% | 57,7% | — |
| Qwen/Qwen3-4B (BF16) | 4,02B | 36,0% | 16,0% | 17,0% | 60,3% | — |
| Qwen/Qwen3.5-4B (BF16) | 4,66B | 19,0% | 2,0% | 31,0% | 66,7% | 100% / 100% |
| HuggingFaceTB/SmolLM3-3B (BF16) | 3,08B | 66,0% | 16,0% | 11,0% | 59,0% | — |

Índice YBI-100 (2.128 casos, ventana de 40.960 tokens, seis pilares):

| Modelo | Params totales | BF16 | WGSL Q4 | Retención Q4 |
|---|---:|---:|---:|---:|
| Pragma-1-4B | 3,78B | 75,36 | 74,11 | 98,71% |
| Qwen/Qwen3-4B | 4,02B | 59,38 | 64,46 | 100,00% |
| Qwen/Qwen3.5-4B | 4,66B | 61,07 | 60,49 | 99,45% |
| google/gemma-4-E4B-it | 8,00B (4,5B ef.) | 60,18 | 46,07 | 86,17% |
| microsoft/Phi-4-mini-instruct | 3,84B | 52,71 | 45,80 | 92,13% |
| HuggingFaceTB/SmolLM3-3B | 3,08B | 38,37 | 32,47 | 94,08% |

Desglose por pilar de Pragma-1-4B en YBI-100:

| Pilar | Peso | BF16 | WGSL Q4 |
|---|---:|---:|---:|
| Browser tools | 25% | 73,4% | 71,8% |
| Grounded reading | 20% | 86,5% | 91,7% |
| Instruction following | 15% | 63,8% | 58,8% |
| Practical knowledge | 15% | 71,9% | 68,1% |
| Browser readiness | 15% | 76,4% | 74,6% |
| Coding and sandbox | 10% | 79,0% | 76,0% |
| Total ponderado | 100% | 75,36 | 74,11 |

Telemetría de la cuantización WGSL Q4 en Chrome WebGPU: 63,25 tok/s de decodificación media (70,77 tok/s en el pico), 101,8 ms de TTFT medio, 2.313,47 MiB (2,26 GiB) de huella de VRAM estimada y capacidad de KV en Int8 de 33.280 tokens.

## Requisitos de hardware

- Pesos BF16 completos: 7,6 GB de repositorio; requiere aproximadamente 8 GB de VRAM para carga en BF16, más memoria para KV cache.
- Cuantización Q4 WGSL (escritorio): 2,37 GB de pesos; huella estimada de 2,26 GiB de VRAM en navegador.
- Cuantización Q3 WGSL (móvil): 1,48 GB (1.511 MiB de pesos) con embeddings de 4 bits.
- GPU de servidor: no se documentan requisitos específicos para A100, H100 u otras GPU de centro de datos; el foco del modelo es la ejecución en cliente.
- GPU de consumo: cabe en GPUs de consumo modernas en BF16 (≈8 GB) y en cualquier navegador Chromium compatible con WebGPU para las cuantizaciones Q4 y Q3.
- Despliegue: transformers (formato safetensors); cuantizaciones WGSL para WebGPU en Chromium. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Rendimiento conocido: 63,25 tok/s de decodificación media y 101,8 ms de TTFT en Chrome WebGPU con Q4; la decodificación especulativa alcanza τ = 2,61 tokens por paso de media.

## Comparativa con modelos similares

| Modelo | Params | Contexto | GSM8K | MATH-500 | MMLU-Pro | YBI-100 BF16 | Licencia |
|---|---:|---:|---:|---:|---:|---:|---|
| Pragma-1-4B | 3,78B | 262.144 | 86,0% | 62,0% | 34,0% | 75,36 | Apache-2.0 |
| Qwen/Qwen3.5-4B (base) | 4,66B | 262.144 | 19,0% | 2,0% | 31,0% | 61,07 | no disponible |
| Qwen/Qwen3-4B | 4,02B | no disponible | 36,0% | 16,0% | 17,0% | 59,38 | no disponible |
| microsoft/Phi-4-mini-instruct | 3,84B | no disponible | 90,0% | 52,0% | 15,0% | 52,71 | no disponible |
| HuggingFaceTB/SmolLM3-3B | 3,08B | no disponible | 66,0% | 16,0% | 11,0% | 38,37 | no disponible |

Frente a Phi-4-mini-instruct, Pragma-1-4B cede en GSM8K (86,0% frente a 90,0%) pero supera en MATH-500 (62,0% frente a 52,0%), MMLU-Pro (34,0% frente a 15,0%) y en el índice YBI-100 (75,36 frente a 52,71). Frente a su base Qwen3.5-4B, la mejora es sustancial en razonamiento matemático y en YBI-100, con un tamaño menor (3,78B frente a 4,66B) y el mismo contexto nativo. La retención de calidad bajo cuantización Q4 (98,71%) es superior a la de gemma-4-E4B-it (86,17%) y Phi-4-mini-instruct (92,13%) según los datos del autor.

## Limitaciones y advertencias

- Idioma: solo se declara inglés (`en`); no hay soporte multilingüe documentado, lo que limita su uso en castellano u otros idiomas.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad ni tasas de alucinación; el MMLU-Pro de 34,0% en BF16 indica un conocimiento general limitado para su tamaño.
- Rendimiento en instrucciones: IFEval estricto del 57,7% en BF16 y 63,8% en el pilar de instruction following de YBI-100; el Q4 baja a 58,8% en ese pilar, por lo que el seguimiento estricto de instrucciones no es su punto más fuerte.
- Benchmarks del autor: los resultados de YBI-100 y de la comparativa por pares provienen de Yours Research; conviene tratarlos con cautela hasta que existan evaluaciones independientes.
- Datos de entrenamiento no disponibles: se desconoce la composición del dataset, el número de tokens y si hubo RLHF/DPO, lo que dificulta evaluar sesgos y riesgos de contaminación.
- Contexto: aunque la ventana nativa es de 262.144 tokens, la capacidad de KV en Int8 de la cuantización WGSL Q4 es de 33.280 tokens, muy por debajo del máximo teórico en despliegue de navegador.
- Licencia: Apache-2.0 permite uso comercial, pero no se documentan cláusulas adicionales ni restricciones de uso aceptable por parte del autor.
- Madurez: el modelo se publicó el 27 de noviembre de 2026 y cuenta con 802 descargas y 1 like, por lo que el ecosistema y la validación comunitaria son todavía reducidos.
- Despliegue: no se documentan integraciones con motores de inferencia habituales (vLLM, llama.cpp, TGI), lo que puede complicar su uso en producción fuera del navegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yours-research/Pragma-1-4B
- Cuantización Q4 WGSL para escritorio: https://huggingface.co/yours-research/Pragma-1-4B-WGSL
- Cuantización Q3 WGSL para móvil: https://huggingface.co/yours-research/Pragma-1-4B-Mobile-Q3-WGSL
- Demo en navegador (WebGPU): https://pragma-demo-production.up.railway.app
- Benchmarks YBI-100: https://pragma-demo-production.up.railway.app/benchmarks
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
