# stealth-model/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es el primer modelo Qwen 4 con pesos abiertos, publicado por Alibaba. Se trata de un transformer de tipo mezcla de expertos (MoE) con 56.376.690.560 parámetros totales, de los que solo unos 3B se activan por token, lo que permite ejecutarlo en hardware de consumo repartiendo los expertos entre VRAM y RAM del sistema. El modelo acepta entradas de texto, imagen y vídeo (pipeline image-text-to-text) y declara una ventana de contexto de 1 millón de tokens, además de un modo de razonamiento configurable.

Este repositorio concreto, `stealth-model/Qwen4-35B-A3B-GGUF`, es una cuantización comunitaria en formato GGUF para llama.cpp, publicada por Stealth Models bajo licencia Apache 2.0. Ofrece cinco niveles de cuantización (IQ3_XXS, IQ4_XS, Q4_K_XL, Q5_K_XL y Q8_K_XL) más un proyector multimodal `mmproj-F16`, pensados para cubrir desde Macs de 24 GB hasta GPUs de 48 GB o más. Incluye además una tabla n-gram de 11,5 GB (21,8 GB en Q8_K_XL) que se lee bajo demanda desde SSD y un cabezal de predicción multi-token (MTP) integrado en cada archivo.

Su relevancia actual radica en que acerca un modelo MoE multimodal de contexto millonario a equipos sin GPU de datacenter, con instrucciones de despliegue concretas y parámetros de muestreo recomendados por el autor de la cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), 40 capas de expertos; soporte multimodal (imagen y vídeo) |
| Parámetros totales | 56.376.690.560 (según safetensors); ~35B nominales en el nombre del modelo |
| Parámetros activos | ~3B por token |
| Longitud de contexto | 1.000.000 de tokens (declarado); configuraciones de ejemplo a 128k y 256k |
| Tipos de cuantización | IQ3_XXS, IQ4_XS, Q4_K_XL, Q5_K_XL, Q8_K_XL (GGUF); proyector mmproj-F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos partes por archivo; mmproj-F16.gguf para visión |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas de expertos, de los que una fracción reducida se activa por token (aproximadamente 3B de parámetros activos sobre 56,4B totales). Esta dispersión es la que permite que la mayor parte de los pesos resida en RAM del sistema mientras la GPU mantiene las capas densas y parte de los expertos, con el parámetro `--n-cpu-moe` controlando cuántas capas de expertos quedan en memoria principal. El modelo incorpora un cabezal de predicción multi-token (MTP) en cada archivo GGUF, orientado a acelerar la decodificación especulativa, y una tabla n-gram empaquetada como segundo archivo que llama.cpp consulta bajo demanda desde SSD mediante mmap.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) en la información proporcionada. La model card sí detalla el proceso de cuantización: las cinco variantes se eligieron midiendo la divergencia KL media respecto a BF16 sobre 11 conjuntos de texto (IQ3_XXS 0,076; IQ4_XS 0,053; Q4_K_XL 0,038; Q5_K_XL 0,028; Q8_K_XL 0,017), descartando tamaños inferiores porque la pérdida se dispara (Q2_K_XL 0,096; IQ1_S 0,301).

## Capacidades

- Generación de texto y razonamiento con modo de "thinking" configurable mediante el campo `reasoning_effort` (valores `low`, `high` por defecto, `xhigh`, `off`).
- Entrada multimodal de imagen y vídeo a través del proyector `mmproj-F16.gguf` (pipeline image-text-to-text).
- Contexto largo de hasta 1 millón de tokens, con configuraciones prácticas documentadas a 128k y 256k.
- Predicción multi-token (MTP) integrada para decodificación especulativa.
- Tabla n-gram externa para recuperación de secuencias sin coste de VRAM.
- Compatibilidad con plantillas de chat Jinja (`--jinja`) en llama-server.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente documental de contexto largo: con 1M de tokens declarados, puede ingerir manuales técnicos completos o expedientes extensos y responder preguntas sobre ellos sin trocear el contenido en un pipeline RAG.
- Análisis de vídeo e imagen en local: el proyector `mmproj-F16` permite describir, resumir o extraer información de fotogramas y capturas en un equipo de 24-32 GB, sin depender de APIs en la nube.
- Despliegue en estaciones de trabajo sin GPU de datacenter: con `Q4_K_XL` y `--n-cpu-moe 23` en una GPU de 16 GB con 32 GB de RAM, se obtiene un servidor de inferencia funcional a 128k de contexto para uso interno.
- Prototipado de agentes con razonamiento ajustable: el campo `reasoning_effort` permite bajar el coste computacional en tareas rutinarias (`low`) y subirlo en tareas complejas (`xhigh`) sin cambiar de modelo.
- Procesamiento por lotes en Macs Apple Silicon: con `IQ4_XS` en un Mac de 32-36 GB se puede ejecutar el modelo íntegramente en GPU mediante `iogpu.wired_limit_mb`, útil para tareas de generación y análisis offline.
- Evaluación e investigación de cuantizaciones: los cinco niveles con divergencia KL medida permiten estudiar el compromiso calidad/memoria en un MoE multimodal de forma reproducible.
- Generación de código y texto técnico en local: al ser un modelo de propósito general con contexto amplio, sirve para autocompletado y revisión de código dentro de un IDE conectado a un `llama-server` local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos cuantitativos aportados son las divergencias KL de las cuantizaciones respecto a BF16, medidas por Unsloth sobre 11 conjuntos de texto:

| Cuantización | Divergencia KL media (menor es mejor) | Tamaño descarga | En memoria |
|---|---|---|---|
| IQ3_XXS | 0,076 | 28,7 GB | 17,2 GB |
| IQ4_XS | 0,053 | 32,0 GB | 20,5 GB |
| Q4_K_XL | 0,038 | 36,2 GB | 24,7 GB |
| Q5_K_XL | 0,028 | 43,2 GB | 27,8 GB |
| Q8_K_XL | 0,017 | 62,3 GB | 40,5 GB |
| Q2_K_XL (descartada) | 0,096 | no disponible | no disponible |
| IQ1_S (descartada) | 0,301 | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: entre 17,2 GB (IQ3_XXS) y 40,5 GB (Q8_K_XL) para la parte del modelo en memoria; el proyector de visión añade 0,90 GB.
- GPU recomendadas según el autor: RTX 3090, RTX 4090 y RX 7900 XTX (24 GB) con `IQ4_XS`; RTX 5090 (32 GB) con `Q5_K_XL`; 48 GB o más de VRAM con `Q8_K_XL`.
- Configuraciones híbridas GPU + RAM: una GPU de 8 GB con 32 GB de RAM usa `Q4_K_XL` con `--n-cpu-moe 38` a 128k (40 con `--cpu-moe` a 256k, sin proyector); 12 GB con 32 GB de RAM usa `--n-cpu-moe 31`; 16 GB con 32 GB de RAM usa `--n-cpu-moe 23` (26 a 256k).
- Consumer GPU: sí cabe en GPUs de consumo desde 8 GB de VRAM combinadas con RAM del sistema; en una GPU de 24 GB el modelo entra íntegro con `IQ4_XS` (`--n-cpu-moe 0`).
- Apple Silicon: Mac de 24 GB con `IQ3_XXS`; 32-36 GB con `IQ4_XS`; 48 GB con `Q5_K_XL`; 64 GB o más con `Q8_K_XL`. En Mac puede requerirse `sudo sysctl iogpu.wired_limit_mb` para ampliar el límite de memoria cableada de la GPU.
- Otras plataformas: AMD Strix Halo y NVIDIA DGX Spark con el archivo correspondiente a su memoria, todo en GPU.
- Despliegue: llama.cpp a partir del 3 de diciembre de 2026 (PR #33626), mediante `llama-server`. No se mencionan otras opciones como vLLM, Ollama o TGI en la información disponible.
- Parámetros de muestreo recomendados: `--temp 1.0 --top-p 0.95 --top-k 20 --min-p 0`; con razonamiento desactivado, `--temp 0.7 --top-p 0.8 --top-k 20 --presence-penalty 1.5`.
- Caché KV: los ejemplos usan caché de 8 bits (`-ctk q8_0 -ctv q8_0`).
- Latencia y throughput: no disponibles; el autor advierte que la RAM rápida importa cuando los expertos residen en memoria del sistema.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento de Qwen4-35B-A3B ni de modelos alternativos que permitan una comparación rigurosa de parámetros, contexto y benchmarks.

## Limitaciones y advertencias

- Los 35B del nombre no coinciden con los 56.376.690.560 parámetros totales registrados en safetensors; conviene verificar el dato antes de dimensionar infraestructura.
- El contexto de 1M de tokens es una capacidad declarada; las configuraciones prácticas documentadas llegan a 128k y 256k, y a 256k con GPU de 8 GB hay que renunciar al proyector de visión.
- Las estimaciones de `--n-cpu-moe` se derivaron de las cabeceras GGUF, no de ejecuciones reales; el propio autor recomienda ajustar al alza si falta memoria.
- El modelo requiere llama.cpp del 3 de diciembre de 2026 o posterior; versiones anteriores no soportan Qwen 4.
- La tabla n-gram ocupa 11,5 GB adicionales (21,8 GB en Q8_K_XL) en disco y depende de lectura desde SSD, lo que puede degradar la latencia en almacenamiento lento.
- `reasoning_effort` debe enviarse como campo de primer nivel en la petición; dentro de `chat_template_kwargs` llama-server devuelve error.
- Idiomas soportados no documentados: riesgo de rendimiento desigual fuera de los idiomas principales del modelo base.
- Sesgos conocidos y tasa de alucinación: no disponibles en la información proporcionada.
- Licencia Apache 2.0 en la cuantización, heredada del modelo base; permite uso comercial, pero conviene revisar los términos del modelo original Qwen/Qwen4-35B-A3B.
- Repositorio comunitario con 1 like y sin validación independiente de benchmarks: tratar los datos de la model card como afirmaciones del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stealth-model/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pull request de soporte Qwen 4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Sitio del autor de la cuantización: https://stealthmodels.com
