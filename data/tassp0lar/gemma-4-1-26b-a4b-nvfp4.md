# TassP0lar/Gemma-4.1-26B-A4B-NVFP4

## Resumen

TassP0lar/Gemma-4.1-26B-A4B-NVFP4 es un ajuste fino de parámetros completos publicado por el usuario TassP0lar sobre el modelo cuantizado nvidia/Gemma-4-26B-A4B-NVFP4, que a su vez deriva de la familia Gemma 4 de Google. Se trata de un Mixture-of-Experts multimodal con aproximadamente 25.200 millones de parámetros totales y unos 3.800 millones activos por token, compuesto por 128 expertos enrutados más un experto compartido y un codificador visual de 27 capas. El repositorio incluye 14.386.941.232 parámetros en formato safetensors (18,8 GB), lo que refleja la topología híbrida de precisión NVFP4 del modelo base.

El modelo se presenta como una mejora de conocimiento, ingeniería, estética y "Recursive Self-Improvement" (RSI) mediante un proceso de entrenamiento QAT en NVFP4 con APOLLO y COAT, ejecutado sobre una estación de trabajo con dos GPU (NVIDIA RTX PRO 4000 Blackwell SFF de 24 GB e Intel Arc Pro B50 de 16 GB) y memoria DDR5. El autor destaca la preservación exacta de la topología de precisión híbrida de NVIDIA ModelOpt: 953 tensores nativos en BF16 (atención, router, MLP compartido y visión) y 11.520 proyecciones de expertos enrutados en NVFP4 de bloque 16.

La relevancia actual del modelo radica en su enfoque de cuantización NVFP4 optimizada para hardware Blackwell, su pipeline de autodestilación con verificación determinista y su evaluación en tareas de ingeniería (compiladores, HDL, SWE). No obstante, se trata de un modelo con muy poca tracción pública (33 descargas, 0 likes) y cuyos resultados de benchmarks proceden exclusivamente de la model card del autor, sin verificación independiente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts multimodal (transformer con 128 expertos enrutados + 1 experto compartido + codificador visual de 27 capas) |
| Parametros totales | ~25.200 millones (model card); 14.386.941.232 en safetensors del repo |
| Parametros activos | ~3.800 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (bloque 16) para expertos enrutados; BF16 para atención, router, MLP compartido y visión; etiqueta 8-bit en Hugging Face |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts multimodal con 128 expertos enrutados, un experto compartido y un codificador visual de 27 capas, heredado de la familia Gemma 4. La topología de precisión es híbrida: 953 tensores permanecen en BF16 (atención, router, MLP compartido y visión) mientras que 11.520 proyecciones de expertos enrutados se almacenan en NVFP4 de bloque 16, siguiendo el esquema de NVIDIA ModelOpt. El ajuste fino se realizó con Quantization-Aware Training (QAT) usando Straight-Through Estimator, junto con los optimizadores APOLLO y COAT, en un entorno de memoria dividida entre dos GPU y un banco de expertos en DDR5.

El entrenamiento incluyó un pipeline de mezcla de datos determinista en cuatro niveles (WindowedSampleMixer v2) con scatter-sharding criptográfico estratificado, permutaciones de ventanas con sal por época, empaquetado de secuencias con máscaras de bloque y entrelazado anti-burstiness entre los 128 routers. Sobre esto se aplicó un proceso de autodestilación en dos rondas denominado Google GUARD RSI, con listas de verificación atómicas validadas por sandboxes deterministas (verilator, yosys, iree-compile, podman, Playwright Chromium, resvg) y críticos estéticos en la Intel Arc Pro B50, con una puerta Soft-HURT y Directional Regret (λ_hurt = 2.5). El autor afirma cero tokens de destilación de profesores propietarios externos.

## Capacidades

- Generación de texto conversacional multi-turno con modo dual de razonamiento (etiquetas think y modo directo rápido).
- Razonamiento de ingeniería: compiladores (MLIR), HDL (Verilog, CVDP, VerilogEval), sistemas CLI y tareas de software (SWE-bench).
- Capacidades multimodales de imagen a texto gracias al codificador visual de 27 capas.
- Supresión de "slop" a nivel de token mediante FTPO y estilo conversacional plano y cálido sin locuciones tipo "As an AI...".
- Evaluación estética y semántica cerrada con críticos perceptuales (suite Playwright/SVG).
- Automejora recursiva (RSI) con verificación determinista en sandboxes.
- Soporte de despliegue vía vLLM con cuantización modelopt y trust-remote-code.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Generación y verificación de código de sistemas en pipelines CI/CD: el modelo se integra en flujos de compilación y pruebas, y su rendimiento declarado en SWE-bench Verified (33,33%) y MLIRBench (100%) lo hace adecuado para tareas de IR de compilador y parches automatizados.
- Asistencia en diseño de hardware digital: con soporte declarado para Verilog y VerilogEval v2 mediante verilator y yosys, puede usarse para generar y validar módulos HDL en entornos de simulación determinista.
- Automatización de tareas CLI y administración de sistemas: su resultado en Terminal-Bench 4.1 (100%) sugiere uso en agentes que ejecutan comandos y validan resultados en sandboxes.
- Revisión estética y generación de SVG/HTML: la suite estética con Playwright y resvg permite usarlo como crítico perceptual en flujos de diseño web y generación de gráficos vectoriales.
- Asistente conversacional de ingeniería: el modo dual de razonamiento y la telemetría de "natural feel" (99,31%) permiten conversaciones multi-turno con contexto técnico y baja fricción en la reformulación de instrucciones.
- Evaluación multimodal de documentos técnicos: el codificador visual permite extraer y razonar sobre diagramas, capturas de terminal y esquemas de circuitos.
- Prototipado de agentes de automejora: el pipeline GUARD RSI con verificación determinista sirve como base para experimentos de auto-refinamiento con puertas de calidad.

## Benchmarks y rendimiento

Datos declarados en la model card del autor (evaluación held-out de 8 pistas, sin verificación independiente):

| Benchmark | Base nvidia/Gemma-4-26B-A4B-NVFP4 | Gemma 4.1 (standalone) | Gemma 4.1 + GUARD Harness |
|---|---|---|---|
| Terminal-Bench 4.1 | 100,00% | 100,00% | 75,00% |
| HLE-Verified & HLE-Rolling | 50,00% | 50,00% | 50,00% |
| SWE-bench Verified | 0,00% | 33,33% | 33,33% |
| MLIRBench | 50,00% | 100,00% | 100,00% |
| SWE-Bench Pro (multi-lenguaje) | 0,00% | 33,33% | 66,67% |
| DeepSWE | 0,00% | 0,00% | 0,00% |
| HDL (CVDP & VerilogEval v2) | 0,00% | 0,00% | 0,00% |
| Aesthetic Suite (Playwright/SVG) | 9,17% | 9,16% | 36,70% |
| Media macro 8 pistas | 26,15% | 40,73% | 45,21% |

Telemetría conversacional declarada: "Composite Natural Feel" del 98,42% al 99,31%; apertura natural, claridad baja en hype, capacidad de redirección y ayuda entre pares al 100,00%.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 18,8 GB en safetensors; con cuantización NVFP4 y overhead de activaciones y contexto, se estima un mínimo de 24 GB de VRAM para despliegue completo, aunque no se dispone de cifras oficiales.
- GPU recomendadas: NVIDIA Blackwell (RTX PRO 4000 Blackwell SFF, RTX 50xx, B200) por el soporte nativo de NVFP4; el autor entrenó en una RTX PRO 4000 Blackwell SFF de 24 GB.
- Cabe en GPU de consumo: previsiblemente en RTX 5090 (32 GB) y RTX 5080 (16 GB) solo con reducción de contexto o offload; no confirmado.
- Opciones de despliegue: vLLM con `--quantization modelopt --trust-remote-code`; otros motores (llama.cpp, Ollama, TGI) no están confirmados para NVFP4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TassP0lar/Gemma-4.1-26B-A4B-NVFP4 | ~25,2B / ~3,8B | no disponible | gemma | Hugging Face (33 descargas) |
| nvidia/Gemma-4-26B-A4B-NVFP4 (base) | ~25,2B / ~3,8B | no disponible | gemma | Hugging Face (NVIDIA) |
| Gemma 4 26B-A4B (original, no cuantizado) | ~25,2B / ~3,8B | no disponible | gemma | Hugging Face (Google) |

No se dispone de datos de rendimiento verificados de los modelos comparables en la información proporcionada; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Los benchmarks proceden exclusivamente de la model card del autor, con muestras aparentemente diminutas (porcentajes como 33,33% o 50,00% sugieren pocos ítems) y sin verificación independiente; deben tomarse con cautela.
- El modelo tiene muy poca tracción pública (33 descargas, 0 likes) y fue creado y actualizado el mismo día, lo que impide validar su reproducibilidad.
- El repositorio declara 14,39B de parámetros en safetensors frente a los ~25,2B de la model card; la discrepancia no está explicada y puede deberse a la compartición de pesos en la cuantización NVFP4.
- La licencia "gemma" impone las restricciones de uso de Google Gemma; es necesario revisar los términos de uso comercial antes de desplegarlo en producción.
- Riesgo de alucinación no cuantificado; el modelo declara supresión de "slop" pero no hay evaluación de factualidad independiente.
- Idiomas soportados y longitud de contexto no disponibles, lo que limita la planificación de despliegues multilingües o de contexto largo.
- El despliegue requiere hardware Blackwell y vLLM con `trust-remote-code`, lo que reduce la portabilidad y aumenta la superficie de riesgo de ejecución de código.
- El pipeline RSI con sandboxes deterministas y críticos perceptuales no es reproducible fuera del entorno del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TassP0lar/Gemma-4.1-26B-A4B-NVFP4
- Modelo base: https://huggingface.co/nvidia/Gemma-4-26B-A4B-NVFP4
- NVIDIA ModelOpt: https://github.com/NVIDIA/TensorRT-Model-Optimizer
- vLLM: https://github.com/vllm-project/vllm
- Familia Gemma: https://ai.google.dev/gemma
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
