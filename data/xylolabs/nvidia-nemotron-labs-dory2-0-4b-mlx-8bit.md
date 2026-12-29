# Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-8bit

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-8bit es una versión cuantizada a 8 bits en formato MLX del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 de NVIDIA, publicada por Xylolabs para su ejecución en Apple Silicon a través de la librería mlx-lm. El modelo original es un language model de 4.000 millones de parámetros con arquitectura híbrida de Gated Delta Product (GDP) y atención, entrenado con Elastic Latent Recurrence, una técnica que permite aplicar repetidamente un bloque compartido de 24 capas entre una y cuatro veces por token para escalar el cómputo de inferencia sin añadir parámetros.

El modelo está orientado a razonamiento general con huella reducida y soporta una longitud de contexto de hasta 256K tokens, lo que lo hace adecuado para tareas que combinan contexto largo y presupuesto de cómputo ajustado. La versión MLX 8-bit ocupa 4,32 GB en disco y mantiene una divergencia KL de 0,0009 respecto al modelo BF16 original, con una tasa de acuerdo top-1 del 98,40% a dos loops.

La relevancia de esta ficha radica en que ofrece una alternativa ejecutable en hardware Apple (Mac con chip M) para un modelo de NVIDIA bajo licencia OpenMDW-1.1, con la posibilidad de ajustar el número de loops en inferencia para intercambiar velocidad por precisión sin cambiar de checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped hybrid gated delta product (GDP) + attention; bloque compartido de 24 capas aplicado de 1 a 4 veces por token |
| Parametros totales | 4B (según model card del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | 8-bit MLX (esta versión); existen versiones hermanas de Xylolabs en MLX 6-bit (3,37 GB) y MLX 4-bit (2,38 GB) |
| Idiomas soportados | Inglés |
| Licencia | OpenMDW-1.1 (pesos); `dory2.py` bajo Apache-2.0 |
| Formato de pesos | safetensors (formato MLX, librería `mlx`, requiere `--trust-remote-code`) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que combina Gated Delta Product (GDP) con atención, configurada como un modelo "looped": un único bloque de 24 capas se ejecuta de una a cuatro veces por token según el parámetro `n_recurrent_loops`. Este diseño de Elastic Latent Recurrence permite escalar el cómputo de inferencia sin incrementar el número de parámetros, de modo que un mismo checkpoint puede servir a distintos presupuestos de cómputo. NVIDIA recomienda el valor por defecto de dos loops; el rango configurable es de 1 a 4.

La model card proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles. La versión MLX 8-bit es una cuantización del checkpoint BF16 original (revisión `d6a003a079`) realizada por Xylolabs, que mantiene la definición del modelo en `dory2.py` bajo Apache-2.0.

## Capacidades

- Generación de texto conversacional y de propósito general en inglés.
- Razonamiento con presupuesto de cómputo ajustable: el número de loops (1 a 4) permite intercambiar velocidad por precisión en inferencia.
- Soporte de contexto largo de hasta 256K tokens.
- Etiquetas think mencionadas en la model card para el modo de razonamiento.
- Ejecución en Apple Silicon mediante MLX y mlx-lm 0.32.2, incluyendo un servidor compatible con la API de OpenAI (`mlx_lm.server`).
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni function calling.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.server` en el puerto 8080 como servidor compatible con OpenAI, sirviendo conversaciones multi-turno en inglés con un contexto de hasta 256K tokens.
- Razonamiento con presupuesto variable: en tareas donde la latencia importa (por ejemplo, autocompletado o clasificación), se puede fijar `n_recurrent_loops=1`; en tareas de razonamiento complejo, subir a 3 o 4 loops para mejorar la precisión sin cambiar de modelo.
- Procesamiento de documentos largos en inglés: la ventana de 256K tokens permite resumir o responder preguntas sobre contratos, informes o artículos extensos sin chunking agresivo.
- Prototipado de agentes de código en local: aunque no se documenta tool calling, el modelo puede usarse como generador de código y texto técnico dentro de flujos controlados por el desarrollador en entornos Apple.
- Evaluación de cuantizaciones: la tabla de KL divergence y acuerdo top-1 publicada por Xylolabs permite comparar el impacto de distintas precisiones (8, 6 y 4 bits) frente al BF16 original, útil para decidir el equilibrio tamaño/precisión en producción.
- Investigación en arquitecturas looped: el modelo sirve como banco de pruebas para estudiar cómo el número de loops afecta a la calidad de razonamiento en un modelo de 4B parámetros.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye métricas de fidelidad de la cuantización frente al BF16 original:

| Cuantización | Tamaño | KL 1 loop | KL 2 loops | KL 4 loops | Top-1 acuerdo (2 loops) |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,32 GB | 0,0009 | 0,0009 | 0,0009 | 98,40% |
| Xylolabs MLX 6-bit | 3,37 GB | 0,0042 | 0,0040 | 0,0039 | 97,14% |
| Xylolabs MLX 4-bit | 2,38 GB | 0,0374 | 0,0348 | 0,0330 | 91,80% |

La KL divergence mide la distancia entre las probabilidades del siguiente token de la versión cuantizada y el BF16 con el mismo número de loops (menor es mejor), promediada sobre WikiText-2, chat y texto held-out en coreano y código. El top-1 indica la frecuencia con la que ambos modelos eligen el mismo token.

## Requisitos de hardware

- Tamaño del repositorio: 4,3 GB; el archivo de pesos MLX 8-bit ocupa 4,32 GB.
- Diseñado para Apple Silicon mediante MLX; la VRAM/unified memory necesaria se aproxima a los 4,32 GB de los pesos más el overhead de activaciones y caché KV, no cuantificado en la información disponible.
- Alternativas de menor huella: la versión MLX 6-bit (3,37 GB) y la MLX 4-bit (2,38 GB) permiten ejecutar en equipos Apple con menos memoria unificada.
- Despliegue: `mlx-lm==0.32.2` con `--trust-remote-code` para cargar `dory2.py`; `mlx_lm.generate` para CLI y `mlx_lm.server` para servidor compatible con OpenAI.
- No se documentan requisitos para GPU NVIDIA (A100, H100, RTX 4090) ni opciones como vLLM, llama.cpp o TGI, ya que los pesos están en formato MLX.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs MLX 8-bit (esta ficha) | 4B | 256K | MLX safetensors | OpenMDW-1.1 | 4,32 GB; KL 0,0009; top-1 98,40% |
| Xylolabs MLX 6-bit | 4B | 256K | MLX safetensors | OpenMDW-1.1 | 3,37 GB; KL 0,0040; top-1 97,14% |
| Xylolabs MLX 4-bit | 4B | 256K | MLX safetensors | OpenMDW-1.1 | 2,38 GB; KL 0,0348; top-1 91,80% |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4B | 256K | safetensors BF16 | OpenMDW-1.1 | Referencia original; precisión completa |

No se dispone en la información proporcionada de comparativas con otros modelos de 4B de distintos fabricantes.

## Limitaciones y advertencias

- El modelo original solo soporta inglés; no se documentan capacidades multilingües más allá de menciones a texto held-out en coreano usado como material de evaluación de la cuantización.
- La cuantización introduce una divergencia respecto al BF16 original; en 8-bit la KL es 0,0009 y el acuerdo top-1 del 98,40%, pero no es idéntico al original.
- La licencia OpenMDW-1.1 es distinta de licencias permisivas estándar; es necesario revisar sus términos para uso comercial. `dory2.py` está bajo Apache-2.0.
- Requiere `--trust-remote-code` para cargar la definición del modelo, lo que implica ejecutar código del repositorio; conviene auditar `dory2.py` antes de desplegarlo en entornos sensibles.
- El número de loops por defecto es 2; valores fuera del rango 1-4 no están recomendados.
- No se documentan capacidades de tool calling, function calling, visión ni audio, por lo que no debe asumirse su disponibilidad.
- Riesgo de alucinación inherente a modelos de 4B parámetros; no se publican evaluaciones específicas de factualidad.
- No se dispone de información sobre sesgos conocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-8bit
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Versión MLX 6-bit: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-6bit
- Versión MLX 4-bit: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-4bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/nvidia-nemotron-labs-dory2.0-4b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Página de NVIDIA Nemotron: https://developer.nvidia.com/nemotron
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia OpenMDW-1.1: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Referencia arXiv: arxiv:2610.12582
