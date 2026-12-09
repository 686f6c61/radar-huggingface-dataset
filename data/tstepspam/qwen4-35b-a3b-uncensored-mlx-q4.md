# tstepspam/Qwen4-35B-A3B-Uncensored-MLX-Q4

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-Q4 es una conversión a formato MLX en cuantización de 4 bits del modelo kitaniai/Qwen4-35B-A3B-Uncensored, un finetune de la familia Qwen4 con arquitectura Mixture of Experts (MoE) y supuestamente desafinado mediante técnicas de abliteration para eliminar los mecanismos de rechazo. El modelo está pensado para ejecutarse en hardware Apple Silicon mediante el framework MLX, lo que lo convierte en una opción orientada al ecosistema de Macs con chip M-series en lugar de GPUs NVIDIA.

El nombre indica 35B de parámetros totales con 3B activos por token, aunque el recuento real de safetensors reporta 55.518.000.128 parámetros totales, lo que sugiere una discrepancia entre el nombre comercial y los pesos efectivos. El repositorio ocupa 31,3 GB y emplea cuantización de 4 bits sobre safetensors. La licencia declarada es Apache 2.0.

La relevancia de este modelo es limitada y muy específica: se publicó el 9 de diciembre de 2026, no tiene descargas ni likes, y no incluye model card detallada ni datos de entrenamiento. Es un artefacto derivado de un modelo base a su vez derivado, sin benchmarks publicados ni documentación técnica sustancial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (qwen4_moe), según tags del repo |
| Parametros totales | 55.518.000.128 (según safetensors); el nombre indica 35B |
| Parametros activos | 3B (según el nombre del modelo, no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX Q4); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (library_name: mlx) |

## Arquitectura y entrenamiento

El tag qwen4_moe indica una arquitectura Mixture of Experts, coherente con el sufijo A3B del nombre (3B activos). No obstante, la información disponible no detalla número de expertos, mecanismo de routing, dimensión de las capas ni topología exacta. El recuento real de parámetros (55,5B) contradice el "35B" del nombre, por lo que o bien el nombre comercial es inexacto o bien incluye parámetros no activos de forma distinta a la habitual.

No hay información sobre el número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas. El modelo base (kitaniai/Qwen4-35B-A3B-Uncensored) es a su vez un finetune con técnicas de abliteration, pero no se documentan los detalles del proceso. Esta conversión concreta se limita a cuantizar los pesos a 4 bits en formato MLX.

## Capacidades

- Generación de texto autoregresiva (pipeline_tag: text-generation).
- Razonamiento y generación de código presumiblemente heredados de la familia Qwen4, aunque no verificados en este repo.
- Comportamiento "uncensored/abliterated": el autor declara que se han eliminado los rechazos, lo que implica menor alineación de seguridad.
- Soporte de tool calling, agentes o modo thinking: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Investigación sobre alineación y abliteration: comparar el comportamiento del modelo base frente a la versión desafinada para estudiar cómo varían las respuestas ante prompts sensibles.
- Inferencia local en Apple Silicon: ejecutar el modelo en Macs con chip M-series usando MLX, aprovechando la cuantización 4-bit para reducir el uso de memoria.
- Generación de texto creativo sin restricciones de contenido: escenarios donde el filtrado de seguridad del modelo base resulta limitante (con las salvedades legales y éticas correspondientes).
- Experimentación con arquitecturas MoE en MLX: estudiar el rendimiento de un MoE cuantizado en el ecosistema MLX frente a alternativas en llama.cpp o vLLM.
- Prototipado de pipelines de texto en local: pruebas de concepto de generación de texto en entornos sin GPU NVIDIA.
- Evaluación comparativa de cuantizaciones: medir la degradación de calidad de Q4 MLX frente a los pesos originales en tareas de generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 31,3 GB, por lo que se necesita al menos ~32 GB de memoria unificada en Apple Silicon para cargar los pesos; en la práctica, más para el contexto y el overhead de MLX.
- GPU recomendadas: exclusivamente Apple Silicon (M1/M2/M3/M4 con 32 GB o más de memoria unificada). No está pensado para GPUs NVIDIA.
- ¿Cabe en consumer GPU? No en el sentido tradicional; requiere Macs de gama alta con memoria unificada amplia.
- Opciones de despliegue: MLX (librería nativa). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| tstepspam/Qwen4-35B-A3B-Uncensored-MLX-Q4 | 55,5B (3B activos según nombre) | no disponible | Apache 2.0 | MLX Q4 | Conversión MLX de un finetune abliterated |
| kitaniai/Qwen4-35B-A3B-Uncensored (base) | 35B (3B activos) | no disponible | no disponible | safetensors | Modelo base del que deriva esta conversión |
| Familia Qwen4 oficial | no disponible | no disponible | no disponible | safetensors/GGUF | Modelos originales alineados |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo "uncensored/abliterated": la eliminación de rechazos implica que puede generar contenido dañino, ilegal o sesgado sin filtros; requiere supervisión y salvaguardas externas en producción.
- Sin model card técnica: no hay información sobre datos de entrenamiento, sesgos conocidos ni evaluación de calidad.
- Discrepancia de parámetros: el nombre indica 35B pero los safetensors reportan 55,5B; conviene verificar antes de confiar en las cifras.
- Riesgo elevado de alucinación: no hay benchmarks ni evaluación de fidelidad.
- Idiomas no declarados: no se garantiza un rendimiento multilingüe adecuado.
- Licencia Apache 2.0 declarada, pero al derivar de un modelo base sin documentación de licencia clara, conviene verificar la cadena de licencias antes de uso comercial.
- Cero descargas y cero likes: sin validación por parte de la comunidad; modelo recién publicado y sin probar.
- Restringido al ecosistema MLX: no utilizable directamente en GPUs NVIDIA ni en la mayoría de stacks de producción habituales.

## Enlaces

- Hugging Face: https://huggingface.co/tstepspam/Qwen4-35B-A3B-Uncensored-MLX-Q4
- Modelo base: https://huggingface.co/kitaniai/Qwen4-35B-A3B-Uncensored
