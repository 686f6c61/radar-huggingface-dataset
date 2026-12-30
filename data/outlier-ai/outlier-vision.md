# Outlier-Ai/Outlier-Vision

## Resumen

Outlier-Vision es un checkpoint de investigación publicado por Outlier-Ai en formato MLX (safetensors) para ejecución local en Apple Silicon. Según las etiquetas del repositorio, está construido sobre una arquitectura `qwen3_5_moe` cuantizada a 4 bits, con un tamaño de repositorio de 20,4 GB. El autor lo describe explícitamente como un artefacto de una línea de modelos anterior, preservado solo por reproducibilidad e interés histórico.

La model card indica que el repositorio ha sido superado (*superseded*) y que no forma parte de la aplicación Outlier actual: la familia en producción es Nano 4B, Lite 9B, Quick 26B, Core 27B y Vision 3.8 27B. Las cifras citadas en la card proceden de experimentos internos y no de las pruebas de publicación del autor, por lo que deben considerarse provisionales.

Su relevancia hoy es, por tanto, documental: sirve para entender la evolución de la línea Outlier y como referencia de una configuración MoE cuantizada a 4 bits para macOS, no como candidato de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta `qwen3_5_moe`), formato MLX |
| Parametros totales | no disponible (el autor no verifica el recuento de parámetros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (según etiqueta del repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); tamaño del repo: 20,4 GB |

## Arquitectura y entrenamiento

El repositorio declara la arquitectura `qwen3_5_moe`, es decir, un transformer con mezcla de expertos (MoE) adaptado a la librería MLX de Apple para ejecución en chips Apple Silicon bajo macOS. Los pesos se distribuyen en safetensors cuantizados a 4 bits, con un total de 20,4 GB en el repositorio. No se especifican en la información disponible el número de capas, la dimensión del modelo, el número de expertos ni los parámetros activos por token.

Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card advierte que el artefacto puede contener adaptadores experimentales, *overlays* o variantes de cuantización que no llegaron al producto final, y que cualquier afirmación técnica de revisiones anteriores de la card es provisional. No se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en formato causal, según la arquitectura MoE declarada.
- Ejecución local en Apple Silicon mediante la librería MLX.
- Cuantización 4-bit orientada a reducir la huella de memoria en equipos macOS.
- Capacidades de visión: no disponibles en la información proporcionada, pese al nombre del repositorio.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas (idiomas no disponibles).
- Modo de pensamiento, audio u otras capacidades especiales: no documentadas.

## Casos de uso

- Evaluación histórica de la línea Outlier: descargar y ejecutar el checkpoint con MLX para reproducir experimentos previos y comparar la arquitectura MoE frente a los modelos actuales (Nano 4B, Lite 9B, Quick 26B, Core 27B).
- Investigación sobre cuantización 4-bit en MoE: analizar el impacto de la cuantización en la calidad de un modelo MoE de 20,4 GB ejecutado en memoria unificada de Apple Silicon.
- Experimentación en macOS: probar el flujo de carga de safetensors MLX en un Mac con memoria unificada suficiente para entender el formato y el consumo real del checkpoint.
- Referencia para arquitectos de modelos locales: usar la estructura del repositorio y sus etiquetas como plantilla para reproducir pipelines de conversión y cuantización MLX.
- Auditabilidad de publicaciones anteriores: conservar el checkpoint para verificar afirmaciones de revisiones previas de la card, dado su carácter de artefacto archivado.
- Docencia y análisis de modelos: ilustrar la diferencia entre checkpoints de investigación y versiones de producción en un entorno controlado.
- No se recomienda para atención al cliente, generación de código en producción, agentes ni pipelines de CI/CD: el autor indica explícitamente que no es la descarga recomendada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que las cifras procedentes de experimentos internos no forman parte de las pruebas de publicación del autor y no las reproduce.

## Requisitos de hardware

- VRAM equivalente: el repositorio ocupa 20,4 GB en safetensors 4-bit; en MLX la memoria se comparte con la memoria unificada del chip, por lo que se necesita un Mac con memoria unificada holgada por encima de ese tamaño para la carga de pesos más el estado de inferencia.
- GPU recomendadas: exclusivamente Apple Silicon con soporte MLX; no hay versión documentada para CUDA (A100, H100, RTX 4090).
- Cabe en consumer GPU: no aplica para GPU NVIDIA; en Mac consumer depende de la memoria unificada del modelo (1a configuración de chip y RAM no documentada).
- Opciones de despliegue: librería MLX (macOS); no se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-Vision (este repo) | no disponible (MoE, 20,4 GB en 4-bit) | no disponible | Apache 2.0 | Archivado, superado | Hugging Face |
| Outlier Nano 4B | no disponible | no disponible | no disponible (repo vinculado, no verificado) | Activo, gratuito | Hugging Face |
| Outlier Lite 9B | no disponible | no disponible | no disponible (repo vinculado, no verificado) | Activo, gratuito | Hugging Face |
| Outlier Quick 26B | no disponible | no disponible | no disponible (repo vinculado, no verificado) | Activo, Pro | Hugging Face |
| Outlier Core 27B | no disponible | no disponible | no disponible (repo vinculado, no verificado) | Activo, Pro | Hugging Face |
| Outlier Vision 3.8 27B | no disponible | no disponible | no disponible | Activo, Pro | Hugging Face (mlx-community) |

Los modelos activos se mencionan como sustitutos en la model card; sus datos internos no están verificados en la información disponible.

## Limitaciones y advertencias

- Repositorio superado y archivado: el propio autor indica que no es la descarga recomendada ni forma parte de la aplicación Outlier actual.
- Cifras provisionales: las métricas internas citadas no proceden de las pruebas de publicación y no se detallan.
- Posibles componentes experimentales: adaptadores, *overlays* o cuantizaciones no graduadas pueden afectar al comportamiento del modelo.
- Riesgo de alucinación: no evaluado; sin benchmarks ni evaluación de seguridad documentada.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles, lo que impide garantizar cobertura multilingüe.
- Licencia Apache 2.0 conservada en el frontmatter; sin restricciones comerciales documentadas adicionales, si bien el uso en producción no está recomendado en la propia card.
- Restricción de plataforma: formato MLX pensado para Apple Silicon; no hay conversión GGUF o CUDA documentada.
- Escaso historial comunitario: 64 descargas y 0 likes en el momento de la consulta.
- La información de búsqueda web devuelta corresponde a entidades distintas (red de expertos, juego de palabras y plataforma educativa) y no es atribuible a Outlier-Ai; no se ha usado como fuente de especificaciones.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Vision
- Sustitutos activos mencionados en la card:
  - https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
  - https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Sitio del autor: https://outlier.host/
