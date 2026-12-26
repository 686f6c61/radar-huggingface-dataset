# Outlier-Ai/Outlier-10B-V3.2

## Resumen
Outlier-10B-V3.2 es un checkpoint de investigación de la organización Outlier-Ai, construido como un adaptador (overlay) sobre el modelo base Qwen/Qwen2.5-7B-Instruct. Se presenta como un modelo de mezcla de expertos (MoE) con cuantización ternaria (1-bit) orientado a ejecución local en dispositivos Apple Silicon y Mac, con soporte declarado para 15 idiomas y una ventana de contexto heredada de la familia Qwen2.5.

El repositorio está etiquetado explícitamente como "superseded" y "archival": la propia model card indica que es un artefacto de investigación de una línea anterior de Outlier, que no se distribuye en la aplicación Outlier y que no se recomienda como descarga de producción. Las cifras que aparezcan en revisiones previas de la tarjeta deben considerarse provisionales, según el propio autor.

Su relevancia ahora es, por tanto, fundamentalmente histórica y de reproducibilidad: documenta una aproximación experimental a la compresión de un modelo denso de 7B en un esquema MoE ternario dentro del ecosistema Outlier, y resulta útil para quien quiera analizar ese linaje técnico antes de la línea v1.8 (Nano 4B, Lite 9B, Quick 26B, Core 27B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (Mixture-of-Experts con overlay ternario, según tags del repo) |
| Parametros totales | No disponible (el nombre comercial "10B" no equivale necesariamente al número de parámetros; el recuento del repo figura como no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la información proporcionada (modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | Ternaria (1-bit) según las etiquetas del repositorio |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (library: transformers) |

Nota adicional: el tamaño del repositorio es de 60,9 GB, dato que no debe interpretarse como tamaño inferido de los pesos tras cuantización.

## Arquitectura y entrenamiento
El modelo se define como un adaptador sobre Qwen/Qwen2.5-7B-Instruct (`base_model_relation: adapter`), de modo que la base arquitectónica corresponde a la familia Qwen2, un transformer decoder-only. Las etiquetas del repositorio indican un diseño Mixture-of-Experts disperso ("outlier-moe", "sparse") combinado con cuantización ternaria de 1 bit ("ternary", "1-bit") y una capa de superposición ("overlay") aplicada sobre el modelo base.

No se proporciona información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF, DPO o cualquier otra. Tampoco se documentan innovaciones concretas de decodificación o mecanismos de atención especiales. La model card advierte que el checkpoint fue un artefacto de investigación/preview y que puede contener adaptadores, overlays o variantes de cuantización experimentales que no llegaron a la línea de producto.

## Capacidades
- Generación de texto conversacional, según el tag `conversational` y la base Qwen2.5-7B-Instruct.
- Soporte multilingüe declarado para 15 idiomas: inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco.
- Orientación a ejecución local y en dispositivo (tags `local-llm`, `on-device`, `apple-silicon`, `mac`).
- Compresión agresiva mediante cuantización ternaria y esquema MoE disperso, según los metadatos.
- Capacidades de tool calling, function calling, agentes, visión o audio: no disponible en la información proporcionada.
- No se documenta un modo de razonamiento explícito ni etiquetas think.

## Casos de uso
- Evaluación de esquemas de cuantización ternaria: el modelo sirve como referencia para investigadores que estudian el impacto de la cuantización 1-bit y de overlays MoE sobre un base 7B, comparando calidad frente al Qwen2.5-7B-Instruct original.
- Reproducibilidad de investigación: al estar preservado como artefacto archival, permite reproducir los experimentos internos que originaron la línea Outlier previa a la v1.8; es adecuado para cuadernos de laboratorio y comparativas de ablación.
- Pruebas de pipeline de transformers con `custom_code`: los tags indican código personalizado, por lo que este checkpoint sirve para validar integraciones de carga de adaptadores y overlays en entornos de CI antes de llevarlas a los modelos en producción de la línea Outlier.
- Experimentación en Apple Silicon y Mac: dada la orientación a `apple-silicon` y a cuantización agresiva, encaja en pruebas de despliegue local de bajo consumo para prototipos de chat multilingüe en 15 idiomas.
- Generación de texto multilingüe en fase de prototipo: útil para validar prompts y flujos conversacionales en idiomas como español, portugués, japonés o árabe antes de migrar al modelo en producción recomendado (Nano 4B, Lite 9B, Quick 26B o Core 27B).
- Benchmarking interno de puntos de referencia: sirve como línea base histórica frente a los checkpoints posteriores de Outlier, midiendo deriva de calidad entre versiones en tareas de generación de texto y conversación.
- Docencia y divulgación: al ser una pieza documentada de una línea de modelos MoE ternarios, es adecuado para explicar conceptos de mezcla de expertos, overlays y cuantización extrema en materiales formativos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

La model card indica explícitamente que las cifras de revisiones anteriores provenían de experimentos internos y no de las pruebas de lanzamiento, y que deben tratarse como provisionales. No se han reproducido números concretos (MMLU, HumanEval, GSM8K u otros) en la información proporcionada.

## Requisitos de hardware
- VRAM estimada: no disponible en la información proporcionada; el tamaño del repositorio (60,9 GB) no debe usarse para inferir el tamaño de los pesos tras cuantización.
- GPU recomendadas: no especificadas por el autor; las etiquetas apuntan a Apple Silicon y Mac como entorno objetivo.
- Compatibilidad con GPU de consumo: el autor declara orientación a local-llm y on-device, pero no detalla modelos concretos de GPU consumer compatibles.
- Opciones de despliegue: `transformers` con `custom_code` (según librería y tags); el repositorio incluye el tag `text-generation-inference` y `endpoints_compatible`, lo que sugiere compatibilidad con TGI. No hay confirmación documentada de soporte en vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.
- Nota: al ser un modelo "superseded", los modelos recomendados por el autor para despliegue real son Outlier Nano 4B, Lite 9B, Quick 26B y Core 27B, en formatos MLX 4-bit.

## Comparativa con modelos similares

| Modelo | Base / parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Outlier-10B-V3.2 | Adaptador MoE ternario sobre Qwen2.5-7B-Instruct; totales no disponibles | No disponible | Apache 2.0 | Archival / superseded |
| Qwen2.5-7B-Instruct | Denso, 7B | No disponible en la información proporcionada | Apache 2.0 | Activo como base de referencia |
| Outlier Lite 9B (MLX 4bit) | No disponible | No disponible | Apache 2.0 (según repo enlazado; no verificado) | Recomendado por el autor (free) |
| Outlier Nano 4B (MLX 4bit) | No disponible | No disponible | Apache 2.0 (según repo enlazado; no verificado) | Recomendado por el autor (free) |
| Outlier Quick 26B (MLX 4bit) | No disponible | No disponible | Apache 2.0 (según repo enlazado; no verificado) | Recomendado por el autor (Pro, Mac) |

No se dispone de datos de rendimiento comparado publicados para realizar una comparación cuantitativa.

## Limitaciones y advertencias
- Checkpoint de investigación y archivado: la model card lo etiqueta como "superseded" y "archival", y señala que no se recomienda para producción.
- Las cifras técnicas de revisiones anteriores de la tarjeta son provisionales y no corresponden a las pruebas de lanzamiento según el propio autor.
- Puede contener adaptadores, overlays o variantes de cuantización experimentales que nunca llegaron al producto.
- Requiere `custom_code` (etiqueta del repo), lo que implica carga con confianza en código personalizado y riesgo asociado en producción.
- El nombre comercial "10B" no está respaldado por un recuento verificado de parámetros; no debe usarse para dimensionar hardware.
- Riesgos de sesgo, alucinación o limitaciones idiomáticas específicos: no disponibles documentados.
- Licencia Apache 2.0 permite uso comercial, pero al ser un derivado de Qwen2.5-7B-Instruct conviene verificar las obligaciones de atribución y los términos del modelo base.
- Algunos enlaces de la model card apuntan a recursos comerciales de Outlier (outlier.host y la app de escritorio) y a anuncios de precio; no son documentación técnica.
- Los resultados de búsqueda web muestran terceros homónimos ("Outlier" como red de expertos y como juego de palabras); no están relacionados con este modelo.

## Enlaces
- Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-10B-V3.2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Outlier Nano 4B (MLX 4bit): https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B (MLX 4bit): https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B (MLX 4bit): https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B (MLX 4bit): https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Qwen3.8-27B-4bit (mlx-community, citado en la model card): https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Sitio del autor (comercial): https://outlier.host/
- Modelo: https://huggingface.co/Outlier-Ai/Outlier-10B-V3.2
