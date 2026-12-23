# Outlier-Ai/Outlier-70B-V3.2

## Resumen

Outlier-70B-V3.2 es un punto de control de investigación publicado por Outlier-Ai, construido como un adaptador sobre el modelo base Qwen/Qwen2.5-32B-Instruct. La ficha lo etiqueta explícitamente como "superseded" y "archival": se conserva por reproducibilidad e interés histórico, no como descarga recomendada para producción. El nombre comercial sugiere 70B, pero la relación declarada con el modelo base es de tipo adaptador, por lo que el tamaño efectivo y la naturaleza exacta del overlay no están documentados en la información disponible.

El modelo se presenta como un Mixture-of-Experts (MoE) con pesos ternarios (1-bit) orientado a inferencia local en Apple Silicon y equipos de sobremesa, dentro de la línea Outlier de modelos para ejecución on-device. El repositorio ocupa 118,9 GB y la model card indica que las cifras internas provienen de experimentos internos y no de las pruebas de release oficiales.

Su relevancia actual es limitada: el propio autor indica que ha sido sustituido por la línea v1.8 (Nano 4B, Lite 9B, Quick 26B, Core 27B y Vision 3.8 27B). Resulta útil únicamente como referencia de una aproximación experimental a MoE ternario sobre Qwen2.5, no como opción de despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con pesos ternarios (1-bit) sobre Qwen2.5-32B-Instruct; overlay/adaptador experimental |
| Parámetros totales | No disponible (el nombre indica 70B, pero no se documenta el recuento real) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Ternaria (1-bit) según las etiquetas del repositorio; no se detallan otras variantes |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de transformers (safetensors presumiblemente, no confirmado); requiere `custom_code` |

## Arquitectura y entrenamiento

La información disponible describe un diseño MoE disperso con pesos ternarios (1-bit), implementado como overlay o adaptador sobre Qwen2.5-32B-Instruct. El repositorio incluye código personalizado (`custom_code`) y una arquitectura propia denominada `outlier_moe`, lo que implica que la carga del modelo requiere confiar en el código del autor. No se documentan el número de expertos, la estrategia de enrutamiento, el número de parámetros activos por token ni el proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO).

La model card advierte que se trata de un artefacto de investigación que puede contener adaptadores, overlays o variantes de cuantización experimentales que no llegaron al producto final, y que las afirmaciones técnicas de revisiones anteriores deben considerarse provisionales. No hay información sobre innovaciones concretas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en 15 idiomas declarados (incluido español).
- Razonamiento y generación de código heredados del modelo base Qwen2.5-32B-Instruct, aunque no se documenta el impacto del overlay ternario en estas capacidades.
- Soporte multilingüe amplio según las etiquetas del repositorio.
- Orientado a inferencia local en Apple Silicon (etiquetas `apple-silicon`, `mac`, `on-device`, `local-llm`).
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Evaluación de técnicas de cuantización ternaria: el modelo sirve como referencia para investigar cómo afecta un overlay MoE 1-bit al rendimiento de un base de 32B en tareas de generación de texto.
- Reproducción de experimentos: útil para replicar resultados históricos de la línea Outlier en entornos de investigación con Apple Silicon.
- Estudio de arquitecturas MoE dispersas: permite analizar el comportamiento de un enrutamiento experimental sobre Qwen2.5 en cargas de trabajo conversacionales.
- Prototipado local en Mac: puede probarse en equipos con Apple Silicon para medir latencia y consumo de memoria de un MoE ternario, aunque no se recomienda para producción.
- Análisis comparativo de licencias y formatos: como ejemplo de modelo Apache 2.0 con código personalizado, útil para estudiar riesgos de dependencia de `custom_code`.
- Docencia sobre cuantización extrema: ilustra las ventajas y limitaciones de los pesos de 1 bit en modelos de gran tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las cifras internas provienen de experimentos internos y no de las pruebas de release oficiales.

## Requisitos de hardware

- El repositorio ocupa 118,9 GB, lo que sugiere requisitos de almacenamiento y memoria muy elevados para su carga completa.
- No se dispone de estimaciones de VRAM por cuantización más allá de la naturaleza ternaria declarada.
- Orientado a Apple Silicon (Mac) según las etiquetas; no se documentan GPU NVIDIA recomendadas.
- No se documentan opciones de despliegue compatibles (vLLM, llama.cpp, Ollama, TGI) ni latencia o throughput estimados.
- La carga requiere `trust_remote_code` debido al código personalizado de la arquitectura `outlier_moe`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Outlier-70B-V3.2 | No disponible (nombre indica 70B) | No disponible | Apache 2.0 | Archivado / superseded |
| Qwen2.5-32B-Instruct (base) | 32B | No disponible en esta ficha | Apache 2.0 | Activo |
| Outlier Core 27B | 27B | No disponible | No disponible | Recomendado por el autor |
| Outlier Quick 26B | 26B | No disponible | No disponible | Recomendado por el autor |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Modelo archivado y sustituido: el propio autor recomienda no usarlo en producción.
- Las afirmaciones técnicas de la model card son provisionales y provienen de experimentos internos.
- Riesgo de alucinación y sesgos no evaluados en la información disponible.
- Requiere ejecutar código personalizado (`custom_code`), con el riesgo de seguridad asociado.
- El nombre "70B" no está respaldado por un recuento de parámetros documentado.
- No se documentan límites de contexto ni evaluación por idioma.
- Aunque la licencia es Apache 2.0, el uso comercial no está recomendado por el estado experimental del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-70B-V3.2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 3.8 27B: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Sitio del autor: https://outlier.host/
- Nota: los resultados de búsqueda web sobre "Outlier" corresponden a outlier.ai y juegos de palabras, no guardan relación con este modelo.
