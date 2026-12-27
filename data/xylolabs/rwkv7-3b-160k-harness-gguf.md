# Xylolabs/RWKV7-3B-160k-harness-GGUF

## Resumen
RWKV7-3B-160k-harness GGUF es una cuantización GGUF del modelo `rwkv-org/RWKV7-3B-160k-harness` (RWKV-7 2.9B Agentic), una red neuronal recurrente lineal del tipo RWKV-7 con 2.948.229.120 parámetros orientada a generación de texto, razonamiento, código y uso de herramientas en múltiples turnos. Está publicada por Xylolabs el 24 de diciembre de 2026 y va dirigida a ejecución en llama.cpp mediante `llama-server`, con plantilla Jinja que soporta niveles de esfuerzo de razonamiento (`reasoning_effort`: off, low, medium, high) y llamadas a funciones.

Su relevancia radica en dos factores técnicos medibles: por un lado, RWKV-7 mantiene una memoria de estado constante O(1) sin caché KV, lo que permite contexto largo (hasta 160k tokens en el modelo base, 65536 tokens en el ejemplo de desplegaba documentado) con coste de memoria estable; por otro, Xylolabs publica cuantizaciones con divergencia KL muy inferior a la receta estándar de llama.cpp (0,0131 de media para Q4_K_M frente a 1,2982 de la receta estándar, según el autor), lo que reduce la degradación respecto a los pesos BF16.

El modelo soporta inglés y chino, se distribuye bajo licencia Apache 2.0 y está etiquetado como compatible con endpoints. El repositorio ocupa 12,6 GB e incluye varios tamaños de cuantización (Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS) con calibración mediante matrices de importancia (imatrix).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7, red neuronal recurrente lineal (linear-RNN, `RWKV7ForCausalLM`), sin caché KV; 32 capas |
| Parametros totales | 2.948.229.120 (2,9B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | Modelo base: 160k tokens; el ejemplo documentado de llama-server usa `-c 65536`; la divergencia KL se mantiene estable hasta 64k tokens según el autor |
| Tipos de cuantizacion | Q8_0 (3,28 GB), Q6_K (2,78 GB), Q5_K_M (2,45 GB), Q4_K_M (2,10 GB), IQ4_XS (2,01 GB); calibración con imatrix |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado, para llama.cpp) |

Dimensiones adicionales del modelo base: `hidden_size=2560`, `num_heads=40`, `vocab_size=65536`, aproximadamente 5,5 GiB en BF16.

## Arquitectura y entrenamiento
El modelo es un RWKV-7, familia de redes recurrentes lineales que sustituyen la atención con caché KV creciente por un estado recurrente de tamaño fijo, lo que da un coste de memoria O(1) independiente de la longitud del contexto y permite inferencia de contexto largo con huella constante. La implementación se ajusta a la arquitectura `RWKV7ForCausalLM` de llama.cpp, con 32 capas, dimensión oculta 2560 y 40 cabezas. Se construye sobre el checkpoint `rwkv7-g1m-2.9b` y la versión harness añade plantilla de chat Jinja con etiquetas think y control de esfuerzo de razonamiento nativo.

No se detalla en la información disponible la composición exacta del corpus de entrenamiento, el número de tokens vistos ni si se aplicaron etapas de RLHF o DPO. El autor sí documenta una orientación clara hacia flujos agénticos de varios turnos: compatibilidad con harnesses tipo `dsh`, `pi` y API compatible con OpenAI, fusión automática de mensajes `user` consecutivos, soporte de `<tool_call>`/`<tool_response>` y preservación del razonamiento entre turnos. La cuantización se acompaña de una metodología propia de Xylolabs (repo `tensix-bfp-gptq`) y métricas en BENCHMARKS.md que comparan KL y acuerdo top-1 frente a BF16.

## Capacidades
- Generación de texto conversacional en inglés y chino con plantilla de chat Jinja (`<|im_end|>` como token de parada).
- Razonamiento controlable en cuatro niveles mediante `reasoning_effort`: `off`, `low`, `medium` (por defecto) y `high`, con soporte de etiquetas think.
- Generación de código y resolución de tareas de programación (HumanEval pass@1 de 64,02% en `medium`, 55,89% en `low`).
- Razonamiento matemático: aritmética, problemas escolares (GSM8K) y matemáticas de nivel competitivo (MATH-500).
- Function calling y tool calling: BFCL-13 estático y BFCL Agentic, además de flujos agénticos multi-turno.
- Soporte de agentes multi-paso con harnesses `pi` y `dsh`, incluyendo lectura de bugs, escritura de tests y edición de código.
- Compatibilidad con API compatible con OpenAI (chat completions) y con parámetros `chat_template_kwargs`.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso
- Asistente de desarrollo en terminal (coding agent): con `pi` el modelo alcanza un 91,41% de tasa de éxito `avg@32` en tareas de lectura de bugs, escritura de tests y edición; encaja en entornos locales porque cabe en 2-3 GB cuantizado y se sirve con `llama-server --jinja`.
- Automatización de revisión y corrección de errores en CI/CD: los niveles de esfuerzo de razonamiento permiten usar `low` para comprobaciones rápidas de diffs y `high` para diagnósticos complejos, con pasos de edición y verificación por herramientas.
- Servicio de atención al cliente bilingüe (en/zh): el modelo mantiene conversaciones multi-turno con contexto de hasta 160k tokens en el base y 64k en el despliegue documentado, con coste de memoria constante gracias a la ausencia de caché KV.
- Generación de tests unitarios: la tarea `t2_write_test` obtiene 90,6% en `pi` y 53,1-56,2% en `dsh`; útil como paso previo a un agente que valida con test runners reales.
- Asistente de matemáticas y cálculo simbólico-guiado: GSM8K 78,06% y MATH-500 63,20% en `medium`, suficiente para resolución guiada paso a paso en aplicaciones educativas o de apoyo a analistas.
- Procesamiento de documentos extensos y resúmenes con ventana larga: la memoria O(1) permite procesar transcripts o código de decenas de miles de tokens sin crecer en VRAM, algo inviable en modelos de igual tamaño con atención estándar.
- Despliegue en entornos con restricciones de memoria (portátiles, mini-PC, servidores de borde): la versión IQ4_XS (2,01 GB) permite ejecutar un modelo de razonamiento agéntico en gama de consumo baja.

## Benchmarks y rendimiento
Resultados publicados por el autor (muestreo `temperature=0.8, top_p=0.95`):

| Benchmark | low | medium |
|---|---:|---:|
| GSM8K (avg@3) | 76,27% ± 0,72% | 78,06% ± 1,07% |
| MATH-500 (avg@3) | 62,20% ± 1,31% | 63,20% ± 1,11% |
| HumanEval pass@1 | 55,89% ± 2,54% | 64,02% ± 0,61% |
| BFCL-13 estático | 70,92% ± 0,50% | 69,72% ± 0,80% |
| BFCL Agentic (memoria) | 20,43% | — |
| BFCL multi-turno | 6,75% | — |
| `pi` + `dsh` global (avg@32) | 84,77% (217/256) | 84,38% (216/256) |
| ├ `pi` | 91,41% | 91,41% |
| └ `dsh` | 78,12% | 77,34% |

Fidelidad de las cuantizaciones respecto a BF16 (medida en llama.cpp sobre H200, KL menor es mejor):

| Cuant | Tamaño | KL, respuestas propias | KL, WikiText-2 | KL, held-out | Top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 3,28 GB | 0,0007 | 0,0012 | 0,0012 | 98,2% |
| Q6_K | 2,78 GB | 0,0011 | 0,0019 | 0,0018 | 97,9% |
| Q5_K_M | 2,45 GB | 0,0027 | 0,0043 | 0,0041 | 97,0% |
| Q4_K_M | 2,10 GB | 0,0098 | 0,0153 | 0,0142 | 94,6% |
| IQ4_XS | 2,01 GB | 0,0107 | 0,0170 | 0,0161 | 94,3% |

El autor compara su Q4_K_M (KL medio 0,0131) con la receta estándar de llama.cpp (KL 1,2982) y afirma que la fidelidad se mantiene estable hasta 64k tokens. No se publican métricas de throughput ni latencia.

## Requisitos de hardware
- VRAM para inferencia: entre 2,1 GB y 3,3 GB para los pesos cuantizados (IQ4_XS 2,01 GB a Q8_0 3,28 GB), más el estado recurrente (O(1), independiente de la longitud del contexto) y el bibliotecario de llama.cpp.
- Cabe en GPUs de consumo: sí, en tarjetas con 4 GB o más (GTX 1650, RTX 3050, RTX 4090, etc.); en BF16 el modelo ocupa unos 5,5 GiB, por lo que cabría en GPUs de 8 GB o más.
- GPUs recomendadas: H200 para medición de precisión; para producción, cualquier GPU con ≥6 GB de VRAM es suficiente dado el tamaño reducido. No se aportan datos específicos sobre A100/H100.
- Opciones de despliegue: llama.cpp (requiere versión b13681 o posterior) con `llama-server` y soporte RWKV-7, bandera `--jinja`, `-ngl 99`, `-c 65536` y parámetros de muestreo recomendados (`--temp 0.8 --top-p 0.95`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No se han publicado comparativas directas con modelos de la misma categoría en la información disponible. Como referencias de contexto de la propia ficha:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| RWKV7-3B-160k-harness GGUF (Xylolabs) | 2,9B | 160k (64k documentado en despliegue) | Apache 2.0 | GGUF en HF; base en `rwkv-org` |
| `rwkv-org/RWKV7-3B-160k-harness` (base BF16) | 2,9B | 160k | Apache 2.0 | HF (`rwkv-org`) |
| `rwkv7-g1m-2.9b` (predecesor) | 2,9B | no disponible | no disponible | HF |

No se dispone de datos comparativos de rendimiento frente a alternativas de igual tamaño (por ejemplo, Llama 3.2 3B o Qwen2.5 3B) en la información proporcionada.

## Limitaciones y advertencias
- Rendimiento notablemente bajo en tareas agénticas de memoria multi-turno: BFCL Agentic (memoria) 20,43% y BFCL multi-turno 6,75%, lo que limita su uso para agentes que requieren mantener estado entre muchas interacciones.
- Harness `dsh` considerablemente peor que `pi` en tareas de escritura de tests (53-56% frente a 90,6%), lo que sugiere dependencia del arnés/plantilla usados.
- El modelo llega con frecuencia al límite de longitud de respuesta: el changelog menciona 79 respuestas que alcanzaron el límite tras la última actualización de Q6_K.
- Cobertura lingüística limitada a inglés y chino; no se confirma soporte para castellano.
- Riesgo de alucinación inherente a modelos de 2,9B, especialmente en razonamiento matemático (MATH-500 63,20%) y código complejo.
- Las cuantizaciones bajas (Q4_K_M, IQ4_XS) degradan la fidelidad un orden de magnitud respecto a Q8_0 (KL ~0,01 frente a 0,0007).
- Licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y de los términos del propio repositorio; conviene revisar el archivo LICENSE adjunto.
- Requiere llama.cpp b13681 o posterior; versiones antiguas pueden no soportar RWKV-7 GGUF o la plantilla Jinja con `reasoning_effort`.
- El changelog indica que los archivos Q5_K_M y Q6_K se reemplazaron el 25-12-2026; descargas anteriores están obsoletas.
- No se han publicado datos sobre sesgos, funcionalidad multimodal ni rendimiento en la tarea de contexto máximo (160k) en la versión cuantizada.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-GGUF
- Modelo base: https://huggingface.co/rwkv-org/RWKV7-3B-160k-harness
- GitHub de Xylolabs (referenciado para logo y metodología): https://github.com/XylolabsInc/tensix-bfp-gptq
- Release de llama.cpp b13681: https://github.com/ggml-org/llama.cpp/releases/tag/b13681
- Gráfica de KL media: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de acuerdo top-1: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-GGUF/resolve/main/accuracy-top1-dark.png
- Notas de benchmarks detalladas (BENCHMARKS.md en el repo): https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-GGUF/blob/main/BENCHMARKS.md
