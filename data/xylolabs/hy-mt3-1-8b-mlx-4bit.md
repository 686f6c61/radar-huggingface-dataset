# Xylolabs/Hy-MT3-1.8B-MLX-4bit

## Resumen

Hy-MT3-1.8B-MLX-4bit es una conversión cuantizada a 4 bits del modelo de traducción multilingüe tencent/Hy-MT3-1.8B, preparada por Xylolabs para su uso con MLX (el framework de Apple Silicon) y la librería mlx-lm. El modelo base es un transformer denso de 1,8 mil millones de parámetros orientado a traducción automática, con capacidad declarada de 102 idiomas, y esta versión 4-bit reduce el tamaño del repo a aproximadamente 1,0 GB (1,04 GB según la tabla de precisión de la model card).

Su relevancia práctica es que permite ejecutar localmente un modelo de traducción de muchos idiomas en equipos Apple Silicon con memoria unificada muy reducida, sin depender de APIs en la nube. La cuantización puede afectar a la calidad: frente a BF16, el 4-bit presenta una divergencia KL de 0,070610 en WikiText-2 y un chrF++ medio de 40,91 en seis direcciones de WMT24++, mientras que la variante 8-bit mantiene chrF++ de 41,64, por lo que el uso intensivo en producción exige valorar la 8-bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tipo en la library_name del repo: `hunyuan_v1_dense`); conversión cuantizada para MLX |
| Parametros totales | 1,8B (según la model card) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (versión distribuida en este repo); existe variante 8-bit publicada por el mismo autor |
| Idiomas soportados | 102 idiomas (zh, en, es, fr, de, pt, it, ja, ko, ar, hi, ru, y más, según lista en el repo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (cuantizados, librería mlx) |

## Arquitectura y entrenamiento

El modelo base es tencent/Hy-MT3-1.8B, de arquitectura transformer densa clasificada como `hunyuan_v1_dense`. No se ha proporcionado información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF/DPO; todos esos datos deben tratarse como "no disponible".

La contribución del repo de Xylolabs es la cuantización a 4 bits para MLX. Según el changelog de la model card, los pesos 4-bit se reconstruyeron el 2026-12-02 con un método de dos pasadas basado en Hessian (OBS) y un reajuste posterior de escalas y sesgos. La model card reporta métricas de fidelidad frente a BF16 medidos con KL y top-1 agreement

## Capacidades

- Traducción automática multilingüe en 102 idiomas, incluyendo pares entre chino, inglés, español, francés, alemán, japonés, coreano, árabe, hindi, ruso, tailandés, vietnamita y varios idiomas de bajos recursos.
- Instrucciones de traducción en prompt: el modelo acepta prompts del tipo "Translate the following text into English..." y responde solo con la traducción, según el ejemplo de la model card.
- Generación monolingüe para cadenas cortas (análisis de fidelidad con KL sobre WikiText-2, chat y texto retenido).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-step en la información disponible.
- No se documenta modo de pensamiento (etiquetas think) ni capacidades de visión o audio.
- Capacidad multilingüe como función principal: cobertura amplia de lenguas y direcciones (seis direcciones reportadas con chrF++ en WMT24++).

## Casos de uso

- Traducción local en macOS con Apple Silicon: la versión 4-bit ocupa unos 1,0 GB y se ejecuta con mlx-lm, lo que permite traducir documentos o correos con privacidad total y sin conexión en un MacBook Air o Mac mini.
- Traducción por lotes en pipelines de datos: al caber en memoria unificada reducida, se pueden procesar corpus de miles de segmentos en local para normalización lingüística, catalogación o generación de datasets paralelos.
- Subtitulado y traducción de contenido audiovisual: el modelo traduce subtítulos (SRT) por segmentos; su tamaño permite integrarlo en un flujo automatizado con Python que invoque a `mlx_lm.generate` desde un script de preprocesado.
- Internacionalización de interfaces y tiendas: razonable para traducir cadenas cortas de UI con revisión humana de los pares con menor calidad (en-zh, en-ko, en-ja obtienen chrF++ de 33,54, 33,09 y 30,36 en 4-bit, respectivamente, frente a 50,47, 51,20 y 46,83 en dirección inversa).
- Traducción de mensajes de usuario en chats o formularios: útil como primera etapa en sistemas de soporte técnico multilingüe, donde el modelo traduce la entrada a inglés y un modelo LLM posterior la procesa.
- Aplicaciones educativas de idiomas: generación de traducciones de ejemplo o comparación de frases en más de cien lenguas sin depender de servicios en la nube, con coste marginal cero por consulta.
- Evaluación comparativa de cuantizaciones: el repo documenta métricas KL y chrF++ frente a 8-bit y BF16, por lo que sirve como caso de estudio para decidir cuándo una cuantización 4-bit es suficiente.

## Benchmarks y rendimiento

Métricas de fidelidad frente a BF16 (KL y top-1 en WikiText-2, chat y texto retenido) y chrF++ medio sobre 1.200 segmentos de WMT24++ en seis direcciones:

| Modelo | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Retenido KL | Top-1 | chrF++ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 1,04 GB | 0,070610 | 85,275 % | 0,070797 | 87,020 % | 0,080821 | 85,294 % | 40,91 |
| Xylolabs MLX 8-bit | 1,90 GB | 0,000859 | 98,225 % | 0,000559 | 98,961 % | 0,000940 | 98,529 % | 41,64 |

chrF++ por dirección (4-bit vs 8-bit):

| Modelo | en-zh | zh-en | en-ko | ko-en | en-ja | ja-en |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 33,54 | 50,47 | 33,09 | 51,20 | 30,36 | 46,83 |
| Xylolabs MLX 8-bit | 34,25 | 50,27 | 34,14 | 51,73 | 31,86 | 47,58 |

No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de benchmarks generalistas, ya que el modelo está orientado exclusivamente a traducción.

## Requisitos de hardware

- Almacenamiento: el repo ocupa 1,0 GB (pesos 4-bit de 1,04 GB según la tabla de precisión). La versión 8-bit requiere 1,90 GB.
- Memoria de inferencia: aunque no se da un valor medido de VRAM, con el tamaño de pesos y la sobrecarga de activaciones, la versión 4-bit es adecuada para Mac con memoria unificada de 8 GB o más; 16 GB da margen cómodo.
- GPU recomendadas: al estar en MLX, el objetivo prioritario es Apple Silicon (series M). No se documenta soporte para CUDA/A100/H100 ni RTX 4090 con estos pesos; para GPU NVIDIA habría que usar el modelo base tencent/Hy-MT3-1.8B y cuantizarlo con otra herramienta.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 indicada en el quickstart), script `mlx_lm.generate` y la run guide de Model Zoo del autor. No está soportado en vLLM, TGI ni llama.cpp con este formato safetensors de MLX.
- Latencia y throughput: no disponible (no se publican valores medidos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-1.8B-MLX-4bit | 1,8B | no disponible | chrF++ medio 40,91 en 6 direcciones | Apache 2.0 | MLX 4-bit en Hugging Face |
| Xylolabs/Hy-MT3-1.8B-MLX-8bit | 1,8B | no disponible | chrF++ medio 41,64; mayor fidelidad a BF16 | Apache 2.0 | MLX 8-bit en Hugging Face |
| tencent/Hy-MT3-1.8B (base BF16) | 1,8B | no disponible | Referencia de calidad original | Apache 2.0 | Hugging Face |
| Otros traductores multilingües (NLLB-200, M2M-100, SeamlessM4T) | no disponible | no disponible | no disponible en la información proporcionada | no disponible | no disponible |

Nota: la comparativa con alternativas de la misma categoría (NLLB-200, M2M-100, SeamlessM4T) no está respaldada por los datos de la búsqueda; solo se dispone de los datos de las variantes del mismo modelo.

## Limitaciones y advertencias

- La cuantización 4-bit introduce una pérdida de calidad medible: el acuerdo top-1 con BF16 es del 85,3 % en WikiText-2 y del 87,0 % en chat, y el chrF++ medio baja 0,73 puntos frente a la 8-bit. Para producción con requisitos estrictos se recomienda la versión 8-bit.
- El rendimiento es asimétrico por dirección: la calidad hacia idioms como ja, ko y zh (en-*) es sensiblemente inferior a la dirección inversa.
- No hay datos sobre sesgos, alucinación, contexto máximo ni precisión en idiomas de bajos recursos distintos de los tres pares evaluados (en-zh, en-ko, en-ja).
- La cuantización puede degradar idiomas con menor representación en los datos de entrenamiento; cobertura de 102 lenguas no equivale a calidad homogénea.
- Licencia Apache 2.0: permite uso comercial siempre que se conserven los avisos de licencia y NOTICE; no se documentan restricciones adicionales del modelo base.
- El paquete solo está funcional en entornos Apple MLX; su uso en Linux/NVIDIA requiere el modelo base y otra vía de cuantización.
- No se garantiza la seguridad de prompts maliciosos; el modelo no es un sistema de contención de contenido, y no hay filtro de toxicidad documentado.
- El recuento de parámetros está marcado como no verificado por la plataforma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Variante 8-bit: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-MLX-8bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/hy-mt3-1.8b-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Proyecto de cuantización del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichas de benchmarks y gráficas del propio repo: BENCHMARKS.md, accuracy-mean-kl-dark.png, accuracy-top1-dark.png, accuracy-chrf-dark.png (dentro del repositorio de Hugging Face)
