# stealth-model/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es el primer modelo de la familia Qwen 4 de Alibaba con pesos abiertos, publicado bajo licencia Apache 2.0. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 35 mil millones de parámetros totales, de los cuales solo unos 3 mil millones se activan por token, lo que permite ejecutarlo en hardware de consumo manteniendo una velocidad de inferencia alta aunque la mayor parte de los pesos resida en RAM del sistema.

El repositorio analizado, `stealth-model/Qwen4-35B-A3B-GGUF`, es una colección de cuantizaciones GGUF preparadas por Stealth Models para llama.cpp, con cinco tamaños (Q8_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS e IQ3_XXS) pensados para cubrir desde Macs de 24 GB hasta GPUs de 48 GB o más. El modelo base es multimodal (pipeline `image-text-to-text`), con soporte de entrada de imagen y vídeo mediante un proyector `mmproj-F16.gguf` de 0,90 GB, y una ventana de contexto de hasta 1 millón de tokens según la model card.

La relevancia de esta ficha radica en que documenta una de las primeras cuantizaciones comunitarias de Qwen 4 con pesos abiertos, incluyendo tablas de ajuste de parámetros (`--n-cpu-moe`, caché KV cuantizada) y métricas de divergencia KL frente al modelo BF16, lo que facilita la evaluación rápida por parte de desarrolladores e investigadores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer; soporte multimodal imagen y vídeo |
| Parámetros totales | 56.376.690.560 (metadatos del Hub); la model card indica 35B |
| Parámetros activos | ~3B por token (según la model card) |
| Longitud de contexto | Hasta 1.000.000 de tokens (1M) según la model card |
| Tipos de cuantización | Q8_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, IQ3_XXS (GGUF); proyector de visión mmproj-F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye cabeza MTP en cada archivo |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas Mixture-of-Experts: de los 35B parámetros declarados, solo unos 3B se activan por token, lo que reduce el coste computacional por paso y permite que los expertos no activos residan en RAM del sistema o se lean bajo demanda desde SSD mediante mmap. La model card menciona además una cabeza MTP (multi-token prediction) presente en todos los archivos GGUF y una tabla de n-gramas asociada a cada cuantización (11,5 GB en la mayoría de tamaños, 21,8 GB en Q8_K_XL) que llama.cpp lee parcialmente desde disco, lo que sugiere decodificación especulativa o asistida por n-gramas como innovación destacable.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card de la cuantización indica que Unsloth midió la divergencia KL media frente al modelo BF16 sobre 11 conjuntos de texto: IQ3_XXS 0,076; IQ4_XS 0,053; Q4_K_XL 0,038; Q5_K_XL 0,028; Q8_K_XL 0,017. Por debajo de IQ3_XXS la pérdida aumenta notablemente (Q2_K_XL 0,096; IQ1_S 0,301).

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes y vídeo como entrada (pipeline `image-text-to-text`, requiere `mmproj-F16.gguf`).
- Contexto largo de hasta 1M de tokens según la model card.
- Modo de razonamiento configurable: el usuario puede elegir "cuánto piensa" el modelo (la model card menciona esta capacidad sin detallar el mecanismo).
- Decodificación asistida por tabla de n-gramas y cabeza MTP incluida en los GGUF.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no declarados).

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: con IQ4_XS (20,5 GB en memoria) o Q4_K_XL (24,7 GB), el modelo cabe en una RTX 3090, RTX 4090 o RX 7900 XTX de 24 GB y permite ejecutar un MoE de 35B con calidad cercana a BF16 (KL 0,038-0,053).
- Asistentes con contexto muy largo: la ventana de 1M de tokens permite procesar documentos extensos, bases de código o transcripciones completas en una sola pasada, con caché KV cuantizada a q8_0 para reducir el consumo de VRAM.
- Análisis de imagen y vídeo en local: el proyector `mmproj-F16.gguf` (0,90 GB) habilita tareas de descripción de imágenes, extracción de información de capturas o revisión de fotogramas de vídeo sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Servidores de inferencia en Mac Apple Silicon: con IQ3_XXS (17,2 GB) o IQ4_XS (20,5 GB) el modelo cabe en Macs de 24 a 36 GB; la model card incluye el ajuste `iogpu.wired_limit_mb` para asignar más memoria a la GPU.
- Integración en pipelines llama.cpp con `llama-server`: la model card proporciona comandos completos con `-ngl all`, `--n-cpu-moe`, `--load-mode mmap`, `--lazy-mode on` y `--jinja`, lo que facilita el despliegue como API compatible con OpenAI en infraestructura propia.
- Evaluación comparativa de cuantizaciones: las métricas KL publicadas (0,017 a 0,076) permiten a investigadores elegir el compromiso calidad/memoria adecuado para experimentos reproducibles.
- Clústeres pequeños o nodos DGX Spark y AMD Strix Halo: con Q8_K_XL (40,5 GB en memoria) el modelo se ejecuta íntegramente en GPU en plataformas de memoria unificada de 64 GB o más.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye métricas de divergencia KL frente al modelo BF16 (ver sección de arquitectura) y remite a StealthMark para los resultados de evaluación de las versiones cuantizadas.

## Requisitos de hardware

- VRAM/RAM estimada según la model card (columna "in memory"):
  - IQ3_XXS: 17,2 GB en memoria, descarga de 28,7 GB.
  - IQ4_XS: 20,5 GB en memoria, descarga de 32,0 GB.
  - Q4_K_XL: 24,7 GB en memoria, descarga de 36,2 GB.
  - Q5_K_XL: 27,8 GB en memoria, descarga de 43,2 GB.
  - Q8_K_XL: 40,5 GB en memoria, descarga de 62,3 GB.
- Proyector de visión: `mmproj-F16.gguf`, 0,90 GB adicionales.
- Tabla de n-gramas: 11,5 GB (21,8 GB en Q8_K_XL), leída bajo demanda desde SSD.
- GPU recomendadas según la model card:
  - 8-16 GB de VRAM con 32 GB de RAM: Q4_K_XL.
  - 24 GB (RTX 3090, RTX 4090, RX 7900 XTX): IQ4_XS.
  - 32 GB (RTX 5090): Q5_K_XL.
  - 48 GB o más: Q8_K_XL.
- Macs: 24 GB con IQ3_XXS; 32-36 GB con IQ4_XS; 48 GB con Q5_K_XL; 64 GB o más con Q8_K_XL. También AMD Strix Halo y NVIDIA DGX Spark con Q8_K_XL.
- Opciones de despliegue: llama.cpp (soporte de Qwen 4 desde el 3 de diciembre de 2026, PR #33626), `llama-server` con `--jinja`; no se mencionan vLLM, Ollama ni TGI en la información disponible.
- Ajustes de contexto: la model card incluye tablas de `--n-cpu-moe` para 128k y 256k de contexto con caché KV en q8_0; por ejemplo, 16 GB de GPU y 32 GB de RAM requieren `--n-cpu-moe 23` a 128k y 26 a 256k.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 35B totales / ~3B activos (MoE) | 1M tokens | Apache 2.0 | GGUF en HF (stealth-model) |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos (MoE) | 1M tokens | Apache 2.0 | Pesos originales en Qwen/Qwen4-35B-A3B |
| Qwen4-35B-A3B IQ3_XXS (ISTA-DASLab) | 35B totales / ~3B activos (MoE) | 1M tokens | Apache 2.0 | GGUF alternativo en HF |
| Otros MoE de tamaño similar | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de otros fabricantes en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización degrada la calidad: la divergencia KL aumenta desde 0,017 (Q8_K_XL) hasta 0,076 (IQ3_XXS); por debajo de IQ3_XXS la pérdida crece de forma abrupta (Q2_K_XL 0,096, IQ1_S 0,301).
- Según la model card, en las versiones de 4 y 3 bits el razonamiento se mantiene pero el detalle visual se debilita.
- Los idiomas soportados no están declarados, por lo que no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni de tasas de alucinación en la información disponible.
- Sesgos conocidos: no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio es una cuantización comunitaria de terceros (Stealth Models) y no está claro si el modelo base Qwen4-35B-A3B comparte exactamente la misma licencia; conviene verificar la model card del modelo base.
- La tabla de n-gramas añade 11,5 GB (21,8 GB en Q8_K_XL) de almacenamiento en disco, aunque su lectura es bajo demanda.
- El soporte en llama.cpp requiere una build posterior al 3 de diciembre de 2026 (PR #33626).
- La model card advierte de que el archivo IQ3_XXS de sus pruebas es distinto del incluido en este repositorio (el de aquí es de Unsloth).
- No se dispone de información sobre tool calling, agentes ni multi-step reasoning, por lo que no se recomienda asumir su soporte en producción sin validación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stealth-model/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio de Stealth Models: https://stealthmodels.com
- Análisis de cuantizaciones: https://stealthmodels.com/quantized/qwen4-35b-a3b
- Benchmarks StealthMark: https://stealthmark.ai/
- PR de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Cuantización alternativa IQ3_XXS (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
