# vyogotech/Vyogo-Coder-Mini-v1.1b-Ministral-3B-GGUF

## Resumen

Vyogo-Coder Mini es un modelo de generación de texto especializado en programación y uso agéntico, publicado por Vyogo Technologies como un ajuste fino (fine-tune) del modelo Ministral-3-3B-Instruct-2512 de Mistral AI. Su propósito concreto es servir como asistente de código autoalojado para el ecosistema Frappe y ERPNext, integrándose con entornos de desarrollo como OpenCode, Cline o Roo Code mediante tool calling estructurado. Se distribuye exclusivamente en formato GGUF, con dos cuantizaciones (Q4_K_M de 2,00 GiB y Q8_0 de 3,40 GiB), pensadas para ejecutarse en portátiles y GPUs de consumo.

El modelo parte de una arquitectura transformer de aproximadamente 3.429 millones de parámetros (3B) y se ha afinado con datos orientados a la generación de ediciones sobre ficheros Python, Go y Makefile, además de esquemas de herramientas compatibles con MCP. La model card declara un contexto de entrenamiento de hasta 8192 tokens para esquemas de herramientas y una configuración recomendada de `num_ctx` de 32768 en Ollama, lo que permite conversaciones multi-turno con contexto amplio en hardware modesto.

Su relevancia actual radica en dos factores: por un lado, corrige un fallo conocido del modelo base (la emisión de tabulaciones literales `0x09` dentro de JSON, que provoca errores HTTP 500 en Ollama) y, por otro, se posiciona como modelo borrador para decodificación especulativa del modelo insignia Vyogo-Coder 24B, al compartir tokenizador. La licencia Elastic 2.0 permite uso interno gratuito pero restringe la reventa como servicio gestionado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Ministral-3-3B-Instruct-2512) |
| Parámetros totales | 3.429.006.336 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Entrenado hasta 8192 tokens para esquemas de herramientas; configuración recomendada de 32768 en Ollama |
| Tipos de cuantización | Q4_K_M (2,00 GiB) y Q8_0 (3,40 GiB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Elastic License 2.0 (ELv2) |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Ministral-3-3B-Instruct-2512 de Mistral AI, un transformer denso de aproximadamente 3,4 mil millones de parámetros. Vyogo Technologies no detalla en la model card el número exacto de tokens de entrenamiento ni la composición completa del dataset, pero sí especifica que el ajuste se orientó a tres frentes: la corrección del fallo de tabulaciones en JSON del modelo base, el entrenamiento con esquemas de herramientas de OpenCode, Cline, Roo Code y MCP (hasta 8192 tokens) y una fase de Tool-DPO centrada en recuperación de errores y parada limpia (*clean-stop*).

La innovación técnica más destacable es la corrección del comportamiento del modelo base al emitir tabulaciones sin escapar dentro de cargas JSON, un problema documentado en el repositorio de Ollama (issue #20266) que provocaba respuestas HTTP 500. La model card reporta que la versión v1.3 alcanza 12/12 en su puerta de evaluación agéntica tanto en Q4_K_M como en Q8_0, con escapado correcto de `\t`. Además, el modelo se ha diseñado para compartir tokenizador con el modelo insignia Vyogo-Coder 24B, lo que le permite actuar como modelo borrador en decodificación especulativa.

## Capacidades

- Generación de código y ediciones guiadas sobre ficheros Python, Go y Makefile, con validación de sintaxis Python vía AST.
- Tool calling estructurado nativo, incluyendo la herramienta `load_skill`, con soporte para esquemas de OpenCode, Cline, Roo Code y MCP.
- Razonamiento agéntico multi-paso orientado a tareas de 1 a 4 pasos en entornos IDE.
- Recuperación de errores y parada limpia en flujos de herramientas (*error-recovery* y *clean-stop*).
- Capacidades anti-alucinación y de corrección ante instrucciones del usuario, con métricas declaradas de tasa de *gaslighting* del 0,0 %.
- Uso como modelo borrador en decodificación especulativa para Vyogo-Coder 24B.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Asistente de código autoalojado para Frappe y ERPNext: el modelo se ha afinado específicamente para este ecosistema, por lo que puede generar y editar ficheros Python y Go propios de las aplicaciones Frappe con conocimiento del framework y de sus convenciones.
- Integración en OpenCode, Cline o Roo Code: los presets incluidos en `ide-presets/` permiten conectarlo como agente de edición en el IDE, con tool calling estructurado y esquemas de hasta 8192 tokens, lo que facilita ediciones guiadas de uno a cuatro pasos.
- Edición de ficheros con tabulaciones (Makefile, Go): la corrección del escapado de `\t` en JSON evita los errores HTTP 500 que el modelo base produce en Ollama al editar este tipo de ficheros, lo que lo hace fiable en pipelines con llama.cpp u Ollama.
- Despliegue en portátiles sin GPU dedicada: con 2,00 GiB en Q4_K_M cabe en cualquier Mac M1–M4 con 8–16 GB de RAM o en CPU de portátil Windows/Linux, permitiendo un asistente de código local sin coste por token.
- Decodificación especulativa en producción: al compartir tokenizador con Vyogo-Coder 24B, puede usarse como modelo borrador para acelerar la inferencia del modelo grande en despliegues con llama.cpp, reduciendo la latencia por token generado.
- Atención al cliente técnica o soporte interno sobre documentación de ERPNext: con contexto configurable de hasta 32768 tokens en Ollama, puede gestionar conversaciones multi-turno con documentación extensa inyectada en el prompt.
- Evaluación y pruebas de agentes en CI: sus informes de evaluación en `eval_reports/` y sus checksums en `SHA256SUMS.txt` permiten reproducir la puerta agéntica de 12 casos como test de regresión en pipelines internos.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (evaluaciones propias, no benchmarks estándar de la industria):

| Métrica | v1.1b | v1.2 (Q4_K_M) | v1.3 (Q4_K_M) | v1.3 (Q8_0) |
|---|---:|---:|---:|---:|
| Puerta agéntica IDE de 12 casos (OpenCode/Cline/MCP) | — | 5/12 (41,7 %) | 12/12 (100,0 %) | 12/12 (100,0 %) |
| Tasa de *gaslighting* ante correcciones del usuario (menor es mejor) | 62,5 % (5/8) | 0,0 % (0/8) | 0,0 % (0/8) | 0,0 % (0/8) |
| Tasa de trampas de alucinación (menor es mejor) | 24,1 % (14/58) | 13,8 % (8/58) | 6,9 % (4/58) | 8,6 % (5/58) |
| Humildad, corrección y asunción de errores (sobre 20) | 40,0 % (8/20) | 55,0 % (11/20) | 45,0 % (9/20) | 60,0 % (12/20) |
| Validez AST de Python (14 tareas de código) | 14/14 (100 %) | 14/14 (100 %) | 13/14 (92,9 %) | 14/14 (100,0 %) |
| Llamadas estructuradas nativas a `load_skill` (2) | 2/2 (100 %) | 2/2 (100 %) | 2/2 (100 %) | 2/2 (100 %) |

No se han publicado resultados en benchmarks estándar de la industria (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,00 GiB en Q4_K_M y 3,40 GiB en Q8_0, más el espacio de la caché KV según el contexto configurado.
- GPU recomendadas: RTX 4050/4060, T4 o L4 para Q8_0 (6–8 GB de VRAM); cualquier GPU con 4 GB o más para Q4_K_M.
- Cabe en GPU de consumo: sí, en cualquier Mac M1–M4 con 8–16 GB de memoria unificada, en portátiles Windows/Linux con CPU y en GPUs de 4 GB o más.
- Opciones de despliegue: Ollama (`ollama pull hf.co/vyogotech/...:Q4_K_M`), llama.cpp (`llama-server` con `--jinja -fa on --ctx-size 32768 --n-gpu-layers 99`) y presets para OpenCode, Cline y Roo Code.
- Configuración recomendada en Ollama: `OLLAMA_FLASH_ATTENTION=1`, `OLLAMA_KV_CACHE_TYPE=q8_0` (evitar `q4_0` para tool calling en IDE) y `OLLAMA_NUM_PARALLEL=1`.
- Parámetros de muestreo sugeridos por el autor: `--temp 0.15 --min-p 0.01 --repeat-penalty 1.05`.
- Latencia y throughput: no disponibles de forma numérica; el autor menciona un agente OpenCode reducido de 6 herramientas para un prefill 2,5 veces más rápido en GPUs de 4 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Vyogo-Coder Mini v1.1b (este) | 3,4 B | 8192 entrenado / 32768 recomendado | Elastic 2.0 | GGUF | Código Frappe/ERPNext y agentes IDE |
| Ministral-3-3B-Instruct-2512 (base) | 3,4 B | No disponible en la información | Apache 2.0 | BF16 (y GGUF derivados) | Instrucciones generales |
| Vyogo-Coder 24B (insignia del mismo autor) | No disponible | No disponible | No disponible | No disponible | Refactorizaciones autónomas multi-fichero |

No se dispone de datos de benchmarks comparativos con otros modelos de 3B en la información proporcionada. La comparación con el modelo base es relevante porque el ajuste corrige el fallo de tabulaciones en JSON y añade entrenamiento agéntico, pero cambia la licencia de Apache 2.0 a Elastic 2.0.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de un modelo entrenado mayoritariamente en inglés, es esperable un sesgo lingüístico y cultural hacia ese idioma.
- Riesgo de alucinación: la model card reporta una tasa de trampas de alucinación del 6,9 % (Q4_K_M) y 8,6 % (Q8_0), lo que implica que sigue produciendo respuestas incorrectas en una fracción no despreciable de casos.
- La puntuación de humildad, corrección y asunción de errores es del 45,0 % en Q4_K_M, inferior al 60,0 % de Q8_0; en producción conviene usar Q8_0 si la fiabilidad conversacional es crítica.
- Limitación de idioma: solo se declara soporte de inglés (`en`); no hay evidencia de calidad en castellano.
- Restricciones de licencia: Elastic License 2.0 permite uso interno autoalojado gratuito, pero prohíbe la reventa como servicio gestionado o alojado para terceros sin licencia comercial de Vyogo Technologies.
- Los pesos en BF16, los derechos de servicio alojado comercial y el fine-tuning personalizado no están incluidos en este repositorio; requieren contacto con el autor.
- Las métricas de la model card son evaluaciones propias del autor (puerta de 12 casos, 58 trampas de alucinación), no benchmarks independientes; deben interpretarse con cautela.
- El modelo está pensado para ediciones guiadas de 1 a 4 pasos; para refactorizaciones autónomas multi-fichero el propio autor recomienda el modelo insignia de 24B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vyogotech/Vyogo-Coder-Mini-v1.1b-Ministral-3B-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Issue de Ollama sobre el fallo de tabulaciones en JSON: https://github.com/ollama/ollama/issues/20266
- Licencia Elastic 2.0: https://www.elastic.co/licensing/elastic-license
- Contacto comercial del autor: dev@vyogo.tech
