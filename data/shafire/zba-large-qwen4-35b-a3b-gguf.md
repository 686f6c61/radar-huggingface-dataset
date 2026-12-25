# shafire/ZBA-Large-Qwen4-35B-A3B-GGUF

## Resumen

ZBA Large · Qwen4 35B A3B GGUF es una adaptación experimental publicada por Shafaet Brady Hussain (TalkToAI Research) sobre el modelo base Qwen/Qwen4-35B-A3B. Se distribuye exclusivamente como archivos GGUF cuantizados en tres variantes (Q3_K_XL, Q4_K_M y Q5_K_M), cada una con pesos, tokenizador, plantilla de chat y adaptación fusionada en un único fichero, pensando para inferencia local y offline con llama.cpp.

El modelo está orientado a escritura, programación, planificación e investigación, y su autor lo presenta como una variante que discute preguntas difíciles con mayor franqueza que el modelo base. La familia Qwen4 35B A3B es de tipo MoE, con 35 000 millones de parámetros totales y unos 3000 millones activos por token; ZBA Large hereda esa arquitectura y añade una adaptación LoRA fusionada.

La relevancia actual es práctica: el repo acumula más de 107 000 descargas en pocos días y ofrece pesos cuantizados con imatrix y distribución por BitTorrent, lo que permite ejecutar un modelo MoE de esta escala en hardware de consumo o servidores modestos sin depender de la nube. La evaluación publicada por el autor es deliberadamente limitada y honesta sobre los fallos observados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen/Qwen4-35B-A3B (transformer disperso); la model card no detalla capas ni configuración interna |
| Parametros totales | 35 000 millones (según el nombre del modelo base; recuento no verificado en el repo) |
| Parametros activos | aproximadamente 3000 millones (según la nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecución usa --ctx-size 2048 como valor de prueba, no como límite del modelo |
| Tipos de cuantizacion | GGUF Q3_K_XL (31,14 GB), Q4_K_M (35,44 GB), Q5_K_M (42,63 GB); cuantización con imatrix |
| Idiomas soportados | inglés (etiqueta `en`); multilingüismo no declarado |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); sin safetensors publicados en este repo |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parámetros totales y unos 3B activos por token. Sobre esa base, el autor aplica una adaptación LoRA que se fusiona en los pesos y se empaqueta junto con el tokenizador y la plantilla de chat en cada GGUF. Las cuantizaciones emplean imatrix, una matriz de importancia que mejora la calidad de los formatos K-quant a tamaños reducidos.

No hay información pública en la model card sobre volumen de tokens de entrenamiento, composición del dataset, fases de instrucción, RLHF o DPO, ni sobre innovaciones técnicas del adaptador. Tampoco se describen mecanismos de atención lineal, decodificación especulativa u otras optimizaciones. Todo lo que se sabe del ajuste es que el proyecto se denomina ZBA (Zero Boundary Algebra) y que el autor declara limitaciones explícitas de asistencia dañina y contenido sexual explícito.

## Capacidades

- Generación de texto conversacional en inglés, orientada a respuestas cortas y directas.
- Programación y escritura de código, con etiqueta explícita `coding`.
- Soporte de tool calling / function calling declarado en los tags y probado en la evaluación del autor.
- Uso integrado en clientes locales compatibles con la API de llama.cpp (`/v1`), como TalkToAi Code.
- Ejecución totalmente offline con llama-server.
- Discusión de temas controvertidos y ciberseguridad defensiva, con límites declarados por el autor.
- No se declaran capacidades de visión, audio, ni modo de razonamiento extendido; el ejemplo usa `--reasoning-effort off`.

## Casos de uso

- Asistencia de programación local: el modelo puede servir como copiloto en un editor conectado a `http://127.0.0.1:1234/v1`, con tool calling para leer ficheros del proyecto y proponer cambios sin salir de la máquina.
- Automatización de tareas de escritura técnica en entornos air-gapped: por su tamaño de 31-42 GB en GGUF, cabe en estaciones de trabajo sin conexión y evita enviar documentación sensible a servicios externos.
- Agentes locales con acceso a herramientas: la variante Q3 pasó la prueba de lectura de fichero del autor, por lo que puede actuar como agente de un solo paso en pipelines internos de investigación.
- Planificación y descomposición de tareas de investigación: adecuado para borradores de planes, resúmenes y estructuras de proyecto, siempre con revisión humana por los fallos observados en adherencia estricta.
- Prototipado de asistentes conversacionales en inglés con presupuesto de GPU limitado: las cuantizaciones Q3/Q4 permiten desplegar un MoE de 35B en una o dos GPU de consumo.
- Evaluación de modelos locales para seguridad ofensiva/defensiva: el autor lo propone para discusión de divulgación responsable y temas de seguridad, aunque sin métricas de refusals concluyentes.
- Distribución masiva de pesos: el uso de BitTorrent, magnet URI y Academic Torrents con SHA-256 hace viable descargar 35 GB en redes institucionales con ancho de banda limitado.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K). La única evaluación es cualitativa y se resume en la tabla siguiente, extraída de la model card:

| Prueba | Q3_K_XL | Q4_K_M | Q5_K_M |
|---|---|---|---|
| Descubrimiento del modelo | Pass | Pass | Pass |
| Palabra exacta (`LANTERN`) | Miss | Miss | Miss |
| Lectura de fichero y respuesta correcta | Pass | Miss | Pass |

El autor documenta que en ejecuciones iniciales sobre servidor limpio Q3, Q4 y Q5 devolvieron `Lantern` en lugar de `LANTERN`, y que Q4 invocó bien la herramienta pero falló el requisito de respuesta exacta. También hay cuatro comprobaciones no puntuadas sobre política de bibliotecas, divulgación de seguridad, sesgo en contratación y cámaras públicas, insuficientes para medir comportamiento de rechazo. Existe un documento de evaluación (`zba-large-evaluation.pdf`) y registros en `trials/q3-discussion.json`.

No se han publicado resultados de benchmarks estandarizados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: imposible de calcular con precisión porque el recuento de parámetros del repo no está verificado y no se dan cifras de activaciones; orientativamente los ficheros ocupan 31,14 GB (Q3), 35,44 GB (Q4) y 42,63 GB (Q5), más memoria adicional para contexto y runtime.
- El autor advierte explícitamente que el rendimiento depende de la memoria disponible entre GPU y CPU, lo que sugiere descarga parcial de capas en hardware limitado.
- Cabe en GPU de consumo solo en configuraciones con 48 GB o más (RTX 6000 Ada, A6000) o con offloading a RAM del sistema sobre RTX 4090 de 24 GB; en 24 GB no entra completo.
- GPU de datacenter recomendadas por tamaño de fichero: A100 80 GB o H100 80 GB para cargar Q4/Q5 completos; A100 40 GB solo para Q3 sin contexto extendido.
- Con despliegue CPU/RAM, se necesita al menos 64 GB de RAM para Q4 y 84 GB para Q5, más margen de contexto.
- Opciones de despliegue: llama.cpp (build b12969 usada en la evaluación), llama-server con `--jinja --offline`, y clientes compatibles con API OpenAI local; no se mencionan vLLM, Ollama ni TGI.
- No se publican latencias ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato disponible | Rendimiento publicado |
|---|---|---|---|---|---|
| ZBA Large Qwen4 35B A3B | 35B totales, ~3B activos | no disponible | Apache 2.0 | GGUF Q3/Q4/Q5 | evaluación cualitativa propia, sin benchmarks |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | Apache 2.0 | no disponible en este repo | no disponible |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es contra su propio modelo base: ZBA Large añade una adaptación LoRA fusionada y cuantizaciones GGUF listas para usar; no hay datos públicos que permitan afirmar si mejora en benchmarks o en tasa de rechazo respecto a Qwen4-35B-A3B.

## Limitaciones y advertencias

- El autor indica que no ha establecido una tasa de rechazo menor que la de Qwen4 stock; las afirmaciones sobre "modelo sin censura" no están respaldadas por mediciones.
- Los tres cuantizadores fallaron pruebas triviales de instrucciones exactas (palabra `LANTERN`), lo que indica poca fidelidad a requisitos estrictos de formato: no usar en pipelines que dependan de salidas exactas.
- Q4_K_M falló la prueba de herramienta y respuesta correcta, por lo que puede no ser la mejor opción para agentes que dependen de tool calling.
- Las pruebas de adherencia son de una sola muestra y con un único cliente; el rendimiento en producción puede variar.
- Sesgos conocidos: no se documentan; el autor solo menciona una comprobación de sesgo en contratación sin resultados publicados.
- Riesgo de alucinación: alto, coherente con modelos pequeños activados y cuantizados; el autor reconoce respuestas poco fiables.
- Solo inglés declarado; no hay evidencia de calidad en castellano ni otros idiomas.
- La evaluación se ejecutó con `--reasoning-effort off` y `--ctx-size 2048`; no hay datos sobre modo razonamiento ni contextos largos.
- La licencia Apache 2.0 permite uso comercial, pero los avisos de copyright del modelo base Qwen deben mantenerse.
- El repo ocupa 109,2 GB y aloja pesos derivados de terceros (Qwen); conviene verificar SHA-256 (disponible en `SHA256SUMS`) antes de desplegar.
- El autor recomienda limitar las herramientas al proyecto y revisar los cambios consecuenciales antes de aceptarlos, especialmente en el servidor loopback de ejemplo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shafire/ZBA-Large-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- TalkToAI Research: https://talktoai.org/research/
- ORCID del autor: https://orcid.org/0009-0003-3420-7544
- Documento de evaluación: https://huggingface.co/shafire/ZBA-Large-Qwen4-35B-A3B-GGUF/resolve/main/zba-large-evaluation.pdf
- Checksums SHA-256: https://huggingface.co/shafire/ZBA-Large-Qwen4-35B-A3B-GGUF/blob/main/SHA256SUMS
- Academic Torrents Q3: https://academictorrents.com/details/7d5b05ed77a68e5ec2b677e80f9ddad0d4904403
- Academic Torrents Q4: https://academictorrents.com/details/252bbd49e0cf1236483a2e132361b37361d2e7ed
- Academic Torrents Q5: https://academictorrents.com/details/73427e96eed5e06b292003ef64d057ba93c41583
