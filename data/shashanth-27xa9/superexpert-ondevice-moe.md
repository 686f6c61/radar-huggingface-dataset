# shashanth-27xA9/SuperExpert-OnDevice-MoE

## Resumen

SuperExpert-OnDevice-MoE es un repositorio de modelos comprimidos en formato GGUF publicado por el investigador Shashanth Athukuri (usuario `shashanth-27xA9` en Hugging Face). No se trata de un modelo entrenado desde cero, sino de una cartera de 11 checkpoints derivados de modelos abiertos de terceros (Qwen3, GLM-4, DeepSeek y GPT-OSS) que han sido cuantizados y, en varios casos, podados mediante una técnica propia denominada calibración de super-expertos con máscara por capas (*Masked Activation Super-Expert Calibration*).

El objetivo declarado es hacer viable la ejecución en dispositivo (*on-device*) y en GPUs de gama media (Tesla T4, 16 GB de VRAM) de modelos que originalmente ocupan entre 56 y 151 GiB en pesos completos. Para ello combina cuantización directa en streaming `Safetensors -> Q3_K_M` mediante `llama.cpp`, poda selectiva de expertos en arquitecturas MoE (por ejemplo, de 512 a 224 expertos en Qwen3-Next-80B-A3B) y verificación empírica con `llama-completion`.

Los metadatos del Hub indican un total de 8.190.735.360 parámetros de pesos completos asociados al repositorio y un tamaño agregado de 103,1 GB, aunque el repositorio contiene múltiples submodelos con tamaños individuales muy distintos (desde 2,33 GiB hasta 16,24 GiB). El modelo es relevante ahora porque demuestra una ruta práctica de compresión agresiva de MoE para hardware limitado, aunque los resultados de benchmark son muy desiguales entre submodelos y algunos presentan degradaciones severas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) en los submodelos derivados de Qwen3-A3B, Qwen3-Next-80B-A3B, GLM-4.7-Flash y GPT-OSS; transformers densos en los derivados de Qwen3-4B/8B, GLM-4-9B y Qwen2.5-Coder-7B |
| Parámetros totales | 8.190.735.360 (metadatos del Hub, agregado del repositorio); no disponible por submodelo |
| Parámetros activos | No disponible (los submodelos MoE derivados de arquitecturas A3B activan aproximadamente 3B por token según el modelo upstream, dato no confirmado en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF `Q3_K_M`, GGUF `Q4_K_M` y `MXFP4` nativo (en el submodelo GPT-OSS-120B) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; conversión desde `Safetensors` en streaming |

## Arquitectura y entrenamiento

El repositorio no entrena modelos nuevos: parte de pesos completos publicados por terceros (`Qwen/Qwen3-Next-80B-A3B-Instruct`, `zai-org/GLM-4-32B-0414`, `zai-org/GLM-4.7-Flash`, `Qwen/Qwen3-30B-A3B-Instruct-2507`, `openai/gpt-oss-120b`, `Qwen/Qwen3-30B-A3B`, `zai-org/GLM-4-9B-0414`, `deepseek-ai/DeepSeek-R1-0528-Qwen3-8B`, `Qwen/Qwen3-8B`, `Qwen/Qwen2.5-Coder-7B-Instruct` y `Qwen/Qwen3-4B`) y aplica un pipeline de compresión en tres fases. La primera es una cuantización directa en streaming desde `Safetensors` a bloques `Q3_K_M` de `llama.cpp` mediante una biblioteca C++ (`libstream_quant.so`) con caché LRU, que evita materializar ficheros intermedios FP16/BF16 de 60 a 160 GiB y permite operar con techos de RAM de 30 GiB.

La segunda fase es la calibración de super-expertos por capas: se ejecutan pasadas forward de una sola capa `Qwen3NextDecoderLayer` con `attention_mask` filtrado sobre prompts de código con plantilla de chat, aritmética, ARC-Challenge y GSM8K, y se retienen los expertos enrutados de mayor saliencia (224 de 512 en el caso de 80B, o 16 de 128 y 32 de 128 en los submodelos GPT-OSS y Qwen3-30B-A3B), junto con las puertas de enrutado recortadas. En Qwen3-Next-80B-A3B esto supone una reducción de 9,3x, de 151,49 GiB a 16,24 GiB. La tercera fase es una puerta de verificación empírica: cada GGUF publicado se somete a inferencia real con `llama-completion` y se evalúa con 30 muestras de ARC-Challenge, 30 de GSM8K y medición de throughput en Tesla T4. No se documenta ningún proceso de RLHF, DPO o ajuste fino propio en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés (etiqueta `conversational` en el Hub).
- Razonamiento aritmético y de sentido común evaluado con GSM8K y ARC-Challenge en los submodelos mejor calibrados.
- Generación de código en los derivados de Qwen2.5-Coder-7B-Instruct y en el calibrado con prompts de código.
- Modo de razonamiento explícito en el derivado de DeepSeek-R1-0528-Qwen3-8B, que emplea etiquetas think.
- Ejecución local mediante `llama.cpp`, con compatibilidad declarada con endpoints (`endpoints_compatible`).
- Compresión y poda de MoE como capacidad de herramienta del repositorio (pruner en streaming y calibración por capas).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni multimodalidad.
- Capacidad multilingüe limitada al inglés según la etiqueta de idioma del Hub.

## Casos de uso

- Evaluación comparativa de técnicas de compresión: el repositorio incluye 11 GGUF con métricas medidas en ARC-Challenge, GSM8K y throughput en T4, lo que permite reproducir y contrastar estrategias de cuantización y poda de MoE en un entorno controlado.
- Inferencia local en GPU de 16 GB: el submodelo Qwen3-30B-A3B-Instruct-2507 en `Q3_K_M` ocupa 13,70 GiB y alcanza 73,42 tok/s en T4 con 96,67% en ARC-Challenge y GSM8K, lo que lo hace apto para asistentes de texto en máquinas con una sola GPU de gama media.
- Prototipado en Google Colab o Kaggle: el notebook `SuperExpert_Colab_Lab.ipynb` proporciona una interfaz Gradio y scripts de evaluación que permiten probar los modelos y ejecutar el pruner sin infraestructura propia.
- Razonamiento aritmético en entornos sin conectividad: los derivados de Qwen3-8B y Qwen3-4B en `Q4_K_M` (4,68 GiB y 2,33 GiB) obtienen 93,33% en GSM8K con 30 muestras, adecuados para cálculo y resolución de problemas en local.
- Generación de código asistida en local: Qwen2.5-Coder-7B-Instruct en `Q4_K_M` (4,36 GiB) sirve para autocompletado y explicación de código en flujos de desarrollo sin salida a la nube, aunque su ARC-Challenge medido es de 83,33%.
- Investigación sobre poda de mezcla de expertos: los submodelos con reducción de expertos (512 a 224, 128 a 16, 128 a 32) permiten estudiar el impacto de la poda en calidad frente a tamaño, comparando directamente con los checkpoints sin podar del mismo repositorio.
- Despliegue con `llama.cpp` en servidores modestos: los formatos GGUF son compatibles con `llama-server`, lo que facilita exponer una API compatible con OpenAI en hardware de 16 a 24 GB de VRAM.

## Benchmarks y rendimiento

Datos medidos por el autor en Tesla T4 con 30 muestras por tarea (`benchmarks/verified_benchmarks_all11.json`):

| Submodelo | Huella | Método | ARC-Challenge (30) | GSM8K (30) | Throughput (T4) |
|---|---|---|---|---|---|
| Qwen3-30B-A3B-Instruct-2507 | 13,70 GiB | Streaming `Q3_K_M` | 96,67% | 96,67% | 73,42 tok/s |
| Qwen3-Next-80B-A3B-SuperExpert | 16,24 GiB | 512 → 224E + `Q3_K_M` | 90,00% | 93,33% | 55,59 tok/s |
| GLM-4-32B-0414 | 14,80 GiB | Streaming `Q3_K_M` | 96,67% | 73,33% | 8,95 tok/s |
| GLM-4.7-Flash-30B-A3B | 13,39 GiB | Streaming `Q3_K_M` | 86,67% | 73,33% | 50,28 tok/s |
| Qwen3-8B | 4,68 GiB | `Q4_K_M` | 93,33% | 93,33% | 3,0 tok/s |
| GLM-4-9B-0414 | 5,74 GiB | `Q4_K_M` | 90,0% | 66,67% | 2,3 tok/s |
| Qwen3-4B | 2,33 GiB | `Q4_K_M` | 83,33% | 93,33% | 5,2 tok/s |
| Qwen2.5-Coder-7B-Instruct | 4,36 GiB | `Q4_K_M` | 83,33% | 70,0% | 3,3 tok/s |
| DeepSeek-R1-0528-Qwen3-8B | 4,68 GiB | `Q4_K_M` (etiquetas think) | 3,33% | 23,33% | 3,0 tok/s |
| OpenAI GPT-OSS-120B SuperExpert | 11,07 GiB | 128 → 16E + `MXFP4` | 10,0% | 0,0% | 2,8 tok/s |
| Qwen3-30B-A3B SuperExpert | 4,99 GiB | 128 → 32E + `Q4_K_M` | 3,33% | 0,0% | 6,1 tok/s |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible. Las muestras de evaluación (30 por tarea) son pequeñas, por lo que la incertidumbre estadística es alta y los porcentajes deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,33 GiB y 16,24 GiB según submodelo y cuantización; los `Q3_K_M` de modelos de 30B en adelante requieren 11 a 16 GiB de VRAM o memoria unificada.
- GPU recomendadas: Tesla T4 (16 GB) es la plataforma de referencia en las mediciones publicadas; GPUs de 16 GB en adelante (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090, A10G, L4) pueden alojar los submodelos de 13 a 16 GiB; los submodelos de 2 a 5 GiB caben en GPUs de 8 GB (RTX 3060, RTX 4060).
- Cabe en GPU de consumo: sí, los submodelos `Q4_K_M` de 4B a 8B (2,33 a 5,74 GiB) y los `Q3_K_M` de 30B-A3B (13,39 a 14,80 GiB) en GPUs de 16 GB; el de 80B SuperExpert (16,24 GiB) exige 24 GB para dejar margen de contexto y KV cache.
- Opciones de despliegue: `llama.cpp` (cuantización streaming, `llama-completion`, `llama-server`), formato GGUF compatible con Ollama y llama-cpp-python; no se menciona compatibilidad con vLLM o TGI en la información disponible.
- Latencia y throughput: 73,42 tok/s para Qwen3-30B-A3B-Instruct-2507, 55,59 tok/s para Qwen3-Next-80B-A3B-SuperExpert, 50,28 tok/s para GLM-4.7-Flash, 8,95 tok/s para GLM-4-32B-0414 y 2,3 a 6,1 tok/s para los submodelos densos pequeños, todo medido en Tesla T4.
- El proceso de cuantización en streaming requiere como máximo 30 GiB de RAM del sistema, según la documentación del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Evaluación |
|---|---|---|---|---|---|
| SuperExpert-OnDevice-MoE (este repo) | 8,19B (metadatos agregados) | No disponible | Apache 2.0 | GGUF en Hugging Face | 96,67% ARC / 96,67% GSM8K en la mejor variante (T4, 30 muestras) |
| Qwen3-30B-A3B-Instruct-2507 (upstream) | 30B totales, ~3B activos | No disponible en esta ficha | Apache 2.0 | Safetensors en Hugging Face | Comparativa directa con la versión `Q3_K_M` publicada aquí |
| Qwen3-Next-80B-A3B-Instruct (upstream) | 80B totales, ~3B activos | No disponible en esta ficha | Apache 2.0 | Safetensors en Hugging Face | Base del SuperExpert 512 → 224E, que retiene 90% ARC y 93,33% GSM8K |
| GPT-OSS-120B (upstream) | 120B totales | No disponible en esta ficha | Apache 2.0 | Safetensors/MXFP4 en Hugging Face | El SuperExpert 128 → 16E del repo cae a 10% ARC y 0% GSM8K |

La comparativa con los checkpoints completos upstream es únicamente estructural: la ficha no dispone de resultados de benchmark de los modelos originales para contrastar la pérdida de calidad con números.

## Limitaciones y advertencias

- Calidad muy desigual: tres submodelos (DeepSeek-R1-0528-Qwen3-8B, GPT-OSS-120B SuperExpert y Qwen3-30B-A3B SuperExpert) presentan resultados de 0% a 23,33% en GSM8K y de 3,33% a 10% en ARC-Challenge, lo que indica degradación severa por la poda o por problemas de formato de salida, y desaconseja su uso en producción.
- La evaluación con 30 muestras por tarea tiene baja significancia estadística y no se han publicado métricas de MMLU, HumanEval ni evaluaciones multilingües.
- Sesgos: proceden de los modelos upstream (Qwen, GLM, DeepSeek, GPT-OSS) y no se documenta ninguna mitigación adicional por parte del autor.
- Riesgo de alucinación: no se publica evaluación específica de factualidad; los modelos con degradación de benchmark deben tratarse como no fiables.
- Limitación de idioma: el modelo está etiquetado solo en inglés (`en`); no hay evidencia de rendimiento en castellano.
- Contexto: la longitud de contexto no está documentada, por lo que no se puede planificar el uso en conversaciones largas ni en tareas de contexto extenso.
- Licencia: Apache 2.0 permite uso comercial, pero las obligaciones de atribución y las licencias de los modelos upstream deben verificarse antes de redistribuir derivados.
- Repositorio con 103,1 GB y 11 submodelos: el tamaño agregado complica la descarga y la gestión de almacenamiento; conviene clonar solo el subdirectorio necesario.
- No hay historial de mantenimiento ni comunidad (0 likes), por lo que los artefactos pueden no recibir correcciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shashanth-27xA9/SuperExpert-OnDevice-MoE
- Perfil del autor: https://huggingface.co/shashanth-27xA9
- Notebook de laboratorio en Google Colab: https://colab.research.google.com/drive/1m0cLy-X0Q4vLSfGnNF4lKpg2S3W_lJdI
- Repositorio de referencia `llama.cpp`: no disponible en la información proporcionada (enlace no incluido en la búsqueda)
- Resultados de benchmark del autor (`benchmarks/verified_benchmarks_all11.json`): ruta interna del repositorio, no se proporciona URL directa
