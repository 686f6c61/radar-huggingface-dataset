# piolpro/cascade-cyber

## Resumen

Cascade Cyber es un adaptador LoRA para la generación de parches de seguridad de memoria en C/C++, ajustado sobre el modelo base synthetic0x/Nemotron-Labs-Cascade-3-30B-A3B-Heretic, una arquitectura híbrida Nemotron-H con mezcla de expertos (MoE) y aproximadamente 3B de parámetros activos. Lo publica el usuario piolpro en Hugging Face y el problema que aborda es concreto: dado un informe de vulnerabilidad, una traza de fallo de sanitizer (ASan/UBSan) y, en su versión recomendada, el código fuente vulnerable, el modelo debe escribir un parche en formato unified diff.

El proyecto destaca por su transparencia metodológica más que por resultados brillantes: el autor documenta cuatro versiones del adaptador (v1 a v4), tres adaptadores "limpios" obtenidos por consenso TIES y mezcla de pesos, y una evaluación de 12 tareas ASan ejecutada íntegramente en CPU. La versión recomendada, v3, produce un diff unified válido en el 83,3% de los casos frente al 50% del modelo base, aunque solo el 8,3% aplica limpiamente y compila con ASan/UBSan, igual que el base.

Es relevante ahora porque muestra un caso realista de investigador independiente: ajuste LoRA hecho en una única GPU T4 sobre datos CyberGym, cuantización GGUF para llama.cpp y una advertencia explícita de que la cuantización Q4_0 destruye entre el 73% y el 85% del delta del fine-tune, por lo que el propio autor recomienda formatos mixtos (q8dense) que aún no ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H híbrida con MoE (heredada del modelo base); adaptador LoRA sobre ella |
| Parametros totales | No disponible de forma verificada; el modelo base se describe como Cascade-3-30B-A3B (3B activos) pero el recuento no está verificado |
| Parametros activos | Aproximadamente 3B (según la denominación A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_0 (todos los publicados); el autor documenta además la receta q8dense: Q8_0 en tensores adaptados + IQ4_XS (~18,0 GB) o IQ3_M (~15,0 GB) en expertos enrutados |
| Idiomas soportados | No disponibles |
| Licencia | other (heredada; el autor no detalla términos adicionales) |
| Formato de pesos | safetensors (adaptadores LoRA crudos y merged-hf), GGUF (llama.cpp), F16 para tensores fusionados |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 (alpha 32) en las adaptaciones limpias, ajustado sobre un modelo base híbrido Nemotron-H con MoE y unos 3B de parámetros activos. El ajuste se realizó en una sola GPU T4 utilizando datos de CyberGym, con tres recetas documentadas: v1 entrenó 457 ejemplos durante 2 épocas con pérdida sobre todo el texto (checkpoint 600); v2 usó masking de pérdida solo en la completación con 2267 ejemplos divididos por hunks (checkpoint 300); y v3, la recomendada, entrenó 697 ejemplos incluyendo extractos del código fuente vulnerable en el prompt. Existen además tres adaptadores "limpios" construidos en espacio de pesos (consenso TIES, soup de alta capacidad con r=24 y alpha=48, y una variante eb-clean) verificados numéricamente en integridad, consenso, enmascarado de pesos muertos y supervivencia a cuantización, pero no evaluados en el benchmark.

La decisión de diseño más relevante es la de v3: el autor argumenta que parchear sin contexto de código fuente es información-teóricamente imposible porque el modelo tendría que inventar rutas de fichero y líneas de contexto. Por eso el prompt de v3 incluye descripción de la vulnerabilidad, traza de crash y extractos del código fuente, y espera un diff unified como salida. La cuantización también se analizó: Q4_0 plano reduce la similitud coseno del delta del fine-tune a 0,15–0,27 (destruye el 73–85%), mientras que Q8_0 la preserva en 0,61–0,89, de ahí la receta q8dense que el autor documenta pero no ha publicado.

## Capacidades

- Generación de parches en formato unified diff a partir de descripción de vulnerabilidad, traza de sanitizer y código fuente.
- Análisis de vulnerabilidades de memoria en C/C++: overflow de heap y stack, format strings, OOB reads, errores de signedness.
- Comprensión de trazas de ASan/UBSan como entrada estructurada del prompt.
- Razonamiento multi-paso limitado dentro de una única generación (greedy, hasta 768 tokens nuevos en la evaluación).
- Generación de parches sin censura ("uncensored"), según los tags del repositorio.
- Soporte conversacional (tag conversational en el repo).
- Capacidad multilingüe: no documentada; el prompt de referencia está en inglés.
- Tool calling y uso como agente: no documentados en la información disponible.

## Casos de uso

- Triaje automático de fallos de fuzzing en CI: el modelo recibe la traza de ASan y el extracto de la función afectada y propone un diff. Encaja con v3 porque el prompt incluye el código fuente y la salida es directamente aplicable a revisión humana; la tasa de compilación actual (1/12) obliga a usarlo como sugerencia, no como parche automático.
- Revisiones de seguridad asistidas en código legado C/C++: el analista pega la descripción de la vulnerabilidad y el fragmento sospechoso y obtiene una propuesta de corrección que acelera el tiempo de respuesta, especialmente en funciones de manipulación de buffers y cadenas.
- Generación de regresiones de seguridad: a partir de un crash trace real, el modelo produce un parche candidato que el equipo convierte en test de repositorio junto al reproductor original, cerrando el ciclo de fuzzing.
- Formación y auditoría: el modelo sirve para ilustrar patrones de parcheo (por ejemplo, sustituir `strcat` por `strncat` con comprobación de tamaño) en talleres internos de seguridad, siempre revisando el diff generado.
- Pre-filtrado en colas de CVE: para vulnerabilidades recién reportadas con traza de sanitizer, el modelo puede generar borradores de parche que reducen el trabajo manual antes de la revisión humana y del analista de mantenimiento.
- Despliegue en entornos aislados con CPU: al ejecutarse con llama.cpp en un Xeon de 8 núcleos con 15 GiB de RAM a 13,74 tok/s de generación, es viable en entornos air-gapped donde no se puede enviar código fuente a APIs externas.
- Asistencia a mantenedores de proyectos open source: integrado en un bot de issues que, dado un reporte con traza, adjunta un parche borrador para que el mantenedor lo edite, ahorrando la parte mecánica de escribir el diff.

## Benchmarks y rendimiento

Evaluación de 12 tareas ASan, decodificación greedy, máximo 768 tokens nuevos, 8 hilos, CPU (Xeon de 8 núcleos, 15 GiB RAM, sin GPU, llama.cpp build 830f776). Las tareas son reproductores C autocontenidos nuevos con el código fuente en el prompt.

| Sistema | Diff unified válido | Aplica limpio | Compila con ASan/UBSan | Pasa reproductor |
|---|---:|---:|---:|---:|
| Base `heretic-base-Q4_0.gguf` | 6/12 (50,0%) | 1/12 (8,3%) | 1/12 (8,3%) | 1/12 (8,3%) |
| `cascade-cyber-v3-q4_0.gguf` | 10/12 (83,3%) | 1/12 (8,3%) | 1/12 (8,3%) | 1/12 (8,3%) |

`llama-bench`, `-t 8 --repack 0 -lm mmap`, mismo hardware:

| Modelo | pp512 (tok/s) | tg128 (tok/s) |
|---|---:|---:|
| Base `heretic-base-Q4_0.gguf` (16,81 GiB) | 26,75 ± 0,72 | 12,45 ± 2,98 |
| `cascade-cyber-v3-q4_0.gguf` (16,74 GiB) | 29,94 ± 2,70 | 13,74 ± 0,59 |

v4, los tres adaptadores limpios y cualquier build q8dense no han sido evaluados, por lo que estos resultados no separan el daño de Q4_0 del del adaptador. Los fallos de v3 se deben en gran parte a saltos de línea literales dentro de cadenas C en lugar del escape `\n` y a cabeceras de hunk con contadores incorrectos; dos salidas degeneran en repeticiones.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_0 ocupapróximadamente 16,7–16,8 GiB; con `--n-cpu-moe 99` el autor indica que cabe en unos 14 GB de VRAM dejando los expertos en CPU.
- El archivo fusionado `cascade-cyber-v4-ties-Q4_0.gguf` pesa 20.198.284.992 bytes (18,80 GiB) porque los 116 tensores fusionados se escriben en F16.
- La receta q8dense documentada ocuparía ~18,0 GB (expertos IQ4_XS) o ~15,0 GB (expertos IQ3_M).
- GPU recomendadas: no hay recomendaciones oficiales; el adaptador se entrenó en una T4 y el benchmark se ejecutó en CPU sin GPU. Para inferencia cómoda con Q4_0 y offload parcial se necesita una GPU con 12–16 GB de VRAM (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090 si se busca margen); con offload total de MoE a CPU cabe en consumer GPU de 8–12 GB a costa de latencia.
- Despliegue: llama.cpp (`llama-cli -m cascade-cyber-v3-q4_0.gguf -ngl 99 --n-cpu-moe 99 -t 16 -p "..."`). No se documenta soporte con vLLM, Ollama ni TGI.
- Latencia y throughput medidos en CPU: 29,94 tok/s de prompt processing (pp512) y 13,74 tok/s de generación (tg128) en un Xeon de 8 núcleos con 15 GiB de RAM. No hay datos de GPU publicados.
- Adaptadores LoRA crudos (`adapter-*`): se usan fusionándolos en el base con PEFT.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (diff válido) | Licencia | Estado |
|---|---|---|---|---|---|
| `piolpro/cascade-cyber` (v3) | ~3B activos (MoE) | No disponible | 10/12 (83,3%) | other | Publicado, 2095 descargas |
| Base `synthetic0x/Nemotron-Labs-Cascade-3-30B-A3B-Heretic` | ~3B activos (MoE) | No disponible | 6/12 (50,0%) | other | Publicado |
| `heretic-base-Q4_0.gguf` | Igual que base | No disponible | 6/12 (50,0%) | other | Publicado en este repo |
| Otros modelos de parcheo (CodeLlama, DeepSeek-Coder, etc.) | No disponible | No disponible | No disponible | — | No comparados en la información |

La única comparación directa documentada es contra el modelo base: v3 mejora la validez formal del diff pero no la tasa de parches que compilan y pasan el reproductor. No hay comparaciones contra otros sistemas de parcheo en la información proporcionada.

## Limitaciones y advertencias

- Tasa de éxito práctica muy baja: aunque el 83,3% de los diffs de v3 son unified-diff válidos, solo el 8,3% aplica limpiamente, compila con ASan/UBSan y pasa el reproductor. No es un generador fiable de parches automáticos.
- Fallos sistemáticos de formato: saltos de línea literales en cadenas C en lugar de `\n`, cabeceras de hunk con contadores erróneos y, en dos casos, degeneración en repeticiones. Cualquier pipeline debe validar el diff antes de aplicarlo.
- Daño por cuantización: el propio autor documenta que Q4_0 plano destruye el 73–85% del delta del fine-tune (coseno 0,15–0,27). Todos los GGUF publicados son Q4_0, por lo que el rendimiento publicado subestima potencialmente el adaptador; no hay build q8dense publicado.
- Modelo base "uncensored": sin filtros de seguridad documentados, no se recomienda en interfaces públicas sin supervisión.
- Longitud de contexto desconocida: no hay datos publicados; la evaluación usa prompts con extractos de fuente y máximo 768 tokens nuevos.
- Idiomas no documentados; el prompt de referencia está en inglés y la evaluación es solo en C/C++.
- Licencia "other" sin términos explícitos: hay que revisar el repositorio del modelo base antes de uso comercial.
- Los adaptadores limpios (TIES, soup) solo están verificados numéricamente, no en benchmark; no se debe asumir que rindan mejor.
- Evaluación muy reducida (12 tareas) y en CPU con decodificación greedy: los resultados tienen poca significación estadística.
- Sin soporte documentado de tool calling ni modo agente.

## Enlaces

- Modelo: https://huggingface.co/piolpro/cascade-cyber
- Modelo base: https://huggingface.co/synthetic0x/Nemotron-Labs-Cascade-3-30B-A3B-Heretic
- Datos de entrenamiento CyberGym: no disponible URL concreta en la información proporcionada
- Documentación de los adaptadores limpios: `tools/README.md` dentro del repositorio
- Script de cuantización mixta: `tools/merge_and_quantize.sh` dentro del repositorio
