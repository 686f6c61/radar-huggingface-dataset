# Xylolabs/Nemotron-3-Nano-4B-MLX-8bit

## Resumen

Nemotron-3-Nano-4B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo NVIDIA Nemotron-3-Nano-4B (version BF16, revision `dfaf35de`), publicada por Xylolabs. El modelo original pertenece a la familia Nemotron 3 Nano de NVIDIA y emplea la arquitectura `nemotron_h`, orientada a generacion de texto conversacional con 4B de parametros. Esta version empaqueta los pesos en safetensors cuantizados para su ejecucion en el stack MLX de Apple.

El modelo resuelve el problema de ejecutar un modelo de 4B en hardware Apple Silicon (chips M-series) con un coste de memoria reducido: el repositorio ocupa 4,22 GB en 8 bits frente a los pesos BF16 de referencia, y mantiene una fidelidad muy alta respecto al original (KL de 0,000684 en WikiText-2 y 98,51% de coincidencia top-1, segun la propia model card). Es relevante ahora porque permite desplegar modelos conversacionales de NVIDIA en portatiles y equipos de escritorio con GPU integrada de Apple mediante `mlx-lm`, sin depender de GPU NVIDIA.

Xylolabs publica ademas variantes de 4 y 6 bits del mismo modelo base, lo que permite elegir el compromiso entre tamano y precision. La ficha se centra en la variante de 8 bits, que es la de mayor fidelidad numerica de la serie.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (`nemotron_h`, segun tags y ficheros de configuracion) |
| Parametros totales | 4B (segun el nombre del modelo base; no verificado en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX, GPTQ/OBS) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License (pesos); codigo de configuracion y modelado bajo Apache-2.0 |
| Formato de pesos | safetensors (MLX); repo de 4,2 GB |
| Libreria | `mlx` / `mlx-lm` |
| Pipeline | text-generation |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 (`dfaf35de`) |
| Tamano del repositorio | 4,2 GB |
| Fecha de creacion | 2026-12-07 |
| Ultima actualizacion | 2026-12-28 |

## Arquitectura y entrenamiento

La arquitectura indicada en los metadatos es `nemotron_h`, correspondiente a la familia Nemotron H de NVIDIA, que en modelos de esta familia combina capas de atencion con bloques de estado recurrente (hibrido Mamba-Transformer, segun la documentacion publica de NVIDIA; no confirmado en la informacion proporcionada). El repositorio incluye ficheros `configuration_nemotron_h.py` y `modeling_nemotron_h.py` bajo licencia Apache-2.0, lo que confirma la implementacion personalizada del modelo en lugar de usar una arquitectura estandar de `transformers`.

Sobre el entrenamiento no se proporcionan datos en la informacion disponible: no consta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO o tecnicas de razonamiento. La unica innovacion tecnica documentada en este repositorio es la cuantizacion: Xylolabs ha aplicado cuantizacion GPTQ con observacion (OBS) a 8 bits sobre los pesos BF16 originales, con evaluacion de divergencia KL y coincidencia top-1 frente a la referencia. El proceso de conversion y cuantizacion esta documentado en la model card, pero no el entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional y multi-turno (pipeline `text-generation` y tag `conversational`).
- Ejecucion local en Apple Silicon mediante `mlx-lm` con un flujo de una sola instruccion (`mlx_lm.generate`).
- Razonamiento y codigo: el modelo base es un modelo de proposito general de NVIDIA; no se detallan capacidades especificas de codigo, matematicas o agentes en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas no figuran en los metadatos).
- Modo thinking o capacidades especiales (vision, audio): no disponible.

## Casos de uso

- Asistente conversacional local en un Mac: el modelo se instala con `pip install -U mlx-lm` y se ejecuta con `mlx_lm.generate`; al ocupar 4,22 GB en 8 bits cabe en la memoria unificada de un Mac con 8-16 GB, lo que permite un chatbot privado sin conexion a la nube.
- Prototipado rapido de aplicaciones LLM en portatiles Apple: un desarrollador puede integrar el modelo en scripts de Python con MLX y validar prompts y flujos conversacionales antes de escalar a un servidor con GPU NVIDIA.
- Evaluacion comparativa de cuantizaciones: la model card publica metricas de KL y top-1 frente a BF16 para las variantes de 4, 6 y 8 bits, por lo que el modelo sirve como referencia para decidir el nivel de cuantizacion segun la memoria disponible.
- Generacion de texto en el dispositivo para entornos con requisitos de privacidad: al ejecutarse localmente con MLX, los datos del usuario no salen del equipo, lo que encaja en casos de analisis de documentos internos o generacion de borradores confidenciales.
- Base para afinado ligero (LoRA) en Apple Silicon: al estar en formato MLX y bajo licencia abierta de NVIDIA, el modelo puede servir de punto de partida para experimentos de ajuste fino local en tareas de dominio especifico.
- Pruebas de regresion de calidad tras cuantizar: el fichero `BENCHMARKS.md` del repositorio permite comparar la salida del modelo 8-bit con el BF16 original y comprobar que la perdida de precision es despreciable antes de ponerlo en produccion.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad frente al modelo BF16 de referencia (no hay benchmarks de tareas como MMLU, HumanEval o GSM8K en la informacion disponible):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,22 GB | 0,000684 | 98,51% | 0,000598 | 99,02% | 0,000621 | 98,77% |
| Xylolabs MLX 6-bit | 3,23 GB | 0,001836 | 97,63% | 0,001770 | 98,28% | 0,001746 | 97,82% |
| Xylolabs MLX 4-bit | 2,24 GB | 0,019778 | 92,65% | 0,020367 | 93,30% | 0,018886 | 92,78% |

La variante de 8 bits es la mas fiel: la divergencia KL es entre 2,7 y 2,9 veces menor que la de 6 bits y unas 30 veces menor que la de 4 bits, con una coincidencia top-1 superior al 98,5% en los tres conjuntos evaluados.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,22 GB de pesos en 8 bits, mas el overhead de ejecucion de MLX (tipicamente 1-2 GB adicionales para el contexto y el runtime).
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra); el stack MLX no esta pensado para GPU NVIDIA.
- Cabe en GPU de consumo Apple con 16 GB o menos de memoria unificada; con 8 GB puede resultar ajustado si se usa un contexto largo.
- Opciones de despliegue: `mlx-lm` (recomendado y documentado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Licencia | Contexto |
|---|---|---|---|---|---|
| Nemotron-3-Nano-4B-MLX-8bit (este) | 4B | MLX safetensors, 8 bits | 4,22 GB | NVIDIA Nemotron Open Model License | no disponible |
| Nemotron-3-Nano-4B-MLX-6bit | 4B | MLX safetensors, 6 bits | 3,23 GB | NVIDIA Nemotron Open Model License | no disponible |
| Nemotron-3-Nano-4B-MLX-4bit | 4B | MLX safetensors, 4 bits | 2,24 GB | NVIDIA Nemotron Open Model License | no disponible |
| NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B | safetensors BF16 | no disponible | NVIDIA Nemotron Open Model License | no disponible |

Las tres variantes comparten modelo base y difieren solo en el nivel de cuantizacion y la fidelidad frente a BF16. No se dispone de datos de modelos competidores de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 8 bits introduce una perdida de precision pequena pero no nula: la coincidencia top-1 es del 98,51% en WikiText-2, por lo que cerca del 1,5% de las predicciones pueden diferir del modelo BF16.
- El modelo esta empaquetado en formato MLX y depende de `mlx-lm`; no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin reconversion.
- La licencia NVIDIA Nemotron Open Model License es una licencia personalizada ("other"), no Apache-2.0 ni MIT: es obligatorio revisar sus terminos antes de un uso comercial. Solo el codigo `configuration_nemotron_h.py` y `modeling_nemotron_h.py` esta bajo Apache-2.0.
- No se documentan idiomas soportados; no se puede asumir un buen rendimiento en castellano sin evaluacion previa.
- La longitud de contexto no esta disponible en la ficha; no debe asumirse una ventana concreta para aplicaciones de contexto largo.
- Riesgo de alucinacion y sesgos: no hay informacion especifica del modelo base en la documentacion proporcionada; se recomienda consultar la model card de `nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16` para advertencias de seguridad y sesgos.
- El numero de parametros (4B) se deduce del nombre del modelo base y no esta verificado en los metadatos; la model card advierte explicitamente de que el recuento de parametros no esta verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Variante 4-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit
- Guia de ejecucion del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/nemotron-3-nano-4b-mlx-8bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio XylolabsInc/tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Benchmark completo: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit/blob/main/BENCHMARKS.md
