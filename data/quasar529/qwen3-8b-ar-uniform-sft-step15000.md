# quasar529/qwen3-8b-ar-uniform-sft-step15000

## Resumen

Qwen3-8B AR + uniform diffusion (checkpoint SFT 15.000) es un modelo de investigación desarrollado por el usuario quasar529 que parte del modelo base Qwen3-8B y lo somete a un entrenamiento conjunto de decodificación autorregresiva (AR) y difusión uniforme. Se trata de un checkpoint intermedio de ajuste supervisado (SFT), correspondiente a la actualización de optimizador número 15.000, preservado de forma separada y no de los pesos finales posteriores SFT35B o CPT60B. El modelo deriva de un preentrenamiento continuado previo (quasar529/qwen3-8b-ar-uniform-cpt60b) y su interés radica en explorar objetivos híbridos de generación sobre una arquitectura transformer densa de 8.190.735.360 parámetros.

El repositorio incluye tanto el checkpoint distribuido original en formato Megatron (bajo `training-checkpoint/iter_0015000/`, con estados de modelo, optimizador y RNG por rango) como una exportación de inferencia compatible con Transformers. Esta exportación permite cargar los pesos BF16 con `from_pretrained` y ejecutar decodificación autorregresiva estándar mediante `generate()`, mientras que la decodificación por difusión o híbrida AR+difusión requiere el layout de atención personalizado y el sampler propios del proyecto.

Es relevante ahora como material de investigación reproducible: el autor documenta la integridad de los ficheros mediante manifiestos y verificaciones SHA256, y publica una prueba de paridad entre la exportación Transformers y el modelo Megatron original en FP32 con TF32 desactivado. No obstante, no se reclama reproducibilidad de benchmarks ni reanudación en servidor limpio, lo que lo sitúa como un artefacto experimental más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con objetivo conjunto autorregresivo + difusión uniforme |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (sigue la licencia del modelo base Qwen) |
| Formato de pesos | safetensors (exportación de inferencia en la raíz) y checkpoint distribuido Megatron (modelo, optimizador y RNG) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3 de tipo transformer denso, con 8.190.735.360 parámetros, sobre la que se aplica un entrenamiento conjunto de dos objetivos: decodificación autorregresiva convencional y difusión uniforme. El checkpoint publicado corresponde a la actualización de optimizador 15.000 de una fase de SFT, partiendo de un modelo con preentrenamiento continuado previo (cpt60b). El entrenamiento se realizó con 128 GPUs GH200 en configuración TP4 x DP32, según la model card.

La model card indica que el manifiesto de producción congelado y los metadatos originales del checkpoint especifican el objetivo, la configuración de datos y el schedule, pero no se detalla el volumen de tokens ni la composición del dataset en la información disponible. Tampoco se documenta explícitamente el uso de RLHF o DPO. La innovación técnica principal es la coexistencia de decodificación AR y difusión uniforme en un mismo modelo, con la salvedad de que la difusión y la combinación AR+difusión requieren un layout de atención personalizado y un sampler específico que no están incluidos en la ruta estándar de Transformers.

La exportación de inferencia se validó cargando los pesos BF16 con Transformers sobre GH200 y comparándolos con el modelo Megatron TP4 original en FP32 con TF32 desactivado. El criterio predeclarado exige una distancia de variación total (TV) de probabilidad inferior a 1e-4, argmax idéntico en cada posición probada y coincidencia exacta de token IDs en generación greedy sobre tres prompts de hasta 32 tokens nuevos. Estos tests acotados no garantizan igualdad bit a bit ni de trayectoria entre kernels, hardware o precisiones.

## Capacidades

- Generación de texto autorregresiva mediante `generate()` estándar de Transformers, con los pesos de la raíz del repositorio.
- Modo de razonamiento con etiquetas think, activable mediante señales compatibles con el entrenamiento (por ejemplo, `/no_think` para desactivarlo y estructura ChatML explícita).
- Decodificación por difusión uniforme y decodificación híbrida AR+difusión, aunque requieren el layout de atención personalizado y el sampler del proyecto.
- Formato de conversación ChatML, con token EOS normal 151645.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo específico.

## Casos de uso

- Investigación sobre objetivos híbridos de generación: el modelo permite estudiar cómo convive la decodificación autorregresiva con la difusión uniforme en un transformer de 8B, comparando muestras AR frente a muestras por difusión con el sampler propio.
- Reproducción de experimentos de preentrenamiento continuado y SFT: al conservarse el checkpoint Megatron con estados de optimizador y RNG, un equipo con el código y runtime de entrenamiento compatible puede reanudar o inspeccionar la fase SFT en la iteración 15.000.
- Validación de pipelines de exportación Megatron a Transformers: la prueba de paridad documentada sirve como referencia para verificar que una exportación BF16 reproduce el comportamiento del modelo distribuido original en FP32.
- Evaluación de razonamiento aritmético básico en modo think/no think: el ejemplo de la model card (17 + 25) permite probar el control del modo de razonamiento mediante señales en el prompt.
- Estudio de robustez y estabilidad de checkpoints intermedios: al ser un checkpoint intermedio preservado, es útil para analizar la evolución del modelo entre iteraciones frente a los pesos finales SFT35B o CPT60B.
- Docencia y experimentación académica sobre decodificación no autorregresiva: el repositorio ofrece pesos, manifiestos de integridad y verificaciones que facilitan prácticas reproducibles en entornos de investigación con GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reclama evaluación de benchmarks para esta release.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8.190.735.360 parámetros en BF16, se requieren aproximadamente 16,4 GB solo para los pesos, más memoria para activaciones y caché KV; en la práctica, se recomienda al menos 20-24 GB de VRAM para inferencia AR con contexto moderado.
- GPU recomendadas: el autor validó la exportación en GH200; para inferencia AR estándar son adecuadas GPUs de datacenter como A100 40/80 GB, H100 o H200. Una RTX 4090 (24 GB) podría alojar los pesos BF16, aunque con margen ajustado para contexto largo.
- Cabe en GPU de consumo: sí, potencialmente en RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia AR en BF16; en GPUs de 16 GB requeriría cuantización, no documentada en el repositorio.
- Opciones de despliegue: Transformers con `AutoModelForCausalLM.from_pretrained` para AR; para difusión o AR+difusión se necesita el código personalizado de atención y sampler del proyecto. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.
- Nota: el repositorio ocupa 131,1 GB e incluye el checkpoint distribuido con estados de optimizador y RNG; conviene restringir los patrones de descarga a los ficheros de inferencia de la raíz si no se necesita recuperación de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| quasar529/qwen3-8b-ar-uniform-sft-step15000 | 8.190.735.360 | no disponible | AR + difusion uniforme (checkpoint SFT intermedio) | apache-2.0 | Hugging Face, investigacion |
| Qwen3-8B (modelo base) | ~8B | no disponible en esta ficha | AR estandar | apache-2.0 | Hugging Face |
| quasar529/qwen3-8b-ar-uniform-cpt60b (modelo base del SFT) | no disponible | no disponible | AR + difusion uniforme (preentrenamiento continuado) | apache-2.0 | Hugging Face |

La comparación con alternativas de la misma categoría (modelos de investigación con objetivos de difusión sobre transformers de ~8B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio de investigación: no es el peso final del proyecto (SFT35B o CPT60B) y no se ha evaluado con benchmarks.
- La model card no garantiza reanudación en servidor limpio ni reproducción de benchmarks; la integridad de ficheros verificada no equivale a reproducibilidad funcional.
- La decodificación por difusión y AR+difusión no funcionan con `generate()` estándar; requieren layout de atención y sampler personalizados, lo que limita su uso fuera del entorno de investigación del autor.
- Los tests de paridad son acotados (tres prompts, hasta 32 tokens) y no garantizan igualdad bit a bit entre kernels, hardware o precisiones.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación; al derivar de Qwen3, hereda los sesgos y limitaciones del modelo base, no evaluados aquí.
- El repositorio contiene estados de optimizador y RNG en formato pickle dentro del checkpoint distribuido; solo deben cargarse desde fuentes de confianza.
- La licencia apache-2.0 se aplica a los pesos, pero los datos de entrenamiento conservan sus propias licencias y no se redistribuyen en el repositorio.
- El tamaño del repositorio (131,1 GB) y la presencia de artefactos de entrenamiento complican el despliegue en producción; se recomienda descargar solo los ficheros de inferencia de la raíz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quasar529/qwen3-8b-ar-uniform-sft-step15000
- Modelo base del SFT: https://huggingface.co/quasar529/qwen3-8b-ar-uniform-cpt60b
- Manifiestos y verificaciones citados en la model card: `source-manifest.json`, `verification.json`, `hf-source-manifest.json`, `hf-verification.json`, `provenance/export-parity.json` (incluidos en el repositorio)
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
