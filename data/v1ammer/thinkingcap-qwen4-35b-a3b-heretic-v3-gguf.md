# V1ammer/ThinkingCap-Qwen4-35B-A3B-Heretic-v3-GGUF

## Resumen

ThinkingCap Qwen4 35B-A3B Heretic v3 GGUF es una compilación comunitaria en formato GGUF que fusiona dos trabajos previos: el modelo ThinkingCap Qwen4 35B-A3B de BottleCap AI y el adaptador LoRA Heretic v3 de OS-Software sobre Qwen4-35B-A3B-Uncensored. El resultado es un modelo MoE (Mixture of Experts) de aproximadamente 56.376 millones de parámetros en pesos totales que mantiene una parte activa del orden de 3.000 millones, orientado a inferencia local con llama.cpp.

La aportación concreta de esta versión es la fusión del adaptador LoRA en los shards 2 y 3 del release original en cuantización IQ4_XS, conservando intactos el shard 1 y el proyector de visión opcional (mmproj en FP16). Además, mantiene la cabeza de predicción multi-token (MTP) en Q5_K, lo que permite decodificación especulativa nativa en llama-server.

Es relevante porque demuestra un flujo de trabajo reproducible de fusionado de LoRA sobre cuantizaciones GGUF ya existentes sin re-cuantizar el modelo completo, reduciendo el coste de distribución a modificar únicamente los shards afectados. La licencia Apache 2.0 facilita su uso tanto en proyectos personales como comerciales, y el soporte de entrada imagen-texto lo sitúa en la categoría de modelos multimodales de despliegue local.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo Qwen4, con cabeza de predicción multi-token (MTP) |
| Parametros totales | 56.376.690.560 (pesos completos según metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | Aproximadamente 3B (según la nomenclatura A3B; dato no confirmado en la model card) |
| Longitud de contexto | No especificada en la model card; el ejemplo de servidor usa `-c 8192` |
| Tipos de cuantizacion | IQ4_XS para los pesos principales (3 shards; 32,65 GB en total), Q5_K para la cabeza MTP, FP16 para el proyector de visión opcional |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero mmproj separado en FP16 para visión |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con diseño MoE esparcido: de los 56.376 millones de parámetros totales solo se activa una fracción por token (la nomenclatura A3B sugiere unos 3.000 millones activos). Sobre esa base se aplicaron dos modificaciones sucesivas: primero el ajuste ThinkingCap de BottleCap AI, que añade un modo de razonamiento con etiquetas think, y después el adaptador LoRA "Heretic v3" de OS-Software orientado a reducir rechazos excesivos. Esta release publica la fusión de esos pesos ya cuantizados a IQ4_XS, sin reentrenar desde cero.

La innovación técnica más destacable de esta distribución es la conservación de la cabeza MTP en Q5_K, que habilita decodificación especulativa nativa (`--spec-type draft-mtp`) en llama.cpp, permitiendo generar 2 tokens draft por paso sin cargar un modelo borrador independiente. Además, el repositorio incluye un proyector multimodal `mmproj-ThinkingCap-Qwen4-35B-A3B-f16.gguf` (0,90 GB) que añade capacidad de entrada imagen-texto sin modificar el modelo textual.

## Capacidades

- Generación de texto conversacional y razonamiento con modo "thinking" (etiquetas think) heredado de ThinkingCap.
- Entrada multimodal imagen-texto mediante el proyector mmproj opcional en FP16.
- Decodificación especulativa nativa con la cabeza MTP en Q5_K, reduciendo latencia en llama.cpp.
- Comportamiento menos restrictivo que el base Qwen4 original gracias al merge del LoRA Heretic v3, orientado a reducir rechazos.
- Cuantización IQ4_XS optimizada con imatrix (según las etiquetas del repositorio).
- Integración directa con `llama-server` mediante `--jinja` y plantilla de chat conversacional.

## Casos de uso

- **Asistente conversacional local en estación de trabajo**: con un MoE de ~3B parámetros activos y una cuantización IQ4_XS de 32,65 GB, el modelo puede ejecutarse en una sola GPU consumer de gama alta o con offload parcial en CPU, manteniendo un throughput razonable para chat multi-turno con contexto de 8.192 tokens.
- **Análisis de capturas y documentos escaneados**: el proyector mmproj en FP16 (0,90 GB) permite pasar imágenes junto con texto a `llama-server`, útil para extraer información de screenshots, diagramas o formularios simples.
- **Generación de código asistida con razonamiento**: el modo think (etiquetas think) combinado con el ajuste ThinkingCap está pensado para tareas donde conviene mostrar el razonamiento antes de la respuesta final; encaja en asistentes de programación locales sin coste de API.
- **Investigación sobre alineación y censura**: la combinación ThinkingCap + Heretic v3 es un caso de estudio para analizar cómo afectan los merges de LoRA orientados a "descensurar" a la tasa de rechazo y a la calidad en tareas sensibles.
- **Despliegue de bajo coste con decodificación especulativa**: la cabeza MTP en Q5_K permite acelerar la generación sin descargar un modelo borrador adicional, reduciendo la huella de VRAM total frente a esquemas draft-model tradicionales.
- **Prototipado de pipelines multimodal en local**: para equipos que quieren experimentar con entrada imagen-texto sin depender de proveedores en la nube ni de GPU de datacenter, esta cuantización IQ4_XS con mmproj ofrece un punto de partida razonable.
- **Fusión de LoRA como técnica de distribución de variantes**: el propio formato (solo se modifican los shards 2 y 3) sirve de ejemplo reproducible para publicar adaptadores fusionados sobre cuantizaciones GGUF ya existentes sin re-cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 32,65 GB en pesos principales (30,40 GiB) en IQ4_XS, más 0,90 GB si se usa el proyector de visión opcional; el margen para KV cache depende del contexto (un ejemplo de la model card usa 8.192 tokens).
- GPU recomendadas: A100 40/80 GB, H100, RTX A6000 48 GB, RTX 4090 24 GB con offload parcial a CPU.
- Cabe en consumer GPU: RTX 4090 24 GB solo en modo parcial (offload de shards a CPU y sistema); GPUs con 48 GB o más (por ejemplo A6000, RTX 6000 Ada) permiten cargar todo en VRAM.
- Opciones de despliegue: llama.cpp (recomendado por la propia model card, con soporte de MoE Qwen4 y MTP nativo) mediante `llama-server`; no se mencionan otros runners en la información disponible.
- Línea de ejecución sugerida: `llama-server -m "ThinkingCap-Qwen4-35B-A3B-IQ4_XS-00001-of-00003.gguf" --jinja --spec-type draft-mtp --spec-draft-n-max 2 -c 8192 -np 1`, añadiendo `--mmproj "mmproj-ThinkingCap-Qwen4-35B-A3B-f16.gguf"` para entrada de imagen.
- Latencia y throughput: no disponibles en la información proporcionada; la decodificación especulativa MTP debería reducir la latencia de generación frente a decodificación estándar, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| ThinkingCap Qwen4 35B-A3B Heretic v3 (este) | 56,38 B | ~3 B (según A3B) | No especificado (ejemplo a 8.192) | GGUF IQ4_XS + mmproj | Apache 2.0 | Fusión de ThinkingCap + LoRA Heretic v3 sobre Qwen4-35B-A3B |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF | No disponible | No disponible | No disponible | GGUF | Apache 2.0 | Base del merge, sin LoRA Heretic |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF | No disponible | No disponible | No disponible | GGUF + LoRA | Apache 2.0 | Aporta el LoRA Heretic v3, sin ajuste ThinkingCap |
| Qwen/Qwen4-35B-A3B | No disponible en la información | No disponible en la información | No disponible en la información | No disponible | Apache 2.0 | Modelo base original |

## Limitaciones y advertencias

- Al ser un merge de LoRA orientado a "Heretic v3", el comportamiento puede diferir significativamente del Qwen4 base en temas sensibles; conviene auditar la tasa de rechazo y la calidad factual antes de uso en producción.
- El ajuste ThinkingCap añade etiquetas think alrededor del razonamiento: si el cliente no las filtra correctamente, pueden aparecer en la salida final.
- La model card indica que los shards 2 y 3 están modificados respecto al release original de ThinkingCap, pero no incluye una tarjeta exhaustiva de evaluación: no hay benchmarks que confirmen que el merge no degrada el rendimiento del modelo original.
- El tamaño efectivo en disco (32,65 GB) y el peso del contexto hacen que en GPUs de 24 GB se requiera offload parcial a CPU, lo que reduce throughput.
- Los idiomas soportados no están declarados; conviene validación propia antes de desplegar en idiomas distintos del inglés.
- La licencia es Apache 2.0 según la model card y el repositorio, pero al derivar de modelos de terceros (BottleCap AI y OS-Software) es recomendable revisar los NOTICE.txt de los repositorios base.
- El soporte de MTP especulativo depende de builds recientes de llama.cpp con Qwen4 MoE y MTP nativo; versiones más antiguas pueden no cargar correctamente la cabeza MTP o ignorarla.
- Es una release comunitaria con 397 descargas y 1 "like" a fecha de creación: la validación de la comunidad es todavía escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/V1ammer/ThinkingCap-Qwen4-35B-A3B-Heretic-v3-GGUF
- Modelo base ThinkingCap Qwen4 35B-A3B: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo base ThinkingCap Qwen4 35B-A3B GGUF: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF
- LoRA Heretic v3: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fichero SHA256SUMS: https://huggingface.co/V1ammer/ThinkingCap-Qwen4-35B-A3B-Heretic-v3-GGUF/blob/main/SHA256SUMS
- Fichero NOTICE.txt: https://huggingface.co/V1ammer/ThinkingCap-Qwen4-35B-A3B-Heretic-v3-GGUF/blob/main/NOTICE.txt
- Licencia: https://huggingface.co/V1ammer/ThinkingCap-Qwen4-35B-A3B-Heretic-v3-GGUF/blob/main/LICENSE
