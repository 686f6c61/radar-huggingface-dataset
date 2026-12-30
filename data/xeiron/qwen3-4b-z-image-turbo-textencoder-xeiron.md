# Xeiron/qwen3-4b-z-image-turbo-textencoder-xeiron

## Resumen

Esta ficha describe `Xeiron/qwen3-4b-z-image-turbo-textencoder-xeiron`, una version cuantizada del modelo Qwen3-4B de Qwen (Alibaba) publicada por el autor Xeiron. El modelo esta disenado para actuar como text encoder dentro del pipeline del generador de imagenes Z-Image-Turbo de Tongyi-MAI, sustituyendo al Qwen3-4B original por una representacion comprimida que ocupa entre 1,75 y 4,17 GB segun la variante.

La cuantizacion emplea el metodo XEIRON (cuantizacion polar sobre el toro de Clifford), desarrollado por Axel Rocholl Gullon, y se almacena en un formato binario propio `.xeiron`. El repositorio ofrece siete variantes con precisiones efectivas comprendidas entre 3,44 y 8,25 bits por peso, lo que permite ajustar el consumo de VRAM (desde 2,37 GB hasta 4,46 GB en pico) segun el hardware disponible.

El modelo conserva la estructura subyacente de Qwen3-4B, por lo que tambien puede emplearse como modelo de lenguaje conversacional mediante el codigo XEIRON. Se trata de una version experimental y de primer lanzamiento: los ficheros `.xeiron` no funcionan directamente con `transformers`, requieren el codigo XEIRON y una GPU NVIDIA. La licencia es Apache 2.0 y el repositorio declara soporte para ingles y espanol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-4B, cuantizado, no disponible el detalle interno exacto) |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | XEIRON polar sobre toro de Clifford; variantes A3-S, A3-L, A4-S, A4-L, A6-S, A6-L, A8-S (3,44 a 8,25 bits/peso) |
| Idiomas soportados | Ingles y espanol (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xeiron` (formato binario propio; no compatible con safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion derivada de Qwen3-4B, un transformer de 4.000 millones de parametros. No se ha realizado reentrenamiento: el autor aplica una tecnica de cuantizacion post-entrenamiento denominada XEIRON, basada en geometria polar sobre el toro de Clifford, que transforma los tensores antes de reducirlos a precision baja y los serializa en el formato binario `.xeiron`.

La cuantizacion se presenta en siete variantes con precision efectiva creciente (de 3,44 a 8,25 bits por peso). Cada variante se identifica por `A<n>-<S|L>`, donde `n` es la parte entera de los bits por peso y `S`/`L` corresponde a la mitad inferior o superior de la parte decimal. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El codigo de inferencia de XEIRON esta publicado en GitHub y el articulo tecnico en Zenodo (DOI 10.5281/zenodo.24864289).

## Capacidades

- Generacion de texto y conversacion como modelo de lenguaje (Qwen3-4B subyacente).
- Extraccion de caracteristicas (feature-extraction), tarea declarada en la pipeline del repositorio.
- Actuacion como text encoder en el pipeline de generacion de imagenes Z-Image-Turbo.
- Soporte para los idiomas ingles y espanol segun la model card.
- Razonamiento y codigo heredados de la arquitectura Qwen3-4B (no se aportan detalles especificos en la informacion).
- No se documenta explicitamente soporte de tool calling, function calling, modo thinking, vision ni audio en la informacion disponible.

## Casos de uso

- **Generacion de imagenes con Z-Image-Turbo en GPU de consumo:** el modelo sustituye al text encoder original de Qwen3-4B reduciendo el uso de VRAM hasta 2,37 GB en pico con la variante A3-S, lo que permite ejecutar el pipeline completo en tarjetas como RTX 5070 Ti de 16 GB.
- **Chat interactivo con Qwen3-4B en local:** segun la model card, usando el script `chat_qwen3_4b.bat` del repositorio XEIRON el modelo puede usarse como asistente conversacional en una sola GPU NVIDIA.
- **Extraccion de embeddings de texto:** la pipeline declarada es `feature-extraction`, por lo que el modelo puede emplearse para representaciones vectoriales de prompts y textos cortos.
- **Prototipado de pipelines de difusion con presupuesto de memoria ajustado:** la disponibilidad de siete variantes entre 1,75 y 4,17 GB permite elegir un equilibrio entre fidelidad (PSNR/LPIPS) y consumo de VRAM.
- **Evaluacion de tecnicas de cuantizacion no estandar:** el repositorio incluye material de evaluacion (mapas de diferencia, graficas, `index.html`) y un informe en Markdown en espanol que sirve como caso de estudio de la cuantizacion XEIRON en produccion.
- **Despliegue experimental en entornos Windows:** los scripts de chat documentados estan orientados a Windows con GPU NVIDIA y `transformers==5.25.0`.

## Benchmarks y rendimiento

Los datos publicados miden la distancia de las imagenes generadas con cada variante respecto a la variante A8-S (referencia), no respecto al modelo sin cuantizar.

| Variante | Tamano (GB) | Bits/peso | VRAM pico (GB) | Encode (s/prompt) | PSNR (dB) | SSIM | LPIPS | FID |
|---|---|---|---|---|---|---|---|---|
| A3-S | 1,75 | 3,44 | 2,37 | 0,05 | 18,57 | 0,669 | 0,295 | 98,1 |
| A3-L | 1,94 | 3,81 | 2,53 | 0,05 | 18,80 | 0,678 | 0,285 | 88,2 |
| A4-S | 2,20 | 4,35 | 2,79 | 0,04 | 21,44 | 0,783 | 0,210 | 67,3 |
| A4-L | 2,38 | 4,69 | 2,95 | 0,04 | 21,59 | 0,789 | 0,207 | 60,6 |
| A6-S | 3,16 | 6,25 | 3,68 | 0,05 | 25,38 | 0,889 | 0,126 | 38,1 |
| A6-L | 3,41 | 6,74 | 3,89 | 0,06 | 28,21 | 0,925 | 0,088 | 22,4 |
| A8-S | 4,17 | 8,25 | 4,46 | 0,08 | referencia | referencia | referencia | referencia |

Medicion realizada con 10 prompts e imagenes de 1024x1024 generadas con Z-Image-Turbo. No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM en pico segun variante: de 2,37 GB (A3-S) a 4,46 GB (A8-S) para el text encoder.
- GPU recomendadas: no se especifican modelos concretos en la documentacion; se menciona una NVIDIA RTX 5070 Ti de 16 GB como hardware de medicion.
- Compatibilidad con GPU de consumo: si, segun los datos de VRAM pico (rango 2,37-4,46 GB) cabe en tarjetas de 8 GB o superiores.
- Requisito de plataforma: GPU NVIDIA y el codigo XEIRON de GitHub; los ficheros `.xeiron` no funcionan solos con `transformers`.
- Opciones de despliegue: repositorio GitHub de XEIRON con scripts `.bat` para Windows; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Dependencia de version: `transformers==5.25.0` fijada; con otra version se desactiva la fusion de Qwen3 y la decodificacion es mas lenta.
- Latencia del text encoder: 0,04-0,08 s por prompt segun variante (mediana del forward pass).
- Throughput de generacion de texto: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xeiron/qwen3-4b-z-image-turbo-textencoder-xeiron | 4B | no disponible | XEIRON (3,44-8,25 b/p) | Apache 2.0 | Hugging Face (70 descargas) |
| Qwen/Qwen3-4B | 4B | no disponible | Original (sin cuantizar) | Apache 2.0 | Hugging Face oficial |
| Xeiron/z-image-turbo-xeiron | no disponible | no disponible | XEIRON | no disponible | Hugging Face (transformer del pipeline) |

La comparativa se limita al modelo base y al transformer del mismo pipeline; no se dispone de datos de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Version experimental y de primer lanzamiento: los ficheros `.xeiron` no son compatibles con `transformers` de forma nativa y requieren el codigo XEIRON y una GPU NVIDIA.
- Obra derivada modificada: no es un producto oficial de Qwen ni de Tongyi-MAI y no cuenta con su respaldo.
- Los benchmarks publicados (PSNR, SSIM, LPIPS, FID) miden la distancia respecto a la variante A8-S y no respecto al modelo sin cuantizar, y no evaluan calidad estetica.
- La evaluacion se realizo con solo 10 prompts, por lo que los datos tienen una base muestral pequena.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad.
- Los tiempos y el consumo de VRAM dependen del hardware y de la implementacion del cargador.
- Restriccion tecnica de version: se requiere `transformers==5.25.0` para que la fusion de Qwen3 permanezca activa.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.
- El autor indica que no habla ingles; la documentacion en ingles es una traduccion y puede contener imprecisiones.

## Enlaces

- Hugging Face: https://huggingface.co/Xeiron/qwen3-4b-z-image-turbo-textencoder-xeiron
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Transformer del pipeline: https://huggingface.co/Xeiron/z-image-turbo-xeiron
- Modelo original Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Organizacion Xeiron: https://huggingface.co/Xeiron
- Codigo en GitHub: https://github.com/Aishor/xeiron
- Web del autor: https://xeiron.dev
- Evaluacion del text encoder: https://llm.xeiron.dev/zimage/
- Articulo (DOI): https://doi.org/10.5281/zenodo.24864289
- Articulo en ingles (PDF): https://zenodo.org/records/25768310/files/xeiron-paper-v2-en.pdf
- Articulo en espanol (PDF): https://zenodo.org/records/25768310/files/xeiron-paper-v2-es.pdf
