# Xylolabs/LTX-2.5-Tenstorrent-Tensix

## Resumen

LTX-2.5-Tenstorrent-Tensix es una conversión cuantizada del modelo de generación de vídeo a partir de imagen (image-to-video) Lightricks/LTX-2.5, publicada por Xylolabs y adaptada para ejecutarse sobre aceleradores Tenstorrent mediante la pila TTNN. El repositorio incluye componentes del modelo (entre ellos el codificador de texto) con pesos almacenados en formatos de bloque de coma flotante propios del hardware Tensix (`bfloat8_b`, `bfloat4_b`), lo que permite reducir el tamaño de los pesos y aprovechar los bloques de cómputo matricial de esos chips.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de un empaquetado específico de hardware: el modelo base LTX-2.5 es un sistema de difusión para vídeo, y esta variante traslada su inferencia al ecosistema Tenstorrent (TTNN) en lugar de a GPUs NVIDIA o AMD. El repositorio ocupa 26,9 GB y está sujeto a acceso restringido (gated) y a la licencia comunitaria LTX-2.x.

No se dispone de información pública sobre el número de parámetros, la longitud de contexto ni los idiomas soportados en la información proporcionada; todos esos campos se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de difusión para image-to-video; pesos cuantizados en bloques para Tensix/TTNN) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Block floating point: `bfloat8_b`, `bfloat4_b` (bloques Tensix, block0) |
| Idiomas soportados | No disponible |
| Licencia | LTX-2.x Community License Agreement (`license:other`) |
| Formato de pesos | Pesos cuantizados para TTNN/Tenstorrent (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Lightricks/LTX-2.5 es un sistema de generación de vídeo condicionado por imagen, es decir, un pipeline de difusión que transforma una imagen de entrada en una secuencia de vídeo. Esta variante de Xylolabs no documenta cambios en la arquitectura del modelo base, sino en la representación de los pesos: se emplean formatos de bloque de coma flotante (`bfloat8_b` y `bfloat4_b`) con bloques de tipo `block0`, que son las representaciones nativas de los núcleos Tensix de Tenstorrent y que la pila TTNN sabe consumir directamente.

El repositorio se etiqueta como `component` y `text-encoder`, lo que sugiere que contiene piezas del pipeline (al menos el codificador de texto) en lugar de un único checkpoint monolítico. No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de ajuste. Tampoco se documentan innovaciones técnicas específicas de esta conversión más allá de la cuantización en bloques para Tensix.

## Capacidades

- Generación de vídeo a partir de una imagen de entrada (pipeline image-to-video).
- Codificación de texto para condicionar la generación (el repositorio incluye el componente text-encoder).
- Ejecución sobre hardware Tenstorrent mediante TTNN, con pesos en formatos de bloque `bfloat8_b` y `bfloat4_b`.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe ni modo de razonamiento (thinking).
- No se documenta soporte de audio ni de otras modalidades distintas de imagen y vídeo.

## Casos de uso

- Prototipado de image-to-video sobre aceleradores Tenstorrent: el repositorio permite ejecutar el pipeline de LTX-2.5 en hardware Tensix sin necesidad de recompilar los pesos desde el checkpoint original, usando los formatos `bfloat8_b`/`bfloat4_b` que TTNN consume de forma nativa.
- Evaluación comparativa de cuantización en bloque: al disponer de versiones `bfloat8_b` y `bfloat4_b`, se puede medir el impacto de la reducción de precisión en la calidad del vídeo generado frente al modelo base en coma flotante.
- Despliegue en entornos con restricciones de memoria: la cuantización en bloques reduce el espacio ocupado por los pesos respecto al checkpoint original, lo que facilita la carga del pipeline en dispositivos con memoria limitada.
- Integración en pipelines de generación de vídeo a partir de imágenes fijas, por ejemplo para animar fotografías de producto o material de archivo en flujos de trabajo internos.
- Investigación sobre portabilidad de modelos de difusión entre backends: sirve como referencia para estudiar cómo se traducen los pesos de un modelo de difusión a las representaciones de bloque de Tenstorrent.
- Generación de clips cortos condicionados por texto e imagen en entornos de demostración o laboratorio, siempre que se acepten las condiciones de la licencia comunitaria y el acceso restringido del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent con núcleos Tensix (la ficha no concreta modelos como Wormhole o Blackhole).
- VRAM/memoria: no disponible. El repositorio ocupa 26,9 GB, pero no se indica el reparto entre componentes ni la memoria necesaria en tiempo de inferencia.
- GPU: no aplica de forma directa; el paquete está orientado a TTNN/Tenstorrent, no a CUDA. No se documenta compatibilidad con GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: no disponible (no se documenta soporte para GPUs de consumo).
- Opciones de despliegue: pila TTNN de Tenstorrent. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LTX-2.5-Tenstorrent-Tensix | Image-to-video cuantizado para Tensix | No disponible | No disponible | LTX-2.x Community License | Gated en Hugging Face |
| Lightricks/LTX-2.5 | Image-to-video (modelo base) | No disponible | No disponible | LTX-2.x Community License | Hugging Face |
| Otros modelos image-to-video | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa posible con la información disponible es frente al modelo base Lightricks/LTX-2.5, del que esta variante deriva: misma tarea y misma licencia, pero con pesos cuantizados en bloques para Tenstorrent en lugar del formato original. No se dispone de datos de rendimiento de ninguno de los dos en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el repositorio.
- Licencia LTX-2.x Community License Agreement: no es una licencia permisiva estándar; conviene revisar las restricciones de uso comercial antes de desplegar el modelo en producción.
- Al ser una conversión cuantizada en bloques (`bfloat8_b`, `bfloat4_b`), es esperable cierta degradación de calidad frente al modelo base en coma flotante; no se documenta el alcance de esa degradación.
- El repositorio se etiqueta como `component` y `text-encoder`: puede no contener el pipeline completo, por lo que habría que combinar componentes para ejecutar image-to-video de extremo a extremo.
- Dependencia fuerte del ecosistema Tenstorrent/TTNN: no se documenta portabilidad a GPUs u otros backends.
- No hay información sobre sesgos, idiomas soportados, riesgo de alucinación ni limitaciones de contexto.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/LTX-2.5-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
