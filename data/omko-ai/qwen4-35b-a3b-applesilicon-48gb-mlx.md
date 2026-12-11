# omko-ai/Qwen4-35B-A3B-AppleSilicon-48GB-MLX

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) desarrollado por el equipo Qwen, con 56.800 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que le permite ofrecer una calidad cercana a modelos densos mucho mayores con un coste de inferencia reducido. Acepta entrada de texto e imagen, lo que lo situa en la categoria de modelos multimodales.

Esta ficha corresponde a una compilacion cuantizada en formato MLX realizada por el usuario omko-ai, optimizada para Macs con Apple Silicon y 48 GB de memoria unificada o mas. No es el modelo original, sino una conversion de 3 bits (segun los tags) pensada para ejecutarse en el runtime oMLX, con un tamano en disco de 34,9 GB y un peso en memoria de aproximadamente 27 GB cuando se activa la funcion de offload de n-gramas en SSD.

La relevancia de esta build radica en que permite ejecutar un modelo MoE multimodal de 35B en hardware de consumo Apple sin GPU dedicada, con una velocidad medida de 84 tokens por segundo en un Mac mini con M5 Pro y 48 GB. El autor reporta una divergencia media (KLD) de 0,060 frente al modelo original en BF16 y una coincidencia del 93,0% en el token superior, lo que la situa como la build con menor perdida de calidad entre las seis comparadas en su model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, base Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 (56,8B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits (build MLX); el autor ofrece variantes de 24 GB, 36 GB y 48 GB |
| Idiomas soportados | No disponible (el modelo base es multilingue segun Qwen, pero no se detalla en la informacion) |
| Licencia | OOML (licencia propia del autor, basada en "other") |
| Formato de pesos | safetensors (MLX), 34,9 GB en disco |
| Runtime | oMLX 0.8.5 o superior, macOS 15 o superior |
| Entrada | Texto e imagen |
| Tamano del repo | 34,9 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 56,8B de parametros totales y aproximadamente 3B activos por token, lo que reduce drasticamente el coste computacional por token frente a un modelo denso equivalente. La model card de esta build no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponderia a la model card del modelo original de Qwen, que no se incluye en la informacion proporcionada.

La innovacion tecnica destacable de esta compilacion concreta es el uso de MTP (multi-token prediction) para el drafting especulativo, que se activa automaticamente en oMLX, y la funcion de SSD N-gram Offload, que permite mantener solo unos 27 GB del modelo en memoria mientras el resto se descarga desde SSD. El autor reporta que la cuantizacion a 3 bits mantiene una divergencia media (KLD) de 0,060 y un 93,0% de coincidencia en el token superior respecto al modelo BF16 original, evaluado sobre 854.335 tokens generados a partir de 600 prompts de chat, codigo, uso de herramientas, matematicas y multilingue.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta entrada de texto e imagen (pipeline image-text-to-text).
- Procesamiento de imagenes: la API de oMLX acepta contenido de tipo image_url en las peticiones.
- Razonamiento multi-paso y uso de herramientas: el modelo base esta disenado para tareas de tool-use, segun los conjuntos de evaluacion empleados por el autor (prompts de tool-use).
- Capacidades matematicas y de codigo: evaluado con prompts de matematicas y programacion en la comparativa de builds.
- Capacidades multilingues: el autor incluye prompts multilingues en su evaluacion, aunque no se detallan los idiomas concretos.
- Decodificacion especulativa mediante MTP, activada por defecto en oMLX.
- Servidor compatible con la API de OpenAI en localhost:8000/v1.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac: el modelo puede generar y revisar codigo en un flujo de trabajo privado, sin enviar datos a la nube, aprovechando los 84 tok/s medidos en M5 Pro con 48 GB.
- Analisis de capturas de pantalla y diagramas: al aceptar entrada de imagen, se puede usar para extraer texto de capturas, interpretar diagramas de arquitectura o describir interfaces en herramientas internas.
- Agente autonomo con tool calling: integrado en un agente que consuma la API compatible con OpenAI, el modelo puede encadenar llamadas a funciones para tareas de automatizacion de escritorio o gestion de ficheros.
- Prototipado de aplicaciones multimodales sin coste de API: investigadores y desarrolladores pueden montar un endpoint local para probar pipelines de vision-lenguaje antes de pasar a produccion en la nube.
- Procesamiento por lotes de documentos con imagenes en un Mac de sobremesa: con 27 GB en memoria y offload a SSD, se pueden procesar lotes de facturas o formularios escaneados durante la noche.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio sirve como referencia reproducible para estudiar el impacto de la cuantizacion a 3 bits en un MoE multimodal, con metricas KLD y coincidencia de token superior publicadas.
- Asistencia en matematicas y analisis de datos en entornos educativos o de investigacion con hardware Apple, manteniendo la confidencialidad de los datos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Lo que si publica es una comparativa de fidelidad de cuantizacion frente al modelo original en BF16, medida sobre 854.335 tokens:

| Build | Tamano (GB) | KLD media | Coincidencia token superior |
|---|---|---|---|
| Shiftedx Quality | 33,33 | 0,184 | 87,7% |
| Xylolabs MLX-4bit | 34,81 | 0,075 | 92,1% |
| Omko MLX 48GB (esta build) | 34,90 | 0,060 | 93,0% |
| Unsloth MLX-4bit | 34,90 | 0,067 | 92,8% |
| mlx-community oQ4e-mtp | 35,20 | 0,080 | 92,0% |
| VisualInference 4bit-36GB | 36,45 | 0,085 | 91,7% |

Ademas, el autor reporta velocidades de generacion en un Mac mini con M5 Pro (48 GB) para sus tres builds: 75 tok/s (24 GB), 89 tok/s (36 GB) y 84 tok/s (48 GB, esta build).

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: Mac con Apple Silicon y 48 GB de memoria unificada o mas para esta build concreta.
- VRAM estimada: no aplica en el sentido tradicional; con SSD N-gram Offload activado, oMLX mantiene unos 27 GB en memoria y el resto se lee desde SSD.
- GPU recomendadas: Apple M5 Pro o superior con 48 GB; el autor probo en un Mac mini M5 Pro. No se especifican otros chips.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 48 GB o mas; no esta pensado para GPUs NVIDIA/AMD de consumo.
- Opciones de despliegue: oMLX 0.8.5+ (aplicacion de barra de menu o CLI `omlx-cli serve`), con API compatible con OpenAI. Existe una build GGUF del mismo autor para llama.cpp en GPUs, CPUs y Macs desde 12,95 GB.
- Latencia y throughput: 84 tok/s en Mac mini M5 Pro (48 GB); 75 tok/s en la build de 24 GB y 89 tok/s en la de 36 GB, siempre segun el autor.
- Requisitos de software: macOS 15 o superior, Trust Remote Code activado (el tokenizer es codigo Python) y SSD N-gram Offload activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omko MLX 48GB (esta build) | 56,8B totales / ~3B activos | No disponible | Texto e imagen | OOML | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B (original) | 56,8B totales / ~3B activos | No disponible | Texto e imagen | No disponible en la informacion | Hugging Face |
| Omko MLX 36GB | 56,8B totales / ~3B activos | No disponible | Texto e imagen | OOML | Hugging Face, MLX |
| Omko MLX 24GB | 56,8B totales / ~3B activos | No disponible | Solo texto | OOML | Hugging Face, MLX |
| omko-ai GGUF (llama.cpp) | 56,8B totales / ~3B activos | No disponible | No disponible | OOML | Hugging Face, GGUF |

Las builds de Xylolabs, Unsloth, mlx-community y VisualInference aparecen en la comparativa de fidelidad del autor, pero no se dispone de sus fichas tecnicas completas en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia OOML es una licencia propia del autor, no una licencia estandar de codigo abierto; es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial.
- Al ser una cuantizacion a 3 bits, existe una perdida de fidelidad respecto al modelo original (KLD media de 0,060, 7% de tokens con cambio en el token superior); en tareas sensibles a la precision puede degradarse el rendimiento.
- El modelo solo funciona en Macs con Apple Silicon y 48 GB o mas; no es portable a otros entornos sin recurrir a la build GGUF o al modelo original.
- Requiere activar Trust Remote Code porque el tokenizer es codigo Python, lo que implica ejecutar codigo del repositorio.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de sesgo o robustez en la informacion disponible.
- No se detallan los idiomas soportados ni la longitud de contexto, lo que limita la planificacion de aplicaciones que dependan de ventanas largas o de idiomas distintos del ingles.
- El rendimiento medido (84 tok/s) corresponde a un Mac mini M5 Pro con 48 GB; en chips anteriores (M1, M2, M3) el throughput sera previsiblemente menor, aunque no se aportan cifras.
- La fecha de creacion del repositorio (diciembre de 2026) y la referencia a macOS 27.0 en las pruebas indican que el ecosistema puede estar en evolucion; conviene verificar la compatibilidad de oMLX antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-48GB-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de 24 GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-24GB-MLX
- Build de 36 GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-36GB-MLX
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF
- Runtime oMLX: https://github.com/jundot/omlx
- Releases de oMLX: https://github.com/jundot/omlx/releases
- Instalador de uv: https://astral.sh/uv/install.sh
