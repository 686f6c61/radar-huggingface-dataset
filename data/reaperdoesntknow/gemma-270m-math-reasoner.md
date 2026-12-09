# reaperdoesntknow/gemma-270m-math-reasoner

## Resumen

`gemma-270m-math-reasoner` es un ajuste fino experimental del modelo base `google/gemma-3-270m`, publicado por el usuario `reaperdoesntknow` (Convergent Intelligence LLC). El objetivo declarado es que un modelo de tan solo 268 millones de parámetros aprenda a producir razonamiento matemático paso a paso, es decir, a imitar la *forma* de una cadena de razonamiento y no necesariamente a resolver correctamente la aritmética subyacente. El propio autor lo describe como un artefacto de investigación y no como un modelo de producción.

El interés de esta ficha radica en su valor como caso de estudio: permite observar hasta qué punto el entrenamiento en formato de razonamiento (reasoning-format training) transfiere capacidades reales a escalas muy pequeñas. Con 270M de parámetros, el modelo es susceptible de ejecutarse en dispositivos de borde, CPU y GPUs de consumo, lo que lo convierte en una referencia útil para comparar contra destilaciones de mayor tamaño (el autor anuncia una variante de 1B).

La información disponible es limitada: la model card contiene secciones de entrenamiento y evaluación sin rellenar, no se publican idiomas soportados ni resultados de benchmarks, y el repositorio ocupa 1,1 GB con pesos en safetensors. La licencia declarada es Apache 2.0, aunque el modelo base Gemma 3 de Google tiene sus propios términos de uso que conviene verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, variante `gemma3_text`) |
| Parametros totales | 268.098.176 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors es cuantizable a GGUF/INT8/INT4 con herramientas estándar |
| Idiomas soportados | No disponible (heredados del modelo base Gemma 3, sin confirmar por el autor) |
| Licencia | Apache 2.0 (declarada); sujeto además a los términos de Gemma 3 de Google |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint `google/gemma-3-270m`, un transformer decoder-only de la familia Gemma 3 en su variante de texto (`gemma3_text`). No se trata de una arquitectura híbrida ni MoE: es un modelo denso de 268M de parámetros, lo que lo sitúa en la gama ultraligera de la familia Gemma 3.

La model card no documenta los detalles del entrenamiento: las secciones de datos, método (SFT, destilación, épocas, learning rate) y hardware aparecen como plantillas sin rellenar (`<!-- fill in -->`). Por tanto, no es posible confirmar el número de tokens de entrenamiento, la composición del dataset, la procedencia de las trazas de razonamiento ni si se aplicó RLHF o DPO. Lo único verificable es que el resultado es un checkpoint conversacional que ha aprendido el formato de razonamiento paso a paso, presumiblemente mediante supervisión sobre ejemplos de cadenas de pensamiento matemáticas.

## Capacidades

- Generación de texto conversacional con plantilla de chat (`apply_chat_template`).
- Producción de razonamiento matemático en formato paso a paso: el modelo escribe los pasos y llega a una respuesta final.
- Razonamiento aritmético básico y problemas verbales de varias etapas, con fiabilidad limitada (ver limitaciones).
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso autónomo: no documentado.
- Capacidades multilingües: no documentadas por el autor; dependen del modelo base.
- Capacidades especiales (modo thinking explícito, visión, audio): no disponibles en esta variante de texto.
- Integración con text-generation-inference y endpoints compatibles (según tags del repositorio).

## Casos de uso

- Investigación sobre transferencia de formato de razonamiento a escala pequeña: usar el modelo como sujeto de estudio para medir cuánto del formato paso a paso se aprende con 270M de parámetros y compararlo con destilaciones de 1B o superiores.
- Baseline en experimentos de destilación: emplearlo como referencia inferior en curvas de rendimiento frente a modelos más grandes entrenados con el mismo dataset de trazas.
- Experimentos en dispositivo de borde: al ocupar del orden de 0,5 GB en FP16, puede ejecutarse en móviles, Raspberry Pi o navegador (vía WebGPU/ONNX) para probar pipelines de razonamiento local sin conectividad.
- Generación de datos sintéticos de formato: producir cadenas de razonamiento de estilo correcto (aunque no siempre correctas en contenido) para aumentar datasets de entrenamiento de modelos mayores, filtrando después por verificación automática.
- Docencia y demostraciones: ilustrar en un taller cómo un modelo pequeño imita la forma del razonamiento sin garantizar la corrección aritmética, como ejemplo de alucinación plausible.
- Pruebas de infraestructura y CI: validar pipelines de despliegue (vLLM, TGI, llama.cpp) con un modelo de huella mínima antes de escalar a checkpoints de producción.
- Comparativa de cuantizaciones: benchmark de degradación de calidad al pasar de FP16 a INT8/INT4 en un modelo matemático, útil para estudiar el impacto de la cuantización en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente "Not yet formally evaluated" y deja pendiente una ejecución sobre un subconjunto de GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en FP16 (268M parámetros × 2 bytes) y alrededor de 0,3 GB en INT8; en INT4 puede bajar de 0,2 GB, más el overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en A100, H100, RTX 4090, RTX 3060 y superiores sin problema.
- Cabe holgadamente en GPU de consumo: RTX 4090, RTX 3060, GTX 1660, e incluso en iGPU y CPU.
- Opciones de despliegue: transformers (referencia), vLLM, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), TGI (el repo está etiquetado como compatible con endpoints).
- Latencia y throughput: no disponibles; por tamaño, se espera latencia de decodificación muy baja (del orden de milisegundos por token en GPU moderna), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-270m-math-reasoner | 268M | No disponible | Razonamiento matemático paso a paso (experimental) | Apache 2.0 declarada | Hugging Face |
| google/gemma-3-270m (base) | 270M | No disponible | Modelo generalista de texto | Términos Gemma 3 | Hugging Face |
| Gemma-3-270m-Opus-Distil (mismo autor) | 270M | No disponible | Destilación generalista | No disponible | Hugging Face |
| Qwen3.5-0.8-Cyber-GGUF (mismo autor) | ~0,8B | No disponible | Ciberseguridad | No disponible | Hugging Face |

La comparación con alternativas de la misma categoría (modelos matemáticos pequeños publicados por terceros) no está disponible en la información proporcionada; el autor solo referencia sus propios checkpoints.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo "a menudo no puede llevar la aritmética hasta el final" y produce cadenas que parecen seguras pero fallan a mitad de camino, especialmente en problemas verbales de varias etapas.
- Riesgo elevado de alucinación plausible: el formato de razonamiento correcto puede enmascarar resultados numéricos erróneos, lo que lo hace inadecuado para producción sin verificación externa.
- No es un modelo de matemáticas de producción: la propia model card lo califica de artefacto de investigación.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Longitud de contexto no especificada; no debe asumirse la ventana del modelo base sin verificarla.
- Restricciones de licencia: aunque se declara Apache 2.0, al derivar de Gemma 3 conviene revisar los términos de uso de Google para uso comercial y redistribución.
- Sin evaluación formal publicada: no hay métricas de GSM8K, MMLU ni HumanEval que respalden afirmaciones de rendimiento.
- Sesgos: no documentados; al heredar del modelo base, pueden persistir sesgos de género, culturales o de idioma no caracterizados.
- Fecha de creación y actualización del repositorio (2026) y autoría de la model card: verificar la vigencia del checkpoint antes de integrarlo en cualquier flujo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/gemma-270m-math-reasoner
- Modelo base: https://huggingface.co/google/gemma-3-270m
- Gemma-3-270m-Opus-Distil (mismo autor): https://huggingface.co/reaperdoesntknow/Gemma-3-270m-Opus-Distil
- Qwen3.5-0.8-Cyber-GGUF (mismo autor): https://huggingface.co/reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF
- Qwen3.5-2B-CyberSec-GGUF (mismo autor): https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF
- Symiotic-14B (mismo autor): https://huggingface.co/reaperdoesntknow/Symiotic-14B
