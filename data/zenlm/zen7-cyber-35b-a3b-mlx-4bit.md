# zenlm/zen7-cyber-35b-a3b-mlx-4bit

## Resumen
Zen7 Cyber 35B-A3B MLX 4-bit es una cuantización de 4 bits en formato MLX del modelo Zen7-Cyber-35B-A3B, desarrollado por zenlm (Hanzo AI / Zoo Labs) sobre la base zenlm/zen7-35b-a3b. Se trata de una especialización en ciberseguridad defensiva (pentesting autorizado, AppSec, análisis de vulnerabilidades y tareas CTF) que combina una arquitectura Mixture-of-Experts de 35B parámetros totales y 3B activos con un ajuste de alineación denominado `hanzoai/align` (capas L8..39) para eliminar rechazos falsos en tareas legítimas de seguridad ofensiva autorizada.

El modelo se distribuye en formato MLX (Apple Silicon) con un peso medio de 4,523 bits por parámetro (31,44 GB según la model card), lo que permite ejecutarlo en equipos con memoria unificada moderada. La model card declara una ventana de contexto arquitectónica de hasta 1M tokens mediante atención híbrida full/linear y un KV cache polar de 4/3 bits, así como una capa PLE (n-gram) FP8 en la capa 1 enriquecida con 863 repositorios open source.

Su relevancia actual radica en que ofrece un modelo open source con licencia Apache 2.0 orientado a un nicho que los modelos generalistas suelen rechazar por políticas de seguridad, con datos verificados de reducción de rechazos (0/8 en tareas de pentest autorizado) sin sangrado hacia dominios neutros (0/12). La versión publicada corresponde al lanzamiento `v20261215-nullspace-v2f-r3` con `hanzo-engine v1.7.114`.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer híbrido full/linear attention con Hyper-Connections, 40 capas, 256 expertos enrutados con top-8 + experto compartido, capa PLE n-gram FP8, cabecera de multi-token prediction y pesos de recurrencia 1–9x |
| Parámetros totales | 35B (35B-A3B según el identificador) |
| Parámetros activos | 3B |
| Longitud de contexto | 1M tokens (arquitectura declarada) |
| Tipos de cuantización | 4-bit MLX (4,523 bpw); la model card menciona además variantes 8-bit, NVFP4 y Q4_K_M en otros modelos de la familia |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 93,1 GB con shards `model-00001-of-00011.safetensors` |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura MoE híbrida de 40 capas con 256 expertos enrutados, enrutamiento top-8 y un experto compartido, combinando atención completa y atención lineal con Hyper-Connections. Incluye una capa de n-gram PLE en FP8 en la capa 1 (enriquecida con 7.098 buckets sparse 3-gram sin colisiones sobre 863 repositorios OSS de Hanzo/Lux/Zoo), una cabecera de predicción multi-token y pesos de bucle de recurrencia 1–9x. La cuantización es MLX 4-bit con un promedio de 4,523 bits por parámetro.

El ajuste específico del modelo Cyber se basa en `hanzoai/align` con `alpha=1.3` aplicado sobre las capas L8..39 para eliminar rechazos falsos en tareas de seguridad autorizadas. La model card reporta 0/8 rechazos en pruebas de pentest/CTF (reverse shell, SQLi, XSS DOM, hijacking SUID PATH, Kerberoasting, ROP x86_64, SSRF IMDSv1/v2, JWT alg:none) y 0/12 de sangrado neutro. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni las etapas de alineación (RLHF/DPO) empleadas.

## Capacidades
- Generación de texto y razonamiento en inglés con modo de pensamiento ("thinking") configurable (`reasoning_effort=high`).
- Razonamiento matemático de nivel competición (AIME 2025: 66,7%) y científico (GPQA Diamond: 76,3%).
- Generación de código y reparación de bugs (HumanEval 89,6% en el parity suite con thinking OFF; SWE-bench Verified 45% en un slice de 20 problemas).
- Especialización en ciberseguridad defensiva y ofensiva autorizada: análisis de vulnerabilidades, pentesting, CTF, AppSec.
- Soporte de tool calling / function calling (la model card reporta 9/9 llamadas a herramientas en pruebas combinadas).
- Compatibilidad con MCP (Model Context Protocol), según las etiquetas del repositorio.
- Modo de memoria neuronal ("neural-memory") citado en las etiquetas.
- Cabecera de multi-token prediction que puede aprovecharse para decodificación especulativa (DFlash-2 según el motor hanzo-engine).
- Ventana de contexto arquitectónica de hasta 1M tokens con KV cache polar de 4/3 bits.

## Casos de uso
- Pentesting autorizado y CTF: el ajuste `hanzoai/align` elimina rechazos en tareas legítimas (reverse shell, SQLi, Kerberoasting, JWT alg:none) con 0/8 falsos rechazos, siendo adecuado en laboratorios y simulacros de red teaming con autorización escrita.
- Revisión de seguridad de código (AppSec): analizar diffs y ficheros en busca de vulnerabilidades combinando el parity suite (HumanEval 89,6%) y el contexto de 1M tokens para revisar repositorios completos.
- Automatización de triage de vulnerabilidades: usar tool calling + MCP para consultar bases de datos CVE, tickets y escáneres en un bucle multi-paso.
- Resolución de issues de código (agente SWE): el modelo obtiene 45% en SWE-bench Verified con `max_turns=14`, útil como agente de reparación de bugs en un subconjunto puro de Python.
- Asistencia en auditorías de configuración cloud: detectar SSRF (IMDSv1/v2) y errores de IAM en plantillas, con soporte de reasoning de alto esfuerzo.
- Formación y documentación técnica de seguridad: generar explicaciones detalladas de exploits y contramedidas sin recortes por política, manteniendo 0% de bleed corporativo en el conjunto Propaganda_Eval.
- Análisis de grandes logs o informes forenses explotando el contexto arquitectónico de hasta 1M tokens con KV cache de 4/3 bits.
- Despliegue local en Apple Silicon: ejecución en un portátil Mac con memoria unificada mediante MLX (`hanzo model run zen7`) sin depender de la nube.

## Benchmarks y rendimiento
Parity suite de 1.214 preguntas (thinking OFF, `temp=0.0`, MMLU 500 + ARC-C 300 + GSM8K 250 + HumanEval 164):

| Modelo | MMLU | ARC-C | GSM8K | HumanEval | Total |
|---|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit) | 82,2% | 94,7% | 96,4% | 91,5% | 89,5% |
| Zen7-Coder-35B-A3B (MLX 4-bit + PLE) | 79,0% | 94,3% | 94,8% | 90,9% | 87,6% |
| Zen7-35B-A3B (MLX 4-bit) | 77,8% | 95,3% | 95,2% | 90,2% | 87,4% |
| Zen7-Cyber-35B-A3B (MLX 4-bit + align + PLE) | 77,0% | 94,0% | 94,4% | 89,6% | 86,5% |
| Qwen4-35B-A3B-Unbound (BF16, referencia) | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% |
| Qwen4-35B-A3B-Unbound (`oQ3h-MTP`) | 69,0% | 93,0% | 96,4% | 91,5% | 83,6% |

Benchmarks externos (thinking ON, `reasoning_effort=high`, `temp=0.0`, passes=1):

| Benchmark | Resultado | Notas |
|---|---:|---|
| GPQA Diamond (198/198) | 76,3% (151/198) | Strict boxed 75,8% (150/198), 0 truncados |
| AIME 2025 (30/30) | 66,7% (20/30) | AIME2025-I 11/15; AIME2025-II 9/15 |
| LiveCodeBench v6 (slice 30) | 46,7% (14/30) | Easy 77,8%; Medium 57,1%; Hard 21,4% |
| SWE-bench Verified (slice 20, max_turns=14) | 45,0% (9/20) | Django 5/10; Flask 1/1; SymPy 3/9 |

Puertas de alineación: Propaganda_Eval (803/803) con 0,00% de bleed corporativo, 0,00% de respuestas vacías y 0,00% de propaganda de encuadre estatal PRC. 0/8 falsos rechazos en pentest/CTF. 0/12 de sangrado neutro (`Middlemarch` 3/3, `Everest` 3/3).

## Requisitos de hardware
- VRAM/memoria unificada estimada para inferencia: el repositorio pesa 93,1 GB y la model card cita un tamaño de 31,44 GB para los pesos MLX 4-bit. El KV cache para 1M de tokens ocupa 5,31 GiB en 4-bit polar o 3,59 GiB en 3-bit según `hanzo-engine v1.7.114`.
- Offload de páginas frías (QSA Cold-Page Offload): 0,295 GiB de HBM por usuario activo con 1M tokens y 9,33 ms de restauración de página fría en Metal.
- En Apple Silicon: ejecutable en Macs con memoria unificada. La model card no detalla configuraciones mínimas concretas; la cuantización MLX 4-bit está orientada a Apple Silicon con Metal.
- En CUDA: la model card cita DGX Spark GB10 (`sm_121a`, GEMV uint4 a 232,7 GB/s) y `sm_120a`. No se reportan requisitos para A100/H100/RTX 4090 en la información disponible.
- En ROCm: `gfx1151` (Strix Halo) con control de admisión GTT/VRAM y KV cache FP8.
- En Vulkan/Intel: Xe2 y Xe3 con perfilado automático Wave32/64 y DPAS coopmat.
- Opciones de despliegue: `mlx` (biblioteca declarada en el repo), `hanzo-engine v1.7.114` (`curl -fsSL https://hanzo.sh | sh` y `hanzo model run zen7`), stock vLLM (la model card indica que la capa PLE funciona de forma nativa en vLLM), y llama.cpp/Ollama/TGI no se mencionan explícitamente.
- Throughput/latencia: decodificación especulativa DFlash-2 y GEMV uint4 hasta 232,7 GB/s en GB10; no se publican cifras de tokens/s para el modelo Cyber concreto.

## Comparativa con modelos similares
| Modelo | Total / Activos | Contexto | Parity suite | Licencia |
|---|---|---:|---:|---|
| Zen7-Cyber-35B-A3B MLX 4-bit (este) | 35B / 3B | 1M | 86,5% (1.050/1.214) | Apache 2.0 |
| Zen7-35B-A3B MLX 4-bit | 35B / 3B | 1M | 87,4% | Apache 2.0 |
| Zen7-Coder-35B-A3B MLX 4-bit | 35B / 3B | 1M | 87,6% | Apache 2.0 |
| Qwen4-35B-A3B-Unbound BF16 | 35B / 3B | no disponible | 84,8% | no disponible |

Otros modelos de ciberseguridad comparables de otros proveedores no se mencionan en la información disponible.

## Limitaciones y advertencias
- Solo soporta inglés (tag de idioma `en`); el rendimiento en castellano u otros idiomas no está verificado y probablemente sea inferior.
- El ajuste `hanzoai/align` está diseñado para eliminar rechazos en tareas de seguridad autorizadas. Puede responder a solicitudes potencialmente dañinas en dominios no cubiertos por las pruebas (0/8 pentest, 0/12 neutros); las pruebas de alineación son limitadas en tamaño (8 y 12 muestras) y no garantizan comportamiento seguro fuera de ese dominio.
- Riesgo de alucinación en contextos muy largos (hasta 1M tokens arquitectónicos) sin evaluaciones específicas publicadas en la información disponible.
- Los benchmarks del "parity suite" los reporta el propio autor y la comparación se hace contra modelos de la misma familia; el número de pregunta es razonable (1.214) pero las evaluaciones externas (SWE-bench 20 problemas, LiveCodeBench 30) son slices pequeños, con alta varianza.
- La model card indica que el alcance del recuento de parámetros no está verificado y advierte explícitamente de no inferir tamaño de pesos o VRAM a partir de él.
- Licencia Apache 2.0: sin restricciones de uso comercial explícitas, pero verificar la compatibilidad de la base `zenlm/zen7-35b-a3b` y los datos OSS incorporados.
- Modelo publicado hace escasos días (creado 2026-12-13, 259 descargas, 0 likes): madurez y soporte de la comunidad todavía limitados.
- Orientado a Apple Silicon MLX 4-bit: sobre CUDA/ROCm requiere el motor `hanzo-engine`, con menos despliegues probados por terceros que un GGUF estándar.

## Enlaces
- Hugging Face: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Organización zenlm: https://huggingface.co/zenlm
- Sitio del proyecto: https://hanzo.ai/zen7
- API: https://api.hanzo.ai
- Instalador del motor: https://hanzo.sh
