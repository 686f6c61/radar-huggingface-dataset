# omko-ai/Qwen4-35B-A3B-AppleSilicon-24GB-MLX

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, desarrollado por el equipo Qwen. Esta ficha corresponde a la build cuantizada en MLX publicada por omko-ai, optimizada para ejecutarse en Macs con Apple Silicon y 24 GB de memoria unificada o mas mediante el runtime oMLX.

La build ocupa 23,7 GB en disco y aplica cuantizacion de 3 bits, con una deriva media de KLD de 0,241 y un 86,1 % de coincidencia en el token mas probable respecto al modelo original en BF16, medido sobre 854.335 tokens. Es relevante porque permite ejecutar un MoE de 35B en hardware de consumo Apple con una fidelidad notable frente a otras builds publicas de tamano similar.

Esta variante concreta acepta solo texto como entrada (las builds de 36 GB y 48 GB del mismo autor anaden imagen). El modelo se sirve mediante una API compatible con OpenAI en el puerto 8000 de oMLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), tipo qwen4_moe, formato MLX |
| Parametros totales | 35B (segun denominacion del modelo base) |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (build de 23,7 GB en disco) |
| Idiomas soportados | no disponible |
| Licencia | OOML (license_name: ooml, license: other) |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Esta build no ha sido reentrenada: es una cuantizacion a 3 bits del checkpoint original en BF16 de Qwen/Qwen4-35B-A3B, realizada con la receta Omko Fit v1 y empaquetada para el runtime oMLX.

La evaluacion de la cuantizacion se hizo comparando cada build con el modelo original en BF16 sobre 854.335 tokens generados a partir de 600 prompts de dominios de chat, codigo, uso de herramientas, matematicas y multilingue. La metrica Mean KLD mide la divergencia de las probabilidades del siguiente token sobre los 1.024 tokens mas probables del original (menor es mejor) y "same top token" indica la frecuencia con la que la build elige el mismo siguiente token que el original. Los detalles del entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto en modo chat y completado, con API compatible con OpenAI servida por oMLX.
- Razonamiento y matematicas: el ejemplo de la model card incluye una consulta aritmetica (17 * 23) con parametros de muestreo recomendados.
- Codigo y uso de herramientas: los prompts de evaluacion cubren coding y tool-use, aunque la model card no detalla el soporte formal de function calling.
- Capacidades multilingues: los prompts de evaluacion incluyen datos multilingues, pero no se especifica la lista de idiomas.
- Entrada de solo texto en esta build de 24 GB (las builds de 36 GB y 48 GB admiten texto e imagen).
- No se mencionan modo thinking, audio ni otras capacidades especiales en la informacion disponible.

## Casos de uso

- Asistente local en Mac: ejecutar un MoE de 35B en un Mac con 24 GB o mas mediante oMLX, con la API en localhost:8000, para prototipos y uso personal sin depender de la nube.
- Generacion de codigo en el editor: integrar la API compatible con OpenAI en extensiones o agentes de programacion locales, aprovechando los 3B parametros activos para mantener 75 tokens por segundo.
- Automatizacion de tareas con tool calling: conectar agentes que consuman el endpoint /v1/chat/completions para encadenar llamadas a herramientas en flujos multi-paso.
- Analisis de documentos y resumenes: procesar textos largos en local; la longitud de contexto no esta publicada, por lo que conviene validarla antes de usarla en produccion.
- Evaluacion e investigacion de cuantizacion: usar la build como referencia de 3 bits con KLD medido (0,241) para comparar tecnicas de compresion en Apple Silicon.
- Desarrollo offline y entornos con requisitos de privacidad: el modelo corre integramente en el Mac, sin enviar datos a servidores externos.
- Chat de proposito general multilingue: conversaciones multi-turno con los parametros de muestreo recomendados (temperature 1.0, top-p 0.95, top-k 20, min-p 0).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica comparativa publicada es de fidelidad de la cuantizacion frente al modelo original y frente a otras builds:

| Build | Tamano (GB) | Mean KLD | Same top token |
|---|---|---|---|
| VisualInference 3bit-32GB | 22,40 | 0,277 | 84,6 % |
| Omko MLX 24GB (esta build) | 23,68 | 0,241 | 86,1 % |
| VisualInference 2bit-24GB* | 24,82 | 0,498 | 78,5 % |

Rendimiento medido en un Mac mini con Apple M5 Pro (48 GB) en oMLX: 75 tokens por segundo para esta build, 89 tok/s para la build de 36 GB y 84 tok/s para la de 48 GB.

## Requisitos de hardware

- Memoria: Mac con Apple Silicon y 24 GB o mas; con SSD N-gram Offload activado, oMLX mantiene unos 15 GB de la build en memoria.
- GPU: hardware Apple Silicon (M5 Pro medido en la model card); no aplica a GPU dedicadas NVIDIA/AMD en esta build (existe una build GGUF para llama.cpp en GPUs, CPUs y Macs desde 12,95 GB).
- Cabe en GPU de consumo: si, en Macs de 24 GB o mas; no es una build para RTX 4090 ni similares.
- Despliegue: oMLX 0.8.5 o superior en macOS 15 o superior; servidor con interfaz OpenAI en http://localhost:8000/v1 o mediante omlx-cli serve --port 8000.
- Latencia y throughput: 75 tokens por segundo en Mac mini con M5 Pro de 48 GB.
- Requisitos de configuracion: activar Trust Remote Code (el tokenizer es codigo Python) y SSD N-gram Offload.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omko MLX 24GB (esta build) | 35B totales / 3B activos | no disponible | KLD 0,241; 86,1 % top token; 75 tok/s | OOML | Hugging Face, requiere oMLX |
| VisualInference 3bit-32GB | 35B / 3B activos (cuantizado) | no disponible | KLD 0,277; 84,6 % top token | no disponible | Hugging Face |
| VisualInference 2bit-24GB* | 35B / 3B activos (cuantizado) | no disponible | KLD 0,498; 78,5 % top token | no disponible | Hugging Face |
| Omko MLX 36GB | 35B / 3B activos (cuantizado) | no disponible | KLD 0,080; 91,9 % top token; 89 tok/s | OOML | Hugging Face, texto e imagen |
| Qwen/Qwen4-35B-A3B (original) | 35B / 3B activos | no disponible | referencia BF16 | no disponible | Hugging Face, texto e imagen |

## Limitaciones y advertencias

- La licencia OOML (license: other) no es una licencia open source estandar; hay que revisar el archivo LICENSE del repositorio antes de cualquier uso comercial.
- La cuantizacion a 3 bits introduce deriva respecto al modelo original (KLD 0,241; 13,9 % de tokens con top token distinto), lo que puede afectar a tareas sensibles a la precision.
- Esta build solo acepta texto; si se necesita vision hay que usar las builds de 36 GB o 48 GB.
- La longitud de contexto y los idiomas soportados no estan publicados en la informacion disponible.
- Requiere activar Trust Remote Code porque el tokenizer es codigo Python, lo que implica ejecutar codigo del repositorio.
- Depende de oMLX 0.8.5 o superior y macOS 15 o superior; no funciona en llama.cpp ni en vLLM sin conversion.
- El rendimiento de 75 tok/s se midio en un M5 Pro de 48 GB; en Macs de 24 GB con chips inferiores el throughput sera menor.
- Riesgo de alucinacion y sesgos: no hay informacion publicada especifica para esta build; son los del modelo base Qwen4-35B-A3B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-24GB-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de 36 GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-36GB-MLX
- Build de 48 GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-48GB-MLX
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF
- Runtime oMLX: https://github.com/jundot/omlx
- Releases de oMLX: https://github.com/jundot/omlx/releases
- Receta Omko Fit v1: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- Equipo Qwen: https://huggingface.co/Qwen
