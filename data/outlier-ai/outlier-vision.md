# Outlier-Ai/Outlier-Vision

## Resumen

Outlier-Vision es un checkpoint de investigación publicado por Outlier-Ai en Hugging Face, identificado internamente con la arquitectura `qwen3_5_moe` y distribuido en formato MLX de 4 bits para Apple Silicon. Con 35.107.181.936 parámetros totales (aproximadamente 35,1 mil millones) y un tamaño de repositorio de 20,4 GB, se trata de un modelo de mezcla de expertos (MoE) derivado de la familia Qwen 3.5, adaptado para ejecución local en Mac mediante el framework MLX de Apple.

La propia model card lo califica como artefacto de investigación y lo marca explícitamente como superseded: no forma parte del lineup v1.8 de la aplicación Outlier y no se recomienda como descarga de producción. El autor lo conserva únicamente por motivos de reproducibilidad e histórico, e indica que su tier multimodal vigente es Outlier Vision 35B-A3B, publicado en un repositorio separado.

Su relevancia actual es, por tanto, limitada y documental: sirve para estudiar la evolución de la línea Outlier y como ejemplo de empaquetado MoE cuantizado a 4 bits para Apple Silicon. No dispone de pipeline declarado, no tiene likes, acumula 68 descargas y la información pública sobre entrenamiento, idiomas y benchmarks es prácticamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (tag `qwen3_5_moe`, derivada de Qwen 3.5) |
| Parametros totales | 35.107.181.936 (aprox. 35,1 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); el repo contiene safetensors cuantizados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4 bits) |

## Arquitectura y entrenamiento

El modelo se etiqueta con `qwen3_5_moe`, lo que apunta a una arquitectura de mezcla de expertos basada en la familia Qwen 3.5, con enrutamiento disperso por token. El repositorio contiene pesos en safetensors ya cuantizados a 4 bits para el framework MLX, lo que implica una conversión específica para Apple Silicon y no un checkpoint en precisión completa. No se especifica el número de parámetros activos por token, el número de expertos, la dimensión oculta ni la configuración de atención.

No hay información pública sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas concretas (atención lineal, decodificación especulativa, adaptadores experimentales). La model card menciona de forma genérica que el artefacto puede contener adaptadores, overlays o variantes de cuantización experimentales que no llegaron al producto final, y advierte que cualquier afirmación técnica de revisiones anteriores de la tarjeta debe considerarse provisional.

## Capacidades

- Generación de texto y razonamiento: capacidades heredadas de la base Qwen 3.5 MoE, si bien no se documentan evaluaciones específicas para este checkpoint.
- Procesamiento multimodal: el nombre Vision sugiere entrada de imágenes, pero la model card no detalla el codificador visual ni las resoluciones soportadas.
- Tool calling / function calling: no documentado para este artefacto.
- Razonamiento multi-paso y uso como agente: no documentado.
- Capacidades multilingües: no documentadas; los idiomas soportados figuran como no disponibles.
- Modo thinking: no documentado; no se confirma el uso de etiquetas think en este checkpoint.
- Ejecución local en Apple Silicon mediante MLX: capacidad confirmada por el formato y las etiquetas del repositorio.

## Casos de uso

- Reproducción de experimentos históricos: cargar el checkpoint en MLX para replicar resultados de la línea Outlier previa a v1.8, dado que el autor lo conserva por reproducibilidad.
- Investigación sobre cuantización MoE en Apple Silicon: analizar cómo se comporta un MoE de 35 B cuantizado a 4 bits en memoria unificada de Mac, comparando perplejidad y latencia frente al checkpoint en precisión completa.
- Estudio de linajes de modelos: examinar diferencias entre este artefacto y el tier vigente Outlier Vision 35B-A3B para entender qué cambios se introdujeron en la transición al producto.
- Prototipado interno en Mac: usar el modelo como banco de pruebas para pipelines MLX antes de migrar al tier recomendado, aceptando que no hay garantías de soporte.
- Docencia y divulgación: ilustrar en un curso o artículo cómo se estructura un repositorio MoE cuantizado para MLX con licencia Apache 2.0.
- Evaluación de riesgos de artefactos no soportados: medir alucinación y estabilidad en conversaciones multi-turno para documentar por qué el autor lo marca como superseded.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las cifras de experimentos internos no corresponden a las pruebas de release y no las reproduce en este repositorio.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 20,4 GB en safetensors de 4 bits, por lo que se necesita al menos esa cantidad de memoria unificada más overhead de contexto y caché KV; en la práctica, un Mac con 32 GB o más es el mínimo razonable.
- GPU compatibles: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) mediante MLX; no está pensado para CUDA.
- GPU de consumo: no aplica en el sentido habitual; encaja en Mac con memoria unificada de 32 GB en adelante, con margen cómodo a partir de 64 GB.
- Opciones de despliegue: MLX (`mlx-lm`) y `mlx_lm.generate`/`mlx_lm.server`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que los pesos están en formato MLX y no en GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Outlier-Vision (este) | 35,1 B (MoE) | no disponible | Apache 2.0 | Hugging Face, 68 descargas | Artefacto de investigación, superseded |
| Outlier Vision 35B-A3B | 35 B (MoE, 3 B activos por el nombre) | no disponible | no disponible | Hugging Face | Tier multimodal vigente según la model card |
| Outlier Core 27B | 27 B | no disponible | no disponible | Hugging Face | Tier por defecto del lineup v1.8 |
| Qwen3-Coder-30B-A3B | 30 B (MoE, 3 B activos) | no disponible | no disponible | Hugging Face (variante MLX 4 bits de Outlier-Ai) | Orientado a código, citado como popular por el autor |

## Limitaciones y advertencias

- Artefacto obsoleto: la model card lo declara superseded y no recomendado para producción; el tier vigente es Outlier Vision 35B-A3B.
- Sin soporte: no se distribuye en la aplicación Outlier y no hay compromiso de mantenimiento ni corrección de errores.
- Riesgo de alucinación: no evaluado públicamente; al ser un checkpoint de investigación sin benchmarks de release, la fiabilidad conversacional es incierta.
- Sesgos: no documentados; se desconoce la composición del dataset de entrenamiento.
- Idiomas y contexto: sin datos oficiales, lo que impide planificar despliegues multilingües o de contexto largo con garantías.
- Licencia: Apache 2.0 permite uso comercial, pero al tratarse de un derivado de Qwen 3.5 conviene verificar las obligaciones de atribución de la licencia de la base original.
- Hardware restringido: formato MLX 4 bits, sin GGUF ni safetensors en precisión completa, lo que limita su uso fuera del ecosistema Apple Silicon.
- Posibles componentes experimentales: la tarjeta advierte de adaptadores u overlays que no llegaron al producto, con comportamiento no verificado.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Vision
- Tier vigente Outlier Vision 35B-A3B: https://huggingface.co/Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- DeepSeek-R1-Distill-Qwen-7B MLX 4 bits: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Qwen3-Coder-30B-A3B Instruct MLX 4 bits: https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Sitio del producto: https://outlier.host/
- Repositorio MLX de Apple: https://github.com/ml-explore/mlx
