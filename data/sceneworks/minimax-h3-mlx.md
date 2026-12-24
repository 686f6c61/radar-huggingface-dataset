# SceneWorks/minimax-h3-mlx

## Resumen

SceneWorks/minimax-h3-mlx es una conversión a MLX de los pesos del modelo de generación de vídeo MiniMax-H3 de MiniMaxAI, pensada para ejecutarse en hardware de Apple. El repositorio redistribuye el transformer de difusión en tres niveles de cuantización (q4, q8 y bf16), junto con pesos del codificador de texto Qwen3-VL-32B-Instruct empaquetados y modificados por SceneWorks en los niveles q4 y q8. Los autoencoders de vídeo y audio se obtienen de forma independiente del proyecto original.

El modelo resuelve la necesidad de llevar un generador de vídeo de gran tamaño a equipos con silicio de Apple mediante el framework MLX, lo que permite inferencia local sin depender de GPUs NVIDIA. Es relevante porque la conversión de pesos de un modelo base de decenas de miles de millones de parámetros a cuantizaciones de 4 y 8 bits reduce de forma drástica los requisitos de memoria, aunque el repositorio sigue ocupando 293,7 GB en total.

El proyecto está publicado en Hugging Face el 12 de agosto de 2026 y actualizado el 19 de diciembre de 2026, sin descargas ni valoraciones registradas en el momento de la consulta. La licencia aplicable es la MiniMax H3 Community License Agreement, con restricciones territoriales y de uso, mientras que el codificador de texto Qwen queda bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (componente `transformer` y `transformer_ref`) con codificador de texto Qwen3-VL-32B-Instruct; autoencoders de vídeo y audio |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4, q8 y bf16 (directorios `transformer` y `transformer_ref`); pesos del codificador de texto empaquetados en q4 y q8 |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (componente de difusión); Apache License 2.0 para el codificador de texto Qwen |
| Formato de pesos | safetensors (repositorio etiquetado como diffusers y mlx) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un modelo de generación de vídeo basado en difusión: un transformer de difusión principal (`transformer`), una variante de referencia (`transformer_ref`), un codificador de texto Qwen3-VL-32B-Instruct, y autoencoders independientes para vídeo y audio. SceneWorks ha convertido los pesos del transformer a formato MLX en tres niveles de precisión (q4, q8 y bf16), y ha empaquetado y modificado los pesos del codificador de texto para los niveles q4 y q8. Algunos archivos originales del proyecto upstream se reproducen sin cambios.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia conversión a MLX y la disponibilidad de cuantizaciones de 4 y 8 bits.

## Capacidades

- Generación de vídeo a partir de texto u otras condiciones de entrada, mediante el pipeline de difusión de MiniMax-H3.
- Generación de audio asociada, dado que el repositorio incluye un autoencoder de audio independiente.
- Codificación y comprensión multimodal del texto de entrada a través del codificador Qwen3-VL-32B-Instruct.
- Ejecución en hardware de Apple mediante MLX.
- Ejecución con distintos niveles de precisión (q4, q8, bf16) para ajustar el consumo de memoria.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Generación de vídeo local en equipos Mac con Apple Silicon: usar los pesos q4 o q8 con MLX para producir clips de vídeo sin GPU NVIDIA, aprovechando la reducción de memoria de las cuantizaciones.
- Prototipado y evaluación de modelos de difusión en investigación: el nivel bf16 permite reproducir la inferencia en alta precisión, mientras que los niveles cuantizados permiten iteraciones rápidas con menor huella de memoria.
- Integración en pipelines de creación de contenido: usar el codificador de texto Qwen3-VL para describir escenas y alimentar el transformer de difusión en flujos de previsualización de guiones.
- Aplicaciones de vídeo con audio sincronizado: el autoencoder de audio incluido permite generar pistas de sonido junto con el vídeo en un mismo despliegue.
- Despliegue en entornos educativos o de demostración: al no requerir GPUs NVIDIA, el modelo puede mostrarse en aulas o talleres con ordenadores Apple.
- Control de calidad de prompts y condiciones: usar el componente `transformer_ref` como referencia para comparar salidas entre niveles de cuantización y detectar degradaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente (memoria unificada en Apple Silicon): no disponible de forma explícita; el repositorio completo ocupa 293,7 GB, por lo que la ejecución requiere seleccionar un único nivel de cuantización (q4, q8 o bf16) y descargar solo los componentes necesarios.
- GPUs recomendadas: el modelo está convertido a MLX, por lo que está orientado a hardware de Apple (chips de la serie M con memoria unificada amplia); no se documentan requisitos para GPUs NVIDIA.
- Cabe en GPU de consumo: la cuantización q4 es la opción más plausible para equipos con memoria unificada limitada, aunque no se especifica el mínimo exacto.
- Opciones de despliegue: MLX (librería principal), etiquetado como diffusers, compatibilidad con safetensors; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SceneWorks/minimax-h3-mlx | no disponible | no disponible | MiniMax H3 Community License Agreement | Hugging Face (0 descargas, 0 likes) |
| MiniMaxAI/MiniMax-H3 | no disponible | no disponible | MiniMax H3 Community License Agreement | Hugging Face (modelo base) |
| Otros modelos de vídeo open source | no disponible | no disponible | no disponible | no disponible |

El único comparable documentado es el modelo base MiniMaxAI/MiniMax-H3, del que esta conversión deriva directamente; la diferencia principal es el formato MLX y las cuantizaciones q4/q8/bf16. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con otros modelos.

## Limitaciones y advertencias

- La licencia MiniMax H3 Community License Agreement impone restricciones territoriales y de uso que deben revisarse antes de cualquier despliegue comercial.
- El codificador de texto Qwen está bajo Apache 2.0, pero los pesos del transformer de difusión se rigen por la licencia comunitaria de MiniMax.
- No se documentan idiomas soportados, por lo que la cobertura multilingüe es desconocida.
- No hay datos de sesgos, riesgo de alucinación ni calidad de las salidas generadas.
- Es una conversión de pesos de terceros: SceneWorks ha modificado los archivos originales y no se garantiza la equivalencia funcional con el modelo base; debe verificarse la fidelidad de las salidas frente al original.
- El tamaño del repositorio (293,7 GB) implica requisitos de almacenamiento muy elevados si se descarga completo.
- El modelo está orientado a MLX; su uso en otros entornos no está documentado.
- No se han publicado benchmarks ni evaluaciones de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SceneWorks/minimax-h3-mlx
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/SceneWorks/minimax-h3-mlx/blob/main/LICENSE
- Aviso de atribución y modificaciones: https://huggingface.co/SceneWorks/minimax-h3-mlx/blob/main/NOTICE
- Licencia Apache 2.0 del codificador de texto: https://huggingface.co/SceneWorks/minimax-h3-mlx/blob/main/Apache-2.0.txt
