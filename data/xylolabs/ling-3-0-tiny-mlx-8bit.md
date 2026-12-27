# Xylolabs/Ling-3.0-tiny-MLX-8bit

## Resumen
Ling-3.0-tiny-MLX-8bit es una versión cuantizada en 8 bits y empaquetada para la librería MLX de Apple del modelo Ling-3.0-tiny, desarrollado por inclusionAI y redistribuido por Xylolabs. La cuantización convierte los pesos originales a 8 bits manteniendo una infraestructura de inferencia nativa para Apple Silicon, lo que reduce la huella de memoria sin salir del ecosistema MLX.

El modelo está pensado para generación de texto y conversación sobre chips de Apple (M1/M2/M3/M4). Según el autor, los pesos 8 bits ocupan 8,868 GB y alcanzan un 96,1% de acuerdo Top-1 con la versión BF16 (KL medio de 0,0083 en WikiText-2, chat y texto reservado), lo que lo hace una opción práctica para desplegar modelos tipo Ling-3.0-tiny en Macs de 16 o 24 GB de memoria unificada.

Es relevante porque ofrece una distribución lista para `mlx-lm` con licencia MIT, sin necesidad de conversión manual desde el modelo base. El repo pesa 8,9 GB y tiene 385 descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `bailing_hybrid` (tag del modelo; detalle no disponible) |
| Parámetros totales | no disponible (el recuento sin verificar no permite inferir tamaño) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la ficha; el autor recomienda 8K en Mac de 16 GB y 32K en Mac de 24 GB |
| Tipos de cuantización | 8-bit (existen variantes 3-bit, 4-bit y 6-bit del mismo autor) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), con `custom_code` y librería `mlx` |

## Arquitectura y entrenamiento
La arquitectura corresponde a `bailing_hybrid`, tal como figura en los tags del repositorio del modelo base `inclusionAI/Ling-3.0-tiny`. Este repositorio no documenta detalles del preentrenamiento, volumen de tokens, composición del dataset ni si hubo RLHF o DPO, por lo que esos datos deben consultarse en el modelo original.

La aportación de esta versión es la cuantización a 8 bits realizada por Xylolabs para MLX. Según las métricas publicadas, la cuantización 8-bit conserva un 96,1% de Top-1 frente a BF16 y un KL medio de 0,0083, frente a 0,0127 en 6-bit, 0,0425 en 4-bit y 0,1368 en 3-bit. Las variantes 3-bit y 4-bit se sitúan por debajo de 4,5 bpw.

## Capacidades
- Generación de texto y modo conversacional (pipeline `text-generation`, tag `conversational`).
- Inferencia nativa en MLX para Apple Silicon mediante `mlx-lm`.
- Soporte de código personalizado (`custom_code`) para cargar la arquitectura `bailing_hybrid`.
- Capacidad multilingüe: no disponible (no se declaran idiomas).
- Tool calling, modo de razonamiento explícito, visión o audio: no disponibles en la información proporcionada.

## Casos de uso
- Prototipado local en Mac: ejecución de un modelo conversacional en un Mac de 16 GB con contexto de 8K mediante `mlx_lm.generate`, útil para pruebas de prompts sin depender de la nube.
- Asistentes de escritorio offline: integración en aplicaciones macOS que requieren generación de texto sin enviar datos a servidores externos, aprovechando MLX sobre memoria unificada.
- Evaluación de cuantización: comparación de la variante 8-bit frente a las versiones 3/4/6-bit del mismo autor usando las métricas KL y Top-1 publicadas para elegir el compromiso tamaño/calidad.
- Investigación sobre arquitecturas híbridas: carga del modelo con `custom_code` para analizar el comportamiento de `bailing_hybrid` en un entorno controlado.
- Generación de texto por lotes en local: scripts de `mlx_lm` para producir resúmenes o borradores en un Mac de 24 GB con contexto ampliado a 32K.
- Base para pipelines de agentes de código: el autor proporciona un prompt de arranque para que un agente de programación ejecute el modelo en `mlx-lm`, útil en flujos de desarrollo locales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente a BF16:

| Pesos | Tamaño (GB) | KL medio | Top-1 medio |
|---|---:|---:|---:|
| Xylolabs MLX 3-bit | 4,062 | 0,1368 | 84,5% |
| Xylolabs MLX 4-bit | 5,521 | 0,0425 | 91,2% |
| Xylolabs MLX 6-bit | 6,607 | 0,0127 | 95,1% |
| Xylolabs MLX 8-bit | 8,868 | 0,0083 | 96,1% |

Las métricas se calculan sobre WikiText-2, chat y texto reservado; KL más bajo es mejor y Top-1 indica la coincidencia de token con BF16.

## Requisitos de hardware
- VRAM/memoria: los pesos ocupan 8,868 GB; el repo completo pesa 8,9 GB.
- El autor indica 16 GB de memoria unificada para contexto de 8K y 24 GB para 32K en Mac.
- GPU recomendadas: chips de Apple Silicon (M-series) por el uso de MLX; no se documentan requisitos para CUDA.
- Cabe en Macs consumer de 16 GB o más; no está pensado para GPUs NVIDIA en este formato.
- Despliegue: `mlx-lm` (comando `mlx_lm.generate --model Xylolabs/Ling-3.0-tiny-MLX-8bit --prompt "Hello"`). No se indican soportes para vLLM, llama.cpp, Ollama o TGI en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño de pesos | Formato | Licencia | Contexto recomendado |
|---|---:|---|---|---|
| Ling-3.0-tiny-MLX-8bit (este) | 8,868 GB | MLX safetensors (8-bit) | MIT | 8K/32K según RAM |
| Ling-3.0-tiny-MLX-6bit (Xylolabs) | 6,607 GB | MLX safetensors (6-bit) | MIT | no disponible |
| Ling-3.0-tiny-MLX-4bit (Xylolabs) | 5,521 GB | MLX safetensors (4-bit) | MIT | no disponible |
| ingestionAI/Ling-3.0-tiny (base BF16) | no disponible | safetensors | no disponible en esta ficha | no disponible |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias
- Al ser una cuantización 8-bit, introduce una divergencia respecto a BF16 (KL medio 0,0083, Top-1 96,1%); no es idéntica al modelo original.
- Riesgo de alucinación y sesgos: no documentados en el repositorio; deben evaluarse contra el modelo base.
- No se declaran idiomas soportados, por lo que el rendimiento multilingüe no está garantizado.
- El repositorio usa `custom_code`, lo que exige confiar en el código remoto al cargar el modelo.
- Restricción de plataforma: el formato MLX está orientado a Apple Silicon y no es portable directamente a CUDA.
- La licencia MIT del repositorio de cuantización no necesariamente cubre los términos del modelo base; conviene revisar la licencia de inclusionAI/Ling-3.0-tiny antes de uso comercial.
- El recuento de parámetros no está verificado y no debe usarse para estimar VRAM.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-8bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Guía de ejecución del model zoo: https://modelzoo.xylolabs.com/m/ling-3.0-tiny-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Variante 3-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-6bit
