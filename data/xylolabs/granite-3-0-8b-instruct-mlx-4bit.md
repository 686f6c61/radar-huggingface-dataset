# Xylolabs/granite-3.0-8b-instruct-MLX-4bit

## Resumen

`Xylolabs/granite-3.0-8b-instruct-MLX-4bit` es una cuantización de 4 bits en formato MLX del modelo `ibm-granite/granite-3.0-8b-instruct` de IBM, publicada por Xylolabs para su ejecución en Apple Silicon mediante la librería `ml-explore/mlx-lm`. El modelo original es un transformer decoder-only de 8.000 millones de parámetros orientado a instrucciones, con una ventana de contexto de 32K tokens según la tabla de hardware de la model card.

La cuantización emplea calibración Hessian OBS con precisión mixta (4/6/8 bits, affine con grupo de 64 y normas, escalas y sesgos en BF16), lo que reduce el peso del repositorio a 5,99 GB frente a los 8,68 GB de la variante MLX 8-bit del mismo autor. La model card reporta una divergencia KL media de 0,032784 y un acuerdo top-1 del 92,45 % frente a la referencia BF16 en WikiText-2, y 0,026210 / 91,43 % en prosa reservada.

Su relevancia práctica es que permite ejecutar un modelo instructivo de 8B con contexto de 32K en equipos Apple con 16 GB de memoria unificada, sin GPU dedicada, usando MLX como backend nativo. La licencia Apache 2.0 facilita el uso comercial y la redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base `ibm-granite/granite-3.0-8b-instruct`); no se detalla en la información disponible si es denso o MoE |
| Parametros totales | 8B (según el nombre del modelo base; el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens (según la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit MLX con precisión mixta 4/6/8 bits, affine g=64, normas/escalas/sesgos en BF16, calibración Hessian OBS; existe variante MLX 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), librería `mlx` |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantización, no a un entrenamiento nuevo. El modelo base es `ibm-granite/granite-3.0-8b-instruct` (revisión `5af56291` citada en la model card), un transformer decoder-only de 8B parámetros ajustado para instrucciones. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron fases de RLHF o DPO en el modelo original.

La innovación técnica de esta publicación es el procedimiento de cuantización: cuantización de precisión mixta (4, 6 y 8 bits según la capa) con calibración Hessian OBS (Optimal Brain Surgeon), grupos affine de tamaño 64 y parámetros auxiliares (normas, escalas, sesgos) mantenidos en BF16. La model card incluye evaluación de fidelidad frente a BF16 mediante divergencia KL media y acuerdo top-1 en WikiText-2 y en prosa reservada, lo que permite cuantificar la degradación introducida por la cuantización.

## Capacidades

- Generación de texto conversacional e instruccional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y respuesta a instrucciones, heredados del ajuste instruct del modelo base.
- Generación de código y matemáticas: capacidad esperable del modelo base, aunque no se documenta en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no lista idiomas.
- Ejecución local en Apple Silicon mediante `mlx_lm` (comando `mlx_lm.generate`).

## Casos de uso

- Asistente local en portátiles Apple: con 5,99 GB de pesos y 16 GB de memoria unificada, el modelo cabe en un MacBook Air o Mac mini y permite un asistente conversacional privado sin conexión a la nube.
- Procesamiento de documentos largos: la ventana de 32K tokens permite resumir informes, contratos o hilos de correo completos en una sola pasada en un equipo de sobremesa Apple.
- Generación y revisión de código en el editor: el modelo puede integrarse en flujos de autocompletado o explicación de código ejecutándose en local, evitando enviar código propietario a servicios externos.
- Prototipado de aplicaciones con MLX: al usar la librería `mlx_lm`, sirve como banco de pruebas para desarrolladores que quieran validar pipelines de inferencia en Apple Silicon antes de pasar a producción.
- Atención al cliente automatizada en entornos con requisitos de privacidad: el despliegue local con licencia Apache 2.0 permite gestionar conversaciones multi-turno sin exponer datos de clientes.
- Evaluación de cuantizaciones: la model card publica métricas de KL y acuerdo top-1 frente a BF16, por lo que el modelo es útil como referencia para comparar el impacto de distintas estrategias de cuantización en un 8B instruct.
- Educación e investigación: ejecución reproducible de un 8B instruct en hardware de consumo para experimentos de prompting, evaluación de sesgos o estudios de eficiencia.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Publica métricas de fidelidad de la cuantización frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (4/6/8-bit mixto, affine g=64, BF16) | 5,99 GB | 0,032784 | 92,45 % | 0,026210 | 91,43 % |
| Xylolabs MLX 8-bit | 8,68 GB | 0,001185 | 98,24 % | 0,001221 | 97,99 % |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 5,99 GB de pesos en 4-bit; la model card indica encaje con 32K de contexto desde 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (MacBook Air, Mac mini, MacBook Pro, Mac Studio, Mac Studio Ultra) con 16, 24, 36, 48, 64, 128 o 256 GB de memoria unificada según la tabla del autor.
- Cabe en GPU de consumo: sí, en equipos Apple con 16 GB o más de memoria unificada. No aplica a GPU NVIDIA/AMD, ya que el formato es MLX.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/granite-3.0-8b-instruct-MLX-4bit --prompt "Hello"`). No se documentan opciones vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-3.0-8b-instruct-MLX-4bit | 8B (base) | 32K | MLX safetensors 4-bit | Apache 2.0 | 5,99 GB; KL 0,032784 en WikiText-2 |
| Xylolabs/granite-3.0-8b-instruct-MLX-8bit | 8B (base) | 32K | MLX safetensors 8-bit | Apache 2.0 | 8,68 GB; KL 0,001185 en WikiText-2 |
| ibm-granite/granite-3.0-8b-instruct | 8B | no disponible en esta ficha | safetensors BF16 | Apache 2.0 | Modelo base de referencia |

No se dispone de datos en la información proporcionada para comparar con modelos de otros fabricantes (Llama, Mistral, Qwen) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La cuantización 4-bit introduce degradación medible: 0,032784 de KL media y 92,45 % de acuerdo top-1 en WikiText-2 frente a BF16; para tareas sensibles a la precisión puede ser preferible la variante 8-bit.
- El formato MLX está orientado a Apple Silicon; no es directamente portable a CUDA ni a servidores x86 con GPU NVIDIA sin conversión.
- No se documentan los idiomas soportados; el comportamiento multilingüe no está verificado en esta ficha.
- No se documentan capacidades de tool calling, agentes ni visión; no deben asumirse en producción sin validación previa.
- Riesgo de alucinación inherente a los modelos de 8B: la model card no incluye evaluaciones de factualidad ni de seguridad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Aunque la licencia Apache 2.0 permite uso comercial, el usuario debe verificar las condiciones del modelo base de IBM y de las dependencias de MLX.
- El recuento de parámetros del repositorio no está verificado; el tamaño de 8B procede del nombre del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-MLX-8bit
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/granite-3.0-8b-instruct-mlx-4bit/
- Librería ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
