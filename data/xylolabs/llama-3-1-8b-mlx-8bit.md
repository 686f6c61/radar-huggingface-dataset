# Xylolabs/Llama-3.1-8B-MLX-8bit

## Resumen

Llama-3.1-8B-MLX-8bit es una cuantización en 8 bits del modelo base meta-llama/Llama-3.1-8B, publicada por Xylolabs en formato nativo de MLX para su uso con la librería mlx-lm en hardware Apple Silicon. No es un modelo nuevo: reproduce la arquitectura y los pesos de Llama 3.1 8B (transformer decoder-only, sin ajuste por instrucciones) y los reempaqueta en precisión de 8 bits para reducir huella de memoria manteniendo una fidelidad alta respecto al modelo BF16 original.

El interés práctico está en la relación precisión/tamano: el checkpoint ocupa 8,54 GB y, según las mediciones del autor frente a Llama-3.1-8B en BF16, presenta una divergencia KL de 0,000610 y una coincidencia top-1 del 98,19 % en WikiText-2 (80 fragmentos de 512 tokens), muy superior a la variante de 4 bits del mismo autor (KL 0,037686, top-1 90,657 %). La versión fue reconstruida el 7 de diciembre de 2026 con técnicas OBS/GPTQ.

Al tratarse de un modelo base, no incluye plantilla de chat ni ajuste por instrucciones: sirve para continuación de texto, evaluación de calidad de cuantización y como punto de partida para fine-tuning, no como asistente conversacional listo para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos base de meta-llama/Llama-3.1-8B |
| Parametros totales | No disponible en la informacion proporcionada (alcance del recuento sin verificar; no se infiere) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8-bit afin (grupos mixtos de 32, 64 y 128) con escalas, sesgos y normas en float16; metodo OBS/GPTQ |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.1 Community License, con Acceptable Use Policy |
| Formato de pesos | safetensors en formato MLX (libreria mlx / mlx-lm) |

## Arquitectura y entrenamiento

La ficha no documenta entrenamiento propio: los pesos provienen directamente de meta-llama/Llama-3.1-8B (revision `d04e592b`), el modelo base de la familia Llama 3.1 desarrollado por Meta, con arquitectura transformer densa y decodificador autorregresivo. Xylolabs únicamente convierte y cuantiza los pesos para MLX; la model card se limita a indicar esto y no describe datos de entrenamiento, número de tokens, composición del corpus ni procesos de RLHF/DPO.

La única innovación técnica documentada por el autor es el proceso de cuantización: 8 bits afines con group sizes mixtos (32, 64 y 128), escalas y sesgos en float16 y reconstrucción mediante OBS/GPTQ el 7 de diciembre de 2026. El autor publica curvas de divergencia KL y coincidencia top-1 en el repositorio para documentar el impacto de cada nivel de cuantización.

## Capacidades

- Generación de texto autoregresiva (pipeline text-generation).
- Capacidad base para razonamiento y código, heredada de Llama 3.1 8B, aunque el modelo no está ajustado por instrucciones y responde por continuación, no siguiendo órdenes de forma fiable.
- Soporte de cuantización nativa en MLX, ejecutable con `mlx_lm.generate` y la API de Python de mlx-lm.
- Sin modo "thinking", sin visión ni audio.
- Sin plantilla de chat ni soporte de tool calling funcional: es un modelo base.
- Multilingüe solo en la medida en que lo sea el modelo original; no se publica lista de idiomas en esta ficha.

## Casos de uso

- Evaluación de calidad de cuantizaciones en Apple Silicon: sirve para medir divergencia KL y coincidencia top-1 frente al BF16 de referencia antes de adoptar una cuantización en producción, usando las suite de WikiText-2 y texto held-out del propio autor.
- Prototipado local en Mac con `mlx-lm`: experimentar con generación de texto en un portátil con memoria unificada sin depender de GPU dedicadas.
- Fine-tuning posterior como modelo base de partida, con LoRA u otros adaptadores, cuando se necesita un punto de inicio sin sesgo de instrucciones.
- Investigación sobre degradación por cuantización (estudio comparativo 8-bit vs 4-bit del mismo autor, con curvas KL vs tamaño).
- Generación de texto en aplicaciones de escritorio macOS: integrar el modelo mediante la API de mlx-lm dentro de una app Swift/Python con inferencia local.
- Reproducibilidad experimental: comparar resultados de un mismo experimento entre ejecuciones en MLX y en otro runtime (vLLM, llama.cpp) utilizando el GGUF publicado por el mismo autor.

## Benchmarks y rendimiento

Resultados publicados por el autor frente a meta-llama/Llama-3.1-8B en BF16 (WikiText-2: 80 fragmentos de 512 tokens; texto held-out: 40 fragmentos de 512; token BOS 128000 en cada fragmento):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,54 GB | 0,000610 | 98,19 % | 0,000529 | 98,39 % |
| Xylolabs MLX 4-bit | 4,643319 GB | 0,037686 | 90,657 % | 0,025261 | 91,382 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor remite a `BENCHMARKS.md` y `accuracy-by-size.csv` dentro del repositorio para el detalle completo.

## Requisitos de hardware

- Tamano del repositorio: 8,6 GB; el checkpoint cuantizado en 8 bits ocupa 8,54 GB.
- VRAM/memoria unificada estimada para inferencia: ligeramente por encima de los 8,54 GB del checkpoint más la caché KV; cabe en equipos Apple Silicon con 16 GB o más de memoria unificada. No hay cifras exactas de pico de memoria publicadas.
- GPU recomendadas: el formato MLX está orientado exclusivamente a Apple Silicon (M1, M2, M3 y M4); no es ejecutable directamente en GPU NVIDIA/AMD mediante CUDA.
- Cabe en ordenadores Mac consumer con 16 GB de memoria y, con margen justo, en modelos de 8 GB (no documentado).
- Opciones de despliegue: mlx-lm (versión 0.32.2 en el quickstart del autor). Para otros runtimes, el propio autor publica una variante GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Precision | Tamano | KL WikiText-2 | Top-1 WikiText-2 | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| Xylolabs/Llama-3.1-8B-MLX-8bit | 8-bit | 8,54 GB | 0,000610 | 98,19 % | Llama 3.1 | MLX safetensors |
| Xylolabs/Llama-3.1-8B-MLX-4bit | 4-bit | 4,64 GB | 0,037686 | 90,657 % | Llama 3.1 | MLX safetensors |
| Xylolabs/Llama-3.1-8B-GGUF | no disponible | no disponible | no disponible | no disponible | Llama 3.1 | GGUF |
| meta-llama/Llama-3.1-8B (BF16) | 16-bit | no disponible | referencia | 100 % | Llama 3.1 | safetensors |

La alternativa principal es la variante 4-bit del mismo autor: sacrifica unos 3,9 GB de tamaño a cambio de una divergencia KL unas 60 veces mayor. Otras cuantizaciones de Llama 3.1 8B para MLX o GGUF existen en la comunidad, pero no hay datos comparativos en la información disponible.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue consignas con fiabilidad, no tiene plantilla de chat y no implementa tool calling ni agentes.
- Riesgo de alucinación inherente a un LM de su tamaño, sin mitigación por RLHF específico en esta ficha.
- Sesgos heredados de los datos de entrenamiento de Llama 3.1, no auditados por este repositorio.
- Licencia Llama 3.1 Community License: uso comercial permitido con condiciones, obligación de aceptar la Licencia y la Acceptable Use Policy (USE_POLICY.md), atribución de "Built with Llama" y restricciones de reventa; conviene revisar los términos antes de producción.
- Compatible únicamente con el ecosistema MLX (Apple Silicon); requiere mlx-lm, con dependencia del sello de versión 0.32.2 indicado por el autor.
- Ficha sin verificar el recuento de parámetros: no se puede inferir el tamaño real de pesos ni el pico de memoria a partir de ese dato.
- Precisión numérica: la reconstrucción por OBS/GPTQ introduce una divergencia no nula (top-1 del 98,19 % en WikiText-2); para tareas sensibles conviene validar frente al BF16.
- Creado el 1 de diciembre de 2026 y actualizado el 26 de diciembre de 2026: es un artefacto reciente, con 350 descargas y 0 likes, sin comunidad validada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Variante 4-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit
- Variante GGUF: https://huggingface.co/Xylolabs/Llama-3.1-8B-GGUF
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.1-8b-mlx-8bit/
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks: `BENCHMARKS.md` y `accuracy-by-size.csv` en el propio repositorio (enlaces relativos en la model card)
- Changelog del autor: reconstrucción OBS/GPTQ el 7 de diciembre de 2026
