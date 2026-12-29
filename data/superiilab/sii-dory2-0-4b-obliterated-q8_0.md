# superiilab/Sii-Dory2.0-4B-OBLITERATED-Q8_0

## Resumen

Sii-Dory2.0-4B-OBLITERATED-Q8_0 es una "Sii Capsule" publicada por superiilab: un paquete de restauración diferencial y firmado criptográficamente que reconstruye, byte a byte, el fichero GGUF cuantizado en Q8_0 que balllvin publicó en su repositorio Dory2.0-4B-OBLITERATED-GGUF. No se trata de un modelo nuevo ni de un reentrenamiento, sino de un artefacto de distribución: la cápsula ocupa 354,87 MB y, aplicada sobre la base Q8_0 de niruai (4,39 GB), regenera el GGUF de 4,39 GB verificando su SHA-256 frente al original del editor.

El modelo subyacente es una variante de 4.000 millones de parámetros de la familia NVIDIA Nemotron Labs Dory2.0, en el formato de pesos GGUF y cuantización Q8_0. La relevancia de esta publicación es logística más que algorítmica: reduce un 91,91 % la descarga en variantes de 4 bits/8 bits cuando el usuario ya dispone de la base compatible, permite verificar la integridad del binario mediante firma Ed25519 y recibos SHA-256, y facilita la distribución por BitTorrent.

La ficha que sigue describe tanto la cápsula como el modelo resultante, distinguiendo qué datos proceden de la model card de superiilab y cuáles no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Nemotron Labs Dory2.0 4B; familia y detalles internos no documentados en la información disponible) |
| Parametros totales | 4B (según nomenclatura del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (esta variante); el repositorio hermana incluye Q4_K_M |
| Idiomas soportados | no disponibles |
| Licencia | openmdw-1.1 (etiquetada como "other" con license_name openmdw-1.1) |
| Formato de pesos | GGUF (Q8_0); la cápsula usa el formato propietario .siic y un recibo .siit |

Datos adicionales del artefacto: tamaño del repo 0,4 GB; fichero de cápsula de 354.871.908 bytes; GGUF restaurado de 4.386.247.712 bytes; base niruai de 4.386.247.392 bytes. SHA-256 de la cápsula: e9fe6697d72be65cf0db4fe53b6c2fcfe746e3bef326168e86d58cbeb4359b97. SHA-256 del GGUF restaurado: b67665408e92265a1a7a5a71cfa2e7d0521480fe9d185659c47741aa0fdf973f.

## Arquitectura y entrenamiento

La información proporcionada no documenta la arquitectura interna del modelo Dory2.0 4B, su número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La model card de la cápsula se limita a remitir al modelo original de NVIDIA Nemotron Labs y al GGUF de balllvin, indicando únicamente que es una relación de cuantización ("base_model_relation: quantized").

Como artefacto técnico, la cápsula implementa una restauración diferencial verificable: utiliza un algoritmo de delta para recomponer el GGUF a partir de la base Q8_0 compatible (niruai), valida la firma Ed25519 del recibo y compara el resultado con el SHA-256 del editor original. El autor informa de un tiempo de restauración de 12,40 segundos en un M1 Pro con la base ya descargada, excluyendo el tiempo de descarga. El requisito de ejecución es un runtime compatible con Dory2.0 (se cita una revisión concreta de llama.cpp, commit c7a2009584dce855eb7dece379010e89f1ceb521) y la herramienta Sii Unfold v0.5.1 para macOS sobre Apple Silicon.

## Capacidades

- Capacidades del modelo Dory2.0 4B en sí: no disponibles en la información proporcionada.
- Distribución diferencial: descarga del 91,91 % menos frente al GGUF independiente cuando ya se dispone de la base Q8_0 compatible.
- Verificación de integridad: firma Ed25519 del recibo y comprobación SHA-256 del fichero restaurado frente al SHA-256 publicado por el editor.
- Recuperación de la base: Sii Unfold puede descargar automáticamente la base niruai Q8_0 exacta si no está presente.
- Compatibilidad con Apple Silicon: flujo de restauración probado en M1 Pro.
- Distribución alternativa: espejos propios, descarga directa y BitTorrent (magnet y fichero .torrent).
- Ejecución local: el GGUF restaurado se abre con runtimes compatibles con Dory2.0 (llama.cpp revisado por el autor).
- Tool calling, agentes, multilingüismo, modo thinking o multimodalidad: no disponibles en la información proporcionada.

## Casos de uso

- Distribución verificable de GGUF en equipos con poco ancho de banda: un usuario que ya tiene el GGUF Q8_0 base de niruai descarga 354,87 MB en lugar de 4,39 GB y obtiene el binario exacto de balllvin, con un 91,91 % menos de transferencia.
- Auditoría de procedencia en pipelines de MLOps: el recibo firmado y la comprobación SHA-256 permiten demostrar en CI que el modelo desplegado coincide bit a bit con el publicado por el editor original, antes de servir inferencias.
- Servicios de modelos en redes restringidas o air-gapped: la cápsula y la base se pueden transferir por separado, con verificación criptográfica en destino y sin depender de un único origen.
- Espejos comunitarios y distribución P2P: los enlaces magnet y los torrente permiten replicar el artefacto entre pares, útil para colectivos que quieran mantener copias redundantes de modelos GGUF.
- Desarrollo y evaluación local en macOS: con Sii Unfold y un Mac Apple Silicon con memoria suficiente para el modelo completo, se restaura en unos 12,4 segundos (M1 Pro, base disponible) y se abre con el runtime de llama.cpp compatible con Dory2.0.
- Gestión de almacenamiento en flotas de equipos: compartir una única base Q8_0 entre varias variantes (el autor documenta cuatro releases Q8_0 que, con la base, suman 5,29 GB frente a 17,55 GB en descargas independientes) reduce el espacio total y el tráfico de descarga.
- Integración en catálogos y exploradores de modelos: el enlace al Space Sii-Capsule-Explorer permite comprobar si la base que ya se tiene coincide con la esperada antes de descargar la cápsula.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento medido que aparece es el tiempo de restauración: 12,40 segundos en un M1 Pro con la base disponible, excluyendo la descarga, con variación en función del almacenamiento y el hardware.

## Requisitos de hardware

- VRAM/RAM para inferencia: no disponible de forma explícita; el GGUF Q8_0 restaurado pesa 4,39 GB, por lo que el runtime necesita memoria suficiente para cargar el modelo completo.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; la documentación disponible se centra en Apple Silicon (prueba con M1 Pro para la restauración).
- Plataformas de despliegue: Sii Unfold v0.5.1 (macOS Apple Silicon) para restaurar; runtime compatible con Dory2.0 para inferencia, con una revisión concreta de llama.cpp como referencia. No se mencionan vLLM, Ollama ni TGI.
- Almacenamiento: hay que prever espacio para la base (4,39 GB), el GGUF restaurado completo (4,39 GB) y ficheros temporales. El conjunto de cuatro variantes Q8_0 con una base compartida ocupa 5,29 GB.
- Latencia/throughput de inferencia: no disponible. El único dato temporal es el de restauración (12,40 s en M1 Pro).
- Nota de instalación: el flujo del autor incluye ejecutar un script de instalación remoto (`curl -fsSL https://superii.site/install-unfold.sh | sh`) tras registrarse en superii.site, lo que conviene revisar antes de ejecutar en entornos de producción.

## Comparativa con modelos similares

No hay datos de arquitectura, contexto ni benchmarks del modelo base en la información proporcionada, por lo que la comparación se limita a los artefactos de distribución disponibles.

| Artefacto | Formato | Descarga | Licencia | Notas |
|---|---|---|---|---|
| Sii-Dory2.0-4B-OBLITERATED-Q8_0 (esta cápsula) | .siic + base niruai Q8_0 | 354,87 MB con base; 4,74 GB con base incluida | openmdw-1.1 | Restauración verificada por SHA-256; requiere Sii Unfold y macOS Apple Silicon |
| Dory2.0-4B-OBLITERATED-GGUF (balllvin, standalone) | GGUF Q8_0 | 4,39 GB | no disponible en la información | Fichero original que la cápsula reproduce; descarga directa sin dependencia de base |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF (niruai, base) | GGUF Q8_0 | 4,39 GB | no disponible en la información | Base compatible necesaria para la restauración diferencial |
| Variantes Q4_K_M del mismo modelo | GGUF Q4_K_M | no disponible | no disponible | Usan una base distinta a la de las Q8_0 |

En términos de tamaño de descarga, la cápsula es claramente inferior a las alternativas cuando la base ya está presente; en un primer despliegue con un único modelo, el GGUF independiente es de menor tamaño (4,39 GB frente a 4,74 GB).

## Limitaciones y advertencias

- El repositorio no contiene pesos de un modelo funcional: contiene un delta .siic. Sin la base Q8_0 exacta de niruai (hash verificado por el instalador) no se puede reconstruir el GGUF.
- Dependencia de plataforma: el flujo documentado de restauración requiere macOS sobre Apple Silicon y Sii Unfold v0.5.1. El soporte en Windows, Linux o ARM genérico no está documentado.
- Dependencia de terceros: la instalación remite a una cuenta gratuita de superii.site y a un script de instalación servido por ese dominio; conviene auditar ambos antes de usarlo en producción.
- Finalidad de la obra: la cápsula es un mecanismo de distribución y verificación, no una mejora del modelo. No aporta datos sobre capacidades, sesgos, calidad de razonamiento o rendimiento del modelo Dory2.0 4B.
- No hay información sobre sesgos, riesgo de alucinación, cobertura idiomática, longitud de contexto ni restricciones internas del modelo base en la información proporcionada.
- Licencia: la model card declara openmdw-1.1 con etiqueta "other". Los términos deben revisarse en el fichero LICENSE del repositorio antes de cualquier uso comercial, y también la licencia del modelo original de NVIDIA y del GGUF de balllvin, que no están detalladas aquí.
- El tamaño del GGUF restaurado (4.386.247.712 bytes) difiere en 320 bytes del de la base (4.386.247.392 bytes), aunque el par base+cápsula está verificado por SHA-256 en la model card.
- La distribución por BitTorrent comparte la dirección IP con los pares y puede consumir ancho de banda de subida.
- Uso de la terminología: la model card menciona la etiqueta "lossless" para referirse a la restauración sin pérdidas del fichero original; no implica que la cuantización Q8_0 sea sin pérdidas respecto a los pesos originales del modelo.
- Para abrir el GGUF hace falta un runtime compatible con Dory2.0; la model card cita una revisión concreta de llama.cpp y advierte de que el número de bucles (loop count) es un ajuste del runtime.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/superiilab/Sii-Dory2.0-4B-OBLITERATED-Q8_0
- Descarga de la cápsula: https://huggingface.co/superiilab/Sii-Dory2.0-4B-OBLITERATED-Q8_0/resolve/main/Dory2.0-4B-OBLITERATED-Q8_0.siic?download=true
- Fichero de licencia: https://huggingface.co/superiilab/Sii-Dory2.0-4B-OBLITERATED-Q8_0/blob/main/LICENSE
- Explorador de cápsulas (Space): https://huggingface.co/spaces/superiilab/Sii-Capsule-Explorer#Dory2.0-4B-niruai-Q8_0
- Colección con las diez cápsulas Dory: https://huggingface.co/collections/superiilab/sii-capsules-dory20-4b-6b337873953674de8f5d79f0
- Página del release y chat local: https://superii.site/models/releases/sii/Dory2.0-4B-OBLITERATED-Q8_0
- Modelo original de NVIDIA Nemotron Labs (enlace truncado en la model card): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs
- GGUF base niruai (commit citado): https://huggingface.co/niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/tree/6f16393cbbf5ad26a29b52dbc61e57852aaeac87
- Fichero base Q8_0: https://huggingface.co/niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/resolve/6f16393cbbf5ad26a29b52dbc61e57852aaeac87/Dory2.0-4B-Q8_0.gguf
- GGUF original de balllvin (commit citado): https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED-GGUF/tree/1df44e114d394e3acfa081487f5ceb88f75ce047
- GGUF original standalone: https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED-GGUF/resolve/1df44e114d394e3acfa081487f5ceb88f75ce047/Dory2.0-4B-OBLITERATED-Q8_0.gguf
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Runtime llama.cpp probado (revisión citada): https://github.com/shan18/llama.cpp/tree/c7a2009584dce855eb7dece379010e89f1ceb521
- Recibo firmado original: https://superii.site/torrents/Dory2.0-4B-Q8_0/Dory2.0-4B-OBLITERATED-Q8_0.siit
- Clave pública Ed25519: https://superii.site/keys/superii_ed25519.pk
- Recibos verificados: https://huggingface.co/datasets/superiilab/Sii-Verified-Receipts
- Catálogo y BitTorrent: https://superii.site/torrent#Dory2.0-4B-OBLITERATED-Q8_0
- Descarga directa alternativa: https://superii.site/receive?item=Dory2.0-4B-OBLITERATED-Q8_0
- Magnet: https://superii.site/receive?item=Dory2.0-4B-OBLITERATED-Q8_0&mode=magnet
- Fichero torrent: https://superii.site/receive?item=Dory2.0-4B-OBLITERATED-Q8_0&mode=torrent
