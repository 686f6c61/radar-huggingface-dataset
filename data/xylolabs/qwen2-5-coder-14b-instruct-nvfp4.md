# Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4

## Resumen

Qwen2.5-Coder-14B-Instruct-NVFP4 es una cuantización NVFP4 (W4A16) del modelo Qwen2.5-Coder-14B-Instruct de Alibaba Qwen, publicada por Xylolabs con la librería ModelOpt de NVIDIA. El modelo base es un transformer denso de 14.000 millones de parámetros orientado a generación de código, y esta variante reduce los pesos a 4 bits con activaciones en 16 bits para su despliegue en vLLM sobre GPUs Blackwell.

El archivo de pesos ocupa 10,55 GB, aproximadamente la mitad que el modelo en BF16, y está pensado para servir en una única NVIDIA H200 con vLLM 0.35.0 y una longitud máxima de 32768 tokens. Xylolabs reporta una divergencia KL media de 0,0124 frente al modelo BF16 y una coincidencia top-1 del 94,8 %, mejor que otras cuantizaciones NVFP4 publicadas del mismo modelo base.

Es relevante ahora porque permite ejecutar un modelo de codificación de 14B con un formato de 4 bits nativo de hardware Blackwell, manteniendo una fidelidad al BF16 superior a la de alternativas W4A16 y W4A4 existentes, con soporte directo en vLLM mediante `--quantization modelopt_fp4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-Coder), cuantizacion NVFP4 W4A16 |
| Parametros totales | 14B (modelo base Qwen2.5-Coder-14B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32768 tokens (configurado en vLLM en el quickstart) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos 4 bits, activaciones 16 bits) via ModelOpt |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tres shards) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-Coder-14B-Instruct es un transformer decoder-only denso de 14.000 millones de parámetros desarrollado por Alibaba Qwen, especializado en generación de código y diálogo instructivo. La model card de esta variante no detalla la arquitectura interna ni los datos de entrenamiento del modelo base; esa información debe consultarse en la model card upstream de Qwen.

La innovación de esta ficha es la cuantización: Xylolabs aplica NVFP4 con el formato W4A16 (pesos en FP4, activaciones en FP16) usando ModelOpt de NVIDIA, con el objetivo de maximizar la fidelidad al BF16 mientras reduce el tamaño de pesos a 10,55 GB. Un cambio reciente (2026-12-23) reemplazó los tres shards para que las capas que vLLM fusiona compartan una única escala. La evaluación de fidelidad se hace mediante divergencia KL frente al BF16 en WikiText-2, chat y texto retenido, junto con la tasa de coincidencia top-1 del siguiente token.

## Capacidades

- Generación de código en múltiples lenguajes, siguiendo la base Qwen2.5-Coder.
- Generación de texto y razonamiento general en contexto conversacional.
- Soporte de instrucciones (variante Instruct) y diálogo multi-turno.
- Capacidades de reasoning y matemáticas heredadas del modelo base (no se detallan en esta ficha).
- Soporte de tool calling / function calling heredado del modelo base (no verificado en esta cuantización).
- Uso en modo agente: la model card incluye un prompt para que un agente de código siga las instrucciones de despliegue.
- Compatibilidad con text-generation-inference y endpoints del hub (tags `text-generation-inference`, `endpoints_compatible`).
- Idiomas específicos: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia a programadores en IDE o CLI: el modelo base está especializado en código y la variante cuantizada mantiene la calidad BF16 con KL 0,0124, por lo que se puede servir detrás de un autocompletado o chat de código en una GPU H200.
- Atención en pipelines de CI/CD para revisión de código: el contexto de 32768 tokens permite analizar ficheros o diffs largos en una pasada, y el formato NVFP4 reduce el coste de memoria respecto a BF16.
- Despliegue en vLLM en producción: el soporte nativo `--quantization modelopt_fp4` facilita levantar un endpoint de generación con throughput alto sobre hardware Blackwell, sin reconvertir pesos.
- Servicio multi-tenant de generación de código: el recorte de memoria a 10,55 GB libera VRAM para más workers o para caché KV ampliada en una H200.
- Prototipado con agentes de código: la model card incluye instrucciones directas para que un agente despliegue el modelo, útil en entornos automatizados.
- Evaluación de impacto de cuantización: la model card y BENCHMARKS.md permiten comparar W4A16 frente a W4A4 y frente al BF16 en un mismo esquema de servido, como caso de uso de investigación.
- Integración con text-generation-inference o endpoints compatibles del hub: los tags indican compatibilidad, útil para endpoints gestionados.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad frente al modelo BF16, no benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 10,55 | 0,0131 | 0,0121 | 0,0119 | 0,0124 | 94,8 % |
| ilessio-aiflowlab NVFP4 (W4A16) | 10,55 | 0,0254 | 0,0202 | 0,0280 | 0,0245 | 92,8 % |
| ilessio-aiflowlab NVFP4 (W4A4) | 10,55 | 0,0582 | 0,0487 | 0,0598 | 0,0556 | 89,7 % |

## Requisitos de hardware

- La model card indica ejecutar con vLLM 0.35.0 sobre una única NVIDIA H200: `vllm serve Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4 --quantization modelopt_fp4 --max-model-len 32768`.
- Tamaño de pesos: 10,55 GB en FP4; a ello se suma la caché KV para 32768 tokens, cuyo tamaño no se detalla en la información disponible.
- GPUs recomendadas: NVIDIA H200 (indicada por el autor); el formato NVFP4 requiere hardware Blackwell para el kernel nativo.
- Compatibilidad con GPUs consumer: no disponible en la información proporcionada; NVFP4 no está soportado en generaciones anteriores a Blackwell con kernels nativos.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4`; los tags listan `text-generation-inference` y `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | KL media / Top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs Qwen2.5-Coder-14B-Instruct-NVFP4 | 14B | 32768 | NVFP4 W4A16 (10,55 GB) | 0,0124 / 94,8 % | Apache-2.0 | Hugging Face, 623 descargas |
| ilessio-aiflowlab Qwen2.5-Coder-14B-Instruct-NVFP4-anima (W4A16) | 14B | no disponible | NVFP4 W4A16 (10,55 GB) | 0,0245 / 92,8 % | no disponible | Hugging Face |
| ilessio-aiflowlab Qwen2.5-Coder-14B-Instruct-NVFP4-anima (W4A4) | 14B | no disponible | NVFP4 W4A4 (10,55 GB) | 0,0556 / 89,7 % | no disponible | Hugging Face |
| Qwen/Qwen2.5-Coder-14B-Instruct (base BF16) | 14B | no disponible en esta ficha | BF16 | Referencia | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La model card no documenta sesgos del modelo; al ser una cuantización hereda los del modelo base.
- Riesgo de alucinación: no evaluado en esta ficha; la cuantización introduce una divergencia KL media de 0,0124 frente al BF16, lo que implica ligeras diferencias en la distribución de salida.
- Idiomas soportados: no disponibles en la información proporcionada.
- Para uso nativo de NVFP4 se requiere vLLM 0.35.0 y hardware Blackwell; en vLLM anterior o en GPUs sin soporte NVFP4 el formato puede no cargar.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio por avisos adicionales.
- El 2026-12-23 los tres shards fueron reemplazados por un cambio de escalas fusionadas; si se descargó antes de esa fecha conviene volver a descargar.
- La longitud de contexto máxima recomendada en el quickstart es 32768 tokens; el tamaño de caché KV no está detallado y debe dimensionarse en producción.
- El recuento de parámetros del hub no está verificado y no debe usarse para inferir VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-14B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-coder-14b-instruct-nvfp4/
- Alternativa NVFP4: https://huggingface.co/ilessio-aiflowlab/Qwen2.5-Coder-14B-Instruct-NVFP4-anima
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y NOTICE: en el propio repositorio de Hugging Face del modelo.
