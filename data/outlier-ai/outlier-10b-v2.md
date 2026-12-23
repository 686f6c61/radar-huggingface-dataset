# Outlier-Ai/Outlier-10B-V2

## Resumen

Outlier-10B-V2 es un checkpoint de investigación publicado por Outlier-Ai, un artefacto de una línea anterior de modelos de la familia Outlier que ya ha sido marcado como superseded y archivado por el propio autor. Está construido sobre Qwen/Qwen2.5-7B-Instruct mediante una relación de tipo adapter, y se distribuye en formato transformers/safetensors con licencia Apache 2.0. La model card lo describe explícitamente como un research checkpoint no incluido en la aplicación Outlier y cuyas cifras provienen de experimentos internos, no de tests de release.

El modelo se etiqueta como mixtura de expertos (MoE) con cuantización ternaria de 1 bit y un esquema de overlay disperso orientado a ejecución local en Apple Silicon y Mac. El nombre comercial indica 10B, pero el recuento de parámetros no está verificado y el propio repositorio advierte de que no debe inferirse el tamaño de los pesos ni la VRAM a partir de esa cifra. El tamaño del repositorio es de 15,2 GB.

Su relevancia actual es fundamentalmente histórica y de reproducibilidad: el autor recomienda descargar las versiones vigentes (Nano 4B, Lite 9B, Quick 26B, Core 27B y Vision 3.8 27B), por lo que este checkpoint debe tratarse como material de archivo y no como opción de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2.5 con adaptador/overlay MoE ternario de 1 bit (según etiquetas del autor) |
| Parámetros totales | No disponible (el nombre indica 10B, pero el recuento no está verificado) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Ternaria / 1-bit (según etiquetas del autor); no se detallan otras variantes |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Modelo base | Qwen/Qwen2.5-7B-Instruct (relación: adapter) |
| Tamaño del repositorio | 15,2 GB |
| Estado | Superseded / archival (checkpoint de investigación) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo parte de Qwen2.5-7B-Instruct y añade un adaptador u overlay de tipo mixtura de expertos con pesos ternarios de 1 bit y estructura dispersa. Las etiquetas del autor mencionan "mixture-of-experts", "moe", "ternary", "1-bit", "overlay" y "sparse", lo que sugiere una estrategia de superposición de expertos de baja precisión sobre el modelo base para reducir huella de memoria en dispositivos locales. No se especifica el número de expertos, la topología de enrutamiento ni si la decodificación es estándar o especulativa.

No hay datos disponibles sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron etapas de RLHF, DPO u otras técnicas de alineación posteriores al modelo base. La model card advierte que las afirmaciones técnicas de revisiones anteriores de la ficha deben considerarse provisionales y que el artefacto puede contener adaptadores, overlays o variantes de cuantización experimentales que no llegaron al producto final.

## Capacidades

- Generación de texto conversacional en 15 idiomas (en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl), heredados del modelo base Qwen2.5-7B-Instruct.
- Razonamiento y matemáticas: capacidades no verificadas en este checkpoint; se asumen las del modelo base, sin datos propios publicados.
- Generación de código: no disponible de forma específica para este checkpoint.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Ejecución local orientada a Apple Silicon y Mac, según las etiquetas del autor.

## Casos de uso

- Reproducibilidad de investigación: el caso de uso principal declarado por el autor es la reproducción de experimentos de la línea Outlier anteriores a la versión 1.8, gracias a que el checkpoint se conserva íntegro con sus adaptadores y overlays originales.
- Estudio de cuantización ternaria y MoE disperso: sirve como referencia para analizar cómo se comporta un overlay de expertos de 1 bit sobre un modelo denso de 7B, comparando perplejidad y calidad de generación frente al base sin cuantizar.
- Experimentación con inferencia en Apple Silicon: las etiquetas "apple-silicon", "mac" y "on-device" indican que el artefacto se diseñó para probar despliegues locales en hardware de Apple, útil para medir latencia y consumo de memoria en ese entorno.
- Evaluación de adaptadores sobre Qwen2.5-7B-Instruct: al declararse como adapter del modelo base, permite estudiar técnicas de superposición de pesos sin reentrenar el modelo completo.
- Docencia y análisis de arquitecturas MoE de baja precisión: el repositorio conserva la configuración y los pesos necesarios para ilustrar el funcionamiento de mezclas de expertos ternarias en un caso real.
- Referencia histórica de la familia Outlier: útil para trazar la evolución de la línea (de este 10B-V2 a Nano 4B, Lite 9B, Quick 26B y Core 27B) en estudios comparativos de familias de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las cifras mencionadas en revisiones anteriores procedían de experimentos internos y no de tests de release, y no incluye tablas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parámetros no está verificado y el autor advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir del nombre "10B".
- GPU recomendadas: no disponibles. Las etiquetas apuntan a Apple Silicon y Mac como entorno objetivo, no a GPU NVIDIA.
- Compatibilidad con GPU de consumo: no confirmada; el enfoque declarado es on-device en Mac.
- Opciones de despliegue: transformers (librería declarada) y text-generation-inference (etiqueta presente). No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.
- Tamaño en disco del repositorio: 15,2 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|
| Outlier-10B-V2 | No verificado (nombre: 10B) | No disponible | Sin benchmarks publicados | Apache 2.0 | Superseded / archival |
| Qwen2.5-7B-Instruct (base) | 7B | No disponible en esta ficha | Benchmark público del modelo base | Apache 2.0 | Vigente |
| Outlier Lite 9B (MLX 4bit) | 9B (según nombre) | No disponible | No disponible | No disponible | Recomendado por el autor |
| Outlier Nano 4B (MLX 4bit) | 4B (según nombre) | No disponible | No disponible | No disponible | Recomendado por el autor |

La comparación directa con el modelo base Qwen2.5-7B-Instruct es la más relevante, ya que Outlier-10B-V2 se declara como adapter sobre él. El autor recomienda migrar a las versiones vigentes de la familia Outlier en lugar de usar este checkpoint.

## Limitaciones y advertencias

- Checkpoint superseded y archivado: el propio autor indica que no es la descarga recomendada y que se conserva solo por reproducibilidad e interés histórico.
- Research checkpoint: no se distribuye en la aplicación Outlier y las cifras técnicas de la ficha son provisionales.
- Recuento de parámetros no verificado: no debe asumirse que el modelo tenga 10B parámetros reales ni derivar de ello requisitos de memoria.
- Sin benchmarks publicados: no hay evidencia verificable de calidad frente al modelo base ni frente a alternativas.
- Riesgo de alucinación: no evaluado en la información disponible; se hereda el comportamiento del modelo base sin datos propios.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado archival y la falta de soporte del autor desaconsejan su uso en producción.
- Posibles componentes experimentales: la model card advierte de adaptadores, overlays o variantes de cuantización que no llegaron al producto final.
- Idiomas: 15 idiomas declarados, sin evaluación por idioma publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-10B-V2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Outlier Nano 4B (MLX 4bit): https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B (MLX 4bit): https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B (MLX 4bit): https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B (MLX 4bit): https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 3.8 27B (MLX 4bit): https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Sitio del producto: https://outlier.host/
- Nota: los resultados de búsqueda web para "Outlier" corresponden a outlier.ai y dominios de juegos de palabras, no relacionados con este modelo.
