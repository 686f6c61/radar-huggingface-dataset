# parkingsoman/Qwen4-35B-A3B-Programmable-Cartridges-MLX

## Resumen

Qwen4-35B-A3B-Programmable-Cartridges-MLX es un paquete de investigación publicado por el usuario parkingsoman que contiene un backbone MoE de Qwen4 (35B totales, 3B activos) en formato MLX y cuantizado a 3 bits, junto con once "cartuchos" intercambiables obtenidos mediante poda programable sin descenso de gradiente (zero-SGD). Cada cartucho es un subconjunto de expertos enrutados que se carga sobre el mismo backbone congelado: seis especialistas de aproximadamente 6B con el 12,5 % de las neuronas enrutadas conservadas y cinco micro-clasificadores "Jev" con el 99,5 %–99,9 % de las neuronas eliminadas.

El objetivo es demostrar que se pueden tallar capacidades muy específicas (matemáticas, regex/SQL, Rust, tutoría socrática, filosofía, escritura creativa, clasificación de riesgo legal, enrutado de intención o seguridad de shell) a partir de un backbone MoE en segundos, sin reentrenamiento, y conmutarlas en un solo comando sobre Apple Silicon. El paquete está etiquetado explícitamente como prototipo temprano de investigación.

Su relevancia radica en explorar una vía alternativa al fine-tuning tradicional para especialización en el edge: el backbone compartido ocupa 2,58 GB más 12,80 GB de tablas PLE mapeadas desde SSD, y los cartuchos van de 0,14 GB a 4,95 GB, lo que permite disponer de múltiples "cerebros" especializados sin duplicar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) Qwen4; framework MLX; poda programable zero-SGD sobre el backbone |
| Parametros totales | 35B en el backbone (etiqueta del modelo); no se declara el desglose completo de parametros |
| Parametros activos | 3B en el backbone (según la denominación A3B); los cartuchos especialistas conservan 4,0265B enrutados (12,5 %) y los micro-Jev entre 32,2M y 161M enrutados (0,1 %–0,5 %) |
| Longitud de contexto | No disponible de forma explícita; una de las pruebas usa trazas de 512 tokens |
| Tipos de cuantizacion | 3 bits (oQ3e, según el modelo base `mlx-community/Qwen4-35B-A3B-oQ3e-mtp`) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX; tablas PLE mapeadas desde SSD (mmap) |

## Arquitectura y entrenamiento

El modelo parte de un backbone Qwen4 con arquitectura de mezcla de expertos de 35B parámetros totales y 3B activos, cuantizado a 3 bits y convertido a MLX. La innovación principal no está en el entrenamiento, sino en el procedimiento de extracción: los cartuchos se obtienen mediante poda programable sin descenso de gradiente (zero-SGD), es decir, seleccionando directamente subconjuntos de neuronas enrutadas del backbone sin optimizar pesos. Según el autor, cada cartucho se talla en entre 6 y 22 segundos en un Apple M5 Max Mac Studio.

Los cartuchos especialistas conservan el 12,5 % de las neuronas enrutadas (4,0265B parámetros enrutados) y los micro-clasificadores Jev conservan entre el 0,1 % y el 0,5 % (32M–161M parámetros enrutados). El proceso de poda se limpia con comprobaciones de solapamiento cero (0 colisiones). No hay información disponible sobre número de tokens de entrenamiento, composición del dataset, RLHF ni DPO, dado que el paquete no entrena: hereda el backbone del modelo base `mlx-community/Qwen4-35B-A3B-oQ3e-mtp`.

## Capacidades

- Generación de texto y razonamiento especializado por cartucho: matemáticas (integrales, aritmética modular), SQL con ejecución en SQLite, regex, depuración de préstamos en Rust, análisis filosófico y tutoría socrática.
- Modo de razonamiento con etiquetas think: los promps dentro de dominio razonan dentro de esas etiquetas; los externos al dominio tienden a quedarse en bucle dentro de ellas (83,3 % fuera de dominio frente a 18,0 % dentro de dominio) en lugar de alucinar.
- Clasificadores de un solo paso de forward pass: ShellGuard (detección de comandos de shell peligrosos), enrutador de intención de 5 categorías y clasificador de riesgo legal.
- Micro-Jev con latencia muy baja: 30–40 ms por pasada de forward (por ejemplo, ~37 ms en `jev_shell_0p5`, ~34 ms en `jev_legal_0p5`).
- Intercambio de cartuchos en un comando sobre el mismo backbone compartido.
- Capacidades multilingües limitadas al inglés.
- No se mencionan tool calling, function calling ni capacidades multimodales en la información disponible.

## Casos de uso

- Auditoría de comandos de shell en pipelines de seguridad: `jev_shell_0p5` clasifica comandos como `rm -rf /etc` en una sola pasada, con ~37 ms de latencia y 93,3 % de precisión calibrada (AUROC 0,993), lo que permite interceptar comandos antes de ejecutarlos en un guardrail de terminal.
- Pre-filtrado de intención en agentes: `jev_router_0p5` asigna una intención en 5 categorías con ~41 ms y 90 % de precisión calibrada frente al 20 % del azar, usándose como primera etapa de un enrutador de peticiones a especialistas o herramientas.
- Clasificación de riesgo legal en triaje documental: `jev_legal_0p5` puntúa fragmentos con 78,3 % de precisión calibrada y AUROC 0,856 en ~34 ms, adecuado para marcar contratos o correos que requieran revisión humana.
- Asistente matemático offline en un Mac: `math_6b_k1` resuelve problemas matemáticos no vistos (16 de 24 con EOS estricto frente a 5 de 24 del base) y se usa en portátiles con 16 GB de RAM sin GPU dedicada.
- Tutoría socrática con fuga cero: `6b_socratic` logra 15 de 16 (93,8 %) con EOS estricto y 0 de 16 bucles, aplicable a aplicaciones educativas que necesitan respuestas guiadas sin revelar la solución directa.
- Depuración de errores de préstamo en Rust: `6b_rust_borrow` obtiene 10 de 16 con EOS estricto (14 de 16 si se cuenta límite de tokens) frente a 0 de 16 del base, útil en una herramienta local de asistencia de compilación.
- Automatización SQL y regex con ejecución en vivo: `6b_regex_sql` alcanza 17 de 24 (70,8 %) con SQL ejecutado contra SQLite, empleable en scripts de transformación de datos que generan y validan la consulta antes de aplicarla.
- Experimentación educativa e investigación sobre poda de MoE: el paquete incluye recetas y transcripciones para reproducir cada cartucho y auditar las comprobaciones de solapamiento cero.

## Benchmarks y rendimiento

Los datos del autor corresponden a evaluaciones ad hoc por cartucho (conjuntos de 12 a 24 tareas), no a benchmarks estándar.

| Cartucho | Metrica | Resultado | Base de referencia |
|---|---|---|---|
| `math_6b_k1` | Math estricto EOS | 16/24 | 5/24 |
| `6b_regex_sql` | Regex + SQLite en vivo | 17/24 (70,8 %) | no disponible |
| `6b_rust_borrow` | Rust estricto | 10/16 (14/16 con limite de tokens) | 0/16 |
| `6b_socratic` | Estricto EOS, 0 bucles | 15/16 (93,8 %) | no disponible |
| `6b_philosophy` | Estricto EOS, 0 bucles | 12/16 (75,0 %) | no disponible |
| `6b_creative` | Estricto EOS | 5/16 (31,2 %) | 1/16 |
| `alg_6b_math_plus_py` | SciCode en vivo | 5/12 | 0/12 (Math), 1/12 (Python) |
| `alg_6b_math_plus_py` | Math | 15/24 | no disponible |
| `jev_shell_0p5` | Clasificacion shell | 93,3 % acc. calibrada / AUROC 0,993 | no disponible |
| `jev_shell_0p1` | Clasificacion shell | 83,3 % acc. calibrada / AUROC 0,917 | no disponible |
| `jev_router_0p5` | Enrutado 5 vias | 90,0 % acc. calibrada | 20 % azar |
| `jev_legal_0p5` | Riesgo legal | 78,3 % acc. calibrada / AUROC 0,856 | no disponible |

Comportamiento fuera de dominio: el autor reporta 83,3 % de bucle dentro de etiquetas think fuera de dominio frente a 18,0 % dentro de dominio.

## Requisitos de hardware

- Apple Silicon con 16 GB o más de RAM recomendados por el autor; probado en un Apple M5 Max Mac Studio.
- Backbone compartido: 2,58 GB en memoria más 12,80 GB de tablas PLE mapeadas desde SSD (~0 GB de RAM adicionales con mmap).
- Cartuchos especialistas: 4,74–4,95 GB en disco cada uno; micro-Jev: 0,14–0,40 GB en disco.
- Descarga total del repo: 20,4 GB; el autor indica ~50 GB si se descargan todos los cartuchos, pero la descarga parcial por cartucho está soportada.
- Latencia de micro-Jev: 30–40 ms por pasada de forward.
- Opciones de despliegue: librería MLX y script `run.py` incluido en el repo; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Programmable-Cartridges-MLX | 35B totales / 3B activos (backbone) | no disponible | Apache 2.0 | Hugging Face (MLX) |
| mlx-community/Qwen4-35B-A3B-oQ3e-mtp (base) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |
| Modelos MoE de ~30-40B con especializacion por poda | no disponible | no disponible | no disponible | no disponible |

No se dispone de otros modelos comparables con cartuchos intercambiables en la información proporcionada; la comparativa más directa es con el propio backbone base, del que este paquete hereda pesos y arquitectura y al que supera en tareas específicas dentro de dominio (por ejemplo, 16/24 frente a 5/24 en matemáticas, o 10/16 frente a 0/16 en Rust) bajo el precio de perder capacidades generales.

## Limitaciones y advertencias

- Prototipos tempranos de investigación, no modelos listos para producción: el autor los califica como "EARLY RESEARCH PROTOTYPES".
- Fronteras de dominio abruptas: los promps fuera de dominio tienden a quedarse en bucle dentro de las etiquetas think (83,3 %) en lugar de responder, porque el backbone intacto recurre a neuronas podadas.
- Rendimiento general muy degradado: al podar el 87,5 % de las neuronas enrutadas (o más en los micro-Jev), el modelo pierde capacidades fuera de su especialidad; no es un sustituto del modelo base para uso general.
- Idiomas: solo inglés.
- Estadística muy limitada: las evaluaciones se hacen sobre 12–24 tareas por cartucho, sin intervalos de confianza ni benchmarks estándar como MMLU, HumanEval o GSM8K.
- Riesgo de alucinación: aunque el mecanismo de fallo documentado es el bucle en etiquetas think, el modelo hereda los sesgos y errores del backbone Qwen4 subyacente.
- Licencia Apache 2.0 en este repo, pero la disponibilidad de derechos del backbone base y de la cuantización oQ3e debe verificarse antes de uso comercial.
- Sin datos sobre número de parámetros totales por cartucho (solo enrutados), contexto máximo, sesgos ni latencia de los cartuchos especialistas de ~4,8 GB.
- El recuento de parámetros del repo no está verificado por el autor, según la propia Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/parkingsoman/Qwen4-35B-A3B-Programmable-Cartridges-MLX
- Modelo base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ3e-mtp
- Repositorio con recetas, auditorías y scripts de tallado: https://github.com/ParkingSoman/Cale_Experimentation/tree/main/prototypes
- Página del autor: https://huggingface.co/parkingsoman
