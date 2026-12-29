# TeamIDE/Kokoro-82M-Moltra

## Resumen

Kokoro-82M-Moltra es un paquete de inferencia para texto a voz (TTS) publicado por TeamIDE bajo el identificador `TeamIDE/Kokoro-82M-Moltra`. Se trata de una conversión sin cambios de pesos del modelo base `hexgrad/Kokoro-82M` (v1.0, revisión `f3ff3571791e39611d31c381e3a41a3af07b4987`), empaquetado en un único archivo `.ingot` que Moltra lee directamente. El paquete agrupa el checkpoint de 81,8 millones de parámetros en F32, los 54 packs de voces, el `config.json` y los léxicos de pronunciación en inglés de `hexgrad/misaki` convertidos a un GGUF intermedio de 384.897.408 bytes, almacenado en Ingot versión 7 con un tamaño de 384.963.704 bytes.

Su relevancia es de infraestructura más que de investigación: permite ejecutar la síntesis de voz de Kokoro en la CPU de un Mac o en un die de NVIDIA Tesla K80 mediante Moltra, con salida de audio mono a 24 kHz y una interfaz HTTP `POST /v1/audio/speech`. Al no modificar los pesos —cada tensor del GGUF es idéntico byte a byte al checkpoint original—, la calidad de voz corresponde exactamente a la del modelo de hexgrad, mientras que el aporte de este repo es la portabilidad, el empaquetado y la integración con el runtime.

La licencia es Apache 2.0, la misma del modelo original, su código y los léxicos de misaki. Los idiomas no están declarados en los metadatos del repo, pero la model card indica soporte de inglés con voces americanas y británicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base hexgrad/Kokoro-82M) |
| Parametros totales | 81,8 millones (81.8 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos F32 sin cuantizar (Ingot version 7 los almacena sin codificar) |
| Idiomas soportados | ingles americano y britanico segun la model card; metadatos de idioma no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF dentro de un archivo Ingot (`.gguf.ingot`) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base Kokoro-82M en la información proporcionada: no se indican tipo de red, composición del dataset de entrenamiento, número de tokens vistos, ni si se aplicó RLHF, DPO o alguna técnica de alineamiento posterior. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

Lo que sí está documentado es la cadena de conversión de este repo: `moltra-convert kokoro` transforma el checkpoint `kokoro-v1_0.pth` (sha256 `496dba118d1a58f5f3db2efc88dbdc216e0483fc89fe6e47ee1f2c53f18ad1e4`), sus 54 voice packs, el `config.json` (sha256 `5abb01e2403b072bf03d04fde160443e209d7a0dad49a423be15196b9b43c17f`) y los léxicos de pronunciación de `hexgrad/misaki` (commit `fba12365`) en un GGUF, que después se empaqueta como Ingot. El archivo `.ingot` se decodifica al GGUF canónico `kokoro-82m.gguf` (384.897.408 bytes, sha256 `bd422788aafc1e1e582e37cddb1a60f022a150c1ba316174d2934d8997ef862a`). No hay reentrenamiento, afinado ni modificación de ningún tensor.

## Capacidades

- Síntesis de voz a partir de texto (pipeline `text-to-speech`), con salida de audio mono a 24 kHz.
- 54 packs de voces integrados en el paquete.
- Voces de inglés americano y británico, según la model card.
- Léxicos de pronunciación en inglés embebidos (hexgrad/misaki), lo que permite resolver pronunciaciones sin dependencias externas.
- Inferencia en CPU de Mac y en un die de NVIDIA Tesla K80 mediante Moltra.
- Interfaz de línea de comandos: `moltra speak --model kokoro-82m.gguf.ingot --voice af_heart --text "Hello." --out hello.wav`.
- Interfaz HTTP local: `POST /v1/audio/speech` en Moltra Local.
- No se documentan capacidades de clonación de voz, multilingüismo adicional, control de emoción ni tool calling.

## Casos de uso

- Generación de audio para maquetas en un Mac: el modelo corre en CPU con Moltra y permite producir narraciones de prueba sin GPU, usando los 54 packs de voces para comparar timbres antes de elegir uno definitivo.
- Servicio local de TTS en un servidor con Tesla K80: el paquete está explícitamente orientado a un die K80, de modo que hardware antiguo y fuera de soporte de los runtimes modernos puede seguir ofreciendo síntesis de voz vía `POST /v1/audio/speech`.
- Lectura de avisos y notificaciones en aplicaciones de escritorio para macOS: el pipeline local evita el envío de texto a un servicio en la nube y elimina la dependencia de conectividad.
- Generación de guiones locutados para vídeos internos y documentación en inglés: los léxicos de pronunciación embebidos reducen errores en siglas y nombres propios con pronunciación irregular.
- Prototipado de asistentes de voz en inglés: la API HTTP compatible por JSON facilita encadenar un LLM local y el motor de TTS con llamadas HTTP a `POST /v1/audio/speech`.
- Empaquetado reproducible para auditoría: al ser un fichero único con sha256 público y pesos idénticos bit a bit al checkpoint de hexgrad, sirve para despliegues en entornos con verificación de integridad de artefactos.
- Voz para herramientas de accesibilidad en inglés: la inferencia en CPU permite leer contenido en pantalla en equipos sin acelerador dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Tampoco se ofrecen cifras de latencia, throughput o MOS (mean opinion score) para este paquete.

## Requisitos de hardware

- Almacenamiento: el archivo `.ingot` ocupa 384.963.704 bytes (aproximadamente 0,4 GB), lo que coincide con el tamaño del repositorio declarado.
- Memoria: los pesos son F32 (81,8 millones de parámetros), de modo que el peso en crudo ronda los 327 MB; el resto hasta 385 MB corresponde a voice packs, config y léxicos. La memoria de trabajo adicional depende del runtime y no está cuantificada en la información disponible.
- GPU: el paquete está declarado para un die de NVIDIA Tesla K80 y para CPU de Mac. No hay cifras publicadas para otras GPU.
- Consumo (consumer GPU): cabe en cualquier GPU con al menos 1 GB de VRAM libre por el tamaño de los pesos, aunque el repo no declara soporte ni rendimiento para tarjetas de consumo.
- Despliegue: Moltra (CLI `moltra speak` y servidor Moltra Local con `POST /v1/audio/speech`) y lectura directa del GGUF por parte de Moltra. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Kokoro-82M-Moltra (este repo) | 81,8 M | no disponible | GGUF en Ingot | Apache 2.0 | Publicado por TeamIDE; 0 descargas y 0 likes en el momento de la ficha |
| hexgrad/Kokoro-82M | 81,8 M | no disponible | checkpoint PyTorch y GGUF | Apache 2.0 | Modelo base original (v1.0, revisión `f3ff357...`); mismo contenido de pesos |

No se han identificado otros modelos comparables en la información disponible. Conviene subrayar que este repo no es un modelo alternativo a Kokoro-82M, sino la misma red con otro formato de distribución.

## Limitaciones y advertencias

- No hay datos sobre sesgos de las voces ni sobre comportamiento con texto fuera de dominio.
- Riesgo de alucinación y de pronunciación incorrecta en nombres propios fuera de los léxicos de misaki: la información disponible no cuantifica la tasa de error.
- Idioma limitado al inglés americano y británico según la model card; no se declaran otros idiomas. Los metadatos del repositorio figuran como "no disponibles", por lo que no se puede verificar automáticamente el listado.
- No se especifica la longitud máxima de texto por petición ni la gestión de entradas largas.
- El modelo es un finetune/empaquetado de hexgrad/Kokoro-82M: cualquier limitación, restricción o término del modelo base aplica igual, pero el repo no las reproduce en su model card.
- Licencia Apache 2.0 (la del modelo original, su código y los léxicos de misaki); se permite uso comercial bajo los términos de Apache 2.0, pero la model card no detalla restricciones adicionales sobre las voces.
- Repositorio sin tracción (0 descargas, 0 likes) y con fecha de creación y actualización en 2026-12-29: no existe evidencia pública de uso en producción ni de revisión independiente del empaquetado. Conviene validar el sha256 del `.ingot` antes de desplegarlo.
- No se documenta el soporte en runtimes distintos de Moltra, por lo que la portabilidad a llama.cpp u otros motores GGUF no está garantizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TeamIDE/Kokoro-82M-Moltra
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Léxicos de pronunciación: https://github.com/hexgrad/misaki
- Formato Ingot: https://github.com/dcherrera/Ingot
- Runtime Moltra: https://github.com/dcherrera/Moltra
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
