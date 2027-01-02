# RagingGirlAI/HexaDragon-8GB-Qwen4-35B-A3B-Chiseled-Snapdragon

## Resumen

HexaDragon-8GB-Qwen4-35B-A3B-Chiseled-Snapdragon es una cuantización extrema del modelo base WarCollarIndustries/Qwen4-35B-A3B-Chiseled, un Qwen4 de arquitectura MoE de 35 000 millones de parámetros (con 3 000 millones activos, segun la nomenclatura A3B del propio nombre) afinado por WarCollarIndustries para reducir el numero de tokens generados y publicado sin censura ("abliterated"). La ficha corresponde al build `RSI8-52`, desarrollado por RagingGirlAI mediante un proceso de mejora recursiva (RSI) automatizada en el que un agente ha generado y evaluado 520 variantes de compresión.

El objetivo es permitir la inferencia de un modelo de 35B en un portátil con 8 GB de RAM, en concreto equipos Snapdragon X con NPU Hexagon y Linux arm64: la versión publicada ocupa 3,0 GiB de RAM en reposo y 3,15 GiB con un prompt de 32 768 tokens, con una velocidad medida de 25,7 tokens por segundo en escritura. Para lograrlo, el repo (26,1 GB) mantiene en SSD una tabla de n-gramas de 11,5 GB y los expertos enrutados (el 92 % del archivo principal), de modo que solo unos 976 MB residen en RAM a la vez.

Su relevancia actual radica en que combina tres tendencias: cuantización agresiva guiada por búsqueda automática, decodificación especulativa basada en MTP y n-gramas, y despliegue on-device sobre NPU. La pérdida de calidad declarada frente al original de 8 bits es del 2,4 % en 32 textos de evaluación externos y el 89 % de sus siguientes tokens coinciden con los del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4 MoE) con MTP para decodificacion especulativa; cuantizacion adaptativa "chiseled" |
| Parametros totales | 20 480 458 752 segun metadatos del Hub; la model card y el nombre del repo indican 35B (A3B: 3B activos) |
| Parametros activos | A3B segun la nomenclatura del modelo; cifra exacta no disponible |
| Longitud de contexto | 131 072 tokens (objetivo declarado); medido con prompt de 32 768 tokens |
| Tipos de cuantizacion | GGUF cuantizado de forma adaptativa por capas/expertos (bits de expertos determinados por calculo); versiones de 8 GB, 16 GB y 32 GB |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, con tabla de n-gramas externa de 11,5 GB y binarios de motor en `/engine-(OS)` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen4-35B-A3B Chiseled de WarCollarIndustries, un Qwen4 MoE "abliterated" y reajustado para emitir menos tokens. Sobre esa base, RagingGirlAI aplica una compresion "chiseled" obtenida por busqueda automatizada: un agente de IA construye versiones, mide su distancia KL respecto al original de 8 bits y aprende de los resultados, con 520 builds generados y el `RSI8-52` seleccionado como el mas reciente publicado (31 de diciembre de 2026). Solo cambia la compresion; los pesos subyacentes no se reentrenan.

La innovacion tecnica principal es la gestion en dos niveles: los expertos enrutados (92 % del archivo principal) y una tabla de n-gramas de 11,5 GB viven en SSD y se leen bajo demanda, de modo que solo unos 976 MB de expertos estan en RAM simultaneamente. El tag `mtp` indica soporte de Multi-Token Prediction, usado junto con la tabla de n-gramas para decodificacion especulativa. El motor HexaDragon (v1.1) explota ademas la NPU Hexagon de los Snapdragon X y la ruta arm64/Linux. No se dispone de datos sobre el dataset de entrenamiento original, el numero de tokens vistos ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino, con modo de pensamiento segun la familia Qwen4 (etiquetas think en el formato de chat).
- Generacion de codigo: la model card reporta el 92,0 % de coincidencia de siguiente token con el original en la categoria de codigo, la mas alta de sus evaluaciones.
- Entrada de imagen y texto (`pipeline_tag: image-text-to-text`), aunque la model card no detalla el alcance multimodal.
- Decodificacion especulativa con MTP y n-gramas para acelerar la escritura.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: la model card menciona el uso como coding agent (sesion Pi) y evalua la categoria "coding agents", pero no detalla soporte estructurado.
- Ejecucion on-device en Snapdragon X con NPU Hexagon, Linux y arm64.
- Modelo "abliterated" (sin censura), lo que afecta al filtrado de contenido en produccion.

## Casos de uso

- Programacion asistida en portatil: un modelo de 35B MoE ejecutandose en 3 GiB de RAM permite autocompletado y generacion de codigo en un Snapdragon X con 8 GB, con calidad cercana al original de 8 bits (92 % de coincidencia en codigo). Es adecuado porque la perdida de calidad en codigo es la menor de todas las categorias evaluadas.
- Agentes de codigo autonomos locales: la model card muestra el modelo escribiendo un entorno de castillo voxel completo en un unico HTML en una sesion Pi limpia; la ventana de 131 072 tokens permite mantener el contexto de un repositorio pequeno.
- Conversacion de contexto largo: 131 072 tokens objetivo con 3,15 GiB de RAM a 32 768 tokens de prompt permiten mantener historiales extensos sin superar los 8 GB del equipo, a unos 25 tokens/s de escritura.
- Despliegue en portatiles ARM Linux corporativos: al estar empaquetado para Snapdragon X, Linux y arm64 con NPU Hexagon, encaja en flotas de portatiles Windows-on-ARM con Linux instalado.
- Evaluacion de tecnicas de compresion: los 520 builds documentados y las metricas KL, perdida de calidad y coincidencia de siguiente token sirven como referencia reproducible para investigar cuantizacion adaptativa de MoE.
- Prototipado de IA generativa sin GPU: al no requerir VRAM y funcionar sobre CPU/NPU con memoria unificada, permite probar un modelo de 35B en hardware sin acelerador grafica dedicada.
- Asistente multilingue ingles-chino en entornos sin conectividad: la ventana larga y el despliegue local permiten traducir y resumir documentos largos sin salida a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye, en cambio, metricas de fidelidad frente al original de 8 bits y velocidades medidas con el motor HexaDragon-8GB v1.1 en un Lenovo IdeaCentre Mini 01Q8X10 (Snapdragon X1-26-100, 32 GB de RAM, Linux):

| Metrica | Valor |
|---|---|
| Distancia KL frente al original 8 bits (build RSI8-52) | no disponible en el fragmento publicado |
| Perdida de calidad frente al original (32 textos externos) | 2,4 % |
| Perdida de calidad sobre los textos de la Tabla 1 | 1,6 % |
| Siguiente token identico al original | 89 % |
| Coincidencia en codigo | 92,0 % |
| Coincidencia en lenguajes | 85,5 % |
| Escritura estimada en portatil de 8 GB | 25,0 tokens/s |
| Escritura medida en el equipo de pruebas | 31,6 tokens/s |

Velocidad por longitud de prompt (respuestas de 128 tokens):

| Prompt (tokens) | Lectura (tokens/s) | Escritura (tokens/s) | RAM (GiB) |
|---:|---:|---:|---:|
| 512 | 249 | 27 | 2,94 |
| 8 192 | 529 | 24 | 2,95 |
| 32 768 | 321 | 25 | 3,15 |

## Requisitos de hardware

- RAM: 3,0 GiB en reposo y 3,15 GiB con 32 768 tokens de prompt; disenado para equipos de 8 GB. Existen variantes de 16 GB y 32 GB en la misma cuenta.
- Disco: 26,1 GB de descarga, de los que 11,5 GB son la tabla de n-gramas y 92 % del archivo principal son expertos; se recomienda SSD (la model card indica explicitamente no mantener la tabla de n-gramas en RAM).
- GPU: no se requiere GPU. El objetivo son Snapdragon X con NPU Hexagon; no hay datos de rendimiento en A100, H100 o RTX 4090.
- Consumer GPU: no aplica directamente, pero al ser GGUF podria cargarse en GPUs con >26 GB de VRAM si el formato es compatible; no confirmado.
- Motores de despliegue: motor HexaDragon (binarios por sistema operativo en `/engine-(OS)`, no recomendado para produccion) y ToRc (recomendado por el autor, https://github.com/Rendeverance/ToRc). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 24 a 27 tokens/s de escritura y 249 a 529 tokens/s de lectura segun la medicion anterior.
- Entorno de ejecucion: Linux, arm64, Snapdragon X (Snapdragon X1-26-100 en las pruebas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HexaDragon-8GB (RSI8-52) | 35B MoE (A3B); 20,48 mil millones en el repo | 131 072 | Apache 2.0 | GGUF + motor propio, 6 557 descargas | 3,0 GiB de RAM, 25 tokens/s en Snapdragon X |
| Qwen4-35B-A3B-Chiseled-GGUF 8 bits | 35B MoE (A3B) | no disponible | Apache 2.0 (heredada) | GGUF | Referencia de calidad; mayor huella de memoria |
| Qwen4-35B-A3B-Chiseled | 35B MoE (A3B) | no disponible | Apache 2.0 | Pesos completos | Modelo base sin cuantizar, "abliterated" |
| Variantes HexaDragon 16GB y 32GB | 35B MoE (A3B) | 131 072 (objetivo) | Apache 2.0 | GGUF + motor propio | Mayores requisitos de RAM y mayor fidelidad |

No se proporcionan datos de otros modelos comparables fuera de la familia Qwen4 Chiseled y las variantes HexaDragon.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida de calidad media del 2,4 % frente al original de 8 bits, con mayor degradacion en la categoria de agentes de codigo que en codigo o razonamiento (85,5 % de coincidencia en lenguajes frente a 92,0 % en codigo).
- El modelo base es "abliterated": no se ha aplicado filtrado de seguridad, por lo que puede generar contenido inapropiado y no es adecuado para aplicaciones de cara al publico sin moderacion.
- El motor HexaDragon esta declarado por el autor como "no recomendado para produccion"; el recomendado es ToRc.
- El rendimiento depende del SSD: mover la tabla de n-gramas o los expertos a RAM o a disco lento altera radicalmente la latencia.
- La model card marca `inference: false` y el despliegue esta pensado para Snapdragon/Linux arm64; fuera de esa plataforma no hay instrucciones ni mediciones.
- No hay benchmarks estandar publicados (MMLU, HumanEval, GSM8K), solo metricas de fidelidad al original.
- Existen discrepancias entre parametros declarados (35B en la card, 20 480 458 752 en los metadatos del Hub); verificar antes de dimensionar.
- La model card contiene texto no verificado, como eslogan de RSI y una imagen generada por el propio modelo; conviene verificar calidades en el caso de uso concreto.
- No hay informacion disponible sobre sesgos ni sobre soporte de idiomas mas alla de ingles y chino.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base "abliterated" traslada riesgos de contenido a cualquier producto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Modelo base (Chiseled): https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled
- Modelo base GGUF 8 bits: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled-GGUF
- Otras versiones del autor (8GB, 16GB, 32GB): https://huggingface.co/RagingGirlAI
- Motor ToRc (recomendado): https://github.com/Rendeverance/ToRc
- Lista completa de builds (candidates/all.md): https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Qwen4-35B-A3B-Chiseled-Snapdragon/blob/main/candidates/all.md
