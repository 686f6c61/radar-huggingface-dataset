# Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit

## Resumen

Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo multimodal Qwen3-VL-8B-Instruct de Qwen (Alibaba). El modelo base acepta texto e imagenes como entrada (pipeline image-text-to-text) y esta pensado para ejecutarse en Apple Silicon mediante `mlx-lm`, sin requerir GPU dedicada. Esta ficha describe la version cuantizada publicada por Xylolabs, no el modelo original.

La relevancia de esta variante reside en la eficiencia del empaquetado: segun la model card, los pesos ocupan 4,717 GB frente a 5,761 GB de los pesos de 4 bits de otro publicador, con una divergencia media KL de 0,0224 frente a 0,0860 respecto a BF16. El autor indica que un Mac de 16 GB puede alojar una ventana de 32K tokens con estos pesos. El repositorio ocupa 4,7 GB y acumula 406 descargas en Hugging Face.

El modelo se publica bajo licencia Apache 2.0, con fecha de creacion el 3 de diciembre de 2026 y ultima actualizacion el 26 de diciembre de 2026. No se detallan en la informacion disponible la arquitectura interna exacta, la longitud de contexto oficial del modelo base ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de la familia Qwen3-VL; tipo qwen3_vl) |
| Parametros totales | no disponible (el identificador indica 8B en el modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma oficial; la model card indica que un Mac de 16 GB aloja 32K de contexto con estos pesos |
| Tipos de cuantizacion | 4 bits (MLX), por debajo de 4,5 bpw segun el autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca mlx) |

## Arquitectura y entrenamiento

No se proporcionan detalles de la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Se sabe que el modelo base es Qwen/Qwen3-VL-8B-Instruct y que la variante aqui documentada es una cuantizacion de tipo `quantized` con relacion `base_model_relation: quantized`, generada por Xylolabs y destinada a la libreria MLX de Apple.

El unico dato tecnico de entrenamiento o ajuste disponible es el de la cuantizacion: el autor reporta que sus pesos de 3 y 4 bits quedan por debajo de 4,5 bpw. La calidad se evalua mediante divergencia KL respecto a BF16 sobre WikiText-2, textos de chat y texto reservado, con valores de KL medio de 0,0758 (3 bits), 0,0224 (4 bits), 0,0020 (6 bits) y 0,0017 (8 bits), y una coincidencia Top-1 media del 93,3 % para la version de 4 bits.

## Capacidades

- Generacion de texto e interaccion conversacional (etiqueta `conversational`).
- Entrada multimodal de imagen y texto (`image-text-to-text`): el modelo puede recibir imagenes junto con instrucciones textuales.
- Ajuste a instrucciones (variante Instruct del modelo base).
- Ejecucion local en Apple Silicon a traves de MLX.
- No se documentan en la informacion disponible capacidades de tool calling, uso de agentes, razonamiento multi-paso, modo thinking, audio ni una lista concreta de idiomas.

## Casos de uso

- Descripcion y analisis de imagenes en local: el modelo acepta imagen y texto, por lo que puede generar descripciones, resumenes o respuestas a preguntas sobre una imagen directamente en un Mac sin depender de la nube.
- Asistente conversacional privado en escritorio: gracias a la cuantizacion de 4 bits (4,717 GB) y a la ventana de 32K en un Mac de 16 GB, es viable mantener conversaciones multi-turno con contexto amplio sin enviar datos a terceros.
- Prototipado rapido de aplicaciones multimodal en macOS: con `mlx_lm.generate` se puede arrancar la inferencia en un solo comando, util para pruebas de concepto y demostraciones.
- Procesamiento de documentos escaneados o capturas de pantalla: extraccion de informacion de imagenes combinada con generacion de texto para tareas de clasificacion o resumen.
- Educacion y experimentacion: entorno accesible para investigadores que quieran estudiar el efecto de la cuantizacion 4-bit en un modelo VL de 8B sin hardware dedicado.
- Evaluacion comparativa de cuantizaciones: el propio autor publica metricas KL y Top-1 frente a BF16, lo que permite usar esta variante como referencia en estudios de degradacion por cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de fidelidad de la cuantizacion frente a BF16:

| Pesos | Tamano (GB) | KL medio | Top-1 medio |
|---|---:|---:|---:|
| Xylolabs MLX 3-bit | 4,315 | 0,0758 | 88,5 % |
| Xylolabs MLX 4-bit | 4,717 | 0,0224 | 93,3 % |
| Xylolabs MLX 6-bit | 7,086 | 0,0020 | 97,9 % |
| Xylolabs MLX 8-bit | 8,703 | 0,0017 | 98,2 % |

La KL mide la divergencia respecto a BF16 sobre WikiText-2, chat y texto reservado (menor es mejor); Top-1 indica la frecuencia con la que ambos modelos eligen el mismo token. El autor menciona ademas que su 4-bit ocupa 4,717 GB frente a 5,761 GB de otro publicador, con KL medio 0,0224 frente a 0,0860.

## Requisitos de hardware

- VRAM equivalente: 4,717 GB de pesos en 4 bits segun la model card; el repo completo ocupa 4,7 GB.
- Memoria unificada: un Mac de 16 GB puede alojar una ventana de 32K tokens con estos pesos, segun el autor.
- Hardware objetivo: Apple Silicon (MLX). No esta pensado para GPU NVIDIA ni CUDA.
- No cabe en consumer GPU de NVIDIA en su formato actual sin conversion (el formato es MLX, no GGUF ni safetensors estandar de PyTorch).
- Despliegue: `mlx-lm` (comando `mlx_lm.generate`); el autor enlaza tambien una guia en su Model Zoo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3-VL-8B-Instruct MLX 4-bit | 8B (modelo base, no verificado) | 32K en Mac 16 GB (segun autor) | KL 0,0224; Top-1 93,3 % | Apache 2.0 | Hugging Face, MLX |
| Xylolabs Qwen3-VL-8B-Instruct MLX 3-bit | 8B (modelo base) | no disponible | KL 0,0758; Top-1 88,5 % | Apache 2.0 | Hugging Face, MLX |
| Xylolabs Qwen3-VL-8B-Instruct MLX 6-bit | 8B (modelo base) | no disponible | KL 0,0020; Top-1 97,9 % | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3-VL-8B-Instruct (modelo base) | 8B | no disponible | referencia BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una degradacion medible frente a BF16 (KL medio 0,0224, Top-1 93,3 %), adecuada para muchos usos pero no equivalente al modelo original.
- La model card no documenta sesgos conocidos, riesgos de alucinacion ni limitaciones linguisticas; deben asumirse los del modelo base Qwen3-VL-8B-Instruct.
- No se detalla la lista de idiomas soportados, por lo que el uso multilingue debe validarse empiricamente.
- El formato es especifico de MLX: no es directamente utilizable en CUDA, vLLM, llama.cpp ni Ollama sin conversion.
- El recuento de parametros de 8B proviene del identificador del modelo base y esta sin verificar.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.
- El repositorio tiene solo 406 descargas y 0 likes, lo que implica validacion comunitaria escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-8b-instruct-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit
- Repositorio Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit/blob/main/BENCHMARKS.md
