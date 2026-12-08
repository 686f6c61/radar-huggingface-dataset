# Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit

## Resumen

Qwen3-VL-8B-Instruct-MLX-6bit es una version cuantizada a 6 bits del modelo vision-lenguaje Qwen3-VL-8B-Instruct de Alibaba Qwen, publicada por Xylolabs para su uso con el framework MLX de Apple. El modelo original resuelve tareas multimodales (imagen y texto a texto) con un enfasis claro en percepcion visual, razonamiento espacial, OCR multilingue y comprension de video de larga duracion. Esta version concreta no altera la arquitectura: simplemente reduce el peso de los parametros para que el modelo pueda ejecutarse en hardware Apple Silicon con un consumo de memoria contenido.

La relevancia de esta ficha radica en que permite desplegar un VLM de 8.190 millones de parametros en equipos Mac con memoria unificada, manteniendo una fidelidad muy alta respecto al modelo BF16 de referencia. Segun las metricas del autor, la cuantizacion a 6 bits alcanza un 97,72 por ciento de top-1 en WikiText-2 y un 98,06 por ciento en el conjunto held-out, con una divergencia KL de 0,002354 y 0,001506 respectivamente, lo que la situa en un punto de compromiso excelente entre tamano (7,09 GB) y calidad.

El modelo base pertenece a la generacion Qwen3-VL, que introduce mejoras arquitectonicas como Interleaved-MRoPE, DeepStack y alineacion texto-marca temporal, orientadas a video y razonamiento espacial. Esta version cuantizada conserva el contexto nativo de 256K tokens del original (ampliable a 1M) y la licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) con ViT y LLM denso; mejoras Interleaved-MRoPE, DeepStack y alineacion texto-marca temporal |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256K tokens nativos, ampliable a 1M |
| Tipos de cuantizacion | 6 bits (esta version); el autor publica tambien 3, 4 y 8 bits |
| Idiomas soportados | no disponible (OCR del modelo base soporta 32 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 7,1 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct es un transformer denso de 8,19 mil millones de parametros que combina un codificador visual (ViT) con un modelo de lenguaje. La generacion Qwen3-VL incorpora tres innovaciones arquitectonicas principales: Interleaved-MRoPE, que asigna frecuencias completas a las dimensiones temporal, de anchura y de altura para mejorar el razonamiento sobre video de largo horizonte; DeepStack, que fusiona caracteristicas ViT de multiples niveles para afinar la alineacion imagen-texto; y una alineacion texto-marca temporal que sustituye a T-RoPE para localizar eventos con precision temporal. El contexto nativo es de 256K tokens y puede extenderse hasta 1M.

No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card original menciona un preentrenamiento visual mas amplio y de mayor calidad que permite "reconocerlo todo" (celebridades, anime, productos, puntos de referencia, flora y fauna) y una expansion del OCR de 19 a 32 idiomas. Esta version concreta es una conversion y cuantizacion del checkpoint original (hash `0c351dd01ed8`) realizada por Xylolabs, sin reentrenamiento: el autor declara metricas medidas contra la referencia BF16 en GPU completa con un control de auto-KL de 0,000000.

## Capacidades

- Generacion de texto y razonamiento multimodal (imagen y texto a texto).
- Percepcion visual avanzada: reconocimiento de objetos, escenas, celebridades, productos, logotipos, flora y fauna.
- Razonamiento espacial 2D y 3D: posiciones de objetos, puntos de vista, oclusiones y grounding para IA encarnada.
- Comprension de video de larga duracion con indexacion a nivel de segundo y recuperacion completa.
- OCR robusto en 32 idiomas, con tolerancia a baja iluminacion, desenfoque e inclinacion, y mejor manejo de caracteres raros o antiguos y jerga tecnica.
- Generacion de codigo visual: produce Draw.io, HTML, CSS y JavaScript a partir de imagenes o videos.
- Agente visual: opera interfaces de escritorio y moviles, reconoce elementos, comprende funciones e invoca herramientas.
- Soporte de tool calling y function calling (heredado del modelo base).
- Capacidades de agente y razonamiento multi-paso.
- Comprension de texto equiparable a modelos puramente de lenguaje, con fusion texto-vision sin perdida.
- Capacidades multilingues (el modelo base es multilingue; el detalle exacto de idiomas no esta disponible).

## Casos de uso

- Automatizacion de atencion al cliente con soporte visual: el modelo puede gestionar conversaciones multi-turno en las que el usuario adjunta capturas de pantalla o fotos de productos, gracias al contexto de 256K tokens y a su OCR integrado.
- Extraccion de datos de documentos escaneados: facturas, formularios y contratos con estructura compleja se procesan mediante OCR multilingue y parsing de estructura de documentos largos, adecuado para pipelines de digitalizacion.
- Agente de automatizacion de escritorio: reconocimiento de elementos de interfaz, comprension de funciones e invocacion de herramientas para completar tareas repetitivas en entornos GUI, aprovechando su capacidad de agente visual.
- Generacion de prototipos de interfaz a partir de bocetos: conversion de imagenes o videos en codigo Draw.io, HTML, CSS o JavaScript para acelerar el diseno front-end.
- Analisis de video de vigilancia o industrial: indexacion temporal a nivel de segundo y comprension de eventos en videos de horas de duracion, con localizacion precisa de marcas temporales.
- Asistencia en robotica y sistemas encarnados: grounding 3D y razonamiento espacial para tareas de manipulacion y navegacion que requieren comprender posiciones y oclusiones.
- Analisis de imagenes medicas o cientificas de apoyo: razonamiento STEM y matematico sobre figuras, con explicaciones causales y basadas en evidencia, util como herramienta de segunda opinion no diagnostica.
- Despliegue local en Mac para prototipado rapido: gracias a la cuantizacion a 6 bits y a MLX, investigadores pueden probar un VLM de 8B en un portatil Apple Silicon sin depender de GPU en la nube.

## Benchmarks y rendimiento

La model card de esta version cuantizada solo publica metricas de fidelidad respecto al modelo BF16 de referencia, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Se reproducen a continuacion los datos de fidelidad disponibles:

| Version | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit (esta) | 7,09 GB | 0,002354 | 97,72% | 0,002118 | 97,98% | 0,001506 | 98,06% | 7/7 |
| MLX 8-bit | 8,70 GB | 0,001815 | 98,00% | 0,001494 | 98,39% | 0,001720 | 98,16% | no disponible |
| MLX 4-bit | 4,72 GB | 0,024397 | 93,12% | 0,023631 | 93,02% | 0,019273 | 93,75% | no disponible |
| MLX 3-bit | 4,315 GB | 0,085923 | 88,31% | 0,075547 | 88,67% | 0,065867 | 88,39% | 6/7 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible para esta version cuantizada. El modelo base Qwen3-VL-8B-Instruct remite a graficas de rendimiento multimodal y de texto puro en su model card original, pero los valores numericos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: aproximadamente 7,1 GB solo para los pesos en 6 bits; con overhead de ejecucion (cache KV, activaciones, procesador de imagenes) conviene reservar entre 9 y 12 GB.
- Hardware objetivo: Apple Silicon (MLX). Funciona en Mac con memoria unificada de 16 GB o superior; 24 GB o mas es recomendable para contexto largo o video.
- GPU dedicadas: esta version esta empaquetada para MLX, por lo que no esta pensada para CUDA. Para GPU NVIDIA se deberia usar el checkpoint original en transformers o una cuantizacion GGUF/AWQ equivalente.
- Cabe en GPU de consumo Apple (M1, M2, M3, M4 en configuraciones Pro, Max y Ultra con memoria suficiente). En NVIDIA consumer (RTX 4090, 24 GB) cabria el modelo base en BF16, pero no con este formato MLX.
- Opciones de despliegue: runtime MLX (mlx-lm / mlx-vlm). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio concreto; para esos entornos habria que recurrir al modelo base o a otras cuantizaciones.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct-MLX-6bit (esta) | 8,19B | 256K (hasta 1M) | 6 bits MLX | Apache 2.0 | Hugging Face (Xylolabs) |
| Qwen3-VL-8B-Instruct (base) | 8,19B | 256K (hasta 1M) | BF16 | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-VL-8B-Instruct-MLX-4bit | 8,19B | 256K (hasta 1M) | 4 bits MLX | Apache 2.0 | Hugging Face (Xylolabs) |
| Qwen3-VL-8B-Instruct-MLX-8bit | 8,19B | 256K (hasta 1M) | 8 bits MLX | Apache 2.0 | Hugging Face (Xylolabs) |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de rendimiento de tareas que permitan contrastar con alternativas de otros fabricantes (por ejemplo, Llama 3.2 Vision u otros VLM de tamano similar). Los datos de fidelidad de las variantes 3, 4, 6 y 8 bits se detallan en la seccion de benchmarks.

## Limitaciones y advertencias

- Alucinacion: como todo modelo generativo, puede inventar contenido, especialmente en descripciones de imagenes ambiguas o documentos con OCR deficiente. No debe usarse como fuente unica de verdad en dominios criticos.
- Sesgos: no se documentan en la informacion disponible los sesgos conocidos del modelo base; al heredar el preentrenamiento de Qwen3-VL, es previsible que arrastre sesgos culturales y de representacion del corpus original.
- Contexto e idioma: aunque el contexto nativo es de 256K tokens, el rendimiento puede degradarse en los extremos de la ventana. El detalle exacto de idiomas soportados no esta disponible; el OCR cubre 32 idiomas, pero la calidad del texto generado en idiomas distintos del ingles y el chino puede variar.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; conviene conservar el aviso de licencia y el reconocimiento del modelo base Qwen.
- Formato: esta cuantizacion esta atada a MLX; no es portable directamente a CUDA, vLLM o llama.cpp. Para produccion en servidores NVIDIA hay que usar el checkpoint original u otra cuantizacion.
- Fidelidad de la cuantizacion: aunque las metricas KL son muy bajas, la cuantizacion a 6 bits puede introducir degradaciones sutiles en tareas de OCR fino o grounding espacial que no se reflejan en las metricas de perplejidad.
- Madurez del repositorio: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue publicado en diciembre de 2026; no hay evidencia de uso en produccion ni validacion independiente de las metricas del autor.
- Uso responsable: al ser un VLM con capacidad de operar interfaces, debe supervisarse en entornos de agente para evitar acciones no deseadas.

## Enlaces

- Repositorio Hugging Face de esta version: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Version MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit
- Version MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit
- Version MLX 3-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit
- Repositorio de herramientas de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Chat oficial de Qwen: https://chat.qwenlm.ai/
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Paper de referencia (arXiv:2502.13923): https://arxiv.org/abs/2502.13923
- Paper de referencia (arXiv:2409.12191): https://arxiv.org/abs/2409.12191
- Paper de referencia (arXiv:2308.12966): https://arxiv.org/abs/2308.12966
