# youshinh/syki-decision

## Resumen

syki-decision es un modelo de decisión de un solo token desarrollado por youshinh, derivado mediante fine-tuning de google/functiongemma-270m-it (familia Gemma 3). No genera prosa: recibe una petición de usuario junto con contexto ligero de interfaz (selección de texto, fichero activo, estado de paneles, correcciones recientes) y emite una única elección codificada como token (`0-9`, `A-F`). Está pensado como enrutador de intenciones para la aplicación de escritorio syki.

El modelo resuelve tres tareas de enrutamiento: clasificación de intención de escritorio en 8 vías (Q&A, edición de notas, diagramas, búsqueda semántica/exacta, despacho a agente de código, ejecución de CLI, infografías), clasificación de seguridad de comandos CLI en 3 vías (seguro/confirmar/bloquear) y clasificación personalizada zero-shot de hasta 16 opciones dinámicas. Su relevancia práctica reside en la latencia: unos 60 ms de mediana en CPU sin GPU, con un peso de 81,66 MiB en cuantización Q4_K_M.

La arquitectura es un transformer decoder de la familia Gemma 3, con el vocabulario recortado a 24.576 tokens (desde el original de FunctionGemma 270M) y 116.054.656 parámetros totales. Se distribuye únicamente en formato GGUF para llama.cpp, con licencia Gemma, y soporta japonés e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (familia Gemma 3, derivado de FunctionGemma 270M) |
| Parametros totales | 116.054.656 (vocabulario recortado a 24.576 tokens) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens (configuración de referencia en llama-server con `-c 2048`) |
| Tipos de cuantizacion | Q4_K_M (única publicada en el repo) |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano en disco | 81,66 MiB (85.622.720 bytes) en Q4_K_M |
| Modelo base | google/functiongemma-270m-it |
| Version | v1.2 |
| Libreria | gguf / llama.cpp |
| Descargas | 2.807 |
| Likes | 1 |

## Arquitectura y entrenamiento

El modelo parte de FunctionGemma 270M, un transformer decoder de la familia Gemma 3. El proceso de adaptación incluye un recorte del vocabulario a 24.576 tokens con cierre de merges BPE, lo que reduce el total a 116,05M de parámetros y baja el tamaño del checkpoint. Sobre esa base se aplicó un fine-tuning con 17.246 ejemplos de enrutamiento en japonés e inglés, cubriendo tareas de 1 a 16 opciones. Posteriormente se cuantizó a Q4_K_M para llama.cpp.

La innovación principal no es arquitectónica sino de formato y uso: el modelo está diseñado para emitir exactamente un token mediante `/v1/completions` con `max_tokens: 1` y `temperature: 0.0`, lo que elimina la generación autoregresiva larga y reduce la latencia a decenas de milisegundos. El prompt sigue una estructura `<DECIDE>` con bloques `[CHOICES]`, `[UI]`, `[SEL]`, `[H]` y `[Q]`, y el autor recomienda restringir la salida con una gramática GBNF de un token (por ejemplo, `root ::= [0-3]`) para clasificación personalizada. No se documentan detalles sobre RLHF o DPO en la información disponible.

## Capacidades

- Clasificación de intención de escritorio en 8 vías: `ask_ai`, `edit_note`, `diagram`, `search_semantic`, `search_grep`, `send_agent`, `run_cli`, `infographic`.
- Clasificación de seguridad de comandos CLI en 3 vías: seguro, confirmar, bloquear.
- Clasificación personalizada zero-shot con hasta 16 opciones dinámicas (tokens `0-9` y `A-F`).
- Enrutamiento sensible al contexto de interfaz: selección de texto, fichero activo, estado de paneles y presencia de agente.
- Uso de correcciones recientes del usuario mediante el bloque `[H]` para ajustar fronteras de clasificación.
- Soporte bilingüe japonés-inglés.
- Salida de un único token, apta para integración como router determinista.
- No soporta generación de prosa, razonamiento multi-paso libre ni instrucciones generales complejas (fuera de alcance según el autor).

## Casos de uso

- Enrutamiento de intenciones en aplicaciones de escritorio: el modelo recibe la petición del usuario y el estado de la UI y devuelve una acción entre 8 posibles, permitiendo que la aplicación despache la operación correcta sin un LLM generativo grande.
- Pasarela de seguridad para comandos CLI: antes de ejecutar un comando de shell, el modelo lo clasifica como seguro, a confirmar o bloqueado, con una recall del 100% en acciones de alto impacto según la suite interna del autor.
- Clasificación de tickets de soporte zero-shot: con hasta 16 categorías definidas en `[CHOICES]`, se puede etiquetar una consulta (facturación, reembolso, bug, petición de funcionalidad) en una sola pasada y en CPU.
- Filtrado previo en pipelines de agentes: decidir si una tarea debe despacharse a un agente de código (`send_agent`) o resolverse localmente, evitando costes de invocación innecesarios.
- Enrutamiento de búsqueda: distinguir entre búsqueda semántica sobre notas y búsqueda exacta por identificador, nombre de fichero o código de error, mejorando la precisión del recuperador.
- Despliegue local y offline en equipos sin GPU: con ~100 MB de RAM y latencia P50 de ~59 ms, es viable en portátiles y entornos air-gapped donde no se puede llamar a un servicio en la nube.
- Corrección adaptativa de enrutamiento: usar el bloque `[H]` con correcciones previas del usuario para ajustar las fronteras de clasificación sin reentrenar el modelo.

## Benchmarks y rendimiento

| Metrica | Resultado | Descripcion |
|---|---|---|
| Latencia CPU P50 (`-ngl 0 -t 6`) | 59,41 ms | Suite E2E de enrutamiento y latencia, solo CPU, Windows, llama.cpp b12818 |
| Latencia CPU P95 | 72,66 ms | Misma suite |
| Multi-scenario E2E (41 casos) | 90,2% (37/41) | Flujos completos de aplicación, incluye 16 opciones personalizadas; +26,8 pts frente a v1.1 (63,4%) |
| Multi-scenario E2E con reglas de app (35 casos) | 100,0% (35/35) | Con reglas de aplicación añadidas |
| Suite interna de 600 items | Macro-F1 core 92,26% (525/600 = 87,50%) | 100% en frontera selección/CLI, rechazo de efectos secundarios y cambio de estado de UI |
| Recall de efectos secundarios | 100,0% (72/72) | Sin detecciones perdidas en `send_agent` y `run_cli` |
| Tamano del modelo | 81,66 MiB | Q4_K_M |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en CPU consume aproximadamente 100 MB de RAM según el autor.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU (`-ngl 0`).
- Cabe en cualquier GPU consumer, pero su uso previsto es CPU-only.
- Opciones de despliegue: llama.cpp mediante `llama-server` (configuración de referencia: `-ngl 0 -t 6 -np 1 -c 2048`), endpoints compatibles con `/v1/completions`.
- Latencia: P50 de 59,41 ms y P95 de 72,66 ms en CPU Windows con llama.cpp b12818 y 6 hilos.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| syki-decision v1.2 | 116,05M | 2.048 | GGUF Q4_K_M | Gemma | Router de 1 token, 8/3/16 vías, ja/en |
| google/functiongemma-270m-it | ~270M | no disponible | safetensors | Gemma | Modelo base de function calling |
| LLM generativos pequeños (p. ej. Gemma 3 270M) | ~270M | no disponible | safetensors, GGUF | Gemma | Generación de texto general |

La comparativa con alternativas específicas de enrutamiento de un token no está disponible en la información proporcionada. Frente a su modelo base, syki-decision reduce el vocabulario y el tamaño, y especializa la salida a una única elección, a costa de perder capacidad de generación libre.

## Limitaciones y advertencias

- Modelo especializado: no sigue instrucciones generales ni genera prosa; su uso fuera del enrutamiento estructurado `<DECIDE>` no está soportado.
- Contexto limitado a 2.048 tokens en la configuración de referencia.
- Solo soporta japonés e inglés; no hay evidencia de rendimiento en castellano.
- Licencia Gemma Terms of Use: existen restricciones y obligaciones específicas para uso comercial que deben revisarse antes de desplegar en producción.
- Riesgo de alucinación bajo en la tarea de clasificación, pero las fronteras entre categorías pueden desviarse si las descripciones de `[CHOICES]` son ambiguas.
- El autor recomienda restringir la salida con gramática GBNF de un token para clasificación personalizada; sin ella, la salida podría no ser válida.
- Solo se publica una cuantización (Q4_K_M); no hay versiones de mayor precisión en el repo.
- Los benchmarks son internos del autor y no han sido validados de forma independiente.
- El modelo está acoplado al diseño de la aplicación syki; las 8 acciones integradas son específicas de ese producto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youshinh/syki-decision
- README en japonés: https://huggingface.co/youshinh/syki-decision/blob/main/README.ja.md
- Demo en vivo: https://huggingface.co/spaces/youshinh/syki-decision-demo
- Repositorio GitHub: https://github.com/youshinh/syki
- Vídeo de producto (EN): https://youtu.be/EKQ3n2gvK8s
- Vídeo de presentación (JA): https://youtu.be/Oflt-sd5Lps
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
