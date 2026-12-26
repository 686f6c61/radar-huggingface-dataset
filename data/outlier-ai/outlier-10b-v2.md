# Outlier-Ai/Outlier-10B-V2

## Resumen

Outlier-10B-V2 es un checkpoint de investigación publicado por Outlier-Ai bajo licencia Apache 2.0. Se trata de un adaptador (overlay) aplicado sobre el modelo base Qwen/Qwen2.5-7B-Instruct, con una capa de mezcla de expertos dispersa (MoE) y cuantización ternaria de 1 bit según las etiquetas declaradas en el repositorio. El objetivo declarado es la ejecución local en Apple Silicon (Mac), orientada al uso en el dispositivo.

El propio autor marca el repositorio como «superseded» (reemplazado) y «archival»: es un artefacto histórico de una línea anterior de Outlier que ya no se recomienda como descarga, y que no se distribuye en la aplicación Outlier actual. El modelo conserva la licencia original y se mantiene para reproducibilidad.

Su relevancia hoy es limitada: sirve como referencia de investigación sobre overlays MoE ternarios sobre un transformer Qwen2.5, pero no como candidato de producción. Las cifras de benchmarks citadas por el autor proceden de experimentos internos, no de pruebas de release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 sobre el que se aplica un overlay MoE disperso (según etiquetas del repo); base Qwen/Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (el alcance del recuento de parámetros no está verificado; se infiere del nombre del repo pero no se confirma) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria / 1-bit (según etiquetas del repo); no se detallan otros formatos |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Tamano del repo | 15.2 GB |
| Modelo base | Qwen/Qwen2.5-7B-Instruct (relación: adapter) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso. Outlier-10B-V2 añade un overlay de mezcla de expertos dispersa y un esquema de cuantización ternaria de 1 bit, según las etiquetas metadata declaradas por el autor. El prefijo «Outlier-10B» y la relación «adapter» respecto al modelo base indican que se trata de pesos adicionales o modificados sobre el transformer original, no de un entrenamiento desde cero.

No se detalla en la model card el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones concretas como decodificación especulativa o atención lineal. El autor indica explícitamente que los artefactos pueden incluir adaptadores, overlays o variantes de cuantización experimentales que no llegaron al producto final, y que cualquier afirmación técnica de revisiones anteriores debe considerarse provisional.

## Capacidades

- Generación de texto conversacional sobre el modelo base Qwen2.5-7B-Instruct.
- Capacidades heredadas del base en cuanto a razonamiento, código y matemáticas (no verificadas para este checkpoint concreto).
- Multilingüe en 15 idiomas: inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco.
- Diseñado para ejecución local en dispositivos Apple Silicon (etiquetas on-device, apple-silicon, mac).
- Soporte de tool calling / function calling: no documentado para este checkpoint; el modelo base lo soporta, pero no hay confirmación de que el overlay lo preserve.

## Casos de uso

- Reproducibilidad de investigación: conservar el checkpoint para replicar experimentos sobre overlays MoE ternarios y cuantización de 1 bit sobre Qwen2.5.
- Estudio de cuantización ternaria en Apple Silicon: analizar el comportamiento de pesos de 1 bit en hardware consumer Mac para comparar con cuantizaciones de 4 y 8 bits.
- Prototipado local en Mac: probar pipelines de transformers con safetensors sobre un modelo de ~10B etiquetados para on-device antes de migrar a los modelos activos de la línea Outlier.
- Evaluación comparativa de overlays: servir como línea base histórica frente a otros overlays o adaptadores sobre el mismo Qwen2.5-7B-Instruct.
- Docencia y formación: ilustrar el funcionamiento de un adapter sobre un modelo base y de un esquema MoE disperso en materiales técnicos.
- No se recomienda para aplicaciones en producción: el autor lo excluye del producto y lo marca como reemplazado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte que cualquier cifra de experimentos internos es provisional y no procede de tests de release.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repo es de 15.2 GB, dato que no equivale a VRAM de inferencia sin verificar el formato efectivo y el alcance de parámetros.
- GPU recomendadas: Apple Silicon (Mac) según las etiquetas del repo; no se detalla qué chips concretos.
- Cabida en GPU consumer: no verificada; las etiquetas apuntan a ejecución en Mac, no a GPUs discretas.
- Opciones de despliegue: librería transformers con pesos safetensors; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Outlier-10B-V2 | No disponible (etiquetado 10B) | No disponible | Apache 2.0 | Repo activo, marcado como superseded |
| Qwen/Qwen2.5-7B-Instruct | ~7B | 128K (según documentación pública de Qwen2.5, no verificada en esta ficha) | Apache 2.0 (según el modelo base) | Público |
| Outlier Nano 4B | No disponible | No disponible | No disponible | Recomendado por el autor |
| Outlier Lite 9B | No disponible | No disponible | No disponible | Recomendado por el autor |

## Limitaciones y advertencias

- Modelo marcado por el propio autor como «superseded» y «archival»: no es la descarga recomendada ni se incluye en la aplicación Outlier.
- Checkpoint de investigación: puede contener adaptadores o variantes de cuantización experimentales que no llegaron a la fase de producto.
- Los números citados en revisiones previas son provisionales y no verificados.
- Los datos sobre arquitectura MoE y cuantización ternaria provienen exclusivamente de las etiquetas del repositorio, no de una descripción técnica detallada.
- Riesgo de alucinación y sesgos: no disponible información específica para este checkpoint; se heredan los del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el estado «archival» desaconseja su empleo en producción.
- No hay información verificada sobre contexto máximo, soporte de tool calling ni rendimiento en tareas concretas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-10B-V2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelos recomendados por el autor:
  - https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
  - https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Sitio del fabricante: https://outlier.host/
