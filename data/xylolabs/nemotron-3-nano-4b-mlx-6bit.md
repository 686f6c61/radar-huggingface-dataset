# Xylolabs/Nemotron-3-Nano-4B-MLX-6bit

## Resumen

Nemotron-3-Nano-4B-MLX-6bit es una cuantización en 6 bits, en formato MLX, del modelo nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, publicada por Xylolabs. No es un modelo entrenado desde cero: se trata de una conversión y compresión de pesos orientada a la ejecución eficiente en Apple Silicon mediante la librería mlx y mlx-lm. El resultado ocupa 3,23 GB en disco y conserva una fidelidad muy alta respecto al modelo de referencia en BF16.

El modelo subyacente es un Nemotron-3 Nano de 4.000 millones de parámetros con arquitectura Nemotron-H, una arquitectura híbrida de la familia de NVIDIA que combina capas transformer con componentes de estado recurrente o lineal. Es relevante para desarrolladores que quieran desplegar un modelo conversacional de tamaño pequeño en portátiles Mac sin acceso a GPU dedicadas, manteniendo una pérdida de calidad mínima: la divergencia KL media frente al BF16 es de aproximadamente 0,0018 en WikiText-2 y 0,0017 en datos de chat, con un 97,63 % y un 98,28 % de acuerdo top-1 respectivamente.

La ficha se centra en la versión MLX 6-bit de Xylolabs; los datos de entrenamiento, contexto o benchmarks de evaluación downstream no están documentados en la model card de esta cuantización y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (hibrida, etiqueta `nemotron_h`), con código personalizado (`configuration_nemotron_h.py`, `modeling_nemotron_h.py`) |
| Parametros totales | 4.000 millones (segun el nombre del modelo base; no verificado en la tarjeta) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit (GPTQ/OBS); la familia incluye tambien 4-bit y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License (pesos); Apache-2.0 para el codigo de configuracion y modelado |
| Formato de pesos | safetensors (MLX), tamano del repo 3,2 GB; archivo de 6-bit 3,23 GB |
| Libreria / runtime | mlx, mlx-lm |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 (revision `dfaf35de`) |
| Pipeline | text-generation (conversacional) |
| Descargas / likes | 464 descargas, 0 likes |

## Arquitectura y entrenamiento

La arquitectura es Nemotron-H, una topología híbrida propia de la familia Nemotron 3 de NVIDIA que alterna capas de atención estándar con capas de estado recurrente o atención lineal para reducir el coste de inferencia en secuencias largas. La model card de esta cuantización no detalla el número de capas ni el reparto entre atención y estado; solo indica la etiqueta `nemotron_h` y el requisito de cargar código personalizado.

En cuanto al entrenamiento, esta publicación no incluye información sobre el corpus, número de tokens, composición del dataset ni uso de RLHF o DPO. Lo único documentado es el proceso de cuantización: Xylolabs aplica GPTQ/OBS sobre los pesos BF16 del modelo base para producir archivos MLX de 6 bits. La fidelidad se evalúa con métricas de divergencia KL y acuerdo top-1 frente al BF16, con un 7/7 de acierto en la comprobación de respuestas en todos los niveles de cuantización publicados (4, 6 y 8 bits).

## Capacidades

- Generación de texto y conversación multi-turno, etiquetada como `conversational` en el pipeline.
- Razonamiento general y código en un modelo compacto de 4.000 millones de parámetros.
- Ejecución nativa en Apple Silicon mediante MLX, optimizada para memoria unificada.
- Formato compatible con `mlx-community` y mlx-lm (`mlx_lm.generate`).
- Capacidades de function calling o tool calling: no disponible en la información proporcionada.
- Modo thinking o razonamiento extendido: no disponible.
- Soporte multilingüe explícito: no disponible.
- Capacidades de visión o audio: no disponible (pipeline solo texto).

## Casos de uso

- Asistente local en portátiles Apple Silicon: el modelo puede cargarse en 3,23 GB de memoria unificada y ejecutarse con `mlx_lm.generate`, lo que permite prototipar un chatbot conversacional sin depender de la nube.
- Generación de código en entornos de desarrollo con Mac: el modelo subyacente de 4B parámetros es adecuado para completar código y refactors locales cuando no se dispone de GPU dedicada.
- Aplicaciones embebidas en macOS/iOS con MLX: integrable como módulo de generación de texto en apps nativas que necesiten inferencia offline.
- Evaluación comparativa de cuantizaciones: sirve como referencia frente a las versiones 4-bit y 8-bit de Xylolabs para elegir el punto de equilibrio entre tamaño (2,24 GB frente a 4,22 GB) y fidelidad (KL de 0,0198 frente a 0,00068).
- Filtrado y clasificación de texto en pipelines de datos: la ventana de contexto no está documentada, pero el modelo es válido para tareas de extracción y resumen a nivel de documento corto.
- Prototipado de agentes conversacionales en local: al ser un modelo de texto con plantilla conversacional, sirve para probar flujos de diálogo multi-turno antes de migrar a modelos mayores.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente al BF16, no benchmarks de calidad downstream (MMLU, HumanEval, GSM8K, etc.).

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 3,23 GB | 0,001836 | 97,63 % | 0,001770 | 98,28 % | 0,001746 | 97,82 % | 7/7 |
| Xylolabs MLX 4-bit | 2,24 GB | 0,019778 | 92,65 % | 0,020367 | 93,30 % | 0,018886 | 92,78 % | 7/7 |
| Xylolabs MLX 8-bit | 4,22 GB | 0,000684 | 98,51 % | 0,000598 | 99,02 % | 0,000621 | 98,77 % | 7/7 |

No se han publicado resultados de benchmarks de evaluación downstream (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/ memoria unificada: 3,23 GB para los pesos 6-bit más el overhead de KV cache y runtime de MLX; estimación práctica de 4-5 GB de memoria total para inferencia.
- Plataforma objetivo: Apple Silicon (M1, M2, M3, M4 y superiores), donde MLX aprovecha la memoria unificada.
- Cabe en MacBook Air (8 GB) y con más holgura en MacBook Pro, Mac Studio y Mac mini (16 GB o más).
- No es un formato para GPU NVIDIA o AMD estándar: requiere MLX y, por tanto, la conversión previa a otro formato (por ejemplo GGUF o safetensors) para ejecutarse en vLLM, llama.cpp o Ollama.
- Librería de despliegue principal: mlx-lm (`mlx_lm.generate --model Xylolabs/Nemotron-3-Nano-4B-MLX-6bit --prompt "Hello"`). Para otros runtimes (vLLM, TGI, llama.cpp, Ollama) no existe una versión publicada en esta ficha.
- Latencia y throughput: no disponibles; dependen del chip Apple Silicon concreto y de la longitud de secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamaño en disco | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Xylolabs/Nemotron-3-Nano-4B-MLX-6bit | 4B (base) | no disponible | 3,23 GB | NVIDIA Nemotron Open Model License | MLX, Hugging Face |
| Xylolabs/Nemotron-3-Nano-4B-MLX-4-bit | 4B (base) | no disponible | 2,24 GB | NVIDIA Nemotron Open Model License | MLX, Hugging Face |
| Xylolabs/Nemotron-3-Nano-4B-MLX-8-bit | 4B (base) | no disponible | 4,22 GB | NVIDIA Nemotron Open Model License | MLX, Hugging Face |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B | no disponible | no disponible | NVIDIA Nemotron Open Model License | HF / NVIDIA |

Otras alternativas de 4B con cuantización MLX (Llama 3.2 3B, Qwen2.5 3B o Gemma 3) no se incluyen con cifras porque no aparecen en la información proporcionada.

## Limitaciones y advertencias

- Esta publicación es una cuantización de terceros (Xylolabs) del modelo de NVIDIA; la responsabilidad técnica del modelo base recae en NVIDIA.
- La cuantización 6-bit introduce pérdida de fidelidad: KL de 0,0018 en WikiText-2 y 97,63 % de acuerdo top-1 frente al BF16. Para tareas sensibles al razonamiento numérico o de código, conviene evaluar la versión 8-bit.
- El modelo carga código personalizado (`custom_code`), lo que obliga a confiar en los archivos de modelado distribuidos y ejecutarlos con precaución.
- Requiere la licencia NVIDIA Nemotron Open Model License; consultar los términos antes de un uso comercial o de redistribución. El código (`configuration_nemotron_h.py`, `modeling_nemotron_h.py`) se distribuye aparte bajo Apache-2.0.
- Longitud de contexto, idiomas soportados y evaluación de sesgos no están documentados en la información disponible; no se recomienda usarlo en producción sin esas comprobaciones.
- Riesgo de alucinación inherente a cualquier modelo de 4.000 millones de parámetros; no hay datos de evaluación de seguridad ni de factibilidad (factuality) en esta ficha.
- Solo se ejecuta de forma nativa en Apple Silicon con MLX; en otras plataformas es necesario convertir los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Versión 4-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit
- Versión 8-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit
- Guía de ejecución: https://modelzoo.xylolabs.com/m/nemotron-3-nano-4b-mlx-6bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
