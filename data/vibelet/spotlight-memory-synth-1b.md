# Vibelet/spotlight-memory-synth-1b

## Resumen

Spotlight Memory Synth 1B es una implementación independiente del mecanismo Spotlight Memory, publicado por Percepta Research el 2 de octubre de 2026. Se trata de un modelo de lenguaje decoder-only cuyo mezclador de secuencia es una atención sobre retícula 2D con estados DeltaNet por celda, lo que le permite mantener un coste por token constante independientemente de la longitud de contexto. El modelo ha sido escrito y entrenado desde cero por Vibelet y no es un lanzamiento oficial de Percepta.

A pesar de que el identificador del repositorio indica "1b", el modelo tiene en realidad 48.964.160 parámetros (aproximadamente 50M), con embeddings atados a la cabeza LM. La arquitectura emplea 8 capas, dimensión de embedding de 512, 8 cabezas de atención con d_k y d_v de 16, una retícula de 32×32, chunk de 128 y FFN oculto de 1536 con activación SwiGLU.

El checkpoint publicado es una versión "annealed" que añade 10.000 pasos de entrenamiento sobre el modelo base con decaimiento coseno de la tasa de aprendizaje hasta cero, revisitando 81,9M tokens. La pérdida de validación en ventana idéntica mejora de 2,75385 a 2,73971. Es relevante como referencia práctica de una arquitectura alternativa a la atención cuadrática tradicional, publicada bajo licencia MIT y con demo ejecutable en el navegador vía WebGPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer con atención sobre retícula 2D y estados DeltaNet por celda (Spotlight Memory) |
| Parametros totales | 48.964.160 (~50M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | entrenado a 8.192 y 16.384 tokens; coste por token constante a cualquier longitud |
| Tipos de cuantizacion | fp32 en pesos maestros; fp16 (~98 MB) para el demo WebGPU; no se documentan GGUF ni otras |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo implementa Spotlight Memory: un mezclador de secuencia basado en atención sobre una retícula 2D de 32×32 celdas, donde cada celda mantiene un estado DeltaNet. La dirección se aprende en lugar de recuperarse mediante búsqueda, y el coste computacional por token se mantiene constante sea cual sea la longitud de contexto. La configuración concreta incluye n_embd 512, 8 capas, 8 cabezas, d_k = d_v = 16, chunk de 128, ffn_hidden de 1536, bump_radius 1,5 y kernel_floor 0,7, con cabeza SwiGLU. Los embeddings están atados (`tie_embeddings=True`), por lo que safetensors solo almacena `emb.weight`; al reconstruir un `SpotlightLM` y cargar con `strict=False` se restaura el atado.

El entrenamiento se realizó sobre el corpus SYNTH con un total de aproximadamente 1.580 millones de tokens: primero 51.250 pasos a contexto 8.192 y después 70.820 pasos a contexto 16.384, con fin de schedule en el paso 122.070 y pérdida de validación base de 2,7516. El checkpoint publicado es una versión annealed que añade 10.000 pasos a contexto 8.192 con decaimiento coseno hasta tasa de aprendizaje exactamente cero (`min_lr_ratio=0`), alcanzando el paso 132.070 y revisitando 81,9M tokens. Los pesos maestros se mantienen en fp32 y la ruta de scan fusionada registra los estados por chunk en registros fp32. No se documentan fases de RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva con vocabulario de 50.257 tokens (tokenizador GPT-2 estándar).
- Modelado de secuencias largas con coste por token constante, gracias al mecanismo de retícula 2D con estados DeltaNet.
- Soporte de inferencia en CPU sin configuración adicional.
- Ejecución en macOS mediante el shader de scan Metal incluido en `spotlight.metal_spotlight`.
- Ejecución en Intel XPU mediante `spotlight.triton_spotlight` (kernels SYCL/graph compilados por separado).
- Demo interactivo en navegador con WebGPU y WGSL que descarga aproximadamente 98 MB de pesos fp16 al cliente, sin llamada al modelo en servidor.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en arquitecturas alternativas a la atención cuadrática: el modelo sirve como implementación de referencia ejecutable de Spotlight Memory para comparar coste y calidad frente a transformers clásicos en contextos largos.
- Experimentación con contextos extensos en hardware modesto: al mantener coste por token constante, permite probar secuencias de decenas de miles de tokens en CPU o en una GPU de gama media sin el crecimiento cuadrático de memoria.
- Demo educativa en navegador: el espacio de Hugging Face con WebGPU permite mostrar el funcionamiento del modelo a usuarios sin infraestructura, descargando solo ~98 MB de pesos fp16.
- Prototipado de pipelines de generación de texto en CPU: el modelo carga y ejecuta en CPU out of the box, útil para pruebas de integración antes de escalar a modelos mayores.
- Estudio de dinámicas de entrenamiento y annealing: la diferencia documentada de pérdida de validación entre el checkpoint base y el annealed (−0,0141 en ventanas idénticas) permite analizar el efecto del decaimiento de LR a cero.
- Base para fine-tuning de tareas concretas de modelado de lenguaje: con licencia MIT y 50M de parámetros, es viable ajustarlo en un único dispositivo para experimentos de dominio específico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta pérdidas de validación:

| Metrica | Checkpoint base | Checkpoint annealed |
|---|---|---|
| Perdida de validacion (ventana identica) | 2,75385 | 2,73971 |
| Diferencia | — | −0,0141 |
| Perdida de validacion base (referencia) | 2,7516 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (48,96M parámetros × 4 bytes ≈ 196 MB más buffers); aproximadamente 98 MB en fp16 para el demo WebGPU.
- GPU recomendadas: cualquier GPU con soporte WebGPU para el demo; no se requieren A100 ni H100 para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU con WebGPU; también ejecuta en CPU.
- Opciones de despliegue: PyTorch nativo en CPU, shader Metal en macOS, kernels Triton/SYCL en Intel XPU y WebGPU/WGSL en navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Mecanismo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spotlight Memory Synth 1B (este) | 48,96M | 8.192 / 16.384 entrenado, coste constante | Retícula 2D + DeltaNet | MIT | Hugging Face + demo WebGPU |
| GPT-2 small | 124M | 1.024 | Atención cuadrática | MIT | Hugging Face |
| Modelos de 50M tipo nanoGPT | ~50M | variable (típicamente 1.024–2.048) | Atención cuadrática | variable | Repositorios de investigación |

La comparación con alternativas de la misma categoría (modelos de ~50M de parámetros) no está disponible con datos de rendimiento publicados. El modelo se distingue por su mecanismo de mezcla de secuencia y su coste constante, no por resultados de benchmarks frente a otros modelos.

## Limitaciones y advertencias

- Tamaño muy reducido (50M de parámetros): la calidad de generación será limitada en comparación con modelos de miles de millones de parámetros.
- Entrenado únicamente sobre el corpus SYNTH; no se documenta la composición del dataset ni la cobertura idiomática, por lo que el comportamiento fuera del dominio de entrenamiento es incierto.
- No se documentan evaluaciones de sesgo, toxicidad ni alucinación.
- El identificador del repositorio ("1b") no coincide con el tamaño real (~50M), lo que puede inducir a error.
- Requiere código externo (`spotlight.config`, `spotlight.model`) para cargar el modelo; no es un checkpoint autocontenido en transformers.
- El atado de embeddings requiere cargar con `strict=False` sobre un `SpotlightLM` recién construido; una carga estricta fallará.
- Sin soporte documentado para tool calling, agentes ni modo thinking, lo que limita su uso en pipelines de producción complejos.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- La implementación es independiente y no está avalada por Percepta Research; diferencias respecto al mecanismo original no están documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vibelet/spotlight-memory-synth-1b
- Blog de Spotlight Memory (Percepta Research): https://percepta.ai/blog/spotlight-memory
- Demo interactivo: https://vibelet-spotlight-demo.hf.space
- Código del demo: https://huggingface.co/spaces/Vibelet/spotlight-demo
- Perfil del autor: https://huggingface.co/Vibelet
