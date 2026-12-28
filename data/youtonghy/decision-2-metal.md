# youtonghy/Decision-2-Metal

## Resumen

Decision-2-Metal es un repositorio de pesos preexportados para la familia de modelos Decision 2.0 de vLLM-SR, empaquetados en formato binario alineado a páginas de 16 KiB para su uso con `mmap` en un runtime nativo de Swift 6 y Metal 4.0 NAX, sin frameworks intermedios. Lo publica el usuario youtonghy y cubre cuatro variantes de la familia: Kai-0.6B, Eos-0.8B, Sol-2B y Nox-4B, cada una en dos precisiones (Q8 affine con group size 64 y BF16 nativo).

El valor principal del repositorio no es un modelo nuevo, sino la distribución optimizada de pesos ya existentes para Apple Silicon: cada subcarpeta contiene un `weights.bin`, un `index.json` y los ficheros del tokenizador, de modo que se puede descargar una variante concreta y cargarla directamente con `Decision2MetalEngine.load(from:)` o con la herramienta `decision2-bench`. El autor reporta aceleraciones de entre 5,36× y 8,17× frente a PyTorch MPS en BF16 sobre una prueba de ocho preguntas con contexto largo (~11,7k tokens), con paridad exacta de tokens y decisiones respecto a la implementación oficial en PyTorch.

La relevancia actual es práctica: facilita ejecutar modelos de la familia Decision 2.0 (etiquetados con Qwen3/Qwen3.5 en los tags) en Macs con Apple Silicon con carga en frío de entre 97 y 193 ms, sin necesidad de reensamblar particiones ni extraer archivos comprimidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (los modelos base pertenecen a la familia vLLM-SR Decision 2.0; los tags mencionan Qwen3 y Qwen3.5) |
| Parámetros totales | Cuatro variantes: 0,6B (Kai), 0,8B (Eos), 2B (Sol) y 4B (Nox) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (la prueba de rendimiento usa ~11,7k tokens totales en 8 preguntas) |
| Tipos de cuantización | Q8 affine con group size 64 y BF16 nativo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `weights.bin` binario alineado a páginas de 16 KiB con `mmap`, más `index.json` y ficheros de tokenizador; no son safetensors ni GGUF |

Tamaños de `weights.bin` por variante:

| Carpeta | Modelo base | Formato | Tamaño | SQNR |
|---|---|---|---|---|
| `kai-0.6b-q8/` | vllm-sr/Decision-2.0-Kai-0.6B | Q8 affine (gs=64) | 610 MiB | 45,3 dB |
| `eos-0.8b-q8/` | vllm-sr/Decision-2.0-Eos-0.8B | Q8 affine (gs=64) | 771 MiB | 45,2 dB |
| `sol-2b-q8/` | vllm-sr/Decision-2.0-Sol-2B | Q8 affine (gs=64) | 1,87 GiB | 45,1 dB |
| `nox-4b-q8/` | vllm-sr/Decision-2.0-Nox-4B | Q8 affine (gs=64) | 4,18 GiB | 45,3 dB |
| `kai-0.6b-bf16/` | vllm-sr/Decision-2.0-Kai-0.6B | BF16 nativo | 1,12 GiB | sin pérdida |
| `eos-0.8b-bf16/` | vllm-sr/Decision-2.0-Eos-0.8B | BF16 nativo | 1,41 GiB | sin pérdida |
| `sol-2b-bf16/` | vllm-sr/Decision-2.0-Sol-2B | BF16 nativo | 3,52 GiB | sin pérdida |
| `nox-4b-bf16/` | vllm-sr/Decision-2.0-Nox-4B | BF16 nativo | 7,85 GiB | sin pérdida |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de los modelos base ni su proceso de entrenamiento. Los tags del repositorio apuntan a Qwen3 y Qwen3.5 como referencias de arquitectura, y la model card menciona "Context-prefix KV + GDN caching", lo que sugiere el uso de caché de prefijo de contexto y de algún mecanismo de estado recurrente (GDN) en el runtime. No se detallan número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica documentada está en el plano del despliegue: los pesos se exportan sin particionar y alineados a páginas de 16 KiB para permitir `mmap` directo, con carga en frío de 97 ms (Kai-0.6B), 168 ms (Eos-0.8B), 181 ms (Sol-2B) y 193 ms (Nox-4B). La cuantización Q8 affine con group size 64 mantiene un SQNR de entre 45,1 y 45,3 dB. El runtime declara paridad bit-exacta de la caché KV de prefijo de contexto (diferencia máxima de probabilidad de 0,000000 frente a un forward independiente) y paridad del 100 % en tokens y decisiones respecto a PyTorch MPS oficial.

## Capacidades

- Generación de texto y respuesta a preguntas de opción múltiple: la prueba de referencia del autor usa un fichero `sample_multi_question_long.json` con ocho preguntas y contexto largo.
- Razonamiento con contexto largo: el benchmark verificado emplea ~11,7k tokens totales repartidos en ocho preguntas.
- Ejecución nativa en Apple Silicon mediante Swift 6 y Metal 4.0 NAX, sin frameworks de Python en tiempo de inferencia.
- Caché de prefijo de contexto y caché GDN para reutilizar contexto entre peticiones.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento explícito: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: descargar una carpeta concreta (por ejemplo `eos-0.8b-q8/`) y cargarla con `Decision2MetalEngine.load(from:)` para obtener respuestas en 170,9 ms en la prueba de referencia, sin dependencias de Python.
- Aplicaciones de escritorio en Swift: integrar el motor directamente en una app macOS nativa gracias a la API en Swift 6 y a la carga por `mmap` en menos de 200 ms.
- Evaluación de modelos de opción múltiple con contexto largo: usar `decision2-bench predict` con ficheros de peticiones tipo `sample_multi_question_long.json` para medir decisiones sobre documentos extensos.
- Servicio de preguntas y respuestas sobre documentación técnica: la variante Nox-4B en Q8 (4,18 GiB) procesa contextos de ~11,7k tokens en 868 ms, adecuada para consultas sobre manuales o especificaciones.
- Prototipado y pruebas de regresión de la familia Decision 2.0: comparar las salidas de las variantes Q8 y BF16 (paridad declarada del 100 % en tokens y decisiones) para validar cuantizaciones antes de desplegar.
- Despliegue con restricciones de memoria en portátiles: Kai-0.6B en Q8 ocupa 610 MiB y responde en 156,1 ms en el benchmark, lo que permite ejecutarlo junto a otras aplicaciones en equipos con memoria unificada limitada.
- Benchmarking de rendimiento en Metal: usar `decision2-bench` para medir latencia y carga en frío de cada variante en un equipo Apple Silicon concreto antes de elegir el tamaño de modelo.

## Benchmarks y rendimiento

Rendimiento verificado en Apple Silicon con ocho preguntas de contexto largo (~11,7k tokens totales), con caché de prefijo KV y GDN sin pérdida:

| Modelo | PyTorch MPS (BF16) | Metal BF16 | Metal Q8 | Aceleración (Q8 vs MPS) | Carga en frío (`mmap`) |
|---|---:|---:|---:|---:|---:|
| Kai-0.6B | 837,4 ms | 192,8 ms | 156,1 ms | 5,36× | 97 ms |
| Eos-0.8B | 1.395,2 ms | 218,1 ms | 170,9 ms | 8,17× | 168 ms |
| Sol-2B | 2.125,4 ms | 380,0 ms | 352,8 ms | 6,02× | 181 ms |
| Nox-4B | 5.679,3 ms | 989,8 ms | 868,0 ms | 6,54× | 193 ms |

Calidad de cuantización medida como SQNR: 45,3 dB (Kai-0.6B Q8), 45,2 dB (Eos-0.8B Q8), 45,1 dB (Sol-2B Q8) y 45,3 dB (Nox-4B Q8).

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Plataforma obligatoria: Apple Silicon con soporte de Metal 4.0 NAX; el runtime es Swift 6 nativo y no hay indicación de soporte para CUDA, ROCm ni CPU genérica.
- Memoria para los pesos: 610 MiB (Kai-0.6B Q8), 771 MiB (Eos-0.8B Q8), 1,87 GiB (Sol-2B Q8) y 4,18 GiB (Nox-4B Q8); en BF16, 1,12 GiB, 1,41 GiB, 3,52 GiB y 7,85 GiB respectivamente.
- Memoria adicional para caché KV y GDN: no disponible; hay que sumarla a los pesos según la longitud de contexto.
- GPU recomendadas: no disponible; el repositorio está orientado a chips Apple Silicon, sin modelos concretos de GPU NVIDIA documentados.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; las cuatro variantes Q8 caben en configuraciones de 8 GB o más, y Nox-4B BF16 (7,85 GiB) requiere al menos 16 GB para dejar margen a la caché.
- Opciones de despliegue: runtime propietario `decision2-metal` (Swift 6 + Metal 4.0 NAX) y la herramienta `decision2-bench`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI con este formato de pesos.
- Latencia: 156,1 ms (Kai-0.6B Q8), 170,9 ms (Eos-0.8B Q8), 352,8 ms (Sol-2B Q8) y 868,0 ms (Nox-4B Q8) en el benchmark de ocho preguntas y ~11,7k tokens.
- Throughput en tokens por segundo: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decision-2-Metal (Kai/Eos/Sol/Nox) | 0,6B / 0,8B / 2B / 4B | No disponible | 156,1–868,0 ms en benchmark de ~11,7k tokens en Apple Silicon | Apache 2.0 | Pesos en Hugging Face en formato binario Metal |
| vllm-sr/Decision-2.0 (modelos base) | 0,6B / 0,8B / 2B / 4B | No disponible | PyTorch MPS BF16: 837,4–5.679,3 ms en el mismo benchmark | No disponible en la información | Pesos originales en Hugging Face |
| Qwen3 (referencia por tags) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de terceros de la misma categoría en parámetros, contexto o benchmarks de tarea.

## Limitaciones y advertencias

- El repositorio contiene pesos para un runtime concreto (Swift 6 + Metal 4.0 NAX); no son utilizables directamente con vLLM, llama.cpp, Ollama ni TGI, y no hay formato safetensors ni GGUF.
- Dependencia de hardware: requiere Apple Silicon con Metal 4.0; no hay soporte documentado para CUDA ni CPU.
- El tamaño total del repositorio es de 22,9 GB porque agrupa ocho variantes; conviene descargar solo la carpeta necesaria con `hf download --include`.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingüe.
- No hay benchmarks de tarea publicados (MMLU, HumanEval, GSM8K), por lo que no se puede evaluar la calidad del modelo más allá de la métrica SQNR de cuantización y la paridad con PyTorch.
- Las etiquetas del repositorio apuntan a Qwen3 y Qwen3.5, pero la model card no confirma la arquitectura ni las condiciones de entrenamiento; hay que verificar la licencia y los términos de los modelos base antes de un uso comercial.
- Riesgo de alucinación: no evaluado en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la librería `decision2-metal` es un runtime propio sin adopción documentada.
- La fecha de creación y actualización indicada es 2026-12-28, posterior a la fecha habitual de consulta; conviene verificar la vigencia de los artefactos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/youtonghy/Decision-2-Metal
- Runtime y código fuente: https://github.com/youtonghy/Decision-2
- Colección de modelos base Decision 2.0: https://huggingface.co/collections/vllm-sr/decision-20
- Modelo base Kai-0.6B: https://huggingface.co/vllm-sr/Decision-2.0-Kai-0.6B
- Modelo base Eos-0.8B: https://huggingface.co/vllm-sr/Decision-2.0-Eos-0.8B
- Modelo base Sol-2B: https://huggingface.co/vllm-sr/Decision-2.0-Sol-2B
- Modelo base Nox-4B: https://huggingface.co/vllm-sr/Decision-2.0-Nox-4B
