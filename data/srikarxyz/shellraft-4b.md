# srikarxyz/ShellRAFT-4B

## Resumen

ShellRAFT-4B es un adaptador LoRA publicado por el usuario `srikarxyz` sobre el modelo base `Qwen/Qwen3.5-4B`, orientado a la traducción de lenguaje natural a comandos Bash (NL2Bash) en entornos Linux. No es un modelo independiente, sino un sistema compuesto ("compound AI") que combina recuperación aumentada sobre páginas `man`, abstracción de literales mediante placeholders y un verificador estático de comandos, todo ejecutado de forma local.

El sistema está diseñado para funcionar sin llamadas a API en la nube, con un consumo declarado de aproximadamente 8,05 GB de VRAM y una latencia de unos 470 ms por comando en `bfloat16` nativo con `enable_thinking=False`. La propuesta técnica se apoya en cuatro componentes: chunking de `man` anclado en sinopsis a nivel de flag (7.021 chunks atómicos), enmascarado determinista de literales, adaptación RAFT con LoRA (`r=16`, `alpha=32`) y un bucle de verificación estática sin ejecución de comandos.

Su relevancia radica en que aborda un problema práctico —generar comandos de shell correctos y seguros sin ejecutarlos— con un modelo de 4B parámetros que cabe en GPUs de consumo, y publica una ablación detallada sobre el conjunto de validación/test de NL2Bash. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-4B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base de 4B; el adaptador LoRA representa 0,3 GB en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor indica ejecución en `bfloat16` nativo) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); librería `peft` |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `Qwen/Qwen3.5-4B` con LoRA de rango 16 y alpha 32. El entrenamiento sigue el esquema RAFT (Retrieval-Augmented Fine-Tuning) a nivel de flag: 24.002 ejemplos que mezclan un 80% de "oracle" más distractores recuperados de alta dificultad (mezclados uniformemente) y un 20% compuesto solo por distractores, con el objetivo de enseñar al modelo cuándo aplicar flags recuperados y cuándo ignorarlos. No se especifica el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

La innovación técnica del sistema no reside solo en el adaptador, sino en el pipeline que lo rodea. Primero, las páginas `man` de las 200 utilidades principales más subcomandos se descomponen en 7.021 chunks atómicos de un flag (media de 115,9 tokens, máximo 200), cada uno prefijado con `Command | Purpose | Synopsis`; la recuperación híbrida FAISS + BM25 sobre estos chunks alcanza un 23,87% de Flag Definition Recall@5 frente al 12,25% de ventanas deslizantes de 256 tokens con el mismo presupuesto de prompt (~575 tokens). Segundo, antes de la recuperación y la generación se enmascaran literales concretos (`<PATH_i>`, `<IP_i>`, `<STR_i>`, `<DIGITS_i>`) que se restauran tras el decodificado, con 0 fallos de ida y vuelta en 30.000 ejemplos y un 0,77% de errores de literal (23/2.998). Tercero, un verificador estático en CPU valida los comandos en ~1 ms mediante `bash -n`, un registro de 10.368 flags y comprobaciones de integridad de placeholders, con un reintento determinista de autocorrección.

## Capacidades

- Generación de comandos Bash a partir de descripciones en lenguaje natural (NL2Bash).
- Recuperación híbrida FAISS + BM25 sobre documentación `man` fragmentada a nivel de flag.
- Enmascarado y restauración determinista de literales (rutas, IPs, cadenas, dígitos).
- Verificación estática de sintaxis e integridad sin ejecutar el comando (`bash -n` y registro de flags).
- Reintento de autocorrección determinista ante comandos inválidos.
- Regeneración local del índice a partir de las páginas `man` de la máquina del usuario, con respaldo de los chunks incluidos.
- Modo interactivo con salida de depuración (`/debug`) y comparación lado a lado entre variantes LoRA cruda, LoRA con enmascarado y RAFT con verificador.
- No se declaran capacidades de visión, audio, tool calling, agentes ni razonamiento multi-paso fuera del bucle de verificación del pipeline.

## Casos de uso

- Asistente de terminal local: el modelo traduce peticiones como "lista los archivos modificados en las últimas 24 horas" a comandos `find` o `rsync` correctos, trabajando con ~575 tokens de contexto recuperado y sin salida a internet, lo que lo hace apto para estaciones de trabajo con datos sensibles.
- Administración de sistemas en entornos aislados: al no depender de APIs externas y ejecutarse en ~8 GB de VRAM, puede desplegarse en servidores on-premise con acceso restringido a documentación de comandos.
- Generación de scripts de mantenimiento y automatización: el pipeline recupera la definición exacta de cada flag desde las páginas `man`, reduciendo el riesgo de usar opciones inexistentes en la versión instalada gracias a la regeneración local de chunks.
- Validación previa en pipelines de CI/CD: el verificador estático (`bash -n`, registro de flags) permite rechazar comandos mal formados antes de ejecutarlos, con un 99,63% de validez sintáctica en el conjunto de test.
- Educación y documentación técnica: el modo `/debug` muestra las asignaciones de placeholders, el estado del verificador y la latencia por etapa (`mask`, `rag`, `gen`, `verify`), útil para explicar cómo se construye un comando.
- Investigación en NL2Bash: el repositorio y la ablación publicada permiten reproducir comparativas entre LoRA estándar, enmascarado y RAFT, así como evaluar métodos de chunking de documentación.
- Asistencia en shells de sistemas con utilidades poco comunes: el usuario puede añadir herramientas instaladas (por ejemplo `ss`, `apt`, `dnf`, `pacman`, `kubectl`) y regenerar los índices localmente.

## Benchmarks y rendimiento

Retrieval (NL2Bash, split de validación held-out, `N = 950` consultas con flags):

| Método | Utility R@5 | Flag Def R@1 | Flag Def R@3 | Flag Def R@5 | MRR@10 | Contexto medio @5 |
|---|---|---|---|---|---|---|
| Fixed-256 (FAISS denso) | 47,58% | 4,71% | 11,09% | 14,68% | 12,95% | 1.259,6 |
| Flag-Chunked (FAISS denso) | 49,38% | 9,44% | 17,16% | 21,11% | 20,34% | 571,8 |
| Fixed-256 (híbrido FAISS + BM25) | 55,71% | 7,27% | 15,31% | 18,71% | 17,77% | 1.266,0 |
| Flag-Chunked (híbrido FAISS + BM25) | 60,89% | 12,86% | 21,12% | 23,87% | 25,81% | 576,4 |

Ablación extremo a extremo (split de test held-out, `N = 2.998`):

| ID | Configuración | Util F1 | Flag F1 | Lit Pres. | `bash -n` | Val. estática | chrF | Tok Sim | EM |
|---|---|---|---|---|---|---|---|---|---|
| M1 | Qwen 3.5 4B base, zero-shot | 56,17% | 41,73% | 93,27% | 98,20% | 95,80% | 49,69 | 41,01 | 6,04% |
| M2 | Base + prompt de rol SysAdmin | 57,87% | 43,30% | 94,47% | 98,03% | 95,80% | 50,79 | 42,72 | 6,74% |
| M3 | Base + rol + RAG Fixed-256 | 53,44% | 39,94% | 88,81% | 97,57% | 92,93% | 47,68 | 40,79 | 7,87% |
| M4 | Base + rol + RAG Flag-Chunked | 52,54% | 38,90% | 91,66% | 98,70% | 94,73% | 46,40 | 39,97 | 6,20% |
| M5 | LoRA estándar (cruda) + Flag-RAG | 71,83% | 60,42% | 98,46% | 99,37% | 95,33% | 63,11 | 58,35 | 13,61% |
| M6 | LoRA estándar (enmascarada) + Flag-RAG | 68,13% | 57,12% | 98,00% | 99,50% | 95,10% | 60,83 | 55,48 | 11,21% |
| M7 | RAFT-LoRA (enmascarada) + Flag-RAG | 77,26% | 60,34% | 96,96% | 99,53% | 95,96% | 65,79 | 62,42 | 16,44% |
| M8 | Sistema completo (+ verificador estático) | 77,26% | 60,34% | 96,90% | 99,63% | 96,96% | 65,73 | 62,43 | 16,44% |

En el subconjunto held-out de NL2Bash `N = 1.122`, M8 obtiene 79,93% de Utility F1, 60,95% de Flag F1, 99,47% de `bash -n` y 97,15% de validez estática. No se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: ~8,05 GB para inferencia en `bfloat16` nativo según el autor; ~8,2 GB al cargar simultáneamente el modelo base para comparación entre variantes.
- GPU recomendadas: no se especifican modelos concretos; el autor menciona soporte CUDA y ROCm, y cita como referencia una AMD Radeon RX 7900 XT con `HIP_VISIBLE_DEVICES=0`.
- GPU de consumo: con ~8 GB de VRAM cabe en tarjetas de gama alta con 8 GB o más (clase RTX 4060 Ti 16 GB, RTX 4070/4080/4090, RX 7900 XT); no cabe en GPUs con 6 GB o menos sin cuantización.
- Despliegue: inferencia vía librería `peft` sobre el modelo base Qwen3.5-4B; el autor proporciona `src/inference.py` (modo interactivo y comparativo) y `src/man_parser.py --rebuild-local` para reconstruir chunks e índice FAISS. No se documentan recetas para vLLM, llama.cpp, Ollama o TGI; los pesos GGUF no se ofrecen.
- Latencia y throughput: ~470 ms por comando declarados; el verificador estático añade ~1 ms en CPU. El throughput agregado no está disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de terceros en la documentación disponible; la ablación incluida compara únicamente configuraciones del propio sistema (M1 a M8) y métodos de chunking/recuperación.

| Modelo / configuración | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShellRAFT-4B (M8) | Base 4B + LoRA r=16 | No disponible | Util F1 77,26% (test), `bash -n` 99,63% | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B base | 4B | No disponible | Util F1 56,17% en la misma tarea | No disponible | Hugging Face |
| Alternativas NL2Bash de terceros | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El entrenamiento y los benchmarks se limitan exclusivamente al inglés; no hay evaluación multilingüe.
- Los resultados de la ablación se reportan sobre NL2Bash, lo que puede no generalizar a comandos fuera de la distribución de páginas `man` cubiertas (200 utilidades principales y subcomandos).
- El sistema no ejecuta los comandos durante la validación: que un comando sea sintácticamente válido (`bash -n`) no garantiza que sea semánticamente correcto ni seguro.
- La generación de comandos de shell tiene riesgos de seguridad inherentes (borrado, sobreescritura, permisos elevados); se recomienda revisión humana antes de la ejecución.
- Riesgo de alucinación de flags no presentes en la documentación recuperada: pese al registro de 10.368 flags, la Flag F1 de 60,34% en test implica errores frecuentes en opciones.
- La longitud máxima de contexto no está documentada, ya que el autor indica únicamente que usa `enable_thinking=False` y un presupuesto de prompt aproximado de 575 tokens para el RAG.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2027-01-01: no hay evidencia de uso productivo ni mantenimiento.
- La licencia Apache 2.0 del adaptador es permisiva para uso comercial, pero las condiciones y posibles dependencias del modelo base Qwen3.5-4B no aparecen detalladas en la información disponible.
- Dependencias de software: requiere PyTorch con CUDA o ROCm, además de FAISS y BM25 para la recuperación; no se ha documentado un camino de despliegue sin GPU.

## Enlaces

- Hugging Face: https://huggingface.co/srikarxyz/ShellRAFT-4B
- Repositorio en el propio Hub (incluye código `src/` y `configs/`): https://huggingface.co/srikarxyz/ShellRAFT-4B/tree/main
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Figuras de entrenamiento y análisis de errores citadas en la model card: `paper/fig2_training_curves.png`, `paper/fig3_error_taxonomy.png` (rutas internas del repo; no se han proporcionado enlaces externos adicionales, papers, blogs ni demos).
