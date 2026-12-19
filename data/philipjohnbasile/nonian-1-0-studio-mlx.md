# philipjohnbasile/Nonian-1.0-Studio-MLX

## Resumen

Nonian 1.0 Studio (MLX) es una compilación multilingüe derivada de Qwen/Qwen4-35B-A3B, publicada por philipjohnbasile (Wisp Science Lab). No es un modelo entrenado desde cero: se trata de una recuantización del modelo base a formato Fast-MixQ 4/4/4 para MLX, conservando el vocabulario completo de 248.320 filas y sin reentrenar los pesos originales. El repositorio ocupa 34,8 GB repartidos en nueve shards en safetensors.

El modelo está pensado para ejecutarse en Apple Silicon mediante MLX, con un enfoque específico en cargas de trabajo multilingües. Según la model card, la recuantización corrige problemas de seguimiento de instrucciones y de adherencia al idioma solicitado respecto a la versión estándar de Qwen4-35B-A3B en 4 bits: 31/31 en las pruebas de restricción de idioma de IFEval frente a 24/31, y 440/541 en el total de IFEval frente a 389/541. La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B del modelo base.

Su relevancia radica en ofrecer una alternativa de inferencia local en Mac para tareas multilingües con memoria contenida (21,8 GiB en régimen estable, 33,3 GiB en carga en frío), bajo licencia Apache-2.0 y con un runtime propio que añade optimizaciones de decodificación especulativa opcional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), formato MLX |
| Parámetros totales | 35B (según el modelo base Qwen/Qwen4-35B-A3B) |
| Parámetros activos | ~3B (nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Fast-MixQ 4/4/4 (8-bit según tags del repositorio) |
| Idiomas soportados | en, zh, ja, ko, fr, de, es |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 9 shards, 34,88 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Nonian 1.0 Studio no reentrena los pesos: la model card indica explícitamente que "the base weights are not retrained". El trabajo del autor consiste en una recuantización a Fast-MixQ 4/4/4 conservando el vocabulario completo de 248.320 filas, lo que permite mantener el rendimiento multilingüe del modelo original.

La innovación técnica principal está en el runtime asociado a la familia Nonian 1.0, no en los pesos. El runtime incluye sesiones de prefijo automáticas, continuidad de delta RoPE en caliente y admisión de snapshots previos al clonado, con mejoras de TTFT de 19,2x a 30,5x en prompts repetidos (chat_repeat 19,18x, fim_repeat 30,47x, con coincidencia bit-exacta). También soporta una cascada opcional Wide-Spec Tier-0/Tier-1 (--wide-spec) que en pruebas sobre Turbo alcanzó 2,64x con coincidencia SHA-256 bit-exacta en decodificación greedy. Para Studio 248K, Wide-Spec usa búsqueda de sufijos/ediciones Tier-0 y spans forzados por gramática Tier-1 con fallback autorregresivo. La decodificación especulativa DFlash2 solo está disponible en las builds Fovea-EN, no en esta compilación multilingüe.

## Capacidades

- Generación de texto conversacional en siete idiomas (inglés, chino, japonés, coreano, francés, alemán y español).
- Seguimiento de instrucciones: 440/541 en el conjunto completo de IFEval y 31/31 en los prompts de restricción de idioma.
- Razonamiento y respuesta conversacional multiturno (pipeline text-generation).
- Capacidad multilingüe reforzada mediante la conservación del vocabulario completo de 248.320 filas.
- Inferencia local en Apple Silicon mediante MLX.
- Soporte de decodificación greedy estándar por defecto; decodificación especulativa DFlash2 no disponible en esta build.
- Soporte de Wide-Spec opcional (--wide-spec) mediante el runtime Nonian 1.0 actualizado.
- No se documentan capacidades de tool calling, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Atención al cliente multilingüe en local: el modelo mantiene la adherencia al idioma solicitado (31/31 en IFEval de restricción de idioma), lo que lo hace adecuado para asistencia en español, francés, alemán, chino, japonés o coreano sin cambiar de idioma a mitad de conversación.
- Generación de contenido en varios idiomas desde un único despliegue: conservar el vocabulario completo de 248.320 filas evita la degradación típica de las recuantizaciones que recortan vocabulario, útil para equipos que publican contenido en siete mercados lingüísticos.
- Procesamiento de documentos y resúmenes en Mac: con 21,8 GiB en régimen estable, cabe en Macs de 48 GB o más, lo que permite ejecutar tareas de resumen y extracción sin depender de la nube.
- Prototipado e investigación en Apple Silicon: la integración nativa con MLX y el runtime Nonian permiten iterar sobre prompts con TTFT acelerado (hasta 30,5x en prompts repetidos), adecuado para desarrollo de aplicaciones conversacionales.
- Evaluación comparativa de cuantizaciones: el repositorio incluye recibos de evaluación (studio_248k_ifeval.json) y forma parte de una colección con builds alternativas (Fovea-EN, Turbo-MLX, DFlash2), lo que facilita comparar calidad frente a velocidad en el mismo hardware.
- Despliegue de chat conversacional con instrucciones estrictas: la mejora en IFEval (440/541 frente a 389/541 del stock 4-bit) y la reducción de respuestas cortadas por límite de longitud (9 frente a 53) lo hacen apto para asistentes que deben respetar formatos y longitudes.
- Tareas de generación de texto en entornos con requisitos de licencia permisiva: Apache-2.0 permite uso comercial sin restricciones adicionales.

## Benchmarks y rendimiento

La model card incluye comparativas internas frente a la versión estándar de Qwen4-35B-A3B en 4 bits (mlx-community/Qwen4-35B-A3B-4bit-text) sobre MLX-LM, medidas en un Apple M5 Max con 128 GB:

| Métrica | Stock Qwen4-35B-A3B 4-bit | Nonian 1.0 Studio |
|---|---|---|
| Adherencia al idioma (31 prompts IFEval) | 24/31 | 31/31 |
| Seguimiento de instrucciones (541 prompts IFEval) | 389/541 | 440/541 |
| Tiempo por respuesta correcta (indicativo) | 51,46 s | 12,8 s (4,01x menos) |
| Respuestas cortadas por límite de longitud | 53 | 9 |
| Memoria pico en Mac | 30,43 GiB RSS | 21,8 GiB estable, 33,3 GiB en carga en frío |

Nota: la propia model card advierte que los tiempos se midieron en días distintos y son indicativos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 21,8 GiB en régimen estable y 33,3 GiB en carga en frío según la model card; se recomienda un Mac con 48 GB o más. Solo se midió en un Mac de 128 GB.
- GPU recomendadas: Apple Silicon (M5 Max medido). No hay datos para GPUs NVIDIA o AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: sí, en Apple Silicon con memoria unificada de 48 GB o superior.
- Opciones de despliegue: runtime MLX-LM y el runtime Nonian 1.0 (servidor con build 3e0bffbf). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 12,8 s por respuesta correcta en la comparativa IFEval (frente a 51,46 s del stock). No se proporcionan cifras de tok/s para esta build multilingüe; las builds Fovea-EN y Turbo-MLX reportan 182-200 tok/s y 228-257 tok/s respectivamente con DFlash2, pero no son aplicables aquí.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nonian 1.0 Studio MLX (este) | 35B MoE (~3B activos) | No disponible | IFEval 440/541; idioma 31/31 | Apache-2.0 | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (~3B activos) | No disponible | Referencia del base | Apache-2.0 (según este repo) | Hugging Face |
| mlx-community/Qwen4-35B-A3B-4bit-text | 35B MoE (~3B activos) | No disponible | IFEval 389/541; idioma 24/31 | Apache-2.0 (según este repo) | Hugging Face, MLX |
| Nonian 1.0 Turbo-MLX | 35B MoE (~3B activos) | No disponible | 228-257 tok/s en coding con DFlash2; vocabulario Fovea-EN de 129.657 filas | Apache-2.0 | Hugging Face, MLX |

La diferencia clave frente a Turbo-MLX y Fovea-EN es el vocabulario: Studio conserva las 248.320 filas para multilingüe, mientras que las builds inglesas lo recortan a 129.657 filas a cambio de velocidad con decodificación especulativa.

## Limitaciones y advertencias

- No es un modelo reentrenado: todas las mejoras provienen de la recuantización y del runtime, no de ajuste de pesos. Los sesgos del base Qwen4-35B-A3B se heredan íntegramente.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad ni de tasas de alucinación en la información disponible.
- Longitud de contexto no especificada en la model card; no se puede asumir un valor concreto.
- Solo se ha medido en un Apple M5 Max de 128 GB; el comportamiento en Macs de 48 GB o en otros chips no está verificado.
- La decodificación especulativa DFlash2 no está disponible en esta build; el rendimiento es menor que en las builds Fovea-EN y Turbo-MLX para cargas en inglés y código.
- Dependencia del runtime Nonian 1.0 para las optimizaciones de TTFT y Wide-Spec; con MLX-LM estándar no se aplican esas mejoras.
- El repositorio tiene 155 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/philipjohnbasile/Nonian-1.0-Studio-MLX
- Colección Nonian 1.0: https://huggingface.co/collections/philipjohnbasile/nonian-10-6b1ea8660a6b14db7ff8f91f
- Hub Nonian 1.0 (runtime y benchmarks): https://huggingface.co/philipjohnbasile/Nonian-1.0
- Build Fovea-EN: https://huggingface.co/philipjohnbasile/Nonian-1.0-oQ4h-8BitTrunk-Fovea-EN
- Build Turbo-MLX: https://huggingface.co/philipjohnbasile/Nonian-1.0-Turbo-MLX
- Modelo draft DFlash2: https://huggingface.co/philipjohnbasile/Nonian-1.0-DFlash2-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia stock 4-bit: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
- Recibo IFEval: https://huggingface.co/philipjohnbasile/Nonian-1.0/blob/main/receipts/studio_248k_ifeval.json
- Wisp Science Lab: https://wisp.science/
