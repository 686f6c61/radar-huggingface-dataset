# netprojects/Ternary-Bonsai-2.5-27B-mlx-1.75bit

## Resumen

Ternary-Bonsai-2.5-27B-mlx-1.75bit es un repack cuantizado en formato MLX del modelo prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit, publicado por netprojects (Paris Michalas). Se trata de un modelo ternario multimodal (image-text-to-text) para Apple Silicon, en el que cada peso empaquetado toma uno de tres valores (-1, 0, +1) multiplicado por una escala por grupo. El repositorio redistribuye el modelo bajo licencia Apache 2.0.

La aportación concreta de este repack es el empaquetado: mientras que el modelo original de PrismML almacena los pesos ternarios como códigos de 2 bits, este repositorio empaqueta 5 pesos por byte (1,75 bits por peso incluyendo la escala fp16 de grupo). El resultado es un descarga un 19 % menor (7,00 GB frente a 8,60 GB) y capas empaquetadas un 22 % más pequeñas, sin recuantizar nada: los pesos empaquetados son idénticos bit a bit a los originales.

Es relevante para desarrolladores que despliegan modelos multimodales grandes en equipos Apple Silicon con memoria unificada limitada, ya que reduce el espacio en disco y el ancho de banda de carga manteniendo la calidad del modelo original. El modelo se ejecuta con la librería mlx-ternary-pack o con mlx-lm 0.32.2 o superior permitiendo código remoto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ternario multimodal con torre de visión; el detalle de arquitectura no se especifica en la información proporcionada) |
| Parametros totales | no disponible (el nombre indica 27B, pero el recuento no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ternario empaquetado a 1,75 bits por peso (5 pesos por byte con escala fp16 de grupo); el modelo base usa códigos de 2 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), con runtime `mlx_ternary_pack_model.py` incluido en el repo |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento en la información proporcionada. El nombre del modelo y las etiquetas indican que se trata de un modelo ternario de la familia Bonsai de PrismML, con una torre de visión que se mantiene sin cambios en este repack. Las capas empaquetadas son 401 y los pesos ternarios se almacenan como códigos de -1, 0 o +1 multiplicados por una escala por grupo.

La innovación técnica de este repositorio es exclusivamente el repack: se pasa de 2 bits por peso a 1,75 bits por peso empaquetando 5 pesos por byte. El autor verificó bit a bit cada capa empaquetada contra el original (0 diferencias) y comprobó que los primeros 32 tokens greedy coincidían con el modelo original en ambos modos. No hay recuantización ni reentrenamiento; todos los números de calidad del modelo original se aplican sin cambios. El repositorio incluye `trit-manifest.json` con un SHA-256 por archivo y por tensor para verificar la integridad de la descarga.

## Capacidades

- Generación de texto conversacional en modo chat.
- Comprensión de imágenes: pipeline image-text-to-text, con torre de visión operativa mediante `mlx-ternary-pack vlm-generate`.
- Dos modos de ejecución con los mismos archivos: `--mode small` (pesos empaquetados en memoria, menor consumo) y `--mode fast` (desempaquetado a 2 bits estándar de MLX al cargar).
- Servidor compatible con la API de OpenAI mediante `mlx-ternary-pack server`.
- Integración con mlx-lm 0.32.2 o superior (con `--trust-remote-code`) para uso solo de texto sin instalar mlx-ternary-pack.
- Capacidades de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: el modelo acepta imagen y texto y puede ejecutarse con `mlx-ternary-pack vlm-generate` en equipos Apple Silicon, lo que permite describir imágenes o responder preguntas sobre ellas sin depender de servicios en la nube.
- Servidor de inferencia local compatible con OpenAI: `mlx-ternary-pack server` expone una API compatible con OpenAI en un puerto local, lo que permite sustituir llamadas a APIs externas en prototipos y herramientas de desarrollo que ya hablan ese protocolo.
- Despliegue en equipos con memoria unificada limitada: el empaquetado a 1,75 bits reduce la descarga a 7,00 GB y las capas empaquetadas un 22 %, lo que facilita cargar el modelo en Mac con menos RAM y menos tiempo de carga desde disco.
- Evaluación y benchmarking de modelos ternarios: al ser un repack sin pérdida del modelo de PrismML, sirve para comparar el rendimiento de pesos ternarios frente a cuantizaciones de 2 bits estándar en MLX con los mismos archivos y dos modos de ejecución.
- Integración en pipelines de mlx-lm: el repositorio incluye el runtime `mlx_ternary_pack_model.py`, de modo que scripts existentes basados en mlx-lm 0.32.2 o superior pueden cargar el modelo con `--trust-remote-code` sin instalar dependencias adicionales.
- Verificación de integridad en producción: el manifiesto `trit-manifest.json` con SHA-256 por archivo y tensor permite auditar la descarga con `mlx-ternary-pack verify` antes de desplegar el modelo en un entorno controlado.
- Chat conversacional de texto en Apple Silicon: con `mlx-ternary-pack chat` o `mlx_lm.generate` se obtiene un asistente conversacional local; en una prueba corta el autor reporta 47 tok/s de decodificación en un M5 Max en ambos modos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una comprobación de fidelidad: los primeros 32 tokens greedy coincidieron con el modelo original en ambos modos, y una velocidad de decodificación de 47 tok/s en una prueba corta sobre un M5 Max (tanto en modo small como en modo fast).

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma oficial; el tamaño del repositorio es de 7,00 GB, por lo que la carga de pesos requiere al menos esa cantidad de memoria unificada, más el overhead del runtime y del contexto.
- GPU recomendadas: Apple Silicon exclusivamente (el formato MLX no se ejecuta en GPU NVIDIA o AMD). El autor reporta pruebas en un M5 Max.
- Cabe en consumer GPU: no aplica a GPU de consumo NVIDIA; está pensado para Mac con Apple Silicon.
- Opciones de despliegue: `mlx-ternary-pack` (generate, chat, server, vlm-generate, verify) o mlx-lm 0.32.2 o superior con `--trust-remote-code`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 47 tok/s de decodificación en una prueba corta en un M5 Max, en modo small y en modo fast.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Ternary-Bonsai-2.5-27B-mlx-1.75bit | no disponible (nombre indica 27B) | no disponible | ternario 1,75 bits (repack) | apache-2.0 | Hugging Face, 260 descargas, 1 like |
| prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit | no disponible (nombre indica 27B) | no disponible | ternario 2 bits | apache-2.0 (según el repack) | Hugging Face (modelo base) |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa con datos en la información proporcionada es frente al modelo base de PrismML: 7,00 GB frente a 8,60 GB de archivos de pesos, 401 capas empaquetadas y una reducción del 22 % en las capas empaquetadas. No se dispone de datos de otros modelos comparables.

## Limitaciones y advertencias

- Exclusivo de Apple Silicon: el formato MLX y el runtime mlx-ternary-pack no funcionan en GPU NVIDIA, AMD ni en CPU convencional.
- El recuento de parámetros no está verificado; el tamaño de 27B procede del nombre del modelo y no debe usarse para inferir VRAM.
- La información sobre arquitectura, contexto, idiomas y entrenamiento no está disponible en la ficha; conviene consultar la model card del modelo base de PrismML antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero el repack conserva la licencia y los avisos del modelo original de PrismML; hay que respetar las condiciones del modelo base.
- El repack no mejora la calidad del modelo original: todos sus sesgos, riesgos de alucinación y limitaciones se heredan sin cambios.
- El modo small mantiene los pesos empaquetados en memoria y el modo fast los desempaqueta a 2 bits al cargar; el modo fast consume más memoria, aunque el autor reporta la misma velocidad en su prueba.
- La carga con mlx-lm requiere `--trust-remote-code`, lo que implica ejecutar código incluido en el repositorio; conviene revisarlo antes de desplegarlo.
- El modelo tiene un uso muy bajo en Hugging Face (260 descargas, 1 like) y fue creado en diciembre de 2026; no hay evidencia comunitaria extensa de su comportamiento en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/Ternary-Bonsai-2.5-27B-mlx-1.75bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit
- Runtime mlx-ternary-pack: https://github.com/internet-projects/mlx-ternary-pack
- Sitio del autor: https://netprojects.com
