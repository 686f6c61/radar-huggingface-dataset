# Xylolabs/NVIDIA-Nemotron-3-Nano-4B-Tenstorrent-Tensix

## Resumen

NVIDIA-Nemotron-3-Nano-4B-Tenstorrent-Tensix es una cuantizacion de la version BF16 de NVIDIA-Nemotron-3-Nano-4B, un modelo de lenguaje pequeno de NVIDIA publicado en diciembre de 2025, adaptada por Xylolabs para ejecutarse en hardware Tenstorrent (arquitectura Tensix, chips Blackhole y Wormhole). El modelo cuantizado convierte los pesos originales a los formatos block floating point propios de Tenstorrent (BFP8 y BFP4) y los empaqueta como tiles Tensix, con el objetivo de ejecutar inferencia local en aceleradores Tensix, no en GPUs NVIDIA.

La contribucion relevante no es el modelo base, sino la cuantizacion: el modelo en BFP8 ocupa 4,99 GB y el modelo en BFP4 3,75 GB, con perdidas muy bajas de fidelidad frente a BF16 (KL medio de 0,00080 en BFP8 y 0,08036 en BFP4 sobre ventanas de 512 tokens). La cuantizacion `bfp4-packed` mantiene las matrices de atencion y las proyecciones de salida de Mamba en BFP8 para reducir divergencia.

El despliegue se realiza a traves de `tensix-runner` v0.3.0, con dos directorios de pesos (`bfp8-packed/` y `bfp4-packed/`). El modelo base esta orientado a razonamiento y generacion de texto, y la ficha incluye mediciones de fidelidad, rendimiento y consumo energetico en un chip Blackhole p300c.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Mamba; base Nemotron-3-Nano 4B (arquitectura exacta no disponible en detalle) |
| Parametros totales | 4B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la ficha reporta metricas con ventanas de 512 y 4096 tokens) |
| Tipos de cuantizacion | BFP8 (4,99 GB), BFP4 (3,75 GB) con BFP8 en matrices de atencion y proyecciones de salida de Mamba |
| Idiomas soportados | no disponibles (la evaluacion usa preguntas en coreano e ingles) |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors empaquetados como tiles Tensix; repo de 8,8 GB |
| Libreria | transformers (cuantizacion requiere `tensix-runner`) |
| Pipeline | text-generation |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 (revision dfaf35de3e) |
| Formato de empaquetado | Tensix tiles (BFP8-packed, BFP4-packed) |

## Arquitectura y entrenamiento

El modelo original, NVIDIA-Nemotron-3-Nano-4B-BF16, ha sido entrenado desde cero por NVIDIA (diciembre de 2025 - enero de 2026) con datos de preentrenamiento con fecha de corte en septiembre de 2024. NVIDIA lo describe como un SLM disenado para razonamiento y tareas no-reasoning de forma unificada: genera primero una traza de razonamiento (etiquetas think) y despues la respuesta final. La ficha original indica una combinacion de atencion y Mamba en su arquitectura.

La version Tensix no reentrena ni anade parametros: es una cuantizacion post-entrenamiento en formatos block floating point de Tenstorrent. El pipeline es BFP-GPTQ (repo `tensix-bfp-gptq`), que optimiza la cuantizacion para minimizar la divergencia respecto al BF16 original. La cuantizacion BFP4 mantiene en BFP8 las matrices de atencion y las proyecciones de salida de Mamba para preservar la fidelidad.

## Capacidades

- Generacion de texto y razonamiento con traza explicita (etiquetas think) y respuesta final.
- Generacion de codigo y tareas de estilo instruccional (base Nemotron).
- Conversaciones multi-turno; la evaluacion de fidelidad usa ventanas de 512 tokens en chat y ventanas mantenidas aparte.
- Evaluacion multilingue en la ficha: se usan preguntas en coreano e ingles (BF16 acierta 29 de 33).
- Ejecucion en aceleradores Tenstorrent (Tensix) via `tensix-runner`.
- No se documentan tool calling, function calling, agentes ni capacidades multimodales en la informacion disponible.

## Casos de uso

- Inferencia local en hardware Tenstorrent: desplegar el modelo en un Blackhole p300c o TT-QuietBox 2 para servir generacion de texto on-premise sin GPUs NVIDIA, usando `tensix-runner` con el formato BFP8 de 4,99 GB.
- Evaluacion de rutas de cuantizacion: comparar BFP8 contra BFP4 medianto KL y top-1 frente a BF16 para decidir el compromiso fidelidad-tamano (BFP8: KL 0,00080 y top-1 98,56%; BFP4: KL 0,08036 y top-1 84,95%).
- Asistentes de razonamiento de bajo consumo: el modelo genera trazas de razonamiento con 34,4-34,0 tok/s en decodificacion y 1,61 J/token en BFP8, adecuado para servidores Tensix con limite de 180 W por chip.
- Procesamiento de documentos con ventanas de 512 a 4096 tokens: la ficha valida que la calidad no colapsa a 4096 tokens (34,0 frente a 34,4 tok/s), utiles para resumen y extraccion sobre texto moderado.
- Prototipado con `transformers`: cargar los safetensors en Python para pipelines de generacion, aunque la ejecucion optimizada requiere `tensix-runner`.
- Flujos interactivos en ingles y coreano: el modelo acierta 29 de 33 preguntas en BFP8, aplicable a atencion tecnica y soporte en esos idiomas.

## Benchmarks y rendimiento

Fidelidad frente a BF16 original (KL y top-1 sobre 80 ventanas WikiText-2, 39 de chat y 40 held-out de 512 tokens):

| Cuantizacion | Carpeta | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Respuestas correctas |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs BFP8 | bfp8-packed/ | 4,99 GB | 0,00084 | 0,00072 | 0,00083 | 0,00080 | 98,56% | 29/33 |
| Xylolabs BFP4 | bfp4-packed/ | 3,75 GB | 0,08578 | 0,06626 | 0,08905 | 0,08036 | 84,95% | 27/33 |

Rendimiento en Tenstorrent Blackhole (p300c, 180 W de limite, greedily decoding, ttnn 0.83.0, tensix-runner 0.3.0):

| Carpeta | Prompt (512 tok) | Decode | Decode a 4096 tok | Sostenido (512 tok) | Potencia | Energia |
|---|---:|---:|---:|---:|---:|---:|
| bfp8-packed/ | 102,4 tok/s | 34,4 tok/s | 34,0 tok/s | 34,6 tok/s | 55,6 W | 1,61 J/token |
| bfp4-packed/ | 99,9 tok/s | 35,6 tok/s | 35,1 tok/s | 36,0 tok/s | 53,3 W | 1,48 J/token |

Coincidencia de siguiente token frente al original (FP32, 48 tokens, dos prompts): BFP8 acerda 47 veces, BFP4 46 veces.

## Requisitos de hardware

- Inferencia en Tenstorrent Blackhole p300c (limite 180 W) o TT-QuietBox 2; la ficha no reporta ejecucion en GPUs NVIDIA.
- Tamano de pesos empaquetados: 4,99 GB (BFP8) y 3,75 GB (BFP4); el repo completo ocupa 8,8 GB.
- VRAM equivalente en GPUs no documentada; no cabe asumir compatibilidad directa con CUDA porque el formato es Tensix BFP.
- Despliegue mediante `tensix-runner` v0.3.0 y `ttnn 0.83.0`, con CPU boost desactivado para las mediciones.
- Rendimiento estimado: 34-36 tok/s de decodificacion, 100-102 tok/s de prompt processing y 1,48-1,61 J/token.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3-Nano-4B-Tenstorrent-Tensix (BFP8/BFP4) | 4,99 GB / 3,75 GB empaquetado | no disponible (medido a 4096 tok) | 34-36 tok/s en Blackhole; KL 0,00080 / 0,08036 | NVIDIA Nemotron Open Model License | Hugging Face (Xylolabs) |
| NVIDIA-Nemotron-3-Nano-4B-BF16 | ~8 GB (BF16 para 4B) | no disponible | no disponible en esta ficha | NVIDIA Nemotron Open Model License | Hugging Face (nvidia) |
| Modelos 4B en formato GGUF/INT4 (por ejemplo, familias Qwen/Llama 3-4B) | 2-3 GB | varian | no comparable, requieren CUDA/CPU | varias | Hugging Face |

La comparativa cuantitativa con modelos 4B de otras familias no esta disponible en la informacion proporcionada; la ficha solo compara BFP8 y BFP4 frente al BF16 original.

## Limitaciones y advertencias

- Es una cuantizacion: introduce divergencia inevitable respecto a BF16; en BFP4 la top-1 cae al 84,95% y el KL medio es 100 veces mayor que en BFP8.
- Compatibilidad limitada a Tenstorrent: los pesos estan empaquetados como tiles Tensix, no son directamente usables en vLLM, llama.cpp ni GPUs CUDA sin conversion.
- El proyecto es independiente de Tenstorrent Inc. (sin afiliacion, respaldo ni patrocinio) y esta limitado por los nombres de marca registrados.
- Licencia NVIDIA Nemotron Open Model License: es una licencia "other", no una licencia OSI; conviene revisar sus restricciones de uso comercial y redistribucion antes de produccion.
- Idiomas y sesgos: la ficha no detalla cobertura linguistica ni sesgos; solo reporta evaluacion en coreano e ingles.
- Riesgo de alucinacion inherente a un modelo de 4B con trazas de razonamiento largas; la fecha de corte de los datos es septiembre de 2024.
- Latencia medida con decodificacion greedy; configuraciones de muestreo o cuantizacion adicional pueden degradar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Pagina de desarrollador NVIDIA Nemotron: https://developer.nvidia.com/nemotron
- Datasets de preentrenamiento: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Datasets de postentrenamiento: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
- Benchmarks por texto: BENCHMARKS.md y accuracy-by-size.csv (incluidos en el repositorio)
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
