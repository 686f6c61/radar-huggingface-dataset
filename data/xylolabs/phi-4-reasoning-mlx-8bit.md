# Xylolabs/Phi-4-reasoning-MLX-8bit

## Resumen

Phi-4-reasoning-MLX-8bit es una cuantización en 8 bits del modelo microsoft/Phi-4-reasoning, publicada por Xylolabs y empaquetada en formato MLX para su ejecución en Apple Silicon. El modelo base es un transformer de la familia Phi-3/Phi-4 especializado en razonamiento, y esta versión cuantizada emplea cuantización afín de 8 bits con grupo de 64 y normas, escalas y sesgos en BF16, ocupando 15,58 GB en disco.

La ficha se centra en la versión de 8 bits, que según el autor mantiene una divergencia KL media de 0,000518 y un 98,29% de acuerdo top-1 con la referencia BF16 en WikiText-2, muy superior a la variante de 4 bits del mismo publicador (8,57 GB). Es relevante para desarrolladores que quieren ejecutar localmente un modelo de razonamiento con menor pérdida de calidad que las cuantizaciones agresivas, aprovechando los chips Apple (M) mediante la librería mlx-lm.

No se dispone de datos de parámetros totales ni longitud de contexto oficial en la información proporcionada; el README sí detalla tamaños de memoria unificada necesarios, que van de 24 GB (contexto 8K) a 256 GB (contexto 32K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Phi-3, segun tag `phi3` del repo) |
| Parametros totales | no disponible (el recuento del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el README indica ventanas de 8K a 32K segun la memoria del equipo) |
| Tipos de cuantizacion | 8-bit affine g=64 (normas, escalas y sesgos en BF16); existe variante 4-bit OBS del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | mit |
| Formato de pesos | MLX safetensors (libreria `mlx`), 15,58 GB / repositorio 15,6 GB |

## Arquitectura y entrenamiento

El modelo base microsoft/Phi-4-reasoning pertenece a la familia Phi-3/Phi-4, que emplea una arquitectura transformer densa orientada a tareas de razonamiento. No se dispone de detalles sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

Esta versión concreta es una cuantización de 8 bits realizada por Xylolabs en formato MLX: usa cuantización afín de 8 bits con grupo de 64 y conserva normas, escalas y sesgos en BF16. El autor publica métricas de fidelidad frente a la referencia BF16 en WikiText-2 y prosa reservada, además de una variante paralela de 4 bits (OBS). El modelo se distribuye bajo librería `mlx-lm` y se ejecuta con `mlx_lm.generate`.

## Capacidades

- Generación de texto y conversación multiplaza según la pipeline `text-generation` y los tags `conversational` y `text-generation`.
- Capacidad de razonamiento heredada del modelo base Phi-4-reasoning (etiquetas think indicadas en el modelo base).
- No se confirman capacidades específicas de código, matemáticas, visión, audio, tool calling o agentes en la información proporcionada.
- Soporte multilingüe: no disponible (no se listan idiomas).
- Ejecución nativa en Apple Silicon vía MLX, con decodificación local.

## Casos de uso

- Ejecución local de razonamiento en portátiles Apple Silicon: con 24 GB de memoria unificada se puede cargar la versión de 8 bits para contexto de 8K, útil para tareas de análisis y resumen sin dependencia de la nube.
- Investigación sobre cuantización: sirve como referencia práctica de cuantización 8-bit afín g=64 frente a la variante 4-bit OBS, permitiendo comparar fidelidad (KL y top-1) y huella de memoria.
- Entornos con requisitos de privacidad: al ejecutarse integramente en local con MLX, es adecuado para procesar texto sensible sin salida a servicios externos.
- Prototipado y desarrollo de aplicaciones de chat: el tag `conversational` y la librería `mlx-lm` permiten integrar el modelo en pipelines locales de generación de texto.
- Evaluación de razonamiento en herramientas de I+D: al derivar de Phi-4-reasoning, es utilizado para probar flujos de razonamiento de varios pasos en desarrollos experimentales.
- despliegue en Mac Studio con memoria elevada: con 128-256 GB se alcanza contexto de 32K, adecuado para documentos largos y análisis extensos.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente a la referencia BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K).

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (8-bit affine g=64, BF16 norms/scales/biases) | 15,58 GB | 0,000518 | 98,29% | 0,000409 | 98,58% |
| Xylolabs MLX 4-bit (OBS) | 8,57 GB | 0,01670865820737359 | 93,69607843137256% | 0,009729436298331883 | 95,20588235294117% |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 15,58 GB para los pesos en 8 bits; el README indica 24 GB de memoria unificada para contexto de 8K.
- Equipos Apple Silicon recomendados según el autor:
  - MacBook Pro / Mac mini con 24 GB: contexto 8K.
  - MacBook Pro con 36 GB, 48 GB, 64 GB y 128 GB: contexto 32K.
  - Mac Studio Ultra con 256 GB: contexto 32K.
- Cabe en GPU de consumo de Apple (MacBook Pro, Mac mini, Mac Studio); no se dispone de datos para GPU NVIDIA.
- Despliegue: MLX (`mlx_lm.generate`), con guía de Model Zoo en modelzoo.xylolabs.com.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Tamano | Licencia |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-MLX-8bit | no disponible | no disponible (README: 8K-32K segun memoria) | MLX 8-bit | 15,58 GB | MIT |
| Xylolabs/Phi-4-reasoning-MLX-4bit (OBS) | no disponible | no disponible | MLX 4-bit | 8,57 GB | MIT |
| microsoft/Phi-4-reasoning (base) | no disponible en la informacion | no disponible en la informacion | BF16 / original | no disponible en la informacion | consultar modelo base |

La comparativa con otros modelos de razonamiento (por ejemplo, de la familia Qwen u otros) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No se dispone de datos de parámetros totales ni de longitud de contexto oficial; el contexto referido en el README (8K/32K) depende de la memoria del equipo.
- La cuantización introduce una pequeña pérdida de fidelidad frente a BF16 (KL media 0,000518 en WikiText-2), mayor que la de la referencia no cuantizada.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) que permitan evaluar el rendimiento real frente al modelo base.
- No se listan idiomas soportados; no se puede asumir cobertura multilingüe amplia.
- Riesgo de alucinación no evaluado en la información disponible para esta versión cuantizada.
- Licencia MIT del empaquetado; se recomienda verificar también las condiciones del modelo base microsoft/Phi-4-reasoning.
- Ejecución limitada a MLX/Apple Silicon; no hay pesos GGUF ni compatibilidad declarada con vLLM, llama.cpp, Ollama o TGI.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- https://huggingface.co/Xylolabs/Phi-4-reasoning-MLX-8bit
- https://huggingface.co/microsoft/Phi-4-reasoning
- https://huggingface.co/Xylolabs/Phi-4-reasoning-MLX-4bit
- https://modelzoo.xylolabs.com/m/phi-4-reasoning-mlx-8bit/
- https://github.com/ml-explore/mlx-lm
- https://github.com/XylolabsInc/tensix-bfp-gptq
