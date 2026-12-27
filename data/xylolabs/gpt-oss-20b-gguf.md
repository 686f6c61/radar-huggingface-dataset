# Xylolabs/gpt-oss-20b-GGUF

## Resumen

Xylolabs/gpt-oss-20b-GGUF es una cuantización en formato GGUF del modelo openai/gpt-oss-20b, publicada por Xylolabs para su uso con llama.cpp. El archivo ocupa 12,11 GB y emplea cuantización MXFP4 con calibración mediante imatrix; el autor declara una divergencia KL de 0,0838 sobre texto de chat, ligeramente inferior a la de la cuantización MXFP4 de ggml-org (0,0882) del mismo tamaño.

El modelo base es un MoE de OpenAI con aproximadamente 20,9 millones de parámetros totales registrados en los metadatos del Hub (20.914.757.184 parámetros de pesos completos). Esta versión está orientada a inferencia en local con llama-server o llama-cli, con soporte de plantilla de chat vía la opción `--jinja`, y se distribuye bajo licencia Apache 2.0.

Es relevante ahora porque permite ejecutar el modelo base de OpenAI en hardware sin GPU de gran formato o con VRAM limitada, manteniendo una fidelidad alta respecto al chequeo original, y con una diferencia medible frente a cuantizaciones alternativas publicadas por terceros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (cuantización de un MoE de gpt-oss-20b) |
| Parámetros totales | 20.914.757.184 (metadatos del Hub; cuantizado MXFP4) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor de ejemplo en la instrucción de lanzamiento `-c 32768`; límite máximo no documentado en la información disponible) |
| Tipos de cuantización | MXFP4 (archivo principal de 12,11 GB); otras cuantizaciones no documentadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con avisos USAGE_POLICY y NOTICE) |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El repositorio es una cuantización, no un entrenamiento propio: Xylolabs reconstruyó el archivo MXFP4 de 12,11 GB usando métodos OBS/GPTQ y calibración con imatrix, según se indica en el changelog (2026-12-06). La cuantización se aplica sobre los pesos del modelo base openai/gpt-oss-20b, por lo que las características de arquitectura del modelo original no se detallan en la model card.

El autor compara su archivo con otras cuantizaciones publicadas usando tres conjuntos de evaluación (WikiText-2, chat sin plantilla y texto reservado), midiendo divergencia KL media y acuerdo top-1 con el modelo original. Los resultados muestran que las cuantizaciones IQ3_M e IQ4_XS de SandLogicTechnologies, publicadas a tamaños similares (12,2 GB), degradan sustancialmente la fidelidad (KL de 0,4 a 0,97), mientras que MXFP4 mantiene valores de KL por debajo de 0,09.

## Capacidades

- Generación de texto conversacional (pipeline text-generation).
- Inferencia compatible con llama.cpp mediante llama-server y llama-cli.
- Uso con plantilla de chat Jinja (`--jinja`) para formateo de diálogo.
- Descarga directa desde el Hub mediante el parámetro `-hf` de llama.cpp.
- Compatibilidad con endpoints y empaquetado estándar de GGUF.
- Soporte de tool calling, agentes o razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Idiomas soportados: no disponibles en la model card.

## Casos de uso

- Infra local con llama-server: lanzar una instancia HTTP con `llama-server -hf Xylolabs/gpt-oss-20b-GGUF:MXFP4 --jinja -ngl 99 -c 32768` para servir un chat compatible con API de OpenAI sobre una GPU de consumo de 16-24 GB o en CPU con offload parcial.
- Chat corporativo interno: desplegar el modelo en una estación de trabajo con 32k tokens de contexto para conversaciones multi-turno con plantilla Jinja, sin salida a Internet.
- Evaluación de calidad de cuantizaciones: usar el modelo como referencia MXFP4 para comparar fidelidad (KL y acuerdo top-1) frente a cuantizaciones IQ alternativas antes de elegir el GGUF de producción.
- Prototipado de aplicaciones conversacionales: integrar llama-server como backend en prototipos web o CLI con plantilla de chat estandarizada, validando la calidad del modelo base antes de invertir en un despliegue mayor.
- Inferencia en entornos sin CUDA: al ser GGUF, permitir ejecución en macOS (Metal) o en CPU Linux con `-ngl` limitado, útil en pipelines de pruebas y CI donde no hay aceleradores dedicados.
- Automatización de agentes: usar el servidor local como endpoint de función en flujos de automatización de código siempre que el modelo base soporte tool calling; esto no está documentado en el repo de cuantización y debe verificarse contra la model card de openai/gpt-oss-20b.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización frente al modelo original (KL media entre distribuciones; Top-1: porcentaje de coincidencia del token más probable):

| Cuantización | Tamaño (GB) | WikiText-2 KL | WikiText-2 Top-1 | Chat KL | Chat Top-1 | Held-out KL | Held-out Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| ggml-org MXFP4 | 12,110 | 0,0672 | 85,1 % | 0,0882 | 83,4 % | 0,0788 | 82,6 % |
| Xylolabs MXFP4 | 12,110 | 0,0676 | 85,1 % | 0,0838 | 83,8 % | 0,0777 | 83,5 % |
| SandLogicTechnologies IQ3_M | 12,203 | 0,4239 | 50,9 % | 0,9700 | 42,8 % | 0,7042 | 41,1 % |
| SandLogicTechnologies IQ4_XS | 12,246 | 0,4058 | 52,0 % | 0,9377 | 44,3 % | 0,6955 | 39,9 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo MXFP4 ocupa 12,11 GB, por lo que se necesitan en torno a 12,5-16 GB de VRAM para cargarlo completo en GPU con offload total (`-ngl 99`) y contexto razonable; con VRAM inferior se puede usar offload parcial o CPU.
- GPU recomendadas: RTX 4090 (24 GB), RTX 5090 (32 GB), A6000/L40S (48 GB), A100 y H100; también funciona en GPUs de 16 GB con offload parcial de capas al CPU.
- Cabe en GPU de consumo: sí, en RTX 4080/4090 (16-24 GB) y modelos equivalentes; en GPUs de 12 GB o menos requeriría cuantizaciones menores no publicadas en este repo.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli) con commit `caea914e9d05153aa32b96a846dca543e7cb16be` o posterior; no se documentan otras como vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la información del repositorio.

## Comparativa con modelos similares

| Cuantización | Tamaño (GB) | Chat KL | Held-out Top-1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Xylolabs MXFP4 (esta) | 12,110 | 0,0838 | 83,5 % | Apache 2.0 | Hugging Face |
| ggml-org MXFP4 | 12,110 | 0,0882 | 82,6 % | Apache 2.0 (heredada del base) | Hugging Face |
| SandLogicTechnologies IQ3_M | 12,203 | 0,9700 | 41,1 % | no disponible | Hugging Face |
| SandLogicTechnologies IQ4_XS | 12,246 | 0,9377 | 39,9 % | no disponible | Hugging Face |

## Limitaciones y advertencias

- La cuantización MXFP4 pierde entre 15 y 17 puntos de acuerdo top-1 frente al modelo original en los conjuntos evaluados, por lo que la salida no es idéntica a la del modelo en precisión completa.
- La ficha no documenta idiomas soportados; el comportamiento multilingüe depende del modelo base openai/gpt-oss-20b.
- No se documentan parámetros activos del MoE ni el límite real de contexto en este repositorio; el valor de 32.768 proviene solo del ejemplo de lanzamiento.
- No se proporcionan benchmarks de tareas (razonamiento, código, matemáticas) ni latencias; las evaluaciones se limitan a fidelidad de cuantización.
- La cuantización requiere una versión concreta o posterior de llama.cpp (`caea914e9d05153aa32b96a846dca543e7cb16be`); versiones anteriores pueden no ser compatibles o degradar resultados.
- Licencia Apache 2.0 con avisos adicionales (USAGE_POLICY, NOTICE) que deben revisarse antes de uso comercial en producción.
- Riesgo de alucinación y sesgos: no documentado en la información disponible, pero aplicables los del modelo base.
- El repositorio tiene 0 likes y 13.262 descargas; el soporte de la comunidad es limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/gpt-oss-20b-gguf/
- Cuantización de referencia ggml-org: https://huggingface.co/ggml-org/gpt-oss-20b-GGUF
- Cuantizaciones SandLogicTechnologies: https://huggingface.co/SandLogicTechnologies/gpt-oss-20b-GGUF
- Detalle de benchmarks del autor: ./BENCHMARKS.md en el repositorio
- Licencia: ./LICENSE en el repositorio
- Aviso de uso: ./USAGE_POLICY en el repositorio
