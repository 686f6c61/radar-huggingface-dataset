# surinatheworld/JVR

## Resumen

JVR es un paquete de traducción de manga japonés a vietnamita distribuido como repositorio de pesos GGUF derivados de la familia Gemma 4 de Google. Lo publica el usuario surinatheworld y no constituye un ajuste fino: los pesos son los originales de Gemma 4 en formato GGUF de Unsloth, y el valor añadido reside en los prompts, perfiles y configuraciones específicos para diálogo de cómic. Se ofrece en tres variantes (JVR 9 Quality, JVR 7 y JVR 7 Lite) construidas sobre modelos base distintos: Gemma 4 12B QAT, Gemma 4 26B-A4B (MoE) y Gemma 4 E4B QAT.

El modelo resuelve la traducción de bocadillos de manga del japonés al vietnamita en local, sin depender de servicios en la nube, integrándose con la aplicación de escritorio Lilyzono para Windows o con llama.cpp mediante herramientas del repositorio lilyzono-rs/JVR. Es relevante porque demuestra cómo un modelo generalista de Google, sin reentrenamiento, puede especializarse en una tarea concreta mediante ingeniería de prompts y perfiles de inferencia bien calibrados, con licencia Apache-2.0 y ejecución en equipos de consumo.

La arquitectura subyacente es la de Gemma 4 (transformer con atención estándar en las variantes densas y mezcla de expertos en la 26B-A4B), con ventanas de contexto propias de la familia Gemma 4. El repositorio ocupa 30,5 GB e incluye pesos cuantizados en GGUF, perfiles JSON y sumas de verificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4); variante MoE en JVR 7 (Gemma 4 26B-A4B) |
| Parametros totales | 25.233.142.046 (metadatos del Hub, agregado del repo); por variante: JVR 9 Quality sobre 12B, JVR 7 sobre 26B-A4B, JVR 7 Lite sobre E4B |
| Parametros activos | No disponible con detalle; JVR 7 usa Gemma 4 26B-A4B (MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_XL (JVR 9 Quality y JVR 7 Lite), Q4_K_M (JVR 7); origen QAT q4_0 en el modelo base 12B |
| Idiomas soportados | Japones (ja), ingles (en), vietnamita (vi) |
| Licencia | Apache-2.0 (los metadatos internos del GGUF conservan la etiqueta "gemma") |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

JVR no entrena pesos nuevos: reempaqueta los GGUF de Unsloth derivados de Google Gemma 4 (12B QAT, E4B QAT y 26B-A4B) y añade perfiles de prompt y parámetros de muestreo optimizados para traducción de diálogo de manga. Las variantes se diferencian por el modelo base: JVR 9 Quality usa Gemma 4 12B QAT en Q4_K_XL repartido en cuatro partes GGUF (6,7 GB totales), JVR 7 Lite usa Gemma 4 E4B QAT en Q4_K_XL (4,2 GB) y JVR 7 usa Gemma 4 26B-A4B en Q4_K_M (16,9 GB). El modelo 26B-A4B es una arquitectura de mezcla de expertos con un subconjunto de parámetros activos por token, lo que explica su mayor tamaño en disco pero una huella de cómputo menor que un denso equivalente.

No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni procesos de RLHF o DPO, porque el autor no ha realizado ajuste alguno. Las innovaciones destacables son de tipo operativo: JVR 9 Quality recibe las líneas cercanas de páginas ya traducidas para mantener coherencia de nombres y tratamientos; JVR 7 razona hasta 768 tokens antes de escribir (modo que eleva la puntuación de 7,41 a 8,25 en la evaluación del autor); JVR 7 Lite identifica el hablante de cada bocadillo en lugar de razonar extensamente, reduciendo la generación de 25.609 a 3.998 tokens en 32 páginas.

## Capacidades

- Traducción de diálogo de manga del japonés al vietnamita, con prompts específicos para bocadillos y contexto de escena.
- Traducción inglés a vietnamita con JVR 7 en la herramienta offline, aunque solo probada de forma exploratoria.
- Razonamiento previo a la traducción en JVR 7 (hasta 768 tokens de cadena de pensamiento antes de emitir la traducción).
- Identificación del hablante por bocadillo en JVR 7 Lite.
- Coherencia entre páginas mediante contexto de líneas previas en JVR 9 Quality.
- Integración con la aplicación Lilyzono para Windows, que detecta y lee el texto japonés y delega la traducción en JVR.
- Ejecución offline con llama.cpp y herramientas del repositorio lilyzono-rs/JVR.
- Soporte de nombres y términos personalizados que Lilyzono pasa al modelo para mantener consistencia terminológica.
- Capacidades generales heredadas de Gemma 4 (generación de texto, conversación, multilingüismo ja/en/vi), aunque el repo está orientado a traducción.

## Casos de uso

- Traducción de manga para escaneo amateur: el flujo Lilyzono detecta el texto japonés en las páginas y JVR traduce cada bocadillo; JVR 9 Quality aporta contexto de las líneas previas para mantener formas de tratamiento coherentes entre páginas de una misma escena.
- Localización profesional con revisión humana: JVR 7 con razonamiento de hasta 768 tokens sirve como primera pasada de alta calidad (8,25/10 en la evaluación del autor) que un traductor revisa antes de publicar, reduciendo el tiempo de borrador.
- Edición en equipos modestos: JVR 7 Lite (4,2 GB, 8 GB de RAM) permite traducir manga en portátiles sin GPU dedicada, con un coste de ~4.000 tokens por 32 páginas.
- Integración en pipelines de publicación: mediante llama.cpp y los scripts de lilyzono-rs/JVR, se puede automatizar la traducción por lotes de capítulos completos en un servidor sin conexión a internet.
- Traducción de doujinshi y obras indie con vocabulario específico: los nombres y términos configurados en Lilyzono se inyectan en el prompt, manteniendo consistencia en sagas con muchos personajes.
- Evaluación comparativa de traducción automática: el repo incluye perfiles y metodología de puntuación con un evaluador automático, útil para investigadores que quieran reproducir o comparar configuraciones de prompt sobre Gemma 4.
- Despliegue en estaciones de trabajo con 24 GB de VRAM: JVR 7 (26B-A4B Q4_K_M) ofrece la mayor calidad del paquete cuando hay memoria y tiempo suficientes.

## Benchmarks y rendimiento

El autor publica puntuaciones de un evaluador automático (comparación línea a línea con traducción de referencia, ejecutado con llama.cpp en CPU). No son evaluación humana y no son comparables entre tablas.

| Version | Tamano | RAM recomendada | Puntuacion | Conjunto |
|---|---:|---:|---:|---|
| JVR 9 Quality | 6,7 GB | 12 GB o mas | 7,75 / 10 | 40 bocadillos |
| JVR 7 Lite | 4,2 GB | 8 GB o mas | 6,06 / 10 | 160 bocadillos |
| JVR 7 | 16,9 GB (15,8 GiB) | 24 GB o mas | 8,25 / 10 | 160 bocadillos con razonamiento |

En la misma ronda, JVR 9 Quality y JVR 7 obtuvieron 7,75 y 7,875 respectivamente. Otras mediciones del autor:

| Modelo | Prueba | Antes | Despues |
|---|---|---:|---:|
| JVR 9 Quality | Segundas paginas de 13 escenas retenidas, 58 bocadillos | 7,07 | 7,07 |
| JVR 9 Quality | Segundas paginas de 12 escenas usadas para elegir la peticion, 51 bocadillos | 6,86 | 7,94 |
| JVR 7 Lite | 32 paginas, 115 bocadillos | 6,83 | 6,57 |
| JVR 7 Lite | Tokens escritos para esas paginas | 25.609 | 3.998 |

En las 26 páginas retenidas (106 bocadillos), JVR 9 Quality obtiene 7,22. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- JVR 9 Quality: 6,7 GB en disco, 12 GB de RAM o más; apto para GPU de consumo con 8 GB de VRAM en cuantización Q4_K_XL (RTX 3060 Ti, RTX 4060, RTX 4070), y con holgura en RTX 4090 o superiores.
- JVR 7 Lite: 4,2 GB en disco, 8 GB de RAM o más; ejecutable en CPU y en GPU integradas o RTX 3050/4060.
- JVR 7: 16,9 GB (15,8 GiB) en disco, 24 GB de RAM o más; encaja en RTX 3090, RTX 4090, A5000, A6000, L40S o A100/H100 con margen.
- Despliegue: llama.cpp (soporte nativo GGUF), aplicación Lilyzono para Windows y scripts de lilyzono-rs/JVR. No se mencionan vLLM, TGI ni Ollama en la información proporcionada.
- Latencia y throughput: no disponibles; el autor indica que la evaluación se realizó con llama.cpp en CPU, sin cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JVR 9 Quality | Gemma 4 12B (Q4_K_XL) | No disponible | 7,75/10 (40 bocadillos) | Apache-2.0 | GGUF en este repo |
| JVR 7 | Gemma 4 26B-A4B (MoE, Q4_K_M) | No disponible | 8,25/10 (160 bocadillos) | Apache-2.0 | GGUF en este repo |
| JVR 7 Lite | Gemma 4 E4B (Q4_K_XL) | No disponible | 6,06/10 (160 bocadillos) | Apache-2.0 | GGUF en este repo |
| Gemma 4 12B-it QAT (Unsloth) | 12B denso | No disponible | No disponible para traduccion de manga | Gemma (terminos de Google) | GGUF en unsloth/gemma-4-12B-it-qat-GGUF |
| Gemma 4 26B-A4B-it (Unsloth) | 26B MoE | No disponible | No disponible para traduccion de manga | Gemma (terminos de Google) | GGUF en unsloth/gemma-4-26B-A4B-it-GGUF |

## Limitaciones y advertencias

- JVR sigue confundiendo hablantes, sujetos omitidos e idiomas en algunas líneas; el autor recomienda revisar la traducción antes de publicarla.
- Las formas de tratamiento en vietnamita dependen de quién habla y JVR debe inferirlo solo del texto; los nombres y términos configurados en Lilyzono ayudan, pero no eliminan el problema.
- Solo se ha evaluado japonés a vietnamita; inglés a vietnamita funciona con JVR 7 en la herramienta offline pero solo se ha probado.
- Las puntuaciones publicadas provienen de un evaluador automático con llama.cpp en CPU, no de evaluación humana, y no son comparables entre tablas.
- En las escenas retenidas, JVR 9 Quality no mejora respecto a la versión anterior (7,07 en ambos casos): 13 bocadillos mejoraron, 12 empeoraron y 33 quedaron iguales.
- Los metadatos internos de los GGUF conservan la etiqueta "gemma"; el autor declara Apache-2.0, pero conviene revisar el archivo de licencia y la proveniencia antes de uso comercial.
- El repositorio no incluye pesos en safetensors y no se documenta la longitud de contexto efectiva de las variantes.
- No se dispone de información sobre sesgos, alucinaciones fuera del ámbito de traducción ni comportamiento en otros idiomas distintos de ja, en y vi.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/surinatheworld/JVR
- README en vietnamita: https://huggingface.co/surinatheworld/JVR/blob/main/README.vi.md
- Perfil de JVR 9 Quality: https://huggingface.co/surinatheworld/JVR/blob/main/jvr9-quality/profile.json
- Licencia JVR 7: https://huggingface.co/surinatheworld/JVR/blob/main/LICENSE-JVR-7.txt
- Licencia JVR 9 Quality: https://huggingface.co/surinatheworld/JVR/blob/main/jvr9-quality/LICENSE.txt
- Proveniencia: https://huggingface.co/surinatheworld/JVR/blob/main/PROVENANCE.json
- Sumas SHA256: https://huggingface.co/surinatheworld/JVR/blob/main/SHA256SUMS.txt
- Aplicación Lilyzono para Windows: https://github.com/lilyzono-world/lilyzono/releases/latest
- Herramientas llama.cpp para JVR 7: https://github.com/lilyzono-rs/JVR
- Gemma 4 12B QAT GGUF (Unsloth): https://huggingface.co/unsloth/gemma-4-12B-it-qat-GGUF
- Gemma 4 E4B QAT GGUF (Unsloth): https://huggingface.co/unsloth/gemma-4-E4B-it-qat-GGUF
- Gemma 4 26B-A4B GGUF (Unsloth): https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF
