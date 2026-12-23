# Outlier-Ai/Outlier-70B-V3.3

## Resumen

Outlier-70B-V3.3 es un checkpoint de investigación publicado por Outlier-Ai bajo el identificador `Outlier-Ai/Outlier-70B-V3.3`. Se presenta como un modelo de mezcla de expertos (MoE) con pesos ternarios y cuantización agresiva, construido como adaptador sobre `Qwen/Qwen2.5-32B-Instruct` y orientado a inferencia local en Apple Silicon y dispositivos edge. La ficha declara 70.000 millones de parámetros nominales en el nombre, aunque el modelo base real es Qwen2.5-32B-Instruct, lo que sugiere que el conteo de 70B corresponde a la suma de expertos/overlays y no a parámetros densos activos.

El propio autor lo etiqueta como un artefacto de investigación obsoleto ("superseded") que no forma parte de la aplicación Outlier que distribuyen actualmente, y remite a su línea vigente (Nano 4B, Lite 9B, Quick 26B, Core 27B). La información técnica disponible en la model card es mínima: no se publican detalles de arquitectura, datos de entrenamiento, ventana de contexto ni resultados de benchmarks verificables, y las cifras mencionadas se describen explícitamente como "experimentos internos, no pruebas de release".

Es relevante ahora únicamente como referencia histórica y para reproducibilidad de una línea experimental de modelos ternarios/MoE orientados a eficiencia energética y ejecución on-device. Para cualquier caso de producción, el propio autor recomienda usar los modelos vigentes en lugar de este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con pesos ternarios y cuantización; construido como adaptador sobre Qwen2.5-32B-Instruct |
| Parametros totales | 70B nominales segun el nombre del modelo (no confirmado en la model card; el modelo base es de 32B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria (tags: ternary, quantized); no se detallan esquemas concretos (GPTQ, AWQ, etc.) |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl (15 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (repo con 0.0 GB reportados; probablemente pesos gestionados fuera del repo o LFS no materializado) |

## Arquitectura y entrenamiento

La model card solo indica que se trata de un modelo de mezcla de expertos con cuantización ternaria, etiquetado como "sparse", "overlay" y "research", y que se construye como adaptador sobre `Qwen/Qwen2.5-32B-Instruct`. Los tags mencionan explícitamente `outlier_moe`, `ternary`, `quantized`, `sparse` y `overlay`, lo que apunta a una arquitectura Qwen2.5 con capas o expertos adicionales superpuestos y pesos de baja precisión (ternarios, es decir, valores en {-1, 0, +1} con factores de escala). No se especifican el número de expertos, la estrategia de enrutamiento, el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

El autor advierte explícitamente que el checkpoint puede contener "adaptadores, overlays o variantes de cuantización experimentales que no llegaron al producto final", y que cualquier afirmación técnica de revisiones anteriores de la tarjeta debe considerarse provisional. No hay información sobre innovaciones como decodificación especulativa, atención lineal o mecanismos de thinking.

## Capacidades

- Generación de texto en 15 idiomas (incluido español).
- Razonamiento de sentido común y problemas matemáticos de tipo word problem, según los ejemplos del widget (problema de las máquinas y los widgets, acertijo lógico de mascotas, problema de trenes).
- Razonamiento paso a paso ("show reasoning step by step" en los ejemplos).
- Ejecución local en Apple Silicon y dispositivos edge (tags `apple-silicon`, `mac`, `on-device`, `edge-ai`).
- Eficiencia energética como objetivo declarado (`energy-efficient`).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión, audio o modo thinking: no disponibles.

## Casos de uso

- Evaluación de investigación sobre cuantización ternaria: el checkpoint sirve para reproducir experimentos de pesos ternarios y overlays MoE sobre Qwen2.5-32B, comparando calidad frente al modelo base en tareas de razonamiento elemental.
- Inferencia local en Mac con Apple Silicon: los tags indican compatibilidad con MLX/Mac, por lo que puede usarse para probar despliegues on-device en equipos con memoria unificada, siempre asumiendo que es un artefacto experimental.
- Pruebas de eficiencia energética: al ser un modelo ternario y disperso, es adecuado para medir consumo y latencia en dispositivos edge frente a alternativas densas de tamaño similar.
- Validación de pipelines de transformers con `custom_code`: el tag `custom_code` implica que la carga requiere `trust_remote_code=True`, por lo que es útil para probar integraciones de código personalizado en entornos de investigación.
- Generación de texto multilingüe experimental: cubre 15 idiomas, incluido español, para pruebas de calidad lingüística en un modelo de bajo coste computacional.
- Referencia histórica y auditoría de linaje: útil para estudiar la evolución de la familia Outlier antes de la línea v1.8 (Nano, Lite, Quick, Core).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el tag `mmlu-verified`, pero no incluye cifras, y advierte que los números de experimentos internos no son pruebas de release. No se inventan valores.

## Requisitos de hardware

- VRAM estimada: no disponible. Al ser un modelo ternario sobre una base de 32B, es razonable esperar requisitos muy inferiores a un 70B denso, pero no hay cifras oficiales.
- GPU recomendadas: no disponible. Los tags apuntan a Apple Silicon (Mac) y edge, no a GPUs de datacenter.
- Cabe en consumer GPU: no confirmado; el enfoque declarado es on-device en Mac y dispositivos edge.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (tag `custom_code`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-70B-V3.3 | 70B nominales (base 32B) | no disponible | sin benchmarks publicados | Apache-2.0 | repo de investigación, 76 descargas |
| Qwen2.5-32B-Instruct | 32B densos | 128K (según documentación de Qwen) | benchmarks públicos de Qwen | Apache-2.0 | ampliamente disponible |
| Outlier Core 27B (MLX 4bit) | 27B | no disponible | no disponible en esta ficha | no disponible | modelo vigente del autor |
| Outlier Quick 26B (MLX 4bit) | 26B | no disponible | no disponible en esta ficha | no disponible | modelo vigente del autor |

La comparación directa más justa es con su propio modelo base, Qwen2.5-32B-Instruct, del que hereda arquitectura y licencia. Frente a los modelos vigentes del mismo autor, este checkpoint está marcado como obsoleto.

## Limitaciones y advertencias

- Artefacto de investigación obsoleto: el autor indica explícitamente que no es la descarga recomendada y que no se distribuye en la app Outlier.
- Sin benchmarks verificados: las cifras de la tarjeta son de experimentos internos y no de pruebas de release.
- Riesgo de alucinación: no cuantificado; al ser un modelo experimental con cuantización ternaria, la degradación de calidad frente al base es plausible pero no medida.
- Sesgos conocidos: no documentados.
- Contexto e idiomas: la ventana de contexto no está especificada; los 15 idiomas declarados no tienen evaluación publicada.
- Licencia Apache-2.0: permite uso comercial, pero el estado experimental y la falta de soporte desaconsejan producción.
- Carga con código personalizado: el tag `custom_code` implica ejecutar código del repositorio con `trust_remote_code=True`, con el riesgo de seguridad asociado.
- Tamaño de repo reportado de 0.0 GB: los pesos pueden no estar materializados en el repo, lo que dificulta la reproducción directa.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-70B-V3.3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 3.8 27B: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Sitio del autor: https://outlier.host/
- Nota: los resultados de búsqueda web sobre "Outlier" (outlier.ai, app.outlier.ai, playoutlier.com) corresponden a entidades distintas y no están relacionados con este modelo.
