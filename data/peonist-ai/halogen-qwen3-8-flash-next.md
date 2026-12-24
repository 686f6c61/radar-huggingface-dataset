# peonist-ai/halogen-qwen3.8-flash-next

## Resumen

`halogen-qwen3.8-flash-next` es una cuantización de 4 bits del modelo Qwen3.8-Flash-Next (arquitectura Mixture-of-Experts, propiedad de Qwen) publicada por el usuario `peonist-ai` en formato propietario `.hgn`. No es un modelo entrenado desde cero: es un checkpoint convertido y optimizado específicamente para ejecutarse en GPU AMD Strix Halo (gfx1151) mediante el motor de inferencia `halogen-flash-server`, desarrollado por el mismo autor. El repositorio incluye pesos principales, tablas de búsqueda n-gram, cabezas de borrador para decodificación especulativa, un checkpoint alternativo más pequeño, un tower de visión opcional y un directorio de tokenizador.

Su relevancia radica en que cubre un nicho poco atendido: inferencia local de un MoE de gran tamaño sobre hardware AMD integrado (Ryzen AI / Radeon Strix Halo) con kernels escritos a medida para esa arquitectura. El repositorio ocupa 317.9 GB por la coexistencia de varias versiones de checkpoint (v2, w4b, ht43) y sus sidecars. Con 233 likes y 0 descargas en el momento de la consulta, el modelo está recién publicado (creado el 1 de septiembre de 2026, actualizado el 23 de diciembre de 2026).

Los pesos en `.hgn` no cargan en transformers, vLLM ni llama.cpp: solo funcionan dentro del contenedor `halogen-flash-server`. Existe una ruta alternativa para usar un GGUF externo (por ejemplo, el `UD-IQ4_XS` de unsloth) con este motor, repackeado en RAM al arranque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (heredada de Qwen3.8-Flash-Next) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (etiquetado como long-context en los tags) |
| Tipos de cuantizacion | 4 bits (checkpoint v2 principal); expertos en menos bits en ht43; GGUF IQ4_XS, IQ4_NL, IQ3_S o Q4_0 admitidos para la ruta GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.hgn` (formato propietario de halogen); admite GGUF de llama.cpp repackeado en RAM |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, un transformer Mixture-of-Experts de Qwen. Este repositorio no contiene ningún entrenamiento nuevo: es una cuantización y conversión al formato `.hgn` del autor, orientada a gfx1151. No hay información pública en la model card sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre fases de RLHF o DPO del modelo base.

Las innovaciones técnicas del repositorio se sitúan en el plano del motor y de la cuantización: decodificación especulativa con cabeza de borrador propia (`qwen38-flash-next-drafter-r2-ht4.hgn`, 1.39 GiB), una tabla de búsqueda n-gram de 47.7 GiB (`qwen38-flash-next-ngram.hgn`) que debe acompañar al checkpoint v2, un sidecar de calidad y un brazo de velocidad para el checkpoint w4b (2.40 GiB y 2.31 GiB respectivamente), y un checkpoint opcional `ht43` que almacena los expertos en menos bits y reduce el uso de memoria en torno a 8 GiB con la misma tabla de búsqueda. La decodificación especulativa no altera las respuestas generadas; si el borrador no está presente, el propio checkpoint actúa como borrador. También se incluye un tower de visión opcional (0.84 GiB) que habilita lectura de imágenes, y una cabeza MTP (1.42 GiB) para alimentar la ruta GGUF.

## Capacidades

- Generación de texto autoregresiva en modo experto-mixto, orientada a inferencia local.
- Contexto largo (según los tags del repositorio; la longitud exacta no se detalla).
- Decodificación especulativa con cabeza de borrador dedicada para acelerar la generación.
- Lectura de imágenes opcional mediante el archivo `qwen38-flash-next-vision.hgn` y la variable `HALOGEN_VISION_TOWER=1`; sin ese archivo el modelo es solo texto.
- Compatibilidad con GGUF externos de llama.cpp (unsloth `UD-IQ4_XS` u otras cuantizaciones con expertos `IQ4_NL`, `IQ4_XS`, `IQ3_S` o `Q4_0` y capas densas `Q8_0`), repackeados sin pérdida en RAM al arrancar.
- Capacidades de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente local en estación de trabajo AMD: el modelo está pensado para correr en un Ryzen AI / Radeon Strix Halo con 128 GB de memoria unificada; adecuado para desarrolladores que no quieren GPU NVIDIA ni servicios en la nube.
- Experimentación con decodificación especulativa: la cabeza de borrador incluida permite medir ganancias de throughput frente al modo sin borrador en el mismo motor.
- Pipeline de lectura de documentación con imágenes: activando el tower de visión opcional se pueden enviar capturas de pantalla o diagramas junto con consultas de texto.
- Inferencia sobre GGUF preexistente: si el usuario ya dispone de un `UD-IQ4_XS` de unsloth, puede reutilizarlo con este motor cargando solo el archivo MTP y el tokenizador, sin descargar los 317 GB del repositorio completo.
- Investigación sobre cuantización 4 bits en MoE: los checkpoints v2, ht43 y w4b con sus sidecars permiten comparar calidad, velocidad y memoria residente en el mismo hardware.
- Despliegue en contenedor Podman o Docker con portada a la API en el puerto 8731, integrable en servicios internos de una organización que requiera inferencia local sin salida a Internet.
- Ajuste de memoria en hosts compartidos: la documentación describe cómo el servidor informa de la memoria libre tras el arranque y ofrece variables para reducir el consumo residente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card no aporta cifras de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos, y remite a la comunidad de Discord para reportar mediciones propias.

## Requisitos de hardware

- Memoria: el checkpoint v2 ocupa 62.1 GiB residentes más la tabla n-gram de 47.7 GiB mapeada en memoria; descarga conjunta aproximada de 110 GiB. La model card recomienda un host de 128 GB por la fragmentación típica del resto de procesos.
- Alternativa menor: `qwen38-flash-next-ht43.hgn` (53.7 GiB) ahorra unos 8 GiB de memoria residente con la misma tabla; la lectura de prompts es algo más lenta y la decodificación con borrador unas pocas por ciento más lenta.
- Checkpoint antiguo: la variante `w4b` ocupa 115.55 GiB y necesita sus dos sidecars (2.40 y 2.31 GiB).
- GPU: solo AMD Radeon Strix Halo (gfx1151) vía ROCm; el contenedor requiere `/dev/kfd`, `/dev/dri` y los grupos de usuario adecuados (`keep-groups` en Podman; `video` y `render` en Docker). No hay soporte documentado para NVIDIA, A100, H100 ni RTX 4090.
- No entra en GPUs de consumo con VRAM discreta: el modelo está diseñado para memoria unificada de un APU con 128 GB de RAM.
- Despliegue: únicamente `halogen-flash-server` (imagen `ghcr.io/peonist-ai/halogen-flash-server:0.24.1` en el ejemplo), en contenedor Podman o Docker. No es compatible con vLLM, llama.cpp, TGI ni Ollama de forma directa, salvo la ruta de repacking de GGUF externo dentro de este mismo motor.
- Latencia y throughput: no disponible; la model card no publica cifras concretas.

## Comparativa con modelos similares

| Modelo | Formato | Cuantizacion | Hardware objetivo | Licencia | Compatible con ecosistema estandar |
|---|---|---|---|---|---|
| halogen-qwen3.8-flash-next (este) | `.hgn` (propietario) | 4 bits principal; admite GGUF externo | AMD Strix Halo (gfx1151) | Apache 2.0 | No (solo halogen-flash-server) |
| Qwen3.8-Flash-Next (base) | safetensors, GGUF segun terceros | No disponible | GPU NVIDIA/AMD genericas | Apache 2.0 (segun el repo derivado) | Si (transformers, vLLM, llama.cpp segun cuantizacion) |
| GGUF 4 bits de terceros (por ejemplo, unsloth `UD-IQ4_XS`) | GGUF | IQ4_XS | GPU con VRAM suficiente o CPU | Herencia de Qwen | Si (llama.cpp y derivados) |

No se dispone de datos numéricos de rendimiento para hacer una comparativa cuantitativa. La diferencia clave de este paquete frente a las alternativas es el binario de inferencia: el modelo solo es operativo junto a `halogen-flash-server` y el hardware gfx1151.

## Limitaciones y advertencias

- Los pesos en `.hgn` no cargan en transformers, vLLM ni llama.cpp; la ruta estándar de Hugging Face Hub no puede servirlos y el widget está desactivado a propósito.
- El formato `.hgn` y el motor son mantenidos por un único autor; el versionado del servidor y del formato está acoplado (archivos v2, w4b, ht43 con requisitos de versión distintos).
- El nombre del modelo base (`Qwen3.8-Flash-Next`) no permite consultar información pública independiente en esta ficha; los datos de arquitectura, parámetros, contexto y rendimiento no están disponibles.
- Riesgo de alucinación, sesgos y limitaciones idiomáticas: no se han documentado en la model card; se desconocen herencia exacta del modelo base.
- En hosts de 128 GB con cargas concurrentes se recomienda planificar memoria: la documentación advierte de que la escasez de memoria continua puede provocar pausas de minutos a plena CPU sin salida, sin ser un cuelgue del servidor.
- La licencia Apache 2.0 del repositorio no necesariamente alcanza a los términos de uso del modelo base; conviene verificar la licencia aplicable en la ficha del modelo original antes de su uso comercial.
- El soporte de visión requiere activar la variable de entorno y descargar un archivo adicional; sin ella, el pipeline falla con un mensaje indicando la variable.
- Dependencia hardware estricta: ROCm y gfx1151; el contenedor requiere `/dev/kfd`, `/dev/dri` y los grupos de permisos correctos; no hay soporte documentado para otras GPU.

## Enlaces

- Hugging Face: https://huggingface.co/peonist-ai/halogen-qwen3.8-flash-next
- Motor de inferencia (GitHub): https://github.com/peonist-ai/halogen-flash-server
- Comunidad (Discord): https://discord.gg/bcm6QknaV6
- Imagen de contenedor: `ghcr.io/peonist-ai/halogen-flash-server:0.24.1`
- Pagina del modelo base (no verificada en esta busqueda): https://huggingface.co/Qwen/Qwen3.8-Flash-Next
