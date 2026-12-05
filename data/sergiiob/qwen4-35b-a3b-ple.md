# SergiioB/Qwen4-35B-A3B-PLE

## Resumen

Qwen4-35B-A3B-PLE es un repositorio de tablas de embeddings auxiliares (Per-Layer Embedding, PLE, y tablas de lookup n-gram) para el modelo Qwen4-35B-A3B de Alibaba Qwen, empaquetadas por el usuario SergiioB para su uso con el runtime xe-serve sobre GPUs Intel Arc Pro de la familia Xe2 (B50, B60, B70). No es un modelo de lenguaje completo, sino un artefacto complementario que se carga en RAM del host, no en VRAM, y que comparten todas las variantes de cuantizacion XeBit del modelo base.

El paquete resuelve un problema concreto de despliegue en hardware Intel Arc: las tablas de embedding por capa y de n-gramas que necesita Qwen4-35B-A3B para su decodificacion ocupan decenas de gigabytes y, si se cargaran en VRAM, dejarian sin memoria al modelo principal. Al mantenerlas en RAM del sistema y compartirlas entre los cuatro niveles XeBit (4.3, 4.9, 6.1 y 8.6), el usuario descarga una sola vez y reutiliza el mismo fichero en todos los perfiles de cuantizacion.

El repositorio ocupa 31,0 GB e incluye dos variantes de tabla: una en INT8 de 19,4 GiB para hosts con 32 GiB o mas de RAM, y una LM4 de 10,7 GiB para hosts con 16-32 GiB. La licencia es Apache 2.0 y el modelo base es Qwen/Qwen4-35B-A3B. No se publican datos sobre idiomas, benchmarks ni pipeline en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tablas de lookup PLE y n-gram para el modelo base Qwen4-35B-A3B (arquitectura del modelo base: no disponible en esta ficha) |
| Parametros totales | No disponible (el modelo base se denomina 35B-A3B; el repo contiene tablas auxiliares, no pesos del modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Tablas en INT8 (`ngram_int8_row128.bin`) y LM4 (`ngram_lm4_row128.bin`); niveles XeBit del modelo base: XeBit4.3, XeBit4.9, XeBit6.1, XeBit8.6 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros binarios `.bin` (tablas de lookup, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El repositorio no contiene pesos de un transformer, sino dos ficheros de tablas de lookup: `ngram_int8_row128.bin` (19,4 GiB) y `ngram_lm4_row128.bin` (10,7 GiB). Ambas tablas usan filas de 128 elementos (`row128` en el nombre) y se cargan en RAM del host, sin consumir VRAM. La tabla INT8 es la opcion por defecto recomendada para hosts con 32 GiB o mas de RAM; la tabla LM4 es la alternativa de media memoria para hosts con 16-32 GiB.

Estas tablas complementan al modelo base Qwen4-35B-A3B en el runtime xe-serve, que las consume mediante el parametro `--ngram-table`. El launcher `b70-launcher` las detecta automaticamente si el directorio se coloca bajo `~/models`. Todas las variantes XeBit del modelo base (4.3, 4.9, 6.1 y 8.6) comparten exactamente la misma tabla, de modo que la descarga se hace una sola vez.

No se proporciona informacion sobre el proceso de entrenamiento, la composicion del dataset, el numero de tokens, ni sobre si hubo RLHF o DPO. Tampoco se detalla la innovacion tecnica del mecanismo PLE mas alla de su funcion como tabla de embeddings por capa y n-gramas.

## Capacidades

- Suministra tablas de embedding por capa (PLE) y de n-gramas al modelo base Qwen4-35B-A3B durante la inferencia con xe-serve.
- Permite cargar el modelo base en GPUs Intel Arc Pro B50, B60 y B70 sin consumir VRAM adicional para estas tablas.
- Comparte un unico juego de tablas entre los cuatro niveles de cuantizacion XeBit del modelo base.
- Ofrece dos perfiles de memoria (INT8 completo y LM4 reducido) para adaptarse a la RAM del host.
- Integracion con el launcher b70-launcher mediante deteccion automatica del directorio bajo `~/models`.
- Las capacidades funcionales (generacion de texto, razonamiento, codigo, tool calling, agentes, multilingue) dependen del modelo base Qwen4-35B-A3B y no se detallan en este repositorio.

## Casos de uso

- Despliegue de Qwen4-35B-A3B en estaciones con GPU Intel Arc Pro B70: se descarga la tabla INT8 una vez y se pasa a xe-serve con `--ngram-table`, permitiendo ejecutar el modelo en VRAM limitada al delegar las tablas a RAM del host.
- Servidores con 16-32 GiB de RAM: se usa la tabla LM4 de 10,7 GiB para ajustar el consumo de memoria del host y mantener el modelo operativo en equipos de gama media.
- Entornos con multiples perfiles de cuantizacion: al compartir la misma tabla entre XeBit4.3, XeBit4.9, XeBit6.1 y XeBit8.6, se evita duplicar descargas y almacenamiento al alternar entre niveles de precision.
- Aprovisionamiento automatizado con b70-launcher: al colocar el directorio bajo `~/models`, el launcher detecta la tabla y configura xe-serve sin intervencion manual, util para despliegues repetibles.
- Laboratorios de investigacion que comparan niveles de cuantizacion: la tabla comun elimina una variable de confusión al evaluar diferencias de calidad entre tiers XeBit.
- Cache local en pipelines de CI o entornos de evaluacion: la descarga unica reduce el tiempo de puesta en marcha de entornos efimeros que reinstalan el modelo con frecuencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM del host: 32 GiB o mas para la tabla INT8 (19,4 GiB); 16-32 GiB para la tabla LM4 (10,7 GiB).
- VRAM: las tablas no consumen VRAM; la VRAM necesaria corresponde al modelo base Qwen4-35B-A3B en el nivel XeBit elegido (no disponible en esta ficha).
- GPUs objetivo: Intel Arc Pro B50, B60 y B70 (familia Xe2).
- No se indica compatibilidad con GPUs consumer ni con otras familias (NVIDIA, AMD).
- Despliegue: runtime xe-serve, con el parametro `--ngram-table`; el launcher b70-launcher detecta el directorio automaticamente.
- Almacenamiento: 31,0 GB de repo; 19,4 GiB o 10,7 GiB segun la tabla elegida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen repositorios equivalentes de tablas PLE compartidas para Qwen4-35B-A3B en hardware Intel Arc, y la informacion proporcionada no incluye alternativas comparables.

## Limitaciones y advertencias

- No es un modelo autonomo: sin los pesos del modelo base Qwen4-35B-A3B y el runtime xe-serve, las tablas no tienen utilidad.
- Solo cubre hardware Intel Arc Pro Xe2 (B50, B60, B70); no se declara soporte para otras GPUs.
- La tabla INT8 requiere al menos 32 GiB de RAM en el host; por debajo debe usarse la variante LM4, con posible perdida de fidelidad en los embeddings (no cuantificada en la informacion disponible).
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion de la comunidad ni evidencia publica de calidad.
- No se publican idiomas soportados, benchmarks, ni detalles de entrenamiento del modelo base en esta ficha.
- Riesgo de alucinacion y sesgos: dependen del modelo base Qwen4-35B-A3B y no se documentan aqui.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B por separado.
- La fecha de creacion del repo (2026-12-05) y la denominacion "Qwen4" deben contrastarse con la disponibilidad real del modelo base antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
