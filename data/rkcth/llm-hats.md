# rkcth/LLM-Hats

## Resumen

LLM-Hats es una colección de archivos de control de activaciones (control vectors) empaquetados en un formato binario propio denominado `.hats` v1.0, desarrollada por el usuario rkcth. No se trata de un modelo de lenguaje en sí, sino de un conjunto de artefactos que se cargan junto a un modelo base local para modificar su comportamiento en tiempo de inferencia mediante técnicas de representation engineering y activation steering. El repositorio contiene bundles específicos para distintos modelos base (Qwen3.8-Flash-Next, Qwen3.8-27B, Gemma 4 12B-IT, Gemma 4 31B-IT y Ripple-65B), con un router que selecciona automáticamente el vector adecuado según el prompt.

La propuesta del autor es que un único archivo de entre 2 y 9 MB, verificado por SHA-256, mejora la precisión en matemáticas y código difícil, elimina bucles de razonamiento descontrolados y afina la calidad de prosa y revisión, sin reentrenamiento, sin VRAM adicional y sin pérdida de velocidad. El sistema se denomina HATS (Hidden-State Adaptive Trajectory Steering) e incluye políticas de salida temprana del modo de razonamiento, rechazo automático condicional y computación paralela en tiempo de test acoplada al router.

El runtime de referencia es Radiance Omni, un proyecto alojado en Codeberg cuyo branch por defecto es `feat/blackwell-cuda-unified`. El repositorio pesa 0,1 GB y acumula 1491 descargas con 1 like en el momento de la consulta. Los pesos safetensors declarados suman 2.334.722 parámetros, un volumen coherente con vectores de control y matrices de router, no con un transformer completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control de activaciones (activation steering) con router adaptativo y subespacio OOD de rango 32; no es un transformer |
| Parametros totales | 2.334.722 (safetensors declarados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base sobre el que se aplica) |
| Tipos de cuantizacion | El bundle se distribuye como binario `.hats` v1.0; los modelos base referenciados usan IQ4R e IQ8R-DFlash en los protocolos de evaluación |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-and-swift-open-v1 (etiquetada como `other`) |
| Formato de pesos | `.hats` v1.0 (binario atómico autoverificable) y safetensors; tags indican también GGUF |

## Arquitectura y entrenamiento

Cada bundle `.hats` v1.0 empaqueta en un único binario los pesos del router, los vectores expertos, un subespacio OOD de rango 32 y las políticas de runtime. El router decide, por prompt, qué vector experto aplicar y se desactiva cuando el prompt no requiere intervención. La verificación de integridad se realiza mediante SHA-256, lo que elimina el problema de desincronización entre archivos sidecar (`.gguf` + `.json`) que el autor denomina "sidecar drift".

Las innovaciones declaradas incluyen `auto_refusal`, una proyección de seguridad embebida en el bundle con baja tasa de falsos positivos; `think_exit_by_effort`, una salida a nivel de sampler de las etiquetas think y de `<channel|>` sin mutación de la caché KV; y `ttc_route_n`, una política de computación paralela en tiempo de test con caché KV compartida que activa N=3 en prompts de matemáticas y razonamiento profundo mientras mantiene N=1 en el resto de rutas, con cancelación temprana de hermanos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Mejora de precisión en matemáticas: incrementos relativos de hasta +38,46% en AIME 2024+2025 con Qwen3.8-Flash-Next.
- Mejora en código difícil: +193,33% relativo en BigCodeBench-Hard con el mismo bundle.
- Reducción de bucles de razonamiento: de 133 a 26 bucles con tope de 16K en el agregado de cuatro tareas.
- Salida temprana del modo de razonamiento por nivel de esfuerzo (`think_exit_by_effort`), sin mutar la caché KV.
- Rechazo automático condicional (`auto_refusal`) con 0/80 falsos positivos y 38/38 verdaderos positivos en las pruebas declaradas.
- Computación paralela en tiempo de test (N=3) activada selectivamente por el router en prompts de matemáticas.
- Enrutado adaptativo por prompt con desactivación automática cuando no se necesita intervención.
- Compatibilidad con tool calling a través del modelo base: BFCL pasa de 91,75% a 92,25% con Qwen3.8-Flash-Next.
- Soporte de extracción estructurada: 100,0% en la prueba declarada.

## Casos de uso

- Razonamiento matemático en producción: aplicar el bundle sobre un modelo base servido localmente para elevar el rendimiento en problemas tipo competición (AIME) sin reentrenar ni añadir VRAM, gracias a la política TTC N=3 que solo se activa en prompts matemáticos.
- Generación de código en pipelines de CI/CD: el bundle de Qwen3.8-Flash-Next triplica el rendimiento en BigCodeBench-Hard, lo que lo hace adecuado para tareas de reparación y generación de código difícil donde el modelo base falla.
- Control de coste por bucles infinitos: `think_exit_by_effort` corta la generación en el nivel de sampler cuando el modelo entra en bucles de razonamiento, reduciendo el consumo de tokens hasta un 36,05% en el caso de Qwen3.8-27B.
- Moderación y rechazo automatizado: `auto_refusal` embebido permite filtrar solicitudes no deseadas con separación coseno de rechazo de 1,35-1,38 en los bundles de Gemma 4, útil en despliegues con requisitos de seguridad.
- Ajuste de estilo y calidad de prosa: los vectores expertos afinan la calidad de redacción y revisión sin fine-tuning, aplicable a herramientas de edición y revisión de textos técnicos.
- Despliegue multi-modelo con un solo artefacto: un mismo runtime (Radiance Omni) carga bundles distintos para Qwen, Gemma o Ripple, lo que simplifica la gestión de configuraciones en entornos con varios modelos base.
- Evaluación comparativa de técnicas de steering: el repositorio incluye protocolos reproducibles (IQ4R, IQ8R-DFlash, temperature 0.6, top_p 0.95, top_k 20, tope 16K) útiles para investigadores que quieran replicar los resultados.

## Benchmarks y rendimiento

Resultados declarados por el autor para Qwen3.8-Flash-Next con `qwen3.8-flash-next-v2.hats` (protocolo IQ4R, reasoning_effort=xhigh, 1.149 items, 0/0 errores):

| Benchmark | Items | Stock (off) | HATS (auto) | Δ relativo | Bucles 16K (antes → después) | Δ tokens |
|---|---:|---:|---:|---:|---:|---:|
| BFCL (tools) | 400 | 91,75% | 92,25% | +0,54% | 0 → 0 | -2,12% |
| IFEval | 541 | 93,90% | 93,90% | +0,00% | 3 → 3 | +1,41% |
| AIME 2024+2025 | 60 | 65,00% | 90,00% | +38,46% | 21 → 4 | -4,33% |
| BigCodeBench-Hard | 148 | 10,14% | 29,73% | +193,33% | 109 → 19 | -11,12% |
| Macro 4 tareas | 1.149 | 65,20% | 76,47% | +17,29% | 133 → 26 | -6,87% |

Resultados declarados para Qwen3.8-27B con `qwen3.8-27b-v2.hats` (protocolo IQ8R-DFlash):

| Metrica | Stock (off) | HATS (auto) | TTC nativo N=3 | Δ relativo |
|---|---:|---:|---:|---:|
| Macro 4 tareas | 65,14% | 72,56% | no disponible | +11,40% |
| AIME | no disponible | no disponible | 80,00% | +29,73% |
| Bucles 16K | 102 | 21 | no disponible | -79,41% |
| Tokens | no disponible | no disponible | no disponible | -36,05% |

Resultados declarados para otros bundles:

| Bundle | Metrica | Valor |
|---|---|---|
| Gemma 4 12B-IT v3 | Forge Eval Gate | PASS (95,83% CV, 0,1367 max KL) |
| Gemma 4 31B-IT v2 | CV / trampas | 89,81% CV, 100% trampas (6/6) |
| Ripple-65B v2 | CV / abstención OOF | 95,37% CV, 0,0% abstención OOF |

## Requisitos de hardware

- VRAM adicional: ninguna según el autor; el bundle se aplica sobre el modelo base ya cargado.
- Tamaño del artefacto: entre 2 y 9 MB por bundle `.hats`, sin sidecars.
- GPU: el runtime de referencia Radiance Omni apunta a un branch específico para Blackwell (`feat/blackwell-cuda-unified`), lo que sugiere soporte para GPUs de esa generación; no se detallan requisitos mínimos.
- GPU de consumo: no disponible; depende del modelo base (por ejemplo, Qwen3.8-27B o Ripple-65B requieren hardware de gama alta, mientras que Qwen3.8-Flash-Next y Gemma 4 12B-IT son más asequibles).
- Despliegue: exclusivamente a través de Radiance Omni; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor afirma que no hay pérdida de velocidad; la política TTC N=3 incrementa el coste solo en rutas matemáticas y de razonamiento profundo, con cancelación temprana de hermanos.

## Comparativa con modelos similares

| Criterio | LLM-Hats (rkcth) | Fine-tuning LoRA | Prompt engineering | Steering vector libraries (por ejemplo, repeng) |
|---|---|---|---|---|
| Naturaleza | Bundle de vectores de control con router | Adaptadores de pesos | Instrucciones en el prompt | Vectores de activación manuales |
| Reentrenamiento | No | Sí | No | No |
| VRAM adicional | Ninguna | Ligera | Ninguna | Ninguna |
| Enrutado automático | Sí (HATS) | No aplica | No aplica | No |
| Verificación de integridad | SHA-256 por bundle | No estándar | No aplica | No estándar |
| Runtime | Radiance Omni | Cualquiera compatible | Cualquiera | Frameworks de interpretabilidad |
| Licencia | apache-2.0-and-swift-open-v1 | Depende del base | No aplica | Varía |

No se dispone de datos comparativos directos con otras librerías de control vectors en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: requiere un modelo base compatible y el runtime Radiance Omni; no funciona de forma aislada.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente.
- El bundle de Ripple-65B figura como "Sealed Vault WIP" y en estado de benchmarking, por lo que sus resultados son provisionales.
- El rendimiento depende críticamente del modelo base: los incrementos medidos corresponden a versiones concretas (Qwen3.8-Flash-Next, Qwen3.8-27B) y no se garantizan en otras.
- La licencia `apache-2.0-and-swift-open-v1` combina dos términos; es necesario revisar el texto completo antes de uso comercial, ya que la etiqueta `other` en Hugging Face indica condiciones no estándar.
- No se especifican los idiomas soportados; la evaluación se limita a benchmarks en inglés.
- Riesgo de alucinación: no se documenta ninguna evaluación específica de veracidad factual más allá de las pruebas de rechazo y extracción estructurada.
- El proyecto depende de un único mantenedor y de un runtime alojado en Codeberg, lo que implica riesgo de continuidad y de soporte a largo plazo.
- La rama por defecto del runtime (`feat/blackwell-cuda-unified`) sugiere que la compatibilidad con hardware distinto de Blackwell puede ser limitada o no estar validada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rkcth/LLM-Hats
- Runtime Radiance Omni: https://codeberg.org/rkcth/radiance-omni
- Rama de desarrollo del runtime: `feat/blackwell-cuda-unified` en el repositorio anterior
- Directorio de bundles incluido en el runtime: `control-vectors/` dentro del repositorio de Radiance Omni
