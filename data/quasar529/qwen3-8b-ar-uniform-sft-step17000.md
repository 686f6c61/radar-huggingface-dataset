# quasar529/qwen3-8b-ar-uniform-sft-step17000

## Resumen

Qwen3-8B joint AR + uniform diffusion (checkpoint SFT 17.000) es un modelo de investigación publicado por el usuario quasar529 en Hugging Face. Se trata de un ajuste fino supervisado (SFT) intermedio sobre el modelo base quasar529/qwen3-8b-ar-uniform-cpt60b, que a su vez parte de la familia Qwen3 de Alibaba. El modelo combina decodificación autorregresiva (AR) con difusión uniforme, un enfoque híbrido poco habitual que busca explorar objetivos de entrenamiento alternativos sobre una arquitectura transformer densa de 8.190.735.360 parámetros.

El checkpoint corresponde a la actualización de optimizador 17.000 de un entrenamiento distribuido realizado con 128 GPUs GH200 (TP4 x DP32) sobre Megatron. No se trata del peso final del autor (que sería SFT35B o CPT60B), sino de una instantánea intermedia preservada deliberadamente. El repositorio incluye tanto el checkpoint original de Megatron (modelo, optimizador y estado RNG por rango) como una exportación de inferencia compatible con Transformers.

Su relevancia es fundamentalmente investigadora: permite reproducir y auditar un experimento de entrenamiento híbrido AR + difusión sobre un modelo de 8B, con verificación de integridad de ficheros documentada, aunque sin evaluación de benchmarks ni pruebas de reanudación en servidor limpio. La licencia Apache 2.0 y la disponibilidad de pesos en BF16 facilitan su estudio, pero no está pensado como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3) con objetivo conjunto AR + difusión uniforme |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (exportación de inferencia) y checkpoint distribuido de Megatron (pickle) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3, un transformer denso de aproximadamente 8,19 mil millones de parámetros. Sobre esa base, el autor aplica un objetivo de entrenamiento conjunto que combina decodificación autorregresiva clásica con difusión uniforme, lo que requiere una disposición de atención personalizada y un sampler específico para el modo de difusión. El checkpoint aquí publicado es un SFT intermedio (actualización de optimizador 17.000) sobre el modelo base CPT60B, entrenado con 128 GH200 en configuración TP4 x DP32 dentro de Megatron.

La model card indica que el manifiesto de producción congelado y los metadatos originales del checkpoint especifican el objetivo, la configuración de datos y el schedule, pero el repositorio no redistribuye los datos de entrenamiento. La exportación a Transformers se validó cargando los pesos BF16 en GH200 y comparándolos con el modelo Megatron TP4 original en FP32 con TF32 desactivado: la puerta predeclarada exige TV de probabilidad < 1e-4, argmax idéntico en cada posición probada y coincidencia exacta de tokens greedy en tres prompts (hasta 32 tokens nuevos cada uno). Estos tests acotados no garantizan igualdad bit a bit ni de trayectoria entre kernels, hardware o precisiones.

## Capacidades

- Generación de texto autorregresiva mediante `generate()` estándar de Transformers, usando el prompt ChatML de ejemplo de la model card.
- Modo de razonamiento con etiquetas think, activable o desactivable mediante el token `/no_think` en el prompt.
- Decodificación por difusión y modo conjunto AR + difusión, que requieren el layout de atención personalizado y el sampler del autor (no disponibles en `generate()` estándar).
- Recuperación de entrenamiento: el checkpoint distribuido de Megatron incluye modelo, optimizador y estado RNG por rango, lo que permite reanudar el entrenamiento con el código y runtime adecuados.
- Capacidades multilingües: no documentadas en la información disponible.
- Tool calling, function calling y comportamiento agéntico: no documentados en la información disponible.

## Casos de uso

- Investigación sobre objetivos híbridos AR + difusión: el modelo permite estudiar cómo se comporta un transformer de 8B entrenado con un objetivo conjunto frente a uno puramente autorregresivo, comparando muestras y probabilidades en igualdad de condiciones.
- Reproducción de experimentos de entrenamiento distribuido: el checkpoint de Megatron con estado de optimizador y RNG posibilita reanudar el entrenamiento en la misma configuración TP4 x DP32, útil para laboratorios que auditen el schedule y la configuración de datos.
- Validación de exportaciones Megatron a Transformers: el repositorio incluye scripts de paridad (`provenance/export-parity.json`) que sirven como referencia para verificar que una exportación BF16 reproduce el modelo original en FP32.
- Estudio de decodificación por difusión: investigadores interesados en samplers de difusión sobre modelos de lenguaje pueden usar el checkpoint como punto de partida para experimentar con el layout de atención y el sampler del autor.
- Docencia y formación en entrenamiento a gran escala: el modelo ilustra un pipeline completo de CPT, SFT, checkpointing distribuido, verificación de integridad SHA256 y exportación a Hugging Face.
- Auditoría de integridad de artefactos: los ficheros `source-manifest.json`, `verification.json`, `hf-source-manifest.json` y `hf-verification.json` permiten practicar la verificación de pesos y metadatos en un caso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reclama evaluación de benchmarks ni prueba de reanudación en máquina limpia para esta release.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB solo para pesos (8,19B parámetros x 2 bytes), más overhead de activaciones y caché KV, lo que sitúa el mínimo práctico en torno a 20-24 GB.
- GPU recomendadas: el autor validó la exportación en GH200; para inferencia en BF16 son adecuadas A100 80GB, H100 80GB o GH200. En consumer, una RTX 4090 (24 GB) puede alojar los pesos en BF16 con contexto corto, y GPUs de 16 GB requerirían cuantización (no publicada).
- Despliegue: `transformers` con `AutoModelForCausalLM.from_pretrained(..., torch_dtype=torch.bfloat16, device_map="auto")` para el modo AR. Los modos de difusión y AR + difusión requieren el código de entrenamiento personalizado de Megatron y el sampler del autor, no incluidos en la exportación estándar.
- Latencia y throughput: no disponibles. La model card no proporciona medidas de rendimiento.
- Almacenamiento: el repositorio ocupa 131,1 GB, por lo que conviene restringir los patrones de descarga a los ficheros de inferencia de la raíz si no se necesita el estado de optimizador y RNG.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| quasar529/qwen3-8b-ar-uniform-sft-step17000 | 8,19B | no disponible | AR + difusión uniforme (SFT intermedio) | Apache 2.0 | Hugging Face, checkpoint Megatron + export Transformers |
| Qwen3-8B (base oficial) | ~8B | no disponible en esta ficha | AR puro | Apache 2.0 | Hugging Face, ampliamente desplegado |
| quasar529/qwen3-8b-ar-uniform-cpt60b (modelo base de este checkpoint) | ~8B | no disponible | AR + difusión uniforme (CPT) | Apache 2.0 | Hugging Face |

La comparación con la familia Qwen3 oficial es la más directa por arquitectura y tamaño, pero no se dispone de datos de rendimiento del checkpoint SFT 17.000 que permitan establecer diferencias cuantitativas frente a Qwen3-8B.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigación (actualización 17.000), no el peso final del autor; su calidad no representa el resultado del entrenamiento completo.
- No se han publicado evaluaciones de benchmarks; no hay evidencia de rendimiento en tareas estándar.
- No se ha probado la reanudación en servidor limpio ni la reproducción de benchmarks; la integridad de ficheros no garantiza que el entrenamiento se recupere correctamente.
- Los modos de difusión y AR + difusión requieren código de entrenamiento personalizado y sampler propios; `generate()` estándar solo hace decodificación AR.
- El prompt debe construirse con ChatML explícito y señales de modo de razonamiento compatibles con el entrenamiento (`/no_think`, etiquetas think); un formato distinto puede degradar la salida.
- Los datos de entrenamiento no se redistribuyen y conservan sus propias licencias; la licencia Apache 2.0 aplica al modelo, no a los datos.
- Los ficheros de checkpoint distribuido basados en pickle deben cargarse solo desde fuentes de confianza.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos de este checkpoint.
- El repositorio es grande (131,1 GB); descargar todo el estado de optimizador sin necesidad es costoso e innecesario para inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quasar529/qwen3-8b-ar-uniform-sft-step17000
- Modelo base (CPT60B): https://huggingface.co/quasar529/qwen3-8b-ar-uniform-cpt60b
- Ficheros de procedencia y verificación citados en la model card: `source-manifest.json`, `verification.json`, `hf-source-manifest.json`, `hf-verification.json`, `provenance/export-parity.json` (dentro del repositorio)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
