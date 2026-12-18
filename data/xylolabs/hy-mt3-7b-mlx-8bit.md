# Xylolabs/Hy-MT3-7B-MLX-8bit

## Resumen

Hy-MT3-7B-MLX-8bit es una cuantización en 8 bits del modelo de traducción tencent/Hy-MT3-7B, realizada por Xylolabs y empaquetada en formato MLX para su ejecución con `mlx-lm` en hardware de Apple (silicon). El modelo base es un transformer denso de 7.000 millones de parámetros especializado en traducción automática neuronal y entrenado para cubrir 102 idiomas, lo que lo convierte en una de las alternativas abiertas con mayor cobertura lingüística de su categoría.

La cuantización a 8 bits reduce el peso del repositorio a 8,0 GB manteniendo una divergencia KL frente al modelo BF16 de 0,001188 sobre WikiText-2 y un 98,922 % de coincidencia top-1, con una pérdida marginal en chrF++ (43,75 frente a 43,69 de la variante de 4 bits). Es relevante ahora porque permite desplegar un traductor multilingüe de 7B en portátiles y estaciones de trabajo con Apple Silicon sin GPU dedicada, con licencia Apache 2.0 y sin restricciones de uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (`hunyuan_v1_dense`) |
| Parámetros totales | 7B (según model card del modelo base) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits (MLX); existe variante de 4 bits del mismo autor |
| Idiomas soportados | 102 idiomas (zh, en, es, fr, de, it, pt, ru, ja, ko, ar, hi, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `hunyuan_v1_dense` de Tencent, un transformer denso de 7B parámetros orientado a traducción automática. La ficha del modelo base no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esta información no está disponible en la documentación proporcionada.

La contribución de Xylolabs es la conversión a MLX y la cuantización a 8 bits, publicada junto a una variante de 4 bits. El proceso de cuantización se evalúa con métricas de fidelidad frente al modelo BF16: divergencia KL y coincidencia top-1 sobre WikiText-2, textos de chat y textos reservados (held-out), además de chrF++ en seis direcciones de traducción sobre 1.200 segmentos de WMT24++. No se documentan innovaciones arquitectónicas adicionales en la cuantización.

## Capacidades

- Traducción automática entre 102 idiomas, con especial cobertura de pares que implican chino, inglés, coreano y japonés.
- Traducción multilingüe de muchos a muchos, incluyendo idiomas de bajos recursos (cebuano, waray, yiddish, uigur, etc.).
- Generación de texto condicionada por instrucciones en prompt (el ejemplo de la model card usa una instrucción explícita de traducción).
- Ejecución local en Apple Silicon mediante `mlx-lm`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Traducción de documentación técnica en pipelines de localización: el modelo puede traducir lotes de cadenas entre inglés, chino, español y otros idiomas desde un Mac con `mlx-lm`, aprovechando la cobertura de 102 idiomas para evitar mantener varios motores.
- Atención al cliente multilingüe en local: traducción de mensajes entrantes y respuestas salientes en tiempo real sin enviar datos a servicios externos, útil por privacidad y por el coste cero de inferencia en hardware propio.
- Subtitulado y doblaje de contenido audiovisual: traducción de guiones y subtítulos entre pares como en-ja, en-ko o zh-en, donde el modelo obtiene chrF++ de 32,48 a 54,98 según dirección.
- Traducción de correo y comunicaciones internas en empresas multinacionales: integración en clientes de correo o herramientas internas para traducir hilos entre idiomas europeos y asiáticos.
- Investigación en PLN multilingüe: generación de traducciones de referencia o aumento de datos para idiomas de bajos recursos (cebuano, waray, yiddish, uigur, etc.) con licencia Apache 2.0.
- Traducción de contenido web y comercio electrónico: localización de fichas de producto y reseñas entre decenas de idiomas en un servidor Apple Silicon, con huella de memoria reducida gracias a la cuantización de 8 bits.
- Evaluación comparativa de cuantizaciones: uso del modelo como referencia para medir el impacto de 8 bits frente a 4 bits en tareas de traducción, dado que el autor publica métricas KL y chrF++ por dirección.

## Benchmarks y rendimiento

Métricas publicadas por el autor de la cuantización (KL frente a BF16, coincidencia top-1 y chrF++ medio en seis direcciones sobre 1.200 segmentos de WMT24++):

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | chrF++ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 7,97 GB | 0,001188 | 98,922 % | 0,000574 | 99,373 % | 0,002071 | 98,725 % | 43,75 |
| Xylolabs MLX 4-bit | 4,35 GB | 0,075343 | 89,343 % | 0,039120 | 93,412 % | 0,085422 | 90,765 % | 43,69 |

chrF++ por dirección:

| Cuantización | en-zh | zh-en | en-ko | ko-en | en-ja | ja-en |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 35,57 | 53,63 | 35,58 | 54,98 | 32,48 | 50,24 |
| Xylolabs MLX 4-bit | 35,45 | 53,34 | 35,64 | 55,07 | 32,59 | 50,02 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que el modelo está especializado en traducción.

## Requisitos de hardware

- VRAM/unified memory estimada para inferencia: alrededor de 8 GB para los pesos en 8 bits, más overhead de contexto y activaciones (el repositorio ocupa 8,0 GB).
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante `mlx-lm`. No está pensado para GPU NVIDIA ni CUDA.
- Cabe en equipos consumer con Apple Silicon de 16 GB de memoria unificada o superior; en configuraciones de 8 GB puede resultar ajustado.
- Despliegue: `mlx-lm==0.32.2` con el comando `mlx_lm.generate`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-7B-MLX-8bit | 7B (denso) | No disponible | 102 | Apache 2.0 | Hugging Face, formato MLX |
| tencent/Hy-MT3-7B (base) | 7B (denso) | No disponible | 102 | Apache 2.0 | Hugging Face, formato original |
| Xylolabs/Hy-MT3-7B-MLX-4bit | 7B (denso) | No disponible | 102 | Apache 2.0 | Hugging Face, formato MLX |

No se dispone de datos de otros modelos de traducción comparables (por ejemplo, NLLB o M2M-100) en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Modelo especializado en traducción: no está diseñado para razonamiento general, generación de código ni tareas conversacionales fuera de la traducción.
- Riesgo de alucinación y de omisión de contenido en textos largos o ambiguos, propio de los modelos de traducción neuronal; conviene validar en dominios técnicos.
- La longitud de contexto no está documentada, lo que dificulta planificar la traducción de documentos extensos.
- Formato MLX: solo ejecutable en Apple Silicon con `mlx-lm`; no es directamente utilizable en GPU NVIDIA ni en la mayoría de stacks de servidor.
- La cuantización de 8 bits introduce una divergencia KL pequeña pero no nula frente a BF16 (0,001188 en WikiText-2); para traducción de alta precisión puede ser preferible el modelo base en BF16.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar `NOTICE` y `LICENSE.txt` del repositorio.
- El recuento de parámetros y el tamaño del repositorio no deben usarse para inferir VRAM exacta; el overhead de contexto y activaciones puede añadir varios GB.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Variante 4 bits: https://huggingface.co/Xylolabs/Hy-MT3-7B-MLX-4bit
- MLX: https://github.com/ml-explore/mlx
- Repositorio de cuantización del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
