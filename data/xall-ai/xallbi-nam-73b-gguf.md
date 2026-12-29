# Xall-AI/XaLLbi-NaM-73B-GGUF

## Resumen
XaLLbi-NaM-73B-GGUF es un modelo de lenguaje de tipo Mixture of Architectures (MoA/MoE) desarrollado por Xall-AI y publicado en cuantizacion GGUF para llama.cpp y Motores compatibles. Erige como el modelo insignia de la casa, con 72.896.219.008 parametros totales, 384 expertos MoE enrutados por bloque a lo largo de 41 bloques (incluido el bloque final de Multi-Token Prediction, `blk.40`), y un contexto nativo de 1.048.576 tokens (1M). La model card referencia tambien el nombre Thread 1-73B-GGUF de Aperfold, lo que sugiere un linaje o co-desarrollo entre ambos proyectos.

El modelo esta orientado a programacion de sistemas (Rust, Go, Python, C/C++, TypeScript), ciberseguridad autorizada y auditoria defensiva (OWASP WSTG, MITRE ATT&CK, CWE/CVE), y recuperacion de informacion en contextos muy largos. Su pipeline es `text-generation` y su biblioteca nativa es GGUF, con soporte explicitamente listado para llama.cpp, imatrix y endpoints compatibles.

Es relevante ahora porque propone un modelo de aproximadamente 73B parametros ejecutable en GPUs de consumo mediante enrutamiento MoE y un motor de ejecucion optimizado (`llama-server` empaquetado), ademas de reclamar un rendimiento alto en HumanEval (98,17% Base, 92,68% HumanEval+ 80x Strict) y recuperacion del 100% en una prueba de 1M contexto (Datos declarados por el autor, no verificados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Architectures (MoA) con Mixture of Experts (MoE); 41 bloques con 384 expertos enrutados por bloque e incluye Multi-Token Prediction nativo en `blk.40` |
| Parametros totales | 72.896.219.008 (~72,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) nativo |
| Tipos de cuantizacion | GGUF (cuantizacion especifica no detallada; la guia de ejecucion menciona KV cache `q4_0` para clave y valor) |
| Idiomas soportados | en, ru, de, es, fr, zh, ja, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`thread-1-73b.gguf`), con imatrix; tamano de repo 73,8 GB |

## Arquitectura y entrenamiento
La arquitectura se describe como Mixture of Architectures (MoA) que combina componentes MoE. Posee 384 expertos enrutados por bloque distribuidos en 41 bloques y un bloque final (`blk.40`) dedicado a Multi-Token Prediction nativo, tecnica que el autor aprovecha para decodificacion especulativa (se observa en la guia de ejecucion `--spec-type draft-mtp`). La model card tambien menciona una "DeltaNet" en la metrica de recall de contexto largo, lo que apunta a componentes de attention con estado o hibridos, aunque la documentacion disponible no desglosa la mezcla exacta de sub-sistemas (la model card habla de "seven components of the MoA architecture" cuyo detalle no esta disponible en su totalidad).

No se dispone en la informacion proporcionada de datos concretos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se emplearon tecnicas de RLHF, DPO o similar. El autor menciona el dataset `Aperfold/MoA-Reasoning-Bench` (7 ejes adversariales) como referencia para la evaluacion de contexto largo. En la ejecucion se recomienda `--load-mode mmap`, cache MoE configurable (`--moe-cache-mib 4096`), y un stride de profundidad configurable (`THREAD_STRIDE`, por defecto 2, con opcion 0 para recorrer las 40 capas completas).

## Capacidades
- Generacion de texto conversacional en ocho idiomas (ingles, ruso, aleman, espanol, frances, chino, japones y coreano).
- Sintesis de codigo: la model card reivindica un rendimiento alto en tareas de programacion (Rust, Go, Python, C/C++, TypeScript).
- Ciberseguridad autorizada y auditoria defensiva, referenciando OWASP WSTG, MITRE ATT&CK y CWE/CVE.
- Manejo de contexto muy largo nativo de 1M tokens, con recuperacion tipo "needle in a haystack" (declarada al 100% en el benchmark del autor).
- Modo razonamiento: la guia de ejecucion incluye `--reasoning-format auto`, lo que indica soporte de modo de razonamiento (etiquetas think).
- Decodificacion especulativa via Multi-Token Prediction (`--spec-type draft-mtp`).
- Compatibilidad con endpoints tipo servidor `llama-server` y flujo de inferencia local en llama.cpp.
- Soporte de plantilla de chat (chat template) con formato propio; la model card indica actualizaciones de nombre/descripcion de plantilla.
- No se documenta de forma explicita tool calling / function calling ni agentes multi-paso en la informacion disponible; no afirmar su soporte.

## Casos de uso
- Auditoria de seguridad defensiva: el modelo esta orientado a mapear hallazgos frente a OWASP WSTG, MITRE ATT&CK y CWE/CVE, por lo que puede usarse para clasificar vulnerabilidades y sugerir controles en revisiones de codigo y analisis de dependencias.
- Programacion de sistemas en local: con 72,9B parametros y enrutamiento MoE, puede emplearse como asistente de codigo Rust/Go/C/C++/Python/TypeScript en portatiles con GPU de 8 GB y 32 GB de RAM, segun las cifras del autor.
- Analisis de repositorios completos: el contexto nativo de 1.048.576 tokens permite cargar repositorios enteros, ficheros de lock, logs extensos o documentacion de varios miles de linea para tareas de resumen y QA sin trocear.
- Investigacion y depuracion en contextos largos: recuperacion de detalles concretos en documentos extensos (contratos, transcripciones, expedientes) con recuperacion tipo needle-in-a-haystack, util en compliance y verificacion documental.
- Asistente conversacional multilingue: soporte de ocho idiomas (incluyendo espanol y frances) en un unico binario GGUF desplegable con llama-server, adecuado para atencion al cliente interno o herramientas de soporte.
- Generacion de pruebas y refactorizacion: con foco en lenguajes de sistemas y rendimiento en HumanEval, adecuado para sugerir tests (unitarios y fuzz basicos) y llevar a cabo refactorizaciones controladas en pipelines locales de CI.
- Evaluacion de agentes de seguridad (red team autorizado): puede servir como generador de hipotesis y planes de auditoria sobre `MITRE ATT&CK` referenciando TTPs, siempre en un entorno autorizado.

## Benchmarks y rendimiento
Resultados declarados por el autor (model-index y model card; no verificados por terceros):

| Suite | Tareas | Pass@1 |
|---|---:|---:|
| HumanEval (EvalPlus HumanEval, 164/164) | 161 / 164 | 98,17% |
| HumanEval+ (80x Strict) | 152 / 164 | 92,68% |
| Recuperacion en contexto largo nativo 1M (Aperfold MoA 7-Axis Adversarial Benchmark, metrica "DeltaNet Long-Context Recall") | no disponible | 100,0% |

Notas: la model card indica que ambas suites de HumanEval usan las mismas 164 tareas y que HumanEval+ anade pruebas adicionales por solucion. Todas las metricas figuran con `verified: false` en el model-index, por lo que deben tomarse como resultados reclamados por el autor.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; el tamaño del repo GGUF es 73,8 GB, luego el modelo completo no entra en GPU de consumo sin offload a RAM o cuantizacion adicional.
- Configuracion reportada por el autor: portatil con RTX 3070 Ti Laptop (8 GB VRAM) y 32 GB DDR5, sin swap, con 75,49 tok/s a contexto 1M (69,40 tok/s con todas las 40 capas activas, stride=0) usando `llama-server` empaquetado. Esto implica offload parcial de las capas de expertos MoE a CPU (`-ot 'blk\.[0-3]?[0-9]\.ffn_.*_exps\..*=CPU'`).
- GPUs recomendadas: no se publica lista oficial; por tamano (~73B) se requiere GPU profesional con al menos ~80 GB (A100 80GB, H100) para ejecucion totalmente en GPU, o combinacion de GPU de consumo con RAM del sistema para offload.
- Cabe en GPU de consumo: con offload mixto, si (configuracion 8 GB VRAM + 32 GB RAM reportada por el autor) aunque a costa de throughput.
- Opciones de despliegue: llama.cpp (recomendado), `llama-server` (build empaquetado en el repo), backend compatible con endpoints, `run-thread.sh` y runtime portatil `tavi-engine-linux-x64-cuda12.tar.gz`. vLLM, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia / throughput: 75,49 tok/s a 1M contexto en RTX 3070 Ti Laptop + 32 GB DDR5; sin mediciones adicionales disponibles.

## Comparativa con modelos similares
No se han proporcionado listados comparativos ni resultados frente a otros modelos en la informacion disponible; por tanto, la comparativa se limita a datos del propio modelo.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| XaLLbi-NaM-73B-GGUF (Xall-AI / Thread 1 de Aperfold) | 72,9B totales (MoE) | 1.048.576 | Apache 2.0 | GGUF en Hugging Face |
| Modelos MoE de ~70B de la misma categoria (referencia externa) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Los resultados de HumanEval, HumanEval+ y contexto 1M estan marcados como `verified: false` en el model-index; son datos declarados por el autor y no verificados externamente.
- No se documenta el numero de parametros activos, la composicion del dataset ni el proceso de post-entrenamiento (RLHF/DPO); sin ese dato, la interpretacion de rendimiento y sesgos es limitada.
- Modelo de ~73B en 8 bits o mayor: ejecucion en GPU de consumo exige offload a RAM y cuantizacion adicional; en produccion, el throughput dependera mucho de la memoria y del stride de profundidad configurado (`THREAD_STRIDE`).
- No se documenta de forma explicita el soporte de tool calling / function calling ni de agentes multi-paso; conviene verificar en produccion antes de integrarlo en pipelines que dependan de estas capacidades.
- Riesgo de alucinacion: como todo LLM generativo de esta escala, puede presentar errores factuales o de codigo; en ciberseguridad debe validarse cualquier salida sobre CVE/CWE antes de aplicar recomendaciones.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial siempre que se respeten las condiciones (aviso de copyright, licencia, cambios documentados); no se indican restricciones adicionales de uso.
- La model card indica que la ultima actualizacion solo cambia nombre, descripcion y chat template, manteniendo los tensores identicos byte a byte; para reproducibilidad, verificar el hash SHA-256 incluido en el repositorio.
- La documentacion mezcla los nombres Xall-AI/XaLLbi-NaM-73B-GGUF y Aperfold/Thread-1-73B-GGUF; confirmar la procedencia antes de citarlo en productos.

## Enlaces
- Hugging Face: https://huggingface.co/Xall-AI/XaLLbi-NaM-73B-GGUF
- Model card relacionada (Aperfold/Thread-1-73B-GGUF): https://huggingface.co/Aperfold/Thread-1-73B-GGUF
- Dataset de benchmark: https://huggingface.co/datasets/Aperfold/MoA-Reasoning-Bench
- Space / Arena: https://huggingface.co/spaces/Aperfold/Thread-1-Arena
- Ecosistema Tavi: https://aperfold.vercel.app/#ecosystem
- Configuracion local: https://aperfold.vercel.app/#models
- Script de arranque: https://aperfold.vercel.app/downloads/run-thread.sh
- Runtime portatil: https://huggingface.co/Aperfold/Thread-1-73B-GGUF/resolve/main/tavi-engine-linux-x64-cuda12.tar.gz
