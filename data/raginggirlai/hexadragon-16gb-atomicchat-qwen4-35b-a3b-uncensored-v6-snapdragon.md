# RagingGirlAI/HexaDragon-16GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon

## Resumen

HexaDragon-16GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon es una cuantizacion GGUF de AtomicChat-Qwen4-35B-A3B-Uncensored-v6, un modelo de lenguaje multimodal de arquitectura Qwen4 MoE con 35.000 millones de parametros totales (3.000 millones activos), que el autor, RagingGirlAI, comprime para que quepa en equipos con 16 GB de memoria, en particular portatiles con Qualcomm Snapdragon X. Solo la compresion y el empaquetado son del autor; el modelo base es de Atomic Chat.

El modelo esta orientado a inferencia local on-device sobre Linux y ARM64, y emplea una receta de cuantizacion denominada RSI (recursive self-improvement), tomada del build `RSI16-486` de HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon. Se publica bajo licencia Apache 2.0 y soporta entrada de imagen, texto y chat conversacional.

La relevancia de esta publicacion reside en su tamano: con una ventana de contexto de 32.768 tokens y un formato IQ2_S de 2 bits que reduce el modelo a unos 23 GB divididos en dos ficheros, el autor afirma que la inferencia puede ejecutarse en una maquina con 16 GB de RAM mas almacenamiento SSD, siempre que la tabla de n-gramas permanezca en disco. A fecha de la ficha el repositorio no registra descargas ni me gusta, y los resultados de benchmarks no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (mixture of experts), multimodal (image-text-to-text) |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el nombre del modelo indica 35B totales |
| Parametros activos | A3B: aproximadamente 3.000 millones por token (segun nomenclatura) |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo con `-c 32768`) |
| Tipos de cuantizacion | GGUF IQ2_S (2 bits) para el modelo principal; Q8_0 para el proyector de vision; borrador de 2,0 bits en formato `.hd16` |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp b13489 o superior), dividido en 2 shards; mmproj GGUF para vision |

## Arquitectura y entrenamiento

El modelo base es un Qwen4 de arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura A3B. Segun los metadatos del Hub los pesos suman 55.518.065.792 parametros, cifra que no coincide con el nombre y que conviene verificar contra la model card original. El autor indica que el modelo ha sido sometido a abliteration y viene sin salvaguardas de contenido. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni sobre innovaciones en atencion o decodificacion distintas de la decodificacion por borrador que implementa el motor propio.

La cuantizacion se realizo con una receta generada mediante RSI (recursive self-improvement): un agente construye una version, la mide, aprende y construye la siguiente. El build concreto aplicado es `RSI16-486`, tomado de Chiseled-Snapdragon; el autor aclara que esta variante no tiene RSI propia porque es tecnicamente el mismo modelo. Los archivos son GGUF estandar para llama.cpp, pero el repositorio incluye ademas un motor propio, `engine-omarchy`, que lee los GGUF de `engine-omarchy-v2` y usa CPU y NPU de Snapdragon X de forma conjunta en Linux (probado sobre Omarchy), con un modelo borrador (`mtp-HexaDragon-Qwen4-35B-A3B-Chiseled-2.0-bits.hd16`) que predice tokens siguientes para acelerar la generacion.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Entrada de imagen y texto conjunta (pipeline `image-text-to-text`), mediante el proyector `mmproj-Qwen4-35B-A3B-Q8_0.gguf`.
- Inferencia local en equipos Snapdragon X con 16 GB de memoria y Linux ARM64.
- Compatibilidad con llama.cpp (b13489 o superior) y con el motor propio `engine-omarchy`.
- Modo sin censura (uncensored/abliterated) declarado por el autor.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes o razonamiento multi-paso, ni modos de think o audio.

## Casos de uso

- Asistente conversacional local en portatil Snapdragon X: el modelo puede ejecutarse en 16 GB de RAM usando `llama-server` con `--lazy-mode on`, compatible con Linux ARM64 y sin depender de la nube.
- Analisis de documentos con imagenes: gracias al proyector de vision (Q8_0, 0,6 GB) se pueden hacer preguntas sobre capturas, diagramas o documentos escaneados desde el equipo local.
- Procesamiento de texto en chino e ingles: util en tareas bilingues de resumen, traduccion o clasificacion en entornos de investigacion.
- Desarrollo y pruebas de tecnicas de cuantizacion: los archivos IQ2_S y la receta RSI documentada sirven como referencia para experimentar con compresion extrema de modelos MoE.
- Experimentacion con motores on-device: `engine-omarchy-v2` permite evaluar el uso conjunto de CPU y NPU en Snapdragon, y ademas de la decodificacion especulativa con el borrador de 2,0 bits.
- Exploracion de modelos sin salvaguardas para investigacion de seguridad y estudios de contenido que requieren respuestas sin filtros, con la advertencia de los riesgos de contenido ofensivo.
- Inferencia en entornos sin GPU: al estar empaquetado como GGUF para llama.cpp, permite desplegar un modelo de 35B totales en hardware modesto con SSD para el almacenamiento de la tabla de n-gramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las mediciones completas se hicieron con la variante Chiseled y que esta version solo se comprobo brevemente. Como dato operativo, el autor mide 3,1 GB de RAM fija en Linux y recomienda mantener la tabla de n-gramas en SSD (`--lazy-mode on`) porque ocupa 11,5 de los 24,0 GB del repositorio.

## Requisitos de hardware

- Memoria: 3,1 GB de RAM fijos medidos en Linux; el fichero principal (11,6 GB) se carga en RAM en la medida en que haya espacio, y el resto se lee desde SSD.
- Almacenamiento: repositorio de 24,0 GB, de los cuales 11,5 GB corresponden a la tabla de n-gramas, que debe permanecer en SSD.
- GPU/NPU: orientado a Qualcomm Snapdragon X con 16 GB (CPU mas NPU mediante `engine-omarchy` en Linux ARM64). No se especifican GPUs discretas (A100, H100, RTX 4090) en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: llama.cpp (b13489 o superior, `llama-server`), `engine-omarchy-v2` (formato GGUF) y `engine-omarchy-v1` (formato propio, usa el build RSI16-335 de Chiseled). La variante para Windows (`engine-windows`) esta vacia y el autor pide colaboradores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| HexaDragon-16GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon | 35B totales / 3B activos (segun nombre); 55,5B segun metadatos | 32.768 | GGUF IQ2_S + mmproj | Apache 2.0 | Cuantizacion RSI, motor Snapdragon |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / 3B activos | no disponible | GGUF | Apache 2.0 | Modelo base original de Atomic Chat |
| RagingGirlAI/HexaDragon-32GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon | misma base | no disponible | GGUF | Apache 2.0 | Variante para equipos con 32 GB de memoria |
| RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon | misma base | no disponible | GGUF/formato propio | Apache 2.0 | Build de referencia de la receta RSI16 |

## Limitaciones y advertencias

- El autor declara que el modelo es uncensored y carece de salvaguardas: las respuestas pueden ser incorrectas, ofensivas o dañinas.
- Riesgo de alucinacion no evaluado en la informacion disponible; al proceder de un modelo abliterated, la fiabilidad de respuestas factuales no esta garantizada.
- Idiomas limitados a ingles y chino; no hay soporte declarado de espanol.
- El rendimiento real puede degradarse al leer desde SSD las partes del modelo que no caben en RAM; el autor lo advierte explicitamente.
- La incompatibilidad entre motores es un riesgo: `engine-omarchy-v1` usa un formato propio y no lee este GGUF; `engine-windows` no existe aun.
- El repositorio no tiene descargas ni me gusta, por lo que no hay evidencia comunitaria de su estabilidad; las mediciones de RAM son del autor.
- La discrepancia entre el nombre (35B) y los metadatos del Hub (55,5B parametros) requiere verificacion antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el aviso de contenido sin filtros traslada la responsabilidad al desplegador.

## Enlaces

- Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Variante 32 GB: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon
- Build Chiseled de referencia: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Atomic Chat: https://atomic.chat
- Omarchy (Linux): https://omarchy.org
- Licencia: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon/blob/main/LICENSE
- NOTICE: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon/blob/main/NOTICE
- Motor engine-omarchy-v2: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon/tree/main/engine-omarchy-v2
- Motor engine-omarchy-v1: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon/tree/main/engine-omarchy-v1
- Motor engine-windows: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon/tree/main/engine-windows
- Foro de discusion: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon/discussions
