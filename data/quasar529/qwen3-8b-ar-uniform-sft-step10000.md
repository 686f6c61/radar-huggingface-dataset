# quasar529/qwen3-8b-ar-uniform-sft-step10000

## Resumen

Qwen3-8B joint AR + uniform diffusion: sft10000 es un checkpoint intermedio de ajuste supervisado (SFT) publicado por el usuario quasar529. Se trata de un experimento de investigación sobre el modelo base Qwen3-8B de Alibaba, en el que se combina decodificación autorregresiva (AR) con un mecanismo de difusión uniforme. El modelo parte de un checkpoint previo de preentrenamiento continuado (quasar529/qwen3-8b-ar-uniform-cpt60b) y representa la actualización de optimizador número 10.000, no el peso final del proyecto.

El interés de esta publicación es fundamentalmente metodológico: el autor preserva el checkpoint distribuido original de Megatron (modelo, estados del optimizador y RNG por rango) junto con una exportación de inferencia compatible con Transformers, lo que permite reproducir tanto el entrenamiento como la inferencia autorregresiva estándar. No obstante, las capacidades de difusión y de AR+difusión requieren el código de entrenamiento y el sampler personalizados, por lo que no están disponibles a través de `generate()` estándar.

Con 8.190.735.360 parámetros y licencia Apache 2.0, el modelo se posiciona como una pieza de investigación más que como un modelo listo para producción. La model card es explícita: no se han ejecutado pruebas de reanudación en servidor limpio ni evaluaciones de benchmarks para esta release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 con objetivo conjunto AR + difusión uniforme (según tags y model card) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos exportados en BF16 para inferencia) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (exportación de inferencia) y checkpoint distribuido Megatron con estados de optimizador y RNG |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3-8B, un transformer denso de aproximadamente 8.190 millones de parámetros, al que se le ha añadido un objetivo de entrenamiento conjunto de modelado autorregresivo y difusión uniforme. El checkpoint publicado corresponde a la actualización de optimizador 10.000 de una fase de SFT, partiendo del checkpoint de preentrenamiento continuado cpt60b. El entrenamiento se realizó con 128 GPUs GH200 en configuración de paralelismo TP4 x DP32, lo que da una idea de la escala del experimento.

La model card indica que el checkpoint distribuido original de Megatron incluye modelo, estados del optimizador y estado RNG por rango, y que la exportación a Transformers se validó comparando los pesos BF16 exportados contra el modelo Megatron TP4 original en FP32 con TF32 desactivado. El criterio de aceptación exigía una divergencia de probabilidad TV < 1e-4, argmax idéntico en cada posición evaluada y coincidencia exacta de tokens greedy en tres prompts de hasta 32 tokens nuevos. Estos tests acotados no garantizan igualdad bit a bit ni de trayectoria entre kernels, hardware o precisiones. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto autorregresiva estándar mediante `AutoModelForCausalLM` y `generate()` de Transformers, usando el formato ChatML.
- Modo de razonamiento con etiquetas think, activable o desactivable mediante el token `/no_think` en el prompt, tal como muestra el ejemplo de la model card.
- Investigación en decodificación híbrida AR + difusión: el checkpoint está diseñado para experimentar con samplers de difusión uniforme, aunque esto requiere código personalizado y no funciona con `generate()` estándar.
- Recuperación de entrenamiento: al conservarse el checkpoint Megatron completo, es posible reanudar el entrenamiento si se dispone del código y el runtime compatibles.
- Soporte de tool calling, function calling, agentes, visión, audio o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre decodificación híbrida: el modelo sirve como base para estudiar la combinación de generación autorregresiva y difusión uniforme, comparando calidad y latencia frente a la decodificación AR pura con el sampler personalizado del autor.
- Reproducción de experimentos de entrenamiento: al incluir estados de optimizador y RNG por rango, permite a grupos de investigación reanudar el SFT desde la actualización 10.000 con el código Megatron adecuado.
- Validación de exportaciones Megatron a Transformers: el repositorio incluye manifiestos de procedencia y paridad (`provenance/export-parity.json`) que sirven de referencia para verificar pipelines de conversión de checkpoints distribuidos a safetensors.
- Inferencia AR de referencia en entornos de investigación: con la exportación raíz en safetensors y el ejemplo de ChatML, se puede ejecutar generación greedy en BF16 sobre GH200 o GPUs equivalentes para obtener una línea base del modelo intermedio.
- Estudio de modos de razonamiento: el uso de `/no_think` y de las etiquetas think permite analizar el comportamiento del modelo con y sin cadena de razonamiento explícita en tareas aritméticas sencillas, como el ejemplo 17 + 25 de la model card.
- Docencia y experimentación con checkpoints intermedios: útil para ilustrar cómo evoluciona un modelo a lo largo del SFT comparando este paso 10.000 con los checkpoints posteriores SFT35B y CPT60B mencionados por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reclama una evaluación de benchmarks para esta release, y que las pruebas de paridad realizadas se limitan a comparar la exportación BF16 con el modelo Megatron original en tres prompts de hasta 32 tokens nuevos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB solo para pesos (8.190 millones de parámetros x 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB para contextos moderados.
- GPU recomendadas: el autor validó la exportación en GH200; para inferencia AR estándar son adecuadas A100 40/80 GB, H100 y GPUs consumer de gama alta con 24 GB o más (RTX 4090, RTX 3090).
- Cabe en GPU consumer: sí, en BF16 con 24 GB para contextos cortos; las cuantizaciones a 8 o 4 bits no están documentadas en la información disponible.
- Opciones de despliegue: Transformers con `from_pretrained` y `device_map="auto"` es la vía documentada; para decodificación por difusión se requiere el código de atención y sampler personalizados del autor. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El repositorio ocupa 131,1 GB debido a los estados de optimizador y RNG; se recomienda restringir los patrones de descarga a los archivos raíz de inferencia si no se necesita reanudar el entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| quasar529/qwen3-8b-ar-uniform-sft-step10000 | 8,19 B | no disponible | AR + difusión uniforme (investigación) | Apache 2.0 | Hugging Face, checkpoint intermedio |
| Qwen3-8B (base original) | ~8 B | no disponible en esta ficha | Transformer AR denso | Apache 2.0 | Hugging Face, modelo de producción |
| quasar529/qwen3-8b-ar-uniform-cpt60b | no disponible | no disponible | AR + difusión uniforme, preentrenamiento continuado | Apache 2.0 (según base) | Hugging Face, checkpoint previo del mismo autor |

La comparación con alternativas de difusión de texto de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigación (paso 10.000 de SFT), no el peso final del proyecto; el autor remite a los checkpoints posteriores SFT35B y CPT60B.
- No se han ejecutado pruebas de reanudación en servidor limpio ni de reproducción de benchmarks; la integridad de los archivos no garantiza que el entrenamiento se pueda retomar sin el código Megatron y el runtime exactos.
- La decodificación por difusión y AR+difusión requieren el layout de atención y el sampler personalizados; `generate()` estándar solo realiza decodificación AR.
- Las pruebas de paridad de la exportación son acotadas (tres prompts, hasta 32 tokens) y no garantizan igualdad bit a bit entre kernels, hardware o precisiones.
- Los estados basados en pickle del checkpoint distribuido solo deben cargarse desde fuentes de confianza.
- No se documentan sesgos, riesgos de alucinación, limitaciones de idioma ni comportamiento multilingüe para este checkpoint concreto.
- La licencia es Apache 2.0, pero los datos de entrenamiento conservan sus propias licencias y no se redistribuyen en el repositorio.
- El tamaño del repositorio (131,1 GB) incluye estados de optimizador y RNG; descargarlo completo sin necesidad de reanudar el entrenamiento es innecesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quasar529/qwen3-8b-ar-uniform-sft-step10000
- Modelo base del SFT: https://huggingface.co/quasar529/qwen3-8b-ar-uniform-cpt60b
- Manifiestos de procedencia e integridad citados en la model card: `source-manifest.json`, `verification.json`, `hf-source-manifest.json`, `hf-verification.json` y `provenance/export-parity.json` (incluidos en el repositorio del modelo)
- Paper, blog, repositorio de código o demo adicionales: no disponibles en la información proporcionada
