# youshinh/syki-decision

## Resumen

syki-decision es un modelo enrutador de decisión de un solo token, desarrollado por youshinh, que clasifica peticiones de usuario en una de hasta 16 categorías (símbolos `0-9` y `A-F`) sin generar texto libre. Está pensado como componente de la aplicación de escritorio local syki, donde decide entre ocho acciones (pregunta general, edición de notas, diagramas, búsqueda semántica, búsqueda exacta, despacho a agente, ejecución de CLI, infografía), clasifica comandos de shell por riesgo (seguro / confirmar / bloquear) y sirve para clasificación personalizada zero-shot.

La versión v2 deriva de Qwen/Qwen3-0.6B: se recorta el vocabulario a 24.576 tokens con cierre estricto de merges BPE, se poda la profundidad de 28 a 16 capas por sensibilidad (276,86 millones de parámetros) y se destila del profesor de 28 capas sobre 17.246 ejemplos de enrutamiento en japonés e inglés. Se distribuye cuantizado en Q4_K_M (163,88 MiB) y diseña para inferencia en CPU sin GPU, con latencia P50 de 37,01 ms en un entorno de 6 hilos.

Su relevancia actual está en el nicho de modelos minúsculos y deterministas para enrutado y guardarraíles locales: sustituyen a un clasificador neuronal grande con coste de red por un modelo de ~164 MiB ejecutable offline en llama.cpp, con salida restringida a un token y, por tanto, sin riesgo de alucinación en el texto de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen3-0.6B (16 capas en v2), podado por sensibilidad de capas |
| Parametros totales | 276,86 M en v2 (Qwen3-0.6B de 28 a 16 capas); 116,05 M en v1.2; 116.054.656 segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (valor de `-c 2048` recomendado en la model card) |
| Tipos de cuantizacion | Q4_K_M con `imatrix` (GGUF) |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache 2.0 (licencia del base y del modelo) |
| Formato de pesos | GGUF (llama.cpp) |
| Vocabulario | 24.576 tokens (recortado desde Qwen3-0.6B con cierre estricto de merges BPE) |
| Tamano del repositorio | 0,4 GB |
| Tamano del fichero Q4_K_M (v2) | 163,88 MiB (171.840.224 bytes) |

## Arquitectura y entrenamiento

syki-decision v2 se construye por destilación y poda a partir de Qwen/Qwen3-0.6B. El proceso descrito en la model card es: recorte del vocabulario a 24.576 tokens preservando el cierre de los merges BPE, poda selectiva de capas de 28 a 16 guiada por sensibilidad de capa (276,86 M de parámetros), destilación de conocimiento del profesor de 28 capas sobre 17.246 muestras de enrutamiento en japonés e inglés y cuantización final a Q4_K_M con matriz de importancia (`imatrix`). La rama v1.2 se basó en google/functiongemma-270m-it y tiene 116,05 M de parámetros.

El formato de uso no es generación de texto libre sino prompt estructurado con etiquetas de sección: una cabecera `<DECIDE>`, un bloque `[CHOICES]` con las etiquetas candidatas (hasta 16), un bloque `[UI]` con estado del editor (origen, selección, fichero activo, contenido, estado de panel lateral y agente) y opcionalmente bloques `[SEL]` con el texto seleccionado y `[H]` con correcciones recientes del usuario. La salida es un único token con `max_tokens: 1` y `temperature: 0.0` mediante `/v1/completions`, lo que hace que el resultado sea determinista y verificable por prefijo.

Las tareas integradas son tres: enrutado de intención de escritorio de 8 vías, clasificación de seguridad de comandos CLI en 3 vías (seguro / confirmar / bloquear) y clasificación custom zero-shot con hasta 16 etiquetas dinámicas. La model card no indica si hubo RLHF o DPO; el entrenamiento descrito es destilación sobre ejemplos etiquetados.

## Capacidades

- Salida de un único token de elección (`0-9`, `A-F`) con temperatura 0.0, es decir, clasificación determinista en lugar de generación de prosa.
- Enrutado de intención de escritorio en 8 acciones integradas: `ask_ai`, `edit_note`, `diagram`, `search_semantic`, `search_grep`, `send_agent`, `run_cli` e `infographic`.
- Clasificación de seguridad de comandos CLI en tres niveles (seguro / confirmar / bloquear).
- Clasificación zero-shot personalizada con vocabulario de hasta 16 etiquetas definidas en el prompt (`[CHOICES]`).
- Uso de contexto ligero de interfaz: origen de entrada, estado de selección, fichero activo, estado del panel lateral y disponibilidad de agente.
- Condicionamiento por correcciones recientes del usuario mediante el bloque `[H]` (estado de interfaz), que actúa como memoria corta de preferencias.
- Multilingüe limitado a japonés e inglés.
- Inferencia offline en CPU; no requiere GPU ni llamada a red.

## Casos de uso

- Enrutado de barra de comandos en una aplicación de escritorio: el modelo recibe el texto del usuario y el estado del editor en `[UI]` y devuelve una de las ocho acciones; al consumir ~100 MB de RAM y 37 ms de latencia en CPU, puede ejecutarse embebido sin afectar a la interacción.
- Guardarraíl de ejecución de comandos de shell: antes de lanzar una orden se pasa el comando por la tarea de seguridad CLI de 3 vías y se bloquea o pide confirmación; el conjunto de evaluación reporta 60/60 en esta tarea.
- Activación de acciones con efectos secundarios (`send_agent`, `run_cli`): se puede exigir confirmación únicamente cuando el token de salida pertenece a las dos acciones de riesgo, con recall reportado del 100 % (72/72) y FPR del 0,00 %.
- Clasificación de tickets de soporte en japonés e inglés: definiendo 4-16 etiquetas en `[CHOICES]`, el modelo enruta el mensaje a facturación, reembolso, error, petición de funcionalidad, etc., con latencia sub-100 ms y sin coste de red.
- Desambiguación búsqueda semántica vs búsqueda exacta: con el marcador de origen de entrada y la selección, el enrutador decide si la petición es de coincidencia exacta de identificadores o de consulta por significado, un caso de frontera donde la model card reporta 100 % (40/40).
- Clasificación de contenidos en local con requisitos de privacidad: al no salir datos del equipo, sirve para triar correos o logs en entornos sin conexión.
- Pruebas de UI y evaluación comparativa de enrutadores: la salida de un token hace trivial comparar renombre de acciones, medir latencia y verificar regresiones con sufijos de evaluación propios.

## Benchmarks y rendimiento

La model card publica métricas internas (suite propia de 600 ítems) comparando v2 y v1.2; no hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) publicados para este modelo.

| Métrica | v2 (Q4_K_M, 16L) | v1.2 (Q4_K_M) |
|---|---|---|
| Tamaño del fichero | 163,88 MiB (171.840.224 B) | 81,66 MiB (85.622.720 B) |
| Parámetros | 276,86 M | 116,05 M |
| Latencia CPU P50 (`-ngl 0 -t 6`) | 37,01 ms | 59,41 ms |
| Latencia CPU P95 (`-ngl 0 -t 6`) | 63,76 ms | 72,66 ms |
| Suite interna 600 ítems | 97,17 % (583/600) | 87,50 % (525/600) |
| Zero-shot 100 ítems | 100/100 | no disponible en la información |
| Seguridad de comandos CLI | 60/60 | no disponible en la información |
| Hard15 | 15/15 | no disponible en la información |
| Recall de acciones con efecto secundario | 100,0 % (72/72) | 100,0 % (72/72) |
| FPR de acciones con efecto secundario | 0,00 % | 0,00 % |

Detalles adicionales de la suite v2: 100 % en frontera de selección/CLI (40/40), 100 % en rechazo de efectos secundarios (40/40) y 100 % en contrapositivo de UI (50/50). Las mediciones se hicieron solo con CPU (Windows), `llama.cpp b12818`, `-ngl 0 -t 6`.

## Requisitos de hardware

- VRAM estimada: 0 GB en configuraciones CPU (`-ngl 0`); en GPU caben los 163,88 MiB del fichero Q4_K_M más el contexto, holgadamente por debajo de 1 GB.
- RAM recomendada: entorno de ~100 MB en CPU en la configuración del README; un equipo con 2 GB de RAM es suficiente.
- GPU recomendadas: cualquier GPU con >=2 GB de VRAM es sobrada para una sola petición; el modelo está optimizado para CPU y no se han publicado cifras de rendimiento en GPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4060, integradas modernas) e incluso en Raspberry Pi / ARM con llama.cpp.
- Despliegue: llama.cpp, con `llama-server -m syki-decision-v2-16l-Q4_K_M.gguf --host 127.0.0.1 --port 8083 -ngl 0 -t 6 -np 1 -c 2048`; compatible con Ollama, TGI u otros por ser GGUF llamo-compatible (la model card solo demuestra `llama-server`).
- Latencia y throughput: P50 37,01 ms y P95 63,76 ms en CPU de 6 hilos (Windows, `llama.cpp b12818`). Throughput no publicado; con `-np 1` recomiendan una sola petición concurrente.

## Comparativa con modelos similares

No hay datos de benchmarks comparativos con modelos de la misma familia en la información disponible; la única comparación pública es interna entre v2 y v1.2.

| Modelo | Parámetros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| syki-decision v2 | 276,86 M (16L, destilado de Qwen3-0.6B) | 2048 | Enrutado de intención y seguridad de comandos, 1 token por salida | Apache 2.0 | GGUF Q4_K_M |
| syki-decision v1.2 | 116,05 M (base FunctionGemma 270M) | no disponible | Misma tarea; P50 59,41 ms y 87,50 % en suite 600 | Apache 2.0 | GGUF Q4_K_M |
| google/functiongemma-270m-it | 270 M (inferido del nombre del checkpoint) | no disponible | Function calling; modelo base de v1.2 | no disponible en la información | Safetensors (no confirmado) |
| Qwen/Qwen3-0.6B | ~600 M (28L) | no disponible | Modelo generalista; profesor de destilación | Apache 2.0 | Safetensors (no confirmado) |

Nota: la model card indica base_model google/functiongemma-270m-it y Qwen/Qwen3-0.6B; las filas de esos dos modelos son datos de referencia de su identificación, no cifras verificadas en esta ficha.

## Limitaciones y advertencias

- El modelo solo produce un token de un conjunto fijo (`0-9`, `A-F`). No genera texto explicativo ni justificación, por lo que errores de enrutado no son autodiagnosticables por el propio modelo.
- Solo cubre japonés e inglés. Otros idiomas pierden precisión; la model card no reporta métricas fuera de ja/en.
- Contexto limitado a 2048 tokens; no sirve para documentos largos ni charlas multi-turno extensas.
- Es un clasificador específico de la aplicación syki y de su esquema `[CHOICES]`, `[UI]`, `[SEL]`, `[H]`. Fuera de ese formato de prompt se comporta de forma impredecible.
- Riesgo de sobreconfianza en la clasificación: las métricas del 97,17 % proceden de una suite interna propia de 600 ítems, no de un conjunto de evaluación público independiente; la generalización a dominios nuevos no está demostrada.
- Las cifras de seguridad CLI y acciones con efecto secundario se reportan sobre un conjunto propio; conviene no confiar únicamente en el modelo como guardarraíl de producción y combinarlo con listas de permisos y confirmaciones explícitas.
- La cuantización Q4_K_M introduce pérdida de precisión respecto al checkpoint de destilación; la model card no publica métricas del modelo sin cuantizar para cuantificar esa diferencia.
- La licencia Apache 2.0 permite uso comercial, pero la base FunctionGemma de la rama v1.2 y los términos de uso de la familia Gemma no se detallan en la model card; verifica la cadena de licencias antes de redistribuir.
- El repositorio registra 1 like y 4539 descargas a 30 de diciembre de 2026; es un proyecto personal de autor único y no ha pasado por validación externa.

## Enlaces

- https://huggingface.co/youshinh/syki-decision
- https://huggingface.co/youshinh/syki-decision/blob/main/README.ja.md (README en japonés)
- https://huggingface.co/spaces/youshinh/syki-decision-demo (demo en vivo)
- https://github.com/youshinh/syki (repositorio de la aplicación)
- https://youtu.be/EKQ3n2gvK8s (vídeo de producto en inglés)
- https://youtu.be/Oflt-sd5Lps (vídeo de presentación en japonés)
- https://www.apache.org/licenses/LICENSE-2.0 (licencia referenciada)
- https://huggingface.co/Qwen/Qwen3-0.6B (modelo base, v2)
- https://huggingface.co/google/functiongemma-270m-it (modelo base, v1.2)
