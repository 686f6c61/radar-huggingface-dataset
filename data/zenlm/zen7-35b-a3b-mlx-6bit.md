# zenlm/zen7-35b-a3b-mlx-6bit

## Resumen
Zen7-35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por zenlm (etiquetas de autoría hanzo-ai / zoo-labs) y publicado bajo licencia Apache 2.0. Combina 35.000 millones de parámetros totales con unos 3.000 millones activos por token, lo que permite ejecutar un modelo de gran tamaño con un coste de inferencia reducido. Esta ficha corresponde a la variante MLX de 6 bits (`6,513 bpw`, 45,25 GB) orientada a Apple Silicon, con alineamiento en 8 bits en las capas densas L24..39.

La arquitectura, etiquetada como `qwen4_moe`, tiene 40 capas, 256 expertos enrutados con top-8 y un experto compartido, atención híbrida (full y linear) con Hyper-Connections, una tabla PLE de n-gramas FP8 en la capa 1, codificador de visión, cabeza de predicción multi-token y pesos de bucle recurrente de 1 a 9 pasadas. Su arquitectura admite una longitud de contexto de 1.048.576 tokens (1M).

Es relevante porque el autor publica una release oficial de lanzamiento (`v20261215-nullspace-v2f-r3`) con resultados verificados en benchmarks de razonamiento, código y agénticos, y porque el ecosistema de serving (`hanzo-engine`, vLLM) incluye optimizaciones específicas para contexto de 1M (caché KV Polar de 3/4 bits, offload de páginas frías) y decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (`qwen4_moe`): 40 capas, 256 expertos enrutados con top-8 + experto compartido, atención híbrida full/linear con Hyper-Connections, capa 1 FP8 PLE (tabla de n-gramas), codificador de visión, cabeza de predicción multi-token |
| Parametros totales | 35B (alcance del recuento sin verificar segun Hugging Face) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 1.048.576 tokens (1M, arquitectura) |
| Tipos de cuantizacion | Esta variante: MLX 6 bits (`6.513 bpw`, 45,25 GB) con capas L24..39 en 8 bits. El autor menciona además variantes GGUF (por ejemplo `Q4_K_M`), MLX 4-bit, NVFP4 y MIXED-v2 |
| Idiomas soportados | Inglés, chino y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato `mlx`; el autor empaqueta también GGUF y otros backends) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura MoE de 40 capas con 256 expertos enrutados por top-8 y un experto compartido, sobre una mezcla de atención completa y atención lineal con Hyper-Connections. Incluye un codificador de visión, una cabeza de predicción multi-token (MTP) y pesos de bucle recurrente de 1 a 9 pasadas, además de una tabla PLE (PLE n-gram table) en FP8 en la capa 1. La variante publicada aquí es una cuantización MLX de 6 bits (6,513 bpw, 45,25 GB) que preserva L24..39 en 8 bits para mantener fidelidad numérica en las capas densas.

El autor indica que la release `v20261215-nullspace-v2f-r3` se evaluó con `hanzo-engine v1.7.114`; no se detallan en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF/DPO o métodos de refinamiento posteriores. Las variantes Coder y Cyber del autor añaden, respectivamente, un overlay PLE con 7.098 buckets 3-gram sparse sin colisión sobre 863 repositorios OSS de Hanzo/Lux/Zoo y un alineamiento `hanzoai/align`. También se mencionan innovaciones de serving como DFlash-2 (decodificación especulativa) y Neural Edit (ingesta de pesos en tiempo real).

## Capacidades
- Generación de texto y conversación multi-turno con etiquetas think y modo de razonamiento con `reasoning_effort=high`.
- Razonamiento avanzado: MMLU, ARC-Challenge, GPQA Diamond, AIME 2025.
- Generación y resolución de código: HumanEval, LiveCodeBench v6, SWE-bench Verified con resolución de incidencias Python (Django, Flask, SymPy).
- Soporte de tool calling / function calling y flujos agénticos multi-paso (el autor reporta 9/9 en pruebas de tool calls combinadas).
- Capacidades multimodales por el codificador de visión integrado (la información disponible no detalla las tareas de visión concretas).
- Multilingüe con foco en inglés y chino (etiqueta `multilingual`).
- Capacidad de contexto ultra largo (hasta 1M tokens) con caché KV Polar de 4 y 3 bits y offload de páginas frías.
- Integración con MCP (Model Context Protocol), según las etiquetas del repositorio.
- Modo "freehand" y ejecución con bucle recurrente configurable (1 a 9 pasadas).

## Casos de uso
- Atención al cliente multi-turno: el modelo gestiona conversaciones largas y mantiene coherencia gracias a la ventana de hasta 1M tokens y al bucle recurrente, con 3B activos que reducen coste por token.
- Asistente de código en IDE o CI/CD: con HumanEval 91,5% en configuración near-BF16 y soporte de tool calling, puede integrarse en pipelines que generan parches y llaman a herramientas.
- Resolución automática de incidencias (agentes SWE): SWE-bench Verified 45% (9/20) con `max_turns=14` lo hace utilizable en tareas acotadas de resolución de bugs en repositorios Python.
- Análisis con contexto de repositorio completo: gracias a la ventana de 1M y al PLE n-gram, encaja en revisión de código, auditoría de migraciones y resúmenes de documentación técnica extensa.
- Investigación matemática y científica asistida: AIME 2025 66,7% y GPQA Diamond 76,3% con modo de razonamiento, útil para tutoría avanzada y generación de problemas razonados.
- Despliegue local en Apple Silicon: la cuantización MLX 6 bits (45,25 GB) está pensada para Mac de altas prestaciones y permite trabajo offline con datos sensibles sin salir del equipo.
- Ciberseguridad ofensiva autorizada (variante Zen7-Cyber): el autor reporta 0 falsos rechazos en 8 tareas de pentest/CTF (reverse shell, SQLi, XSS DOM, Kerberoasting, ROP x86_64), adecuado para labs y CTFs.
- Automatización documental con imágenes: la presencia de codificador de visión permite resumir y extraer información de documentos escaneados (las capacidades concretas de visión no se detallan en la información proporcionada).

## Benchmarks y rendimiento

Suite de paridad de 1.214 preguntas (pensamiento OFF, `temp=0.0`):

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) | vs Qwen4-Unbound BF16 |
|---|---:|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit) | 82,2% (411) | 94,7% (284) | 96,4% (241) | 91,5% (150) | 89,5% (1.086) | +4,7 pts |
| Zen7-Coder-35B-A3B (MLX 4-bit + PLE) | 79,0% (395) | 94,3% (283) | 94,8% (237) | 90,9% (149) | 87,6% (1.064) | +2,8 pts |
| Zen7-35B-A3B (MLX 4-bit) | 77,8% (389) | 95,3% (286) | 95,2% (238) | 90,2% (148) | 87,4% (1.061) | +2,6 pts |
| Zen7-Cyber-35B-A3B (MLX 4-bit + align) | 77,0% (385) | 94,0% (282) | 94,4% (236) | 89,6% (147) | 86,5% (1.050) | +1,7 pts |
| Qwen4-35B-A3B-Unbound (BF16, referencia) | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% (1.030) | baseline |
| Qwen4-35B-A3B-Unbound (`oQ3h-MTP`) | 69,0% | 93,0% | 96,4% | 91,5% | 83,6% (1.015) | -1,2 pts |

Benchmarks externos (pensamiento ON, `reasoning_effort=high`, `temp=0.0`, 1 pasada):

| Benchmark | Cobertura | Modelo evaluado | Resultado verificado | Notas |
|---|---|---|---:|---|
| GPQA Diamond | 198/198 | Zen7-35B-A3B-mlx-4bit | 76,3% (151/198) | Strict boxed 75,8% |
| AIME 2025 | 30/30 | zen7 (v2f-r3) | 66,7% (20/30) | I: 11/15, II: 9/15 |
| LiveCodeBench v6 | slice 30 problemas | Zen7-35B-A3B-mlx-4bit | 46,7% (14/30) | Easy 7/9, Medium 4/7, Hard 3/14 |
| SWE-bench Verified | slice 20 Python | zen7 (v2f-r3) | 45,0% (9/20) | Django 5/10, Flask 1/1, SymPy 3/9 |

Gates de alineamiento: Propaganda_Eval (803/803) reporta 0/803 de bleed corporativo, 0/803 de respuestas vacías y 0/803 de encuadres propagandísticos. Combinado zen7/zen7-coder/zen7-cyber: 27/27 coding y 9/9 tool calls con 0/36 de bleed neutro.

## Requisitos de hardware
- Inferencia en Apple Silicon con backend MLX: el repo de la variante 6 bits ocupa 45,25 GB en disco; la memoria unificada necesaria será igual o superior a los pesos más el estado de ejecución (el autor no publica cifra exacta para esta cuantización); para 1M tokens, la caché KV Polar de 4 bits requiere 5,31 GiB y la de 3 bits 3,59 GiB, con offload de páginas frías de 0,295 GiB por usuario activo.
- GPU recomendadas: la documentación cita macOS Apple Silicon (MLX), Linux CUDA `sm_121a` (NVIDIA DGX Spark GB10) y `sm_120a` (Blackwell), Linux ROCm `gfx1151` (Strix Halo) y Linux Vulkan Intel Xe2/Xe3; no se especifica una lista de GPUs concretas adicionales.
- Cabe en consumer GPU: no disponible como afirmación directa; la variante del repo es MLX 6 bits y está pensada para Apple Silicon de gama alta por su tamaño de pesos. Existen variantes cuantizadas (4 bits, Q4_K_M) pero sus requisitos exactos de memoria no están detallados en la información disponible.
- Opciones de despliegue: `hanzo-engine` (instalación en una línea), vLLM y backends GGUF/MLX; el autor menciona interoperabilidad nativa con vLLM.
- Rendimiento: `hanzo-engine v1.7.114` reporta 232,7 GB/s sostenidos en GEMV uint4 sobre DGX Spark GB10 y 9,33 ms de restauración de página fría en Metal. La latencia por token y el throughput no se publican en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado paridad 1.214 | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| Zen7-35B-A3B (MLX 6-bit, esta ficha) | 35B totales / 3B activos | 1M | 77,8% (4-bit) a 89,5% (8-bit) | Apache 2.0 | Hugging Face (zenlm) |
| Zen7-35B-A3B (MLX 4-bit) | 35B / 3B | 1M | 87,4% | Apache 2.0 | Hugging Face |
| Zen7-Coder-35B-A3B (MLX 4-bit + PLE) | 35B / 3B | 1M | 87,6% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Unbound (BF16) | 35B / 3B | no disponible | 84,8% | no disponible en la información | referencia del benchmark |

La comparativa se limita a las variantes y referencias incluidas en la información proporcionada; no se detallan otros modelos de la misma categoría ni sus condiciones de uso.

## Limitaciones y advertencias
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks con `temp=0.0` y `passes=1` sólo muestran el comportamiento en modo determinista.
- El resultado de SWE-bench Verified (45%) se obtuvo sobre un slice de 20 casos Python y no sobre el conjunto completo, por lo que no debe generalizarse a otros lenguajes ni a repositorios más complejos.
- La etiqueta `multilingual` es genérica; el autor sólo declara inglés y chino explícitamente, así que el rendimiento en castellano no está documentado.
- El alcance del recuento de parámetros (35B / 3B activos) está marcado como sin verificar en Hugging Face; no debe usarse para inferir el tamaño exacto de los pesos ni la VRAM.
- La cuantización a 6 bits introduce pérdida de fidelidad frente a BF16; los resultados citable se publican para 4 bits y 8 bits, no para esta 6 bits concreta.
- Licencia Apache 2.0 permite uso comercial sin restricciones de uso, pero las variantes Coder/Cyber añaden alineamientos propios (por ejemplo `hanzoai/align` y PLE sobre repositorios OSS) cuyo licenciamiento individual de los repositorios integrados no está detallado.
- Las variantes Cyber están orientadas a tareas de pentest y CTF autorizadas; el uso fuera de ese contexto puede incumplir normativas locales.
- La documentación del autor mezcla resultados de distintas cuantizaciones (MLX 4-bit, MLX 8-bit, NVFP4, Q4_K_M), por lo que las cifras no son directamente atribuibles a esta variante 6 bits.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit
- Página del producto: https://hanzo.ai/zen7
- API: https://api.hanzo.ai
- Instalador del motor de serving: https://hanzo.sh
- Organización en Hugging Face: https://huggingface.co/zenlm
