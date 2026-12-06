# Outlier-Ai/Outlier-Vision

## Resumen

Outlier-Vision es un checkpoint de investigación publicado por Outlier-Ai bajo licencia Apache 2.0. Se distribuye en formato MLX (safetensors) y está pensado para ejecutarse en Apple Silicon (macOS). El repositorio contiene 35.107.181.936 parámetros totales y ocupa 20,4 GB, lo que sugiere una cuantización de 4 bits. La etiqueta de arquitectura del repositorio es `qwen3_5_moe`, lo que indica una arquitectura Mixture of Experts derivada de la familia Qwen3.5, aunque no se especifican los parámetros activos.

La model card es explícita: se trata de un artefacto de investigación de una línea anterior de Outlier, preservado por reproducibilidad y referencia histórica, y ya no es la descarga recomendada. El propio autor lo marca como "superseded" y redirige a su línea actual (Nano 4B, Lite 9B, Quick 26B, Core 27B y Vision 35B-A3B). No se ha publicado información sobre el dataset de entrenamiento, el número de tokens, el proceso de alineación ni los idiomas soportados.

Por tanto, esta ficha documenta lo que se puede verificar del repositorio y advierte de que cualquier dato de rendimiento o capacidad no está respaldado por la información disponible. Es relevante ahora únicamente como referencia histórica o para experimentación en Mac, no como base para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (etiqueta `qwen3_5_moe`); detalles no disponibles |
| Parametros totales | 35.107.181.936 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (según etiqueta del repo y tamano de 20,4 GB); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La única información verificable es la etiqueta `qwen3_5_moe`, que apunta a una arquitectura transformer con capas Mixture of Experts heredada de la familia Qwen3.5. El número de parámetros totales (35,1 mil millones) y el tamano del repositorio (20,4 GB) son coherentes con una cuantización de 4 bits para ejecución en Apple Silicon mediante MLX. No se dispone de datos sobre el número de expertos, el número de parámetros activos por token, la longitud de contexto nativa ni la composición del dataset de entrenamiento.

La model card indica que el artefacto puede contener adaptadores experimentales, overlays o variantes de cuantización que no llegaron al producto final, y que cualquier afirmación técnica de revisiones anteriores de la tarjeta debe considerarse provisional. No hay información sobre RLHF, DPO, decodificación especulativa ni otras innovaciones de inferencia.

## Capacidades

- Generación de texto y razonamiento: capacidad esperable por su linaje Qwen3.5, pero no verificada en la información disponible.
- Procesamiento multimodal: el nombre "Vision" sugiere entrada de imagen, aunque la model card no documenta el encoder visual ni las resoluciones soportadas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.
- Ejecución local en Apple Silicon mediante MLX: confirmado por las etiquetas y la librería del repositorio.

## Casos de uso

- Experimentación con MLX en Mac: el modelo se puede cargar con la librería `mlx` en un equipo Apple Silicon para probar la arquitectura MoE cuantizada a 4 bits, gracias a su formato nativo y a su tamano de 20,4 GB.
- Reproducibilidad de investigación: útil para replicar experimentos de la línea anterior de Outlier, ya que el autor preserva el checkpoint explícitamente con ese fin.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de la cuantización 4 bits en un MoE de 35B sobre hardware Apple.
- Pruebas de pipelines multimodales en local: si el checkpoint incluye el encoder visual, permite validar flujos de imagen-texto sin depender de la nube, aunque la capacidad no está documentada.
- Docencia y formación: adecuado para demostrar el despliegue de modelos MoE en macOS con MLX en entornos controlados.
- Archivado histórico: conserva un artefacto que ya no se distribuye en la app de Outlier y que puede ser citado en publicaciones sobre la evolución de la línea de modelos.

No se recomienda su uso en producción, atención al cliente, generación de código crítica ni tareas que requieran garantías de calidad, al no existir benchmarks ni documentación de alineación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los números de experimentos internos no corresponden a las pruebas de release y no los incluye.

## Requisitos de hardware

- VRAM/unified memory estimada: al menos 20,4 GB solo para los pesos en 4 bits; con overhead de ejecución conviene disponer de 24 GB o más de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (familias M2 Pro/Max, M3 Pro/Max, M4 Pro/Max); no está pensado para CUDA.
- Cabe en GPU de consumo: sí, en Mac con 24 GB o más de memoria unificada; no se documenta soporte para GPUs NVIDIA de consumo.
- Opciones de despliegue: librería `mlx` (MLX); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Outlier-Vision (este repo) | 35,1B totales | no disponible | Apache 2.0 | Hugging Face, formato MLX 4 bits |
| Outlier Vision 35B-A3B | 35B (A3B) | no disponible | no disponible | Hugging Face, sucesor recomendado por el autor |
| Outlier Core 27B | 27B | no disponible | no disponible | Hugging Face, tier por defecto actual |
| Qwen3-Coder-30B-A3B | 30B (A3B) | no disponible | no disponible | Hugging Face, variante MLX 4 bits en el mismo perfil |

La comparación se limita a parametros y disponibilidad porque no hay benchmarks publicados para este checkpoint.

## Limitaciones y advertencias

- Checkpoint obsoleto: el autor lo marca como "superseded" y recomienda la línea actual; no debe usarse como descarga por defecto.
- Sin benchmarks: no hay resultados verificados de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales.
- Sin documentación de alineación: no se especifica RLHF, DPO ni filtros de seguridad, por lo que el riesgo de alucinación y de respuestas inadecuadas no está acotado.
- Idiomas no documentados: no se puede garantizar calidad en castellano ni en otros idiomas.
- Contexto desconocido: no se puede planificar su uso en tareas de contexto largo.
- Sesgos: no documentados; al no conocerse el dataset, no es posible evaluar sesgos de género, etnia o dominio.
- Licencia Apache 2.0: permite uso comercial, pero el autor desaconseja su uso en producción y no ofrece garantías.
- Restricción de plataforma: el formato MLX limita su despliegue a Apple Silicon; no es portable a CUDA sin conversión.
- Artefacto experimental: puede contener adaptadores u overlays no graduados, según advierte la propia model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Vision
- Sucesor multimodal recomendado: https://huggingface.co/Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit
- Tier por defecto actual: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Tier de entrada: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Tier Lite: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Tier Quick: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Modelo de razonamiento popular en el mismo perfil: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Modelo de código popular en el mismo perfil: https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Sitio del autor: https://outlier.host/
