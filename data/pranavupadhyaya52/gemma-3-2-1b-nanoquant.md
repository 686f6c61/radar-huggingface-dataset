# pranavupadhyaya52/gemma-3.2-1b-nanoquant

## Resumen

Gemma 3.2 1B NanoQuant es un checkpoint experimental de cuantización de 1 bit derivado de google/gemma-3-1b-it, comprimido con el pipeline NanoQuant. El autor, pranavupadhyaya52, factoriza cada capa lineal en una cadena de dos matrices binarias de signo (±1) cuyas magnitudes se transportan en vectores de escala, de modo que cada peso queda reducido a un único bit de signo. El resultado pasa de unos 2,5 GB en bf16 a un checkpoint de 690 MB, incluidas las embeddings en bf16 sin cuantizar.

La relevancia del artefacto es su capacidad de ejecutarse en CPU con AVX2 sin GPU: el autor lo ha validado en un Intel i7-4770 de 2013 de cuatro núcleos a unos 3 tokens por segundo en decodificación. Se trata de un checkpoint de calidad "smoke" —el pipeline se ha ejecutado de extremo a extremo pero con una sola época de ajuste—, orientado a investigación en cuantización ultrabaja y a inferencia en el borde, no a despliegue en producción. La arquitectura subyacente es la del Gemma 3 1B instruct original, con 182 capas lineales cuantizadas en 26 bloques.

La ficha refleja únicamente la información publicada en la model card y los metadatos del repositorio de Hugging Face; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 3 1B, con 182 capas lineales factorizadas en dos matrices binarias de signo (rank 1024) y vectores de escala por elemento |
| Parametros totales | No disponible (modelo base de 1B; pesos lineales cuantizados a 1 bit, embeddings y layernorms en bf16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el ejemplo de carga usa seqlen 2048) |
| Tipos de cuantizacion | 1 bit de signo empaquetado 32 bits por int32, con tres vectores de escala por capa (`scale_pre`, `scale_mid`, `scale_post`); embeddings y layernorms en bf16 |
| Idiomas soportados | No disponible |
| Licencia | other (se aplican las restricciones de la licencia de Gemma del modelo base) |
| Formato de pesos | safetensors en formato empaquetado propietario (tensores `*_packed` + metadatos `*_shape`), no compatible con un state dict estándar de transformers |

## Arquitectura y entrenamiento

Cada capa lineal cuantizada sustituye la matriz `W (out × in)` por una factorización en dos etapas: `interm[r] = scale_mid[r] · Σ_k s_pre[k] · sign(V[r,k]) · x[k]` y `y[m] = scale_post[m] · Σ_r sign(U[m,r]) · interm[r]`. Las matrices `V (rank × in)` y `U (out × rank)` son matrices puras de signo almacenadas como bits empaquetados, y toda la magnitud reside en los vectores `scale_pre`, `scale_mid` y `scale_post`. El rank de la factorización es 1024 y afecta a 182 capas lineales (26 bloques × q/k/v/o/gate/up/down).

El proceso de construcción combina calibración con RazorCal (Nickyang/RazorCal, 2.048 muestras de chat de 7 dominios renderizadas con la plantilla de chat de Gemma), precondicionamiento acumulativo online de importancia (2.048 muestras, secuencia 2048), factorización ADMM (`admm_type: nanoquant`, 400 iteraciones externas × 5 internas, scheduler `linear` con ρ, rank 1024), ajuste por bloques con 1 época y destilación de conocimiento del modelo profesor con 1 época utilizando logits del modelo fp y divergencia KL forward. Este ajuste de una sola época es lo que convierte el resultado en un checkpoint "smoke": el pipeline completo se ejecuta, pero la calidad de texto muestra la degeneración típica de 1 bit, con bucles de repetición en decodificación greedy. Se recomienda muestrear con `temperature ≈ 0.8`, `top_p ≈ 0.9` y `repetition_penalty ≈ 1.1`.

Los kernels de CPU AVX2 están verificados bit a bit contra los kernels CUDA de referencia mediante una suite que incluye diferenciales bit a bit escalar frente a SIMD, invarianza entre hilos, paridad con golden CUDA y unos 1.500 casos de fuzzing. La acumulación es fp32 en la ruta GEMM, con semántica de clamping espejo de CUDA, y el núcleo de atención se ejecuta en fp32.

## Capacidades

- Generación de texto y conversación conversacional, heredadas del modelo base google/gemma-3-1b-it.
- Razonamiento básico y respuesta a preguntas en inglés y multilenguaje: las capacidades reales del checkpoint están degradadas por la cuantización de 1 bit y el ajuste "smoke".
- Generación de código y matemáticas: no verificada en la información disponible; la model card no presenta evaluaciones.
- Soporte de tool calling y function calling: no disponible; no se documenta en la model card.
- Capacidades de agente y razonamiento multi-paso: no disponibles; no se documentan y la degradación de fluidez las hace poco fiables en este checkpoint.
- Modo de pensamiento: no disponible.
- Visión y audio: no disponibles; el modelo base es de texto.
- Ejecución en CPU con AVX2 sin GPU, con kernels C++ propios (`binary_kernels`) y decodificación a unos 3 tok/s en un i7-4770.

## Casos de uso

- Investigación en cuantización ultrabaja de LLM: sirve como artefacto de referencia para reproducir y auditar el pipeline NanoQuant (calibración RazorCal, ADMM, destilación del profesor) y para comparar derivas de calidad frente a bf16.
- Inferencia en el borde sin GPU: despliegue en equipos de escritorio o industriales con CPU AVX2 donde no hay acelerador gráfico, a unos pocos tokens por segundo, suficiente para experimentos interactivos o generación de baja frecuencia.
- Validación de kernels SIMD: los tests bit a bit frente a CUDA convierten el checkpoint en un banco de pruebas para portar operadores binarios a AVX2/FMA/F16C/BMI2.
- Educación y demostraciones: el Space de chat sobre este checkpoint permite mostrar en vivo la generación de texto de un modelo de 1 bit en navegador o CPU compartida.
- Prototipado de pipelines de compresión: el código y la configuración (rank 1024, número de épocas, calibración) permiten rehechos con ajuste completo (8 épocas) para obtener versiones de calidad investigación.
- Pruebas de robustez y repetición: los bucles de repetición característicos de 1 bit lo hacen útil para estudiar estrategias de muestreo (temperatura, top_p, penalización de repetición) que mitigan degeneración.
- Almacenamiento y transporte de modelos: el checkpoint de 690 MB frente a 2,5 GB en bf16 facilita distribuir una versión del modelo base en entornos con poco ancho de banda o almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta el tamaño del checkpoint (690 MB), el número de capas cuantizadas (182) y la velocidad de decodificación validada en CPU (aproximadamente 3 tok/s en un Intel i7-4770 de 2013, incluyendo el núcleo de atención en fp32).

## Requisitos de hardware

- VRAM: no aplica para ejecución en CPU; en memoria RAM el checkpoint ocupa aproximadamente 690 MB más el cache de desempaquetado y las activaciones, con secuencia de 2048 (el `unpack cache` puede aumentar el uso de memoria).
- GPU: no es necesaria; la model card documenta la ejecución en CPU. En GPU el formato empaquetado requeriría el loader de NanoQuant; la paridad con kernels CUDA está verificada, pero no se documenta soporte directo de despliegue.
- CPU: requiere instrucciones AVX2, FMA, F16C y BMI2 (compilación con `-mavx2 -mfma -mf16c -mbmi2`); validado en un Intel i7-4770 de cuatro núcleos.
- Opciones de despliegue: no hay soporte de vLLM, llama.cpp, Ollama ni TGI; el despliegue se hace con el loader propio (`load_compressed_model` de NanoQuant), la extensión AVX2 `binary_kernels` y el Space `pranavupadhyaya52/nanoquant-gemma-cpu`.
- Software: PyTorch ≥ 2.6 (CPU), `transformers`, `accelerate`, `huggingface_hub`, `safetensors` y el repositorio NanoQuant con los fuentes C++ de los kernels.
- Latencia y throughput: aproximadamente 3 tokens por segundo en decodificación sobre i7-4770; no se reportan cifras para otras CPUs ni GPUs.
- Tamaño del repositorio en Hugging Face: 0,7 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 3.2 1B NanoQuant (este) | 1B, pesos lineales a 1 bit, embeddings bf16 | No disponible (ejemplo con seqlen 2048) | safetensors empaquetado propietario | other | Repositorio HF (0 descargas, 0 likes) |
| google/gemma-3-1b-it (base) | 1B | Contexto del Gemma 3 1B (no facilitado aquí) | bf16, transformers | Licencia de Gemma con restricciones | Modelo oficial gated en HF |
| Alternativas oficiales de cuantización (GGUF Q4, AWQ, GPTQ) | 1B | El del modelo base | GGUF, safetensors cuantizado | Según modelo base | Ecosistema de llama.cpp y vLLM |
| Otros modelos de 1 bit de investigación | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay en la información proporcionada benchmarks ni comparativas cuantitativas con modelos equivalentes.

## Limitaciones y advertencias

- Calidad degradada: el checkpoint es "smoke" (1 época de ajuste de bloques y 1 época de destilación), con degeneración característica de 1 bit y bucles de repetición en decodificación greedy; la fluidez es notablemente peor que la del modelo base.
- No apto para producción: la propia model card lo desaconseja para despliegue como asistente en producción a este nivel de ajuste.
- Licencia: el uso queda sujeto a la licencia "other" y a las restricciones de uso de Gemma del modelo base, que es gated; el tokenizer se redistribuye solo por comodidad.
- Dependencias de ejecución: no funciona con un state dict estándar de transformers; requiere el loader de NanoQuant, la extensión C++ AVX2 y PyTorch ≥ 2.6 en CPU.
- Requisitos de CPU: sin AVX2/FMA/F16C/BMI2 no se puede compilar ni ejecutar los kernels.
- Sesgos y alucinación: no se han documentado análisis específicos; los sesgos y la alucinación del modelo base no se han auditado tras la cuantización.
- Idiomas y contexto: la model card no declara idiomas soportados ni longitud de contexto; no se debe asumir comportamiento de Gemma 3 1B sin verificación.
- Solapamiento de calibración: no se ha auditado si RazorCal comparte datos con conjuntos de evaluación; RazorCal es un corpus de calibración, no un benchmark.
- Sin métricas de evaluación: no hay MMLU, HumanEval, GSM8K ni otras cifras publicadas para este checkpoint.
- Metadatos: 0 descargas y 0 likes; el repositorio es muy reciente (creado el 29 de diciembre de 2026).
- Las etiquetas de razonamiento del modelo base, si se usan, no deben confundirse con las capacidades del checkpoint; no se documenta modo de pensamiento en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranavupadhyaya52/gemma-3.2-1b-nanoquant
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Space de chat en CPU: https://huggingface.co/spaces/pranavupadhyaya52/nanoquant-gemma-cpu
- Corpus de calibración RazorCal: https://huggingface.co/Nickyang/RazorCal
- Script oficial de conversión de safetensors citado: https://github.com/safetensors/safetensors/blob/main/bindings/python/convert.py
- Repositorio NanoQuant: la model card enlaza https://github.com/ con los fuentes de kernels en `src/nanoquant/kernel/avx2`, sin URL completa disponible
- Paper asociado: arXiv:2609.30465 (tag `arxiv:2609.30465` del repositorio; no se proporciona enlace directo)
