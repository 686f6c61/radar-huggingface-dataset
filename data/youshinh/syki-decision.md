# youshinh/syki-decision

## Resumen

syki-decision es un modelo de decisión (router) de muy pequeño tamaño, derivado por fine-tuning de google/functiongemma-270m-it (familia Gemma 3) y publicado por el desarrollador youshinh. Su propósito no es generar texto libre, sino leer una petición del usuario junto con un contexto ligero de interfaz (texto seleccionado, fichero activo, estado del panel lateral, correcciones recientes) y emitir un único token de elección entre `0-9` y `A-F`. De este modo resuelve el problema del enrutamiento de intenciones y la clasificación de comandos con una latencia mínima y sin salir del dispositivo.

El modelo se distribuye cuantizado en `Q4_K_M` para llama.cpp, con un tamaño de 81,66 MiB (85.622.720 bytes) y unos 116,05 millones de parámetros tras recortar el vocabulario del modelo base a 24.576 tokens. Está pensado para ejecutarse íntegramente en CPU, con una latencia P50 de 59,41 ms y P95 de 72,66 ms en la suite del autor, lo que lo hace adecuado para aplicaciones de escritorio que necesitan clasificar acciones en tiempo real sin depender de la nube.

Es relevante porque cubre tres tareas de enrutamiento listas para usar: enrutamiento de intenciones de escritorio en 8 vías, clasificación de seguridad de comandos CLI en 3 vías (seguro, confirmar, bloquear) y clasificación personalizada zero-shot de hasta 16 opciones dinámicas. Todo ello con un consumo de memoria en torno a 100 MB de RAM y soporte para japonés e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Gemma 3 / FunctionGemma 270M) |
| Parametros totales | 116.054.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (valor de `-c` en el ejemplo de despliegue) |
| Tipos de cuantizacion | Q4_K_M (única publicada en el repo) |
| Idiomas soportados | ja, en |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de google/functiongemma-270m-it, un transformer decoder-only de la familia Gemma 3 orientado a function calling. El autor aplica un recorte de vocabulario a 24.576 tokens con cierre de merges BPE, lo que reduce el total a 116,05 millones de parámetros y permite empaquetar el modelo en 81,66 MiB tras cuantización `Q4_K_M`. El fine-tuning se realizó sobre 17.246 ejemplos de enrutamiento en japonés e inglés, cubriendo escenarios de 1 a 16 opciones de elección.

La innovación principal no está en la arquitectura, sino en el formato de prompt estructurado `<DECIDE>`, que combina bloques `[CHOICES]` (descripción de cada opción), `[UI]` (estado de la interfaz), `[SEL]` (fragmento seleccionado) y `[H]` (correcciones recientes del usuario). El modelo emite exactamente un token mediante `/v1/completions` con `max_tokens: 1` y `temperature: 0.0`, y el autor recomienda restringir la salida con una gramática GBNF de un token (por ejemplo `root ::= [0-3]`) para clasificación personalizada. El ajuste de fronteras de clasificación se hace modificando las descripciones de `[CHOICES]` y los ejemplos de `[H]`, no mediante prompts de sistema libres. El autor indica que el seguimiento de instrucciones generales y las reglas multipaso complejas quedan fuera del alcance del modelo.

## Capacidades

- Enrutamiento de intenciones de escritorio en 8 vías: `ask_ai`, `edit_note`, `diagram`, `search_semantic`, `search_grep`, `send_agent`, `run_cli`, `infographic`.
- Clasificación de seguridad de comandos CLI en 3 vías: seguro, confirmar, bloquear.
- Clasificación personalizada zero-shot de hasta 16 opciones dinámicas (tokens `0-9` y `A-F`).
- Salida determinista de un único token, apta para integración directa en pipelines de decisión.
- Uso de contexto de interfaz (`[UI]`) y correcciones del usuario (`[H]`) para ajustar la decisión.
- Capacidades multilingües limitadas a japonés e inglés.
- No soporta tool calling generativo, agentes multipaso ni razonamiento extendido: su función es exclusivamente clasificar y enrutar.

## Casos de uso

- Enrutamiento de acciones en aplicaciones de escritorio: la app envía la consulta del usuario junto con el estado `[UI]` y el modelo devuelve en unos 60 ms en CPU qué acción ejecutar (responder, editar nota, buscar, lanzar agente, etc.), sin coste de red.
- Clasificación de seguridad de comandos de terminal: antes de ejecutar un comando shell, el modelo lo etiqueta como seguro, a confirmar o bloqueado, con una recall del 100% en acciones de alto impacto según el autor.
- Triaje de soporte al cliente: con clasificación zero-shot de hasta 16 categorías (facturación, reembolso, bug, petición de funcionalidad, etc.), el modelo asigna tickets a la cola correcta en local.
- Asistentes de escritura con detección de selección: cuando hay texto seleccionado (`sel=1`), el router decide si la intención es reescribir, resumir, traducir o dar formato, pasando el fragmento en `[SEL]`.
- Búsqueda inteligente en notas: distingue entre búsqueda semántica (`search_semantic`) y búsqueda exacta de identificadores o códigos de error (`search_grep`), mejorando la precisión del recuperador.
- Despacho a agentes de código: decide cuándo una petición debe enviarse a un agente externo (`send_agent`) frente a una respuesta directa, con rechazo explícito de efectos secundarios no deseados.
- Filtrado previo en pipelines de CI/CD o herramientas internas: clasificación rápida y local de intenciones o comandos antes de invocar modelos mayores, reduciendo coste y latencia.

## Benchmarks y rendimiento

| Metrica | Resultado | Descripcion |
|---|---|---|
| Tamano del modelo (Q4_K_M) | 81,66 MiB (85.622.720 B) | 116,05M parametros con vocabulario de 24.576 tokens |
| Latencia CPU P50 (`-ngl 0 -t 6`) | 59,41 ms | Suite de enrutamiento y latencia E2E en Windows, llama.cpp b12818 |
| Latencia CPU P95 | 72,66 ms | Igual que la anterior |
| Suite E2E multi-escenario (41 casos) | 90,2% (37/41) | Flujos de app completos, incluye 16 opciones personalizadas |
| Suite E2E con reglas de app (35 casos) | 100,0% (35/35) | Mejora de +26,8 pt frente a v1.1 (63,4%) |
| Suite interna de 600 items | Macro-F1 core 92,26% (525/600 = 87,50%) | 100% en frontera seleccion/CLI, rechazo de efectos secundarios y cambio de estado de UI |
| Recall de efectos secundarios | 100,0% (72/72) | Cero detecciones perdidas en `send_agent` y `run_cli` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en CPU consume en torno a 100 MB de RAM con `Q4_K_M`.
- GPU recomendadas: no aplica; el modelo está diseñado para ejecución exclusiva en CPU (`-ngl 0`).
- Cabe en cualquier equipo consumer, incluidos portátiles de gama baja y sistemas embebidos con ~100 MB de RAM libre.
- Despliegue mediante `llama-server` de llama.cpp (probado con b12818); también es compatible con otros frontends de llama.cpp.
- Ejemplo de arranque: `llama-server -m syki-decision-v1.2-Q4_K_M.gguf --host 127.0.0.1 --port 8083 -ngl 0 -t 6 -np 1 -c 2048`.
- Latencia: P50 59,41 ms y P95 72,66 ms en CPU con 6 hilos.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| syki-decision (este) | 116,05M | 2.048 | Router de 1 token, CPU-only | Gemma Terms of Use | GGUF en Hugging Face |
| google/functiongemma-270m-it | ~270M | no disponible | Function calling generativo | Gemma Terms of Use | Hugging Face |
| google/gemma-3-270m | ~270M | no disponible | Modelo generalista pequeño | Gemma Terms of Use | Hugging Face |

La comparativa se limita al modelo base y a su variante generalista de la misma familia; no se dispone de datos de benchmarks comparables entre ellos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo conversacional ni de generación de texto: solo emite un token de elección y no sigue instrucciones generales ni reglas multipaso complejas.
- Riesgo de alucinación bajo en el sentido generativo, pero puede clasificar erróneamente ante entradas ambiguas o fuera de las categorías de entrenamiento.
- Contexto limitado a 2.048 tokens; no apto para entradas largas.
- Idiomas limitados a japonés e inglés; el rendimiento en castellano no está documentado.
- Licencia Gemma Terms of Use: revisar las restricciones de uso comercial y las obligaciones de atribución antes de desplegar en producción.
- El ajuste de fronteras de clasificación debe hacerse mediante descripciones en `[CHOICES]` y ejemplos en `[H]`, no con prompts de sistema; un uso inadecuado degrada la precisión.
- Se recomienda constreñir la salida con gramática GBNF de un token para evitar salidas fuera del conjunto de opciones.
- Los benchmarks publicados son internos del autor y no han sido validados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youshinh/syki-decision
- Repositorio del proyecto syki: https://github.com/youshinh/syki
- Vídeo de presentación (EN): https://youtu.be/EKQ3n2gvK8s
- Vídeo de presentación (JA): https://youtu.be/Oflt-sd5Lps
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Fichero de pesos: https://huggingface.co/youshinh/syki-decision/resolve/main/syki-decision-v1.2-Q4_K_M.gguf
