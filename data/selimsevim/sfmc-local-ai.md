# SelimSevim/sfmc-local-ai

## Resumen

SFMC Local AI es un ajuste fino (LoRA) sobre Qwen3.5-0.8B, cuantizado a GGUF Q4_K_M, que convierte peticiones en lenguaje natural sobre Salesforce Marketing Cloud Engagement en llamadas a funciones (function calling). Lo desarrolla Selim Sevim (Redpill Linpro CX) como pieza de acompañamiento de una aplicación de escritorio de código abierto, SFMC Local AI, cuyo objetivo es la automatización de Marketing Cloud sin depender de ningún proveedor de IA externo.

El modelo no es un chat conversacional generalista: está entrenado para recibir un prompt exacto con la fecha del día, la lista de funciones disponibles y los nombres reales de la cuenta, y devolver una llamada al endpoint o recurso correspondiente (por ejemplo, crear o eliminar un envío, consultar un elemento). Esta especialización le permite alcanzar un 86,4 % de acierto íntegro (función y todos los argumentos) en su benchmark interno de 309 peticiones, frente a un 23,6 % del modelo base sin ajustar a 0,8 B de parámetros.

Es relevante ahora porque ilustra una tendencia práctica: modelos muy pequeños (sub-1B), ejecutables en cualquier portátil sin GPU dedicada, especializados en una tarea estrecha y validados por un capa de comprobación determinista. El proyecto se distribuye bajo licencia Apache 2.0, igual que el modelo base, y el autor publica también el dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), ajuste fino LoRA sobre Qwen3.5-0.8B |
| Parametros totales | No verificado (no se infiere del recuento sin verificar; el modelo base es Qwen3.5-0.8B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (ficheros de 535 MB cada uno) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |

Ficheros publicados:

| Fichero | Version | Tamano |
|---|---|---|
| `qwen3.5-0.8b-V2-s3-Q4_K_M.gguf` | V2, version estandar | 535 MB |
| `qwen3.5-0.8b-V3-Q4_K_M.gguf` | V3, mejor en copiado y peticiones multipaso | 535 MB |
| `functions-v2.json`, `functions-v3.json` | Listas de funciones asociadas | — |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B (transformer decoder-only) y se ajusta con LoRA de rango 16, alpha 32, learning rate 0,0003, 3 epocas, batch 32, y posterior fusión de adaptadores y conversión a GGUF Q4_K_M mediante llama.cpp. Se entrenaron tres semillas por versión y se seleccionó la mejor con datos de desarrollo. La versión 2 se entrenó con 8.400 ejemplos y la versión 3 con 11.400.

El dataset (`SelimSevim/sfmc-local-ai-training`) no contiene datos de clientes ni cuentas reales: todos los datos son ficticios y, según el autor, las redacciones de los ejemplos y del benchmark fueron generadas por un modelo de IA. El entrenamiento está orientado exclusivamente a la emisión de llamadas a funciones sobre la API de Salesforce Marketing Cloud Engagement (crear, consultar y eliminar elementos, entre otras), no a responder preguntas en lenguaje natural.

## Capacidades

- Generación de llamadas a funciones (function calling / tool use) sobre la API de Salesforce Marketing Cloud Engagement.
- Encadenamiento de peticiones multipaso cuando el usuario formula una solicitud compuesta.
- Interpretación del esquema de funciones proporcionado en el prompt (ficheros `functions-v2.json` y `functions-v3.json`).
- Manejo de nombres de elementos y fecha de referencia inyectados en el prompt desde la aplicación.
- Salida pensada para su validación posterior por una capa determinista que comprueba cada llamada y solicita aprobación del usuario antes de crear (una aprobación) y antes de eliminar (dos aprobaciones).
- No dispone de modo conversacional libre, generación de código general, visión, audio ni razonamiento multilingüe.

## Casos de uso

- **Automatización de operaciones en Marketing Cloud desde escritorio:** el usuario escribe en lenguaje natural una petición sobre su cuenta y el modelo devuelve la llamada de API; la aplicación la valida y la ejecuta. El modelo de 535 MB se ejecuta en local con llama.cpp, sin enviar datos de la cuenta a terceros.
- **Creación asistida de envíos y recursos:** el modelo propone la función y argumentos para crear un envío o un recurso; la aplicación exige una aprobación antes de ejecutar, reduciendo el riesgo de crear objetos no deseados.
- **Eliminación controlada con doble aprobación:** para peticiones de borrado, el modelo emite la llamada y la aplicación solicita dos confirmaciones; la V3 no propuso ningún borrado no solicitado en 150 peticiones separadas.
- **Consultas y navegación de cuenta:** en lugar de recorrer manualmente el árbol de recursos de Marketing Cloud, el usuario pide "muéstrame X" y el modelo traduce a la función de lectura correspondiente.
- **Asistente integrado en flujos MCP:** al etiquetarse con `mcp`, el modelo puede exponerse como selectos de funciones dentro de un servidor MCP local para automatizar tareas repetitivas de Marketing Automation sin salida a Internet.
- **Punto de partida para experimentos de ajuste sobre modelos sub-1B:** investigadores pueden usar el par modelo + dataset + benchmark como caso realista de especialización en una API concreta, replicando el enfoque en otros dominios (CRM, ERP, etc.).

## Benchmarks y rendimiento

Benchmark interno v1.0 con 309 peticiones (todos los datos son ficticios). "Correcto" significa función y todos los argumentos correctos:

| Modelo | Correctas | Porcentaje |
|---|---|---|
| Qwen3.5 0.8B sin ajustar | 73 / 309 | 23,6 % |
| Version 2 (Q4, con las comprobaciones de la app) | 267 / 309 | 86,4 % |
| Version 3 (version completa, con comprobaciones) | 256 / 309 | 82,8 % |
| Claude Opus 5.6 (misma entrada) | 292 / 309 | 94,5 % |

Datos adicionales aportados por el autor:

- La V3 no cumplió tres de los cinco límites fijados antes del entrenamiento; por ejemplo, acertó 33 de 52 peticiones multiparte (63 %, frente a un límite del 80 %).
- En 150 peticiones separadas, la V3 no propuso ningún borrado no solicitado.
- El fichero GGUF Q4_K_M de la V3 publicado aquí se midió solo sobre datos de desarrollo: 260 de 300, frente a 268 del modelo completo.

## Requisitos de hardware

- El tamaño de cada fichero GGUF Q4_K_M es de 535 MB, por lo que el espacio en disco necesario es mínimo.
- La VRAM/RAM requerida para inferencia no está indicada por el autor; con un modelo base de 0,8 B y cuantización de 4 bits se espera que la carga más el contexto cabiga en unos pocos GB, pero la cifra exacta no se ha publicado.
- Al no ser un modelo masivo, es ejecutable en CPU en portátiles convencionales mediante llama.cpp; por tanto, cabe en GPUs de consumo, aunque el autor no detalla cifras ni modelos de GPU concretos.
- Despliegue: llama.cpp (formato nativo del repo). No hay información sobre soporte de vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se identifican modelos directamente comparables en la información proporcionada (no es un modelo generalista sino un ajuste fino específico de Marketing Cloud). En la tabla de benchmarks se compara con el modelo base sin ajustar y con Claude Opus 5.6 sobre la misma tarea.

| Modelo | Parametros | Contexto | Rendimiento en la tarea SFMC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SFMC Local AI V2 (Q4) | Base 0,8 B | No disponible | 86,4 % (267/309) | Apache 2.0 | GGUF en Hugging Face |
| SFMC Local AI V3 (Q4) | Base 0,8 B | No disponible | 82,8 % (256/309) en version completa | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5 0.8B sin ajustar | 0,8 B | No disponible | 23,6 % (73/309) | Apache 2.0 | Repo Qwen |
| Claude Opus 5.6 | No disponible | No disponible | 94,5 % (292/309) | Propietaria | API Anthropic |

## Limitaciones y advertencias

- No es un modelo conversacional: los textos del prompt, la fecha y los nombres de cuenta deben coincidir con los de su entrenamiento (construidos por `app/core/prompt-v2.ts`). Con otro prompt, los resultados son pobres.
- No debe ejecutarse ninguna llamada del modelo sin comprobación previa: el modelo puede proponer el elemento equivocado o un borrado. La aplicación debe validar cada llamada y pedir aprobación explícita (una antes de crear, dos antes de eliminar).
- Solo funciona en inglés.
- En peticiones con varios pasos puede omitir alguna parte (V3: 63 % en 52 peticiones multiparte frente al límite del 80 %).
- No calcula sumas, medias ni agregaciones numéricas por grupo.
- Los datos de entrenamiento y del benchmark fueron redactados por un modelo de IA; usuarios reales escriben de forma distinta, lo que puede degradar el rendimiento en producción.
- Todos los datos de entrenamiento y evaluación son ficticios: no hay validación con cuentas reales de Marketing Cloud.
- Uso comercial: permitido bajo Apache 2.0 (mismo licenciamiento que el modelo base). Salesforce y Marketing Cloud son marcas registradas de Salesforce, Inc.; el proyecto es independiente y no está avalado por Salesforce.
- La V3 no es la version por defecto recomendada por el autor; la opción estándar es la V2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SelimSevim/sfmc-local-ai
- Dataset de entrenamiento: https://huggingface.co/datasets/SelimSevim/sfmc-local-ai-training
- Repositorio de la aplicación: https://github.com/selimsevim/sfmc-local-ai
- Releases de la aplicación: https://github.com/selimsevim/sfmc-local-ai/releases
- Prompt de la V2: https://github.com/selimsevim/sfmc-local-ai/blob/main/app/core/prompt-v2.ts
- Documento de resultados y limitaciones: https://github.com/selimsevim/sfmc-local-ai/blob/main/docs/RESULTS.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Redpill Linpro CX: https://www.redpill-linpro.com/en/solutions/customer-experience
