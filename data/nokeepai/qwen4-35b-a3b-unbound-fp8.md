# nokeepai/Qwen4-35B-A3B-Unbound-FP8

## Resumen

Qwen4-35B-A3B-Unbound-FP8 es una cuantización en FP8 dinámico del modelo Qwen4-35B-A3B-Unbound v2.0, publicada por nokeep labs (nokeepai) sobre la arquitectura Qwen4 MoE. Se trata de un modelo de mezcla de expertos con 56.823.261.843 parámetros totales en pesos (metadatos del Hub) y una designación comercial de 35B activos por token, orientado a tareas de imagen-texto-a-texto, razonamiento y uso de herramientas.

El modelo deriva de una versión BF16 verificada del mismo autor y se distribuye como conversión autónoma de pesos completos en un único repositorio de 186,1 GB con 33 shards de safetensors. Su relevancia principal es práctica: permite servir el modelo en una sola GPU de gama alta (H100, H200 o B200) con vLLM, con una ventana de contexto configurada de 65.536 tokens y decodificación con parsers específicos para tool calling y razonamiento.

La variante "Unbound" se presenta explícitamente como un modelo sin capas de rechazo ante instrucciones sensibles o dañinas, lo que lo sitúa en el segmento de modelos "uncensored" para investigación y despliegues controlados, con la advertencia de que requiere moderación externa antes de exponerse a usuarios finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (mezcla de expertos, transformer) |
| Parametros totales | 56.823.261.843 (metadatos del Hub); designación comercial 35B-A3B |
| Parametros activos | 3B (según la nomenclatura A3B del nombre del modelo) |
| Longitud de contexto | 65.536 tokens (valor configurado en el ejemplo de vLLM) |
| Tipos de cuantizacion | FP8 dinámico (este repo); BF16 en el modelo base |
| Idiomas soportados | en, zh, multilingual (según tags de la model card) |
| Licencia | Apache 2.0 + NOTICE |
| Formato de pesos | safetensors (33 shards, 46 archivos verificados, 56,04 GiB) |

## Arquitectura y entrenamiento

La arquitectura es de tipo Qwen4 MoE, es decir, un transformer con mezcla de expertos identificado en los tags como `qwen4_moe` y `moe`. El nombre del modelo indica una configuración 35B-A3B, con aproximadamente 3.000 millones de parámetros activos por token, mientras que el recuento completo de parámetros en los pesos asciende a 56.823.261.843. El repositorio incluye `encoding_qwen4.py` y `configuration.json`, lo que confirma una implementación de tokenizador y configuración específica de Qwen4 que requiere `--trust-remote-code` en vLLM.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. La cuantización es un FP8 dinámico derivado directamente de los pesos BF16 verificados de la versión v2.0 del modelo base, con 46 archivos de pesos y acompañamiento verificados mediante sumas SHA-256 publicadas en `SHA256SUMS.txt`. La model card menciona parsers dedicados (`qwen3_coder` para tool calls y `qwen4` para razonamiento) y soporte de prefix caching, lo que indica que el modelo emite trazas de razonamiento mediante etiquetas think que el parser de vLLM debe procesar.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento explícito gestionado por el parser `qwen4`.
- Capacidad de imagen-texto-a-texto (pipeline declarado `image-text-to-text`), lo que implica entrada de imágenes junto con texto.
- Tool calling y function calling, con soporte en vLLM mediante `--enable-auto-tool-choice` y el parser `qwen3_coder`.
- Uso de herramientas en modo difícil: la model card reporta 205/218 (94,0 %) en Tool-Eval-Bench con `--hardmode` sobre 109 escenarios.
- Capacidades multilingües, con inglés y chino declarados y etiqueta `multilingual` para cobertura adicional.
- Comportamiento "uncensored": responde a instrucciones sensibles o dañinas sin rechazos en capas, por diseño explícito del autor.

## Casos de uso

- Atención al cliente automatizada en despliegues controlados: el modelo puede gestionar conversaciones multi-turno con hasta 65.536 tokens de contexto, suficiente para hilos largos con historial e integración de herramientas, siempre que se añada una capa de moderación externa antes de exponerlo a usuarios finales.
- Agentes con tool calling en producción: el soporte nativo de function calling en vLLM y el resultado de 94 % en Tool-Eval-Bench lo hacen adecuado para pipelines de agentes que invocan APIs, bases de datos o servicios internos en varios pasos.
- Automatización de tareas sobre documentos e imágenes: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con instrucciones textuales para extracción y resumen.
- Investigación en seguridad y alineamiento: la variante "Unbound" sirve para estudiar comportamiento sin rechazos, medir tasas de cumplimiento de instrucciones dañinas y evaluar técnicas de moderación posterior.
- Generación de código asistida por herramientas: el parser `qwen3_coder` y el soporte de razonamiento permiten integrarlo en asistentes de programación que ejecutan código o consultan repositorios mediante tool calls.
- Servicio de inferencia en una sola GPU: con FP8 dinámico y 56,04 GiB de pesos, es desplegable en una H100, H200 o B200 con `--tensor-parallel-size 1`, lo que simplifica la operación frente a alternativas BF16 que requieren más memoria.
- Evaluación comparativa de cuantizaciones: el repositorio publica sumas SHA-256 de los 46 archivos, lo que facilita reproducir y auditar la conversión FP8 frente al original BF16.

## Benchmarks y rendimiento

| Benchmark | Resultado | Configuración | Notas |
|---|---|---|---|
| Tool-Eval-Bench | 205/218 (94,0 %, ★★★★★) | `--hardmode`, 109 escenarios | Verificación en vivo con vLLM |

La model card remite al repositorio del modelo BF16 principal para 16 benchmarks emparejados, tablas de chat en 10 idiomas y el desglose por categoría de `unboundBench v3`. Esos datos no están incluidos en la información disponible de esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: 56,04 GiB de pesos en FP8, más overhead de KV cache y activaciones; con `--gpu-memory-utilization 0.92` y `--max-model-len 65536` el requisito práctico es una GPU de 80 GB o superior.
- GPU recomendadas: H100, H200 o B200 en configuración de una sola GPU (`--tensor-parallel-size 1`), según el quickstart del autor.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB (RTX 4090) ni en 48 GB; el tamaño de pesos FP8 de 56,04 GiB lo descarta.
- Opciones de despliegue: vLLM es el runtime verificado por el autor, con `--trust-remote-code`, `--enable-prefix-caching`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder` y `--reasoning-parser qwen4`. No se documentan en la información disponible opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-FP8 (este) | 56,8B totales, 3B activos | 65.536 tokens (config vLLM) | 205/218 en Tool-Eval-Bench hardmode | Apache 2.0 + NOTICE | Hugging Face, FP8 safetensors |
| Qwen4-35B-A3B-Unbound (BF16) | 56,8B totales, 3B activos | no disponible en esta ficha | 16 benchmarks emparejados publicados en su card | Apache 2.0 + NOTICE | Hugging Face, BF16 |
| Alternativas de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con el modelo base BF16 del mismo autor, del que esta versión FP8 es una conversión cuantizada. No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo sigue instrucciones dañinas o sensibles sin rechazos en capas; el propio autor advierte de que requiere moderación independiente y controles de aprobación antes de exponerlo a usuarios finales o conectar herramientas.
- Riesgo de alucinación: no se han publicado tasas específicas en la información disponible; como modelo generativo estándar, debe asumirse el riesgo habitual y validar salidas en producción.
- Idiomas: la model card declara en, zh y multilingual, pero no se detallan niveles de calidad por idioma; el español no está confirmado explícitamente.
- Contexto: 65.536 tokens es el valor configurado en el ejemplo de vLLM, no necesariamente el máximo arquitectónico; no se especifica en la información disponible.
- Licencia Apache 2.0 con obligación de conservar el archivo NOTICE conforme a la sección 4(d); el autor aprecia atribución en APIs alojadas, aunque no es obligatoria.
- Requiere `--trust-remote-code` en vLLM por el tokenizador y la configuración específicos de Qwen4, lo que implica ejecutar código del repositorio.
- El tamaño de pesos FP8 (56,04 GiB) impide su despliegue en GPUs de consumo; el requisito mínimo práctico es una GPU de 80 GB.
- No se documentan opciones de cuantización adicionales (GGUF, AWQ, GPTQ) en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Sitio del autor: https://nokeep.ai/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Sumas SHA-256 de los archivos: SHA256SUMS.txt (incluido en el repositorio)
