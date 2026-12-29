# the1905/icepick-core

## Resumen
`the1905/icepick-core` es un repositorio de Hugging Face publicado por el autor `the1905` que no contiene pesos de un modelo de lenguaje, sino capas de motor (pod engine layers) en formato OCI para Icepick, una herramienta de despliegue distribuida a traves del dominio icepick.mos6581.cc. El repositorio empaqueta imagenes con manifiestos versionados y verificacion por bloques mediante SHA-256 antes de desempaquetar, lo que permite arrancar instalaciones de Icepick con integridad comprobada.

El contenido declarado se orienta a la ejecucion en GPU NVIDIA: la imagen 0.5.5 soporta arquitectura Blackwell (`sm_120`) para RTX 5090 y RTX PRO 4500/4000/5000; la imagen 0.5.6-ampere-ada soporta Ampere (`sm_86`) y Ada (`sm_89`) para RTX 3090, RTX 3090 Ti, RTX A5000, RTX 4090, RTX A6000 y A40; y la imagen 0.5.4 se mantiene como legado para Blackwell. Las descargas de arranque son pequenas (115,9 MiB y 147,6 MiB), lo que indica que el repositorio distribuye capas de inicializacion y no el modelo completo.

Es relevante ahora porque ilustra un patron de distribucion emergente: usar Hugging Face como espejo de artefactos de despliegue (capas OCI con verificacion criptografica) para herramientas de inferencia local en GPU consumer y profesional. El tamano total del repositorio es de 0,4 GB, la licencia es MIT y no se han publicado metadatos de pipeline, idiomas ni especificaciones de modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene capas OCI de motor, no pesos de un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | capas OCI (manifiestos con verificacion SHA-256; no se indican safetensors ni GGUF) |

## Arquitectura y entrenamiento
No hay informacion sobre arquitectura de red neuronal ni sobre entrenamiento: el repositorio no describe un modelo de lenguaje, sino un conjunto de imagenes OCI etiquetadas como `icepick`, `oci` y `cuda`, destinadas a la herramienta Icepick. Las imagenes se segmentan por arquitectura de GPU (`sm_120` para Blackwell; `sm_86` y `sm_89` para Ampere y Ada) y cada manifiesto se verifica por bloques con SHA-256 antes de extraerse, lo que constituye el mecanismo de integridad del despliegue.

Los manifiestos verificados documentados son tres: 0.5.5 (Image A, Blackwell `sm_120`, descarga de arranque de 115,9 MiB, SHA-256 `sha256:575b98d0b8bc40ef918bb8cfba1355cc9fa9eb3c2f8a6a33439dea353a3c4502`), 0.5.6-ampere-ada (Image B, Ampere `sm_86` y Ada `sm_89`, descarga de arranque de 147,6 MiB, SHA-256 `sha256:c40a24c735ea169c388ad06e4b750e02617cfddb694f68a3e73c0b78aaebdee4`) y 0.5.4 legacy (Blackwell `sm_120`, RTX 5090, descarga de arranque de 115,9 MiB, SHA-256 `sha256:fba4739bebfb476a9ffd02fa29ed45f01b9b19e96c9492a48da697e9acf8cefc`). Los manifiestos antiguos se mantienen fijados para que las instalaciones existentes sigan arrancando.

## Capacidades
- Distribucion de capas de motor en formato OCI a traves de Hugging Face como espejo.
- Verificacion de integridad por bloques con SHA-256 antes del desempaquetado.
- Seleccion de imagen por arquitectura de GPU: Blackwell (`sm_120`), Ampere (`sm_86`) y Ada (`sm_89`).
- Soporte documentado para GPU de 24 a 72 GB: RTX 5090, RTX PRO 4500/4000/5000, RTX 3090, RTX 3090 Ti, RTX A5000, RTX 4090, RTX A6000 y A40.
- Compatibilidad retroactiva mediante manifiestos antiguos fijados (imagen 0.5.4 legacy).
- No se declaran capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; no disponible.

## Casos de uso
- Aprovisionamiento de entornos Icepick en estaciones con RTX 4090 o A6000: se descarga la imagen 0.5.6-ampere-ada, se verifica el manifiesto SHA-256 `c40a24c7...` y se extraen las capas OCI, con lo que el arranque se limita a una descarga inicial de 147,6 MiB.
- Despliegue en GPU Blackwell (RTX 5090 o RTX PRO 5000): se usa la imagen 0.5.5 para `sm_120` con una descarga de arranque de 115,9 MiB, evitando kernels incompatibles con arquitecturas anteriores.
- Integridad de la cadena de suministro en CI/CD: el pipeline puede comparar el SHA-256 del manifiesto con el valor fijado en el repositorio antes de permitir el arranque, bloqueando capas manipuladas o truncadas.
- Mantenimiento de flotas heterogeneas: un parque mixto de RTX 3090 (Ampere) y RTX 4090 (Ada) puede usar la misma imagen 0.5.6-ampere-ada, mientras que los nodos con RTX 5090 usan la 0.5.5, reduciendo el numero de artefactos a gestionar.
- Replicacion en entornos sin acceso directo a internet: el repositorio de 0,4 GB actua como espejo descargable desde Hugging Face y permite arrancar Icepick en redes internas con la verificacion local activada.
- Continuidad de instalaciones existentes: las instalaciones que ya apuntan al manifiesto 0.5.4 legacy siguen arrancando sin cambios, lo que facilita migraciones graduales a 0.5.5 sin romper nodos en produccion.
- Auditoria de artefactos de despliegue: al publicar los hashes SHA-256 de cada imagen en la model card, un equipo de seguridad puede registrar que version exacta de capas se ejecuto en cada nodo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM: el repositorio declara soporte para GPU de 24 a 72 GB, pero no especifica el consumo de VRAM de ningun modelo concreto porque no distribuye pesos.
- GPU soportadas por imagen: 0.5.5 para Blackwell `sm_120` (RTX 5090, RTX PRO 4500, RTX PRO 4000, RTX PRO 5000); 0.5.6-ampere-ada para Ampere `sm_86` y Ada `sm_89` (RTX 3090, RTX 3090 Ti, RTX A5000, RTX 4090, RTX A6000, A40); 0.5.4 legacy solo para RTX 5090.
- GPU consumer: si, las imagenes cubren RTX 3090, RTX 3090 Ti, RTX 4090 y RTX 5090, todas con 24 GB o mas de VRAM.
- Despliegue: capas OCI gestionadas por Icepick; no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento y red: descarga de arranque de 115,9 MiB (imagenes 0.5.5 y 0.5.4) o 147,6 MiB (0.5.6-ampere-ada); el repositorio completo ocupa 0,4 GB.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Criterio | the1905/icepick-core | Alternativas de pesos abiertos (p. ej. repositorios GGUF/safetensors) |
|---|---|---|
| Contenido | Capas OCI de motor con manifiestos SHA-256 | Pesos de un modelo de lenguaje |
| Parametros | no disponible | Variable segun modelo |
| Contexto | no disponible | Variable segun modelo |
| Verificacion de integridad | SHA-256 por bloques declarado | Habitual en safetensors, no siempre por bloques |
| Restriccion de hardware | Exigida por arquitectura CUDA (`sm_86`, `sm_89`, `sm_120`) | Habitualmente portable entre CPU y GPU |
| Licencia | MIT | Variable |
| Disponibilidad | Hugging Face (0 descargas, 0 likes en el momento de la consulta) | Variable |

No se dispone de modelos comparables directos en la informacion proporcionada; la comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias
- El repositorio no contiene un modelo de lenguaje: no debe evaluarse como tal ni esperarse capacidades de generacion, razonamiento o codigo.
- No se declaran idiomas soportados ni pipeline; los metadatos de la ficha de Hugging Face aparecen vacios en esos campos.
- Las imagenes estan ligadas a arquitecturas CUDA concretas: usar una imagen `sm_120` en una GPU Ampere o Ada, o viceversa, no esta soportado segun la tabla de manifiestos.
- El soporte se limita a GPU de 24 a 72 GB de las familias listadas; no hay informacion sobre GPU de menos VRAM ni sobre ejecucion en CPU.
- La imagen 0.5.4 es legacy y solo cubre RTX 5090; no se recomienda para instalaciones nuevas.
- No se publican benchmarks, latencias ni throughput, por lo que no es posible estimar rendimiento en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta y fue creado el 26 de diciembre de 2026, por lo que no hay evidencia publica de adopcion ni de mantenimiento a largo plazo.
- La licencia MIT permite uso comercial, pero se aplica al contenido del repositorio (capas OCI y manifiestos), no a posibles modelos o servicios que Icepick ejecute por encima.
- La verificacion SHA-256 solo protege la integridad de las capas descargadas; no sustituye una auditoria del contenido ni de la herramienta Icepick que las ejecuta.

## Enlaces
- Hugging Face: https://huggingface.co/the1905/icepick-core
- Sitio de Icepick: https://icepick.mos6581.cc
