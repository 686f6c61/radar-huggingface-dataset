# Xylolabs/Hy-MT3-7B-MLX-4bit

## Resumen

Hy-MT3-7B-MLX-4bit es la versión cuantizada a 4 bits en formato MLX de Hy-MT3-7B, un modelo de traducción automática de 7.000 millones de parámetros desarrollado por Tencent y convertido por Xylolabs para su uso con `mlx-lm` en hardware Apple Silicon. El modelo cubre 102 idiomas y está especializado en tareas de traducción multilingüe, con una pipeline declarada de `translation`.

La versión que nos ocupa reduce el peso del repositorio a 4,4 GB (frente a los 7,97 GB de la variante 8 bits de Xylolabs), lo que permite ejecutar traducción neuronal de alta calidad en equipos con memoria unificada modesta, como portátiles Mac con Apple Silicon. La licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales.

Su relevancia actual radica en la combinación de cobertura lingüística amplia (incluyendo idiomas de bajos recursos como tibetano, mongol, yidis, cebuano o waray-waray) con un formato de despliegue ligero y nativo para el ecosistema MLX, una alternativa práctica a llama.cpp en Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `hunyuan_v1_dense` (transformer denso, según el tag del repositorio) |
| Parametros totales | 7B (según la model card de referencia del modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); existe variante oficial en 8-bit de Xylolabs |
| Idiomas soportados | 102 idiomas, entre ellos zh, en, es, fr, de, it, pt, ja, ko, ar, ru, hi, vi, th, tr, pl, nl, uk, ca, eu, gl y lenguas de bajos recursos |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX cuantizado, librería `mlx`) |

## Arquitectura y entrenamiento

La arquitectura declarada en los tags es `hunyuan_v1_dense`, correspondiente a la familia Hunyuan de Tencent en configuración densa. Se desconoce el número exacto de capas, dimensiones ocultas y mecanismos de atención; la model card disponible no detalla innovaciones como decodificación especulativa, atención lineal o mezcla de expertos.

No se dispone de información sobre el corpus de entrenamiento (número de tokens, composición, fases de RLHF o DPO) ni sobre el proceso de cuantización específico más allá de la indicación de que se trata de pesos MLX de 4 bits convertidos desde `tencent/Hy-MT3-7B`. La model card del derivado documenta una métrica de fidelidad frente a BF16 (KL y top-1) evaluada sobre WikiText-2, chat y texto reservado, con chrF++ medido sobre 1.200 segmentos de WMT24++. También indica que el 2 de diciembre de 2026 se reemplazaron los pesos de 4 bits.

## Capacidades

- Traducción automática multilingüe entre 102 idiomas, con instrucciones en lenguaje natural (por ejemplo, "Translate the following text into English").
- Traducción bidireccional documentada en seis direcciones: en-zh, zh-en, en-ko, ko-en, en-ja y ja-en.
- Soporte de idiomas de bajos recursos como tibetano (bo), mongol (mn), yidis (yi), cebuano (ceb), waray-waray (war) o kurdo sorani (ckb).
- Generación de texto autoregresiva estándar mediante `mlx_lm.generate`.
- Capacidad de seguir instrucciones de formato en el prompt para restringir la salida a la traducción sin explicaciones adicionales.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión o audio.

## Casos de uso

- Traducción de documentación técnica en un Mac: ejecutar `mlx_lm.generate` con el modelo local permite traducir manuales o README entre inglés, chino, japonés, coreano y español sin depender de servicios en la nube.
- Localización de productos para mercados asiáticos: las direcciones en-zh, en-ja y en-ko tienen rendimiento chrF++ documentado (32,59 a 35,64 en la dirección en-X), lo que permite evaluar el modelo frente a requisitos de calidad por par de idiomas.
- Procesamiento offline en portátiles Apple Silicon: con 4,4 GB de pesos, cabe holgadamente en portátiles con 16 GB de memoria unificada, útil para entornos sin conexión.
- Traducción de contenido de usuario a escala media en empresas con requisitos de privacidad: al ejecutarse localmente, los textos no salen del dispositivo.
- Investigación en traducción de idiomas de bajos recursos: la cobertura de 102 idiomas facilita experimentos en pares como tibetano-inglés o mongol-ningún-otro, aunque la calidad no está documentada para todos ellos.
- Integración en scripts batch de organismos de traducción: la API de `mlx-lm` permite procesar corpus de forma programática con evaluación automática de chrF++.

## Benchmarks y rendimiento

Métricas de fidelidad frente a BF16 (KL y top-1) y calidad de traducción (chrF++ medio de seis direcciones sobre 1.200 segmentos WMT24++):

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | chrF++ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 4,35 GB | 0,075343 | 89,343 % | 0,039120 | 93,412 % | 0,085422 | 90,765 % | 43,69 |
| Xylolabs MLX 8-bit | 7,97 GB | 0,001188 | 98,922 % | 0,000574 | 99,373 % | 0,002071 | 98,725 % | 43,75 |

chrF++ por dirección:

| Cuantización | en-zh | zh-en | en-ko | ko-en | en-ja | ja-en |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 35,45 | 53,34 | 35,64 | 55,07 | 32,59 | 50,02 |
| Xylolabs MLX 8-bit | 35,57 | 53,63 | 35,58 | 54,98 | 32,48 | 50,24 |

No se han publicado resultados de benchmarks del modelo base Hy-MT3-7B (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 4,5 GB para los pesos en 4 bits más la caché KV y buffers de ejecución.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), dado que MLX no está pensado para CUDA.
- Equipos consumer: cabe en cualquier Mac con 8 GB de memoria unificada como mínimo, y con holgura en 16 GB; no es ejecutable en GPU NVIDIA o AMD con este formato.
- Despliegue: `mlx-lm` (versión 0.32.2 recomendada), con la orden `mlx_lm.generate`. No se proporcionan pesos GGUF, por lo que Ollama o llama.cpp no son opciones directas con este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-7B-MLX-4bit | 7B | no disponible | MLX 4-bit | Apache 2.0 | 4,4 GB; chrF++ 43,69; ejecutable solo en Apple Silicon |
| Xylolabs/Hy-MT3-7B-MLX-8bit | 7B | no disponible | MLX 8-bit | Apache 2.0 | 7,97 GB; chrF++ 43,75; top-1 superior (98,9 % vs 89,3 %) |
| tencent/Hy-MT3-7B | 7B | no disponible | safetensors BF16 | no disponible en la información proporcionada | Modelo base; requiere más memoria (aprox. 14 GB en BF16) |

## Limitaciones y advertencias

- El modelo está especializado en traducción; no se documentan capacidades generalistas de razonamiento, código o matemáticas y no deberían asumirse.
- La cuantización a 4 bits degrada notablemente la fidelidad al BF16: top-1 de 89,3 % frente al 98,9 % del 8-bit, con KL de 0,075 frente a 0,001 en WikiText-2.
- Los chrF++ documentados cubren solo seis direcciones (en y zh, ko, ja); la calidad en el resto de los 102 idiomas no está medida y puede ser sustancialmente inferior.
- Riesgo de alucinación no cuantificado en la model card; en tareas de traducción puede manifestarse como omisiones o añadidos en el texto de salida.
- No se puede ejecutar en GPUs CUDA; si el despliegue no es Apple Silicon, este repositorio no es adecuado.
- El changelog indica reemplazo de pesos el 2 de diciembre de 2026; conviene invalidar resultados anteriores a esa fecha.
- Licencia Apache 2.0 permite uso comercial, pero han de respetarse `LICENSE.txt` y `NOTICE` del repositorio.
- No hay información sobre sesgos conocidos ni sobre restricciones de uso derivadas del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Variante 8-bit: https://huggingface.co/Xylolabs/Hy-MT3-7B-MLX-8bit
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/hy-mt3-7b-mlx-4bit/
- Repositorio MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Herramientas Tensix BFP-GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Hy-MT3-7B-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Hy-MT3-7B-MLX-4bit/blob/main/LICENSE.txt
- Aviso legal: https://huggingface.co/Xylolabs/Hy-MT3-7B-MLX-4bit/blob/main/NOTICE
