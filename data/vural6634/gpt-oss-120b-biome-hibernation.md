# vural6634/gpt-oss-120b-biome-hibernation

## Resumen
`gpt-oss-120b-biome-hibernation` es un experimento de investigación publicado por el usuario vural6634 (proyecto VuralAI) sobre el modelo MoE `gpt-oss-120b` de 120B parámetros en formato MXFP4 (59,03 GB). El objetivo no es crear un modelo nuevo, sino documentar y publicar técnicas de optimización para ejecutar ese modelo en hardware de consumo modesto: una RTX 3060 de 12 GB de VRAM, 32 GB de RAM y un Ryzen 7 5700X.

La técnica principal, bautizada como Biome-80/Biome-48, se basa en la observación de que la activación de los 128 expertos por capa sigue una distribución de Pareto: los 80 expertos más usados concentran de media el 95,2 % de las activaciones en tareas de código y razonamiento en turco. En lugar de cuantizar los expertos poco usados a 1-2 bits, el autor los «hiberna» y conserva los expertos activos al 100 % de su precisión MXFP4 original, reduciendo el tamaño del archivo a 37,69 GB (variante Biome-80) o 23,45 GB (Biome-48, «camaleón», que cabe sin paginación a disco).

El interés actual de la ficha reside en sus mediciones empíricas de velocidad de generación y en los scripts de reproducción incluidos, no en una mejora de capacidad del modelo base. No hay datos publicados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K, etc.).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE: 128 expertos por capa, 4 activos por token |
| Parámetros totales | ~120B |
| Parámetros activos | ~5.1B por token |
| Longitud de contexto | 4096 tokens (configuración de ejecución con `-c 4096`; no se especifica el máximo del modelo base) |
| Tipos de cuantización | MXFP4 (pesos originales); KV cache Q8_0; cuantización selectiva de expertos en variantes Biome-48 (no detallada) |
| Idiomas soportados | No disponible en la información proporcionada (la model card menciona pruebas en turco e inglés) |
| Licencia | PolyForm Noncommercial License 1.0.0 (uso personal, académico y educativo; uso comercial prohibido sin permiso escrito) |
| Formato de pesos | GGUF (`gpt-oss-120b-biome80-MXFP4.gguf`, 37,69 GB; `gpt-oss-120b-biome48-MXFP4.gguf`, 23,45 GB) |

## Arquitectura y entrenamiento
El modelo de partida es `gpt-oss-120b-MXFP4`, un transformer de mezcla de expertos (MoE) con 128 expertos por capa y 4 activos por token; el autor indica que cada token mueve alrededor de 5,1B de parámetros activos. No se describe en la model card ningún entrenamiento adicional ni ajuste fino: el trabajo consiste en una transformación de pesos a partir de un fichero GGUF MXFP4 existente.

La innovación técnica es la «hibernación de expertos» mediante el script `biome_hibernate.py`, guiado por un `imatrix` de perfilado de activaciones. Tomando como base la distribución de Pareto de activaciones, se conservan los Top-80 expertos (el 62,5 % del total) con precisión MXFP4 íntegra y se degradan o «duermen» los 48 restantes; el resultado pasa de 59,03 GB a 37,69 GB. La variante Biome-48 reduce más agresivamente (23,45 GB) y cabe sin paginación a disco en 12 GB de VRAM + 32 GB de RAM. Además se documenta una optimización de VRAM en el runtime: reducir `ubatch` de 4096 a 1024, KV cache en Q8_0 y ampliar la caché de expertos MoE de 4,9 GB a 7,55 GB mediante `--moe-cache-mib`. Se reporta también un resultado negativo: la decodificación especulativa con `eagle3-gpt-oss-120b-Q8_0.gguf` (0,79 GB) rinde peor (1,92 t/s, aceptación 109/344) porque el draft model compite con la caché de expertos por la VRAM.

## Capacidades
- Generación de texto y razonamiento con canal de pensamiento (reasoning) del modelo base `gpt-oss`.
- Resolución de problemas lógicos aritméticos cuando el razonamiento está activo; según el autor, la variante Biome-80 resuelve correctamente el problema de «10 pollos y 4 vacas» si no se desactiva con `--reasoning-budget 0`.
- Generación y corrección de código (el autor evalúa tareas de FastAPI, PostgreSQL y bug fixing).
- Resúmenes y procesamiento de texto en turco (la model card reporta pruebas de Turkish Summary).
- Ejecución local sobre hardware de consumo mediante `llama-server` (pipeline `llama.cpp`).
- Capacidades no disponibles en la información proporcionada: tool calling, function calling, uso de agentes, visión, audio, soporte multilingüe declarado.

## Casos de uso
- Ejecución local de un modelo MoE de ~120B en una RTX 3060 de 12 GB: la variante Biome-48 (23,45 GB) cabe en 12 GB de VRAM + 32 GB de RAM sin paginación a disco, lo que permite usar un modelo de ese tamaño en un equipo de escritorio con hardware de gama media.
- Generación de servicios backend en local: con Biome-48 el autor mide 11,61 t/s en tareas tipo FastAPI y 22,39 t/s en tareas tipo PostgreSQL, adecuado para tareas batch o de desarrollo con tolerancia a latencia alta.
- Depuración y corrección de código en local: 22,59 t/s en tareas de bug fix con Biome-48, útil para scripts de revisión de código en entornos sin salida a internet.
- Resumen de documentos en turco: el autor reporta 25,51 t/s en resumen en turco con Biome-48, la cifra más alta de su tabla de pruebas.
- Laboratorio de investigación sobre MoE y cuantización selectiva: el repositorio GitHub incluye scripts de perfilado con `imatrix`, el propio `biome_hibernate.py`, informes de benchmarks y documentación técnica, reproducible en cualquier máquina con `llama.cpp`.
- Prototipado de razonamiento con presupuesto controlado: la combinación de `--reasoning-budget` y la variante Biome-80 permite alternar entre calidad completa con razonamiento activo y modos rápidos, a costa de degradar la resolución de problemas lógicos.
- Evaluación de compromisos entre caché de expertos y decodificación especulativa: el informe incluye un caso documentado donde el draft model `eagle3-gpt-oss-120b-Q8_0.gguf` degrada el rendimiento, útil como referencia para equipos que diseñen despliegues low-VRAM.

## Benchmarks y rendimiento
El autor publica mediciones de velocidad de generación (t/s) en su hardware de referencia (RTX 3060 12 GB, 32 GB RAM, Ryzen 7 5700X), no benchmarks de calidad estándar:

| Fase / Modelo | Tamaño | Carga | Prompt (t/s) | Generación (t/s) | Aceleración |
|---|---|---|---|---|---|
| Fase 0: MXFP4 original | 59,03 GB | 15,16 s | 4,02 | 2,51 | 1,00x |
| Fase 1.5 + 2: Biome-80 + caché 7,5 GB | 37,69 GB | 12,18 s | 6,91 | 4,30 | 1,71x |

| Modelo / Método | Tamaño | FastAPI (t/s) | PostgreSQL (t/s) | Bug Fix (t/s) | Turkish Summary (t/s) |
|---|---|---|---|---|---|
| MXFP4 original | 59,03 GB | 2,02 | 2,91 | 2,82 | 1,55 |
| Biome-80 + Top-3 | 37,69 GB | 4,10 | 6,61 | — | — |
| Biome-48 (camaleón) | 23,45 GB | 11,61 (5,75x) | 22,39 (7,69x) | 22,59 (8,01x) | 25,51 (16,46x) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor menciona que en una batería de 20 tareas, 18 de 20 se completaron con calidad completa en Biome-80, pero no detalla qué métricas ni qué tareas.

## Requisitos de hardware
- VRAM: 12 GB (RTX 3060) es la plataforma de referencia; el autor consigue dejar 7,55 GB de caché de expertos MoE en VRAM usando `-ngl 37 -cmoe --moe-cache-fit`, `ubatch` 1024 y KV cache Q8_0.
- RAM del sistema: 32 GB, necesarios para alojar el resto de las capas de un modelo de 37,69 GB.
- Producto de referencia: RTX 3060 de 12 GB + Ryzen 7 5700X + 32 GB RAM. No se documentan pruebas en A100, H100, RTX 4090 ni otros aceleradores.
- Container en consumo: la variante Biome-80 (37,69 GB) requiere paginación a disco o RAM adicional; la variante Biome-48 (23,45 GB) cabe sin paginación según el autor.
- Despliegue: `llama-server` de `llama.cpp` con los parámetros indicados (`-b 1024 -ub 1024 -ctk q8_0 -ctv q8_0 -fa on -c 4096 -t 8`). No se documenta vLLM, TGI ni Ollama.
- Rendimiento máximo medido: 25,51 t/s en resumen en turco con Biome-48; 4,30 t/s en generación con Biome-80 y variante original a 2,51 t/s.
- EAGLE-3 (draft model) empeora el rendimiento: 1,92 t/s con aceptación 109/344.

## Comparativa con modelos similares
No se han incluido en la información disponible comparaciones con modelos externos. La comparativa se limita a variantes del propio proyecto:

| Variante | Tamaño | Nº expertos conservados | Aceleración aprox. (referencia) | Caso de uso |
|---|---|---|---|---|
| MXFP4 original | 59,03 GB | 128 / 128 | 1,00x | Referencia de calidad completa |
| Biome-80 | 37,69 GB | 80 / 128 | 1,71x | Calidad de referencia con razonamiento activo |
| Biome-48 | 23,45 GB | 48 / 128 | 5,75x - 16,46x según tarea | Ejecución sin paginación a disco en 12 GB VRAM |
| EAGLE-3 (draft) | +0,79 GB | — | 0,76x (1,92 / 2,51) | Descartado en este hardware |

## Limitaciones y advertencias
- Licencia PolyForm Noncommercial 1.0.0: uso comercial, integración en productos o servicios de pago y hosting comercial prohibidos sin permiso escrito del autor; solo permitido uso personal, académico y educativo.
- La variante Biome-48 degrada los 80 expertos restantes; la model card no detalla a qué precisión ni cuantifica la pérdida de calidad.
- La ficha no documenta benchmarks estándar de calidad, por lo que no se puede confirmar el rendimiento en MMLU, HumanEval o GSM8K.
- El rendimiento medido depende fuertemente del hardware: las cifras en una RTX 3060 pueden ser muy distintas en otras GPU.
- Se detecta un fallo de lógica en una tarea («10 pollos y 4 vacas») cuando el razonamiento se desactiva con `--reasoning-budget 0`; con razonamiento activo, la variante Biome-80 lo resuelve correctamente.
- La decodificación especulativa con el draft model EAGLE-3 empeora la velocidad en 12 GB de VRAM; para otros entornos habrá que remedirla.
- No se especifican idiomas declarados ni cuantizaciones adicionales; las mediciones de idioma son puntuales (turco) y no exhaustivas.
- El modelo proviene de un experimento con licencia del autor y sin descargas ni «likes» en el momento de la consulta: no hay evidencia de uso en producción ajena al proyecto.
- El rendimiento en tareas de agentes, tool calling o atención al cliente no es evaluado por el autor.

## Enlaces
- Hugging Face: https://huggingface.co/vural6634/gpt-oss-120b-biome-hibernation
- Licencia (referenciada en la model card): https://polyformproject.org/licenses/noncommercial/1.0.0/
- Repositorio GitHub: no disponible en la información proporcionada (la model card menciona un repositorio, pero no incluye URL)
- Paper, blog o demo: no disponible en la información proporcionada
