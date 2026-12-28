# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit es una cuantización en 4 bits para MLX del modelo hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored, una variante "abliterated" (sin los mecanismos de rechazo habituales) del Mistral 5 Nano NemoChonk, que Mistral AI desarrollo junto con NVIDIA dentro de la Nemotron Coalition. El modelo original es un transformer con arquitectura de mezcla de expertos (MoE) de 95,2B parametros totales y 6,7B activos, disenado para ofrecer calidad de frontera con un coste de inferencia propio de un modelo mucho mas pequeno.

Esta ficha corresponde a la version MLX-4bit publicada por Xylolabs, pensada para ejecutarse en Apple Silicon con el framework MLX de Apple. Emplea pesos de expertos nativos MXFP4 (4 bits) y pesos de vision en BF16, con un tamano de repositorio de 56,7 GB. El modelo admite entrada multimodal (texto e imagen) y una ventana de contexto de 1M de tokens, ademas de un nivel de esfuerzo de razonamiento configurable (low, high, max).

Su relevancia actual radica en que permite ejecutar en hardware de Apple un modelo MoE de ~95B con contexto muy largo y capacidad multimodal, algo que en precision completa no cabria en un equipo personal. La contrapartida es que se trata de un derivado "uncensored" que sacrifica algunas capacidades (especialmente en matematicas e instrucciones estrictas) a cambio de eliminar rechazos, y que su licencia es una licencia propia de Mistral con condiciones especificas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 95,2B (modelo base); repo de 56,7 GB en MLX-4bit |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MLX 4-bit (expertos MXFP4 nativos + pesos de 8 bits; vision en BF16) |
| Idiomas soportados | Aproximadamente 50 (segun model card del modelo base); no disponibles como lista detallada |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | MLX safetensors (libreria mlx) |
| Tokenizer | n4-v6 (~262k tokens de vocabulario) |
| Modalidades | Entrada texto e imagen, salida texto |
| Esfuerzo de razonamiento | Low / High (predeterminado) / Max |
| Cuantizacion | 4-bit |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 95,2B parametros totales y 6,7B activos por token, lo que reduce drasticamente el coste computacional por token frente a un modelo denso del mismo tamano. Mistral 5 Nano Preview es el primer modelo que Mistral AI preentreno conjuntamente con NVIDIA a traves de la Nemotron Coalition. El tokenizer es n4-v6, con vocabulario de aproximadamente 262k tokens, y el modelo admite razonamiento con esfuerzo configurable (low, high, max) de forma por peticion.

Esta variante concreta parte de hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored, una modificacion "abliterated" del checkpoint original de Mistral. Xylolabs ha convertido ese checkpoint a MLX en 4 bits, manteniendo los expertos en MXFP4 y los pesos de vision en BF16. No se dispone de informacion sobre el proceso de abliteracion (dataset, numero de pasos, metodo de RLHF/DPO) ni sobre la composicion del dataset de entrenamiento del modelo base, salvo que el modelo fue preentrenado conjuntamente con NVIDIA.

## Capacidades

- Generacion de texto y razonamiento con nivel de esfuerzo configurable (low, high, max).
- Capacidad multimodal de entrada: texto e imagen, con salida de texto.
- Generacion de codigo, orientada a copilots y agentes de programacion.
- Resumen y traduccion sobre el conjunto de idiomas del modelo (aproximadamente 50 segun su model card).
- Contexto de 1M de tokens para documentos largos y sesiones de agente extensas.
- Soporte de conversacion multi-turno y prompting con mensajes de sistema y few-shot.
- Modo de razonamiento con etiquetas think (el modelo base permite cerrar el bloque de pensamiento).
- Comportamiento "uncensored": sin los rechazos habituales del modelo original en temas sensibles.
- No consta soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Copilotos de programacion y generacion de codigo: el modelo puede integrarse en IDE o agentes de codigo con contexto largo (1M tokens), de modo que mantenga en memoria repositorios completos y conversaciones extensas, y el esfuerzo de razonamiento se ajuste por peticion.
- Documentos largos y analisis normativo: el contexto de 1M tokens permite procesar manuales, contratos o informes extensos sin troceado agresivo; el nivel "max" de razonamiento es adecuado para extraccion estructurada y comparaciones entre secciones.
- Atencion al cliente y asistentes conversacionales: sobre Apple Silicon y con cuantizacion 4-bit, el modelo se puede servir en un Mac Studio o MacBook de gama alta para conversaciones multi-turno con latencia aceptable y coste cero de API.
- Analisis de documentos con imagenes: al aceptar entrada de imagen y texto, sirve para extraer informacion de capturas, tablas o graficos acompanados de instrucciones en texto.
- Traduccion y adaptacion multilingue: cubre aproximadamente 50 idiomas, por lo que puede usarse como motor de traduccion en pipelines internos o en herramientas de edicion.
- Investigacion sobre decodificacion sin rechazos: la version abliterated resulta util para estudiar el impacto de eliminar el comportamiento de negativa del modelo en tareas de seguridad y alineacion.
- Ejecucion local en Mac para desarrollo: gracias al formato MLX y al repo de 56,7 GB, se pueden hacer pruebas de inferencia en local antes de desplegar en GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card de esta cuantizacion comparados con el checkpoint original de Mistral, en WikiText-2, Mistral v15 chat y texto reservado (160 x 512 tokens):

| Cuantizacion | Tamano | Mean KL | WikiText-2 KL | Chat KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX-4bit (MXFP4 + 8-bit) | 56,62 GB | 0,04443 | 0,04176 | 0,03956 | 0,05198 | 91,50% |

Resultados de capacidad frente al modelo base, evaluados en GGUF MXFP4_MOE con llama.cpp, decodificacion greedy (temperature=0), reasoning_effort="low", thinking cerrado y max_length=8192:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83,43% | 81,61% | -1,82 pp |
| GSM8K (5-shot) | Strict / Flex | 93,86% / 91,51% | 92,65% / 81,73% | -1,21 / -9,78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,78% | 72,10% | -0,68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83,92% | 83,78% | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72,64% / 79,26% | 71,72% / 79,38% | -0,92 / +0,12 pp |

## Requisitos de hardware

- Tamano del repo: 56,7 GB en MLX-4bit, por lo que la memoria unificada necesaria para cargarlo ronda esa cifra mas el espacio de KV cache. Con contexto de 1M tokens la cache puede anadir decenas de GB, a tener en cuenta.
- Hardware objetivo de esta cuantizacion: Apple Silicon (Mac con memoria unificada suficiente, como Mac Studio de 64/128 GB o MacBook Pro de gama alta); no esta pensada para GPU CUDA.
- Modelo base original: la model card indica 1x H100 o 1x H200 en FP8 para el checkpoint sin cuantizar.
- Despliegue en esta version: libreria MLX de Apple, con los scripts incluidos mlx_mistral_large5.py y tekken.json; requiere mistral-common y huggingface-hub.
- Despliegue del checkpoint original: llama.cpp (GGUF MXFP4_MOE) y, previsiblemente, vLLM y TGI para el modelo base sin cuantizar, aunque la informacion disponible no confirma estas opciones para el derivado abliterated.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (Mistral) | 95,2B totales / 6,7B activos | 1M | Texto e imagen | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview-Uncensored (hletrd) | 95,2B / 6,7B activos | 1M | Texto e imagen | Derivada de la anterior | Hugging Face |
| Esta cuantizacion MLX-4bit (Xylolabs) | 95,2B / 6,7B activos | 1M | Texto e imagen | Mistral 5 Ecosystem Open-Weight License | Hugging Face, repo 56,7 GB |

No se proporcionan otros modelos comparables de terceros en la informacion disponible, por lo que no se incluyen cifras de modelos externos.

## Limitaciones y advertencias

- Sesgos: al tratarse de un modelo "abliterated", se han eliminado los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino, ofensivo o inapropiado y complica su uso en produccion sin filtros adicionales.
- Alucinaciones: como cualquier LLM, el modelo puede inventar informacion; el nivel de esfuerzo de razonamiento no elimina este riesgo.
- Perdida de capacidades: la comparativa del autor muestra caidas en MMLU (-1,82 pp) y, sobre todo, en GSM8K Flex (-9,78 pp), por lo que no es aconsejable para tareas matematicas exigentes sin verificar.
- Idiomas: la informacion disponible no detalla la lista exacta de idiomas soportados; el modelo base indica aproximadamente 50, pero este derivado no la documenta.
- Licencia: la Mistral 5 Ecosystem Open-Weight License es una licencia propia con condiciones; hay que revisar LICENSE.md y NOTICE antes de uso comercial.
- Contexto de 1M tokens: la memoria requerida para la KV cache crece con la longitud; en Apple Silicon puede limitar el contexto efectivo.
- No consta en la informacion disponible soporte explicito de tool calling, function calling ni de despliegue en frameworks CUDA para este derivado concreto.
- El checkpoint es una "Preview" del modelo base, por lo que su estabilidad y calidad pueden cambiar en futuras versiones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit
- Modelo base (libertad de censura): https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo original de Mistral AI: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Benchmarks: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit/blob/main/LICENSE.md
