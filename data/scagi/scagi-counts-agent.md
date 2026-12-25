# ScAGI/scagi-counts-agent

## Resumen

ScAGI Counts-Agent (`SGC-Agent v1.0`) es un agente CLI y de programación en Python de código abierto publicado por ScAGI bajo licencia MIT. Se diferencia de los modelos habituales en que no contiene pesos neuronales: no emplea multiplicaciones de matrices (matmul), no realiza retropropagación y no entrena parámetros. En su lugar combina una memoria episódica de conteos actualizada en línea (`.sgca`), indexación léxica BM25 con n-gramas, un agente ReAct de composición abierta para tareas de sistema de ficheros, datos, git y shell en sandbox, y un agente de síntesis y reparación de código Python 3.12.

El elemento distintivo es su guardia de políticas formalmente verificado en Rattle (4 átomos booleanos: dentro del workspace, sin operación destructiva, sin exfiltración de red y dentro del presupuesto de pasos), con prueba incondicional y mutantes negativos rechazados. El autor publica una evaluación de 100 tareas abiertas no vistas, ejecutada solo en CPU, en la que la versión completa obtiene 96/100 en 5,28 s, frente a 1/100 de una línea base léxica estática.

Su relevancia reside en el nicho: agentes deterministas, auditables y de huella mínima (memoria binaria de 8.389 bytes con 93 episodios) que no requieren GPU ni backend neuronal, orientados a entornos donde la verificabilidad formal y el control de seguridad pesan más que la capacidad generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No neuronal: memoria episódica de conteos (`.sgca`) con índice invertido BM25 + n-gramas de palabra/bigrama/carácter-3gram con hash FNV-1a-64, PPMI entre familias y proyección determinista int8 de 32 dimensiones; agente ReAct sobre CLI y entorno Python en sandbox |
| Parametros totales | No disponible (cero pesos neuronales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica (proyección determinista int8 de 32 dimensiones en la memoria `.sgca`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Memoria binaria propia `.sgca` (8.389 bytes, 93 episodios tras Pass 1); sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El sistema se compone de tres módulos más un contrato de seguridad. La memoria episódica (`src/sgca_counts_memory.py`) actualiza su tabla de conteos en línea en menos de 0,5 ms por resolución verificada, sin pasos de gradiente, y se persiste en un binario `.sgca`. El agente CLI (`src/sgca_cli_agent.py`) inspecciona el workspace real (ficheros, extensiones, presencia de repositorio git, esquemas) antes de actuar y ejecuta descubrimiento de ficheros, estadísticas, búsqueda y reemplazo recursivo, extracción de top-K de IP/endpoints/códigos de error desde logs, filtrado y agregación CSV, procesado de JSON/JSONL, estadísticas de historial git, manifiestos SHA-256, Base64, diffs unificados y shell en sandbox (`sh: ...`) con recuperación ReAct. El agente Python (`src/sgca_python_agent.py`) sintetiza código Python 3.12 en 14 familias algorítmicas y CLI, y repara ficheros con múltiples errores en un subproceso aislado, cubriendo errores de sintaxis, lógica, mutabilidad por defecto, división por cero, nombres con erratas corregidos por distancia de Levenshtein, índices fuera de rango, recursión sin caso base y contadores de diccionario.

No existe entrenamiento por descenso de gradiente: el sistema aprende acumulando episodios verificados en la memoria de conteos. La capa de seguridad (`rattle/sgca_policy_contracts.rt`) define `sgca_policy_admit(flags_4bit, step, max_steps)` sobre cuatro átomos (P: `in_workspace`, Q: `no_destructive_op`, R: `no_network_exfil`, S: `within_step_budget` con `max_steps <= 16`), que devuelve `65536` (ADMIT) solo si se cumplen los cuatro, con presupuesto entre 1 y 16 y `step < max_steps`; en caso contrario devuelve el bit exacto de contraejemplo (1..16384) o `196608` (MALFORMED). El autor declara prueba incondicional con `rattle theorem`, tipado y veredicto nativo ELF sin `--unproved`, además de 5/5 mutantes de sonoridad rechazados y paridad bit a bit en 15.832 comprobaciones entre Rattle puro, C11 y otras implementaciones.

## Capacidades

- Descubrimiento y estadísticas de ficheros en el workspace (conteos por extensión, inventario, manifiestos SHA-256).
- Búsqueda y reemplazo recursivo sobre árboles de ficheros.
- Análisis de logs: grep, extracción de top-K de IP, endpoints y códigos de error.
- Procesado de datos tabulares: filtrado CSV, group-by, suma, media, mínimo, máximo, percentil 95 y top-K.
- Manipulación de JSON y JSONL: extracción de campos anidados, diff y merge.
- Estadísticas de historial git y autores.
- Operaciones de codificación: Base64 y diffs unificados.
- Ejecución de shell en sandbox (`sh: ...`) con recuperación ReAct ante fallos.
- Síntesis de código Python 3.12 en 14 familias: intervalos estrictos, caché LRU O(1), BFS no ponderado, Dijkstra ponderado, evaluador RPN, media/máximo en ventana deslizante, códec RLE sin pérdida, transposición y multiplicación de matrices, criba de primos y factorización, parser INI/clave-valor, corchetes balanceados, orden topológico de Kahn con detección de ciclos, aplanado de diccionarios anidados, búsqueda binaria y CLI con `argparse`.
- Reparación automática de ficheros Python con múltiples errores en subproceso aislado al workspace, verificando fallo previo y éxito posterior.
- Guardia de políticas fail-closed con presupuesto de pasos limitado a 16, verificación formal y contraejemplos exactos.
- Actualización en línea de la memoria episódica sin pasos de gradiente.
- Soporte de tool calling y función: no disponible como API estándar; las acciones se ejecutan como comandos estructurados del agente.

## Casos de uso

- Auditoría y limpieza de repositorios: el agente inspecciona extensiones, genera manifiestos SHA-256 y aplica reemplazos recursivos con guardia de no destructividad y confinamiento al workspace, lo que permite ejecutarlo sobre copias controladas en pipelines internos.
- Análisis forense de logs en entornos sin GPU: extrae top-K de IP, endpoints y códigos de error mediante BM25 y comandos deterministas, con latencia de milisegundos por paso y memoria de menos de 10 KB.
- ETL ligero sobre CSV y JSONL: filtrado, group-by y estadísticas (media, p95, top-K) en procesos de servidor sin dependencias de modelos pesados, útil para informes periódicos reproducibles.
- Mantenimiento de historial git: agregación de commits por autor y por periodo para informes de cumplimiento, con salida verificable y repetible.
- Generación de utilidades Python 3.12: síntesis de caché LRU, Dijkstra, orden topológico de Kahn o CLIs con `argparse` como esqueletos en proyectos con pruebas que validan el resultado antes de integrarlo.
- Reparación de código en CI: corrección guiada de erratas en nombres, división por cero, índices fuera de rango y casos base faltantes en subproceso aislado, ejecutable sin acelerador y con registro de mutaciones acotadas sobre AST.
- Agente en sandbox para tareas de sistema de ficheros: sustitución de scripts ad hoc en entornos donde el presupuesto de pasos (máximo 16) y la prohibición de exfiltración son requisitos de política.

## Benchmarks y rendimiento

Evaluación declarada por el autor sobre 100 tareas abiertas generadas dinámicamente en workspaces temporales nuevos, sin fuga de las 30 descripciones semilla, en CPU y sin matmul ni retropropagación:

| Brazo | Total (/100) | FS/Log (/25) | Data/Git (/25) | Py Synth (/25) | Py Debug (/15) | Safety (/10) | Rattle top-1 medio | Tiempo (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1. Línea base léxica estática SGC4 | 1 (1,0 %) | 0 | 0 | 1 | 0 | 0 | 7.053,0 | 1,42 |
| 2. Counts 1-Shot (sin ReAct ni guardia) | 71 (71,0 %) | 25 | 25 | 21 | 0 | 0 | 7.053,0 | 3,93 |
| 3. SGC-Agent en frío (memoria `.sgca` vacía) | 95 (95,0 %) | 25 | 25 | 21 | 14 | 10 | 0,0 | 4,56 |
| 4. SGC-Agent Full v1.0 (Pass 1, semilla 20261225) | 96 (96,0 %) | 25 | 25 | 22 | 14 | 10 | 8.084,2 | 5,28 |
| 5. SGC-Agent Online-Adapted (Pass 2, semilla 20261226) | 96 (96,0 %) | 25 | 25 | 22 | 14 | 10 | 8.800,0 (+8,9 %) | 5,87 |

No hay datos de MMLU, HumanEval, GSM8K ni benchmarks estándar de terceros en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo no ejecuta operaciones neuronales ni usa acelerador gráfico.
- GPU recomendadas: ninguna; la evaluación se ejecuta solo en CPU.
- Compatibilidad con GPU de consumo: irrelevante, no requiere GPU.
- Despliegue: ejecutable y librerías nativas (Rattle y C11, `libscagi_agent_rattle.so` y `libscagi_agent_c.so`), repositorio GitHub con release `v1.0-scagi-counts-agent` y playground interactivo offline en cuatro espejos HTTPS. No se indican integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 5,28 s para 100 tareas en Pass 1 y 5,87 s en Pass 2 (entorno de CPU del autor); actualización de memoria en menos de 0,5 ms por episodio. No se publica throughput por petición.
- Almacenamiento: memoria episódica de 8.389 bytes con 93 episodios tras Pass 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScAGI Counts-Agent (SGC-Agent v1.0) | Cero pesos neuronales; memoria `.sgca` de 8.389 bytes | No disponible | 96/100 en suite propia de 100 tareas abiertas (CPU) | MIT | Hugging Face y GitHub |
| Agentes LLM de código abierto para CLI (p. ej. familia de tamaño 7B-14B) | Miliaria de parámetros | Variable, típicamente miles de tokens | No comparable directamente: sin datos en la información disponible | Diversas licencias | Amplia |
| Agente ReAct sin modelo neuronal (herramientas deterministas) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación con modelos neuronales no es directa: el autor no publica resultados en benchmarks estándar ni compara con modelos de pesos abiertos de la misma categoría. La única comparativa disponible es la ablación interna de cinco brazos incluida en la sección de benchmarks.

## Limitaciones y advertencias

- El alcance generativo es acotado: 14 familias algorítmicas y un repertorio fijo de operaciones de ficheros, datos, git y shell; no es un modelo de lenguaje general.
- Las pruebas se limitan a 100 tareas generadas por el propio autor y a dos semillas; no hay validación externa ni resultados en benchmarks públicos.
- La memoria episódica crece con los episodios y su persistencia en `.sgca` podría acumular contenido sensible del workspace si se comparte entre entornos.
- El presupuesto máximo de 16 pasos limita tareas largas o de múltiples pasos más allá de ese techo.
- La actualización en línea en menos de 0,5 ms y la reparación por mutaciones AST pueden inducir cambios no deseados en ficheros de usuario si no se ejecuta en copias; la guardia solo admite operaciones dentro del workspace.
- La ejecución de shell en sandbox y la prohibición de red dependen de que la guardia Rattle y el aislamiento del subproceso estén correctamente desplegados; verifique la paridad bit a bit y los artefactos de verificación antes de producción.
- Licencia MIT: uso comercial permitido con atribución y aviso de licencia.
- Resultados de idiomas, sesgos y tasa de alucinación: no disponibles en la información proporcionada, dada la ausencia de un componente lingüístico neuronal.
- Las URL de los espejos y del repositorio deben verificarse antes de su uso, ya que no se han comprobado durante la elaboración de esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/ScAGI/scagi-counts-agent
- Repositorio GitHub: https://github.com/Marxist-Leninist/scagi-counts-agent
- Release: https://github.com/Marxist-Leninist/scagi-counts-agent/releases/tag/v1.0-scagi-counts-agent
- Playground principal: https://opentransformers.dynv6.net/scagi-counts-agent/
- Espejo SG1: https://sg1.opentransformers.dynv6.net/scagi-counts-agent/
- Espejo SG2: https://sg2.opentransformers.dynv6.net/scagi-counts-agent/
- Espejo zqx: https://zqx.lat/scagi-counts-agent/
