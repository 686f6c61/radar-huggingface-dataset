# webmp3/Sakura-DeepSeek-V4.1-Flash-1214-Unsloth-UD-IQ2_XXS-Engram-Q3_K-GGUF

## Resumen

Sakura es una cuantizacion GGUF comunitaria del modelo DeepSeek-V4.1-Flash-1214, un modelo hibrido de generacion de texto con 748.494.643.824 parametros (unos 748,5 B) desarrollado originalmente por DeepSeek. La release combina los ficheros UD-IQ2_XXS de Unsloth con una tabla de busqueda (lookup table) Q3_K recuperada del repositorio de merve, reduciendo el conjunto total de 300,5 GB a 249,8 GB. No es una release oficial: el autor (webmp3) declara explicitamente que no ha ejecutado el modelo con estos ficheros, solo ha verificado integridad, estructura y muestras de filas.

El modelo base esta disenado para tareas agenticas y de razonamiento de nivel alto (Terminal-Bench, OSWorld, razonamiento matematico), y esta cuantizacion busca hacerlo viable en maquinas de 192 GB de VRAM o sistemas con GPU consumer mas RAM de sistema abundante. La tabla de busqueda se lee desde SSD durante la inferencia, por lo que requiere almacenamiento NVMe rapido. Solo soporta texto (sin proyector de vision) e idiomas ingles y chino.

La relevancia de esta release es practica: permite probar un modelo de casi 750 B en hardware no enterprise mediante llama.cpp a partir del 26 de octubre de 2026, a cambio de una perdida de calidad por compresion muy agresiva (IQ2_XXS) que el autor no ha medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida (tag `hybrid`; detalles internos no disponibles) |
| Parametros totales | 748.494.643.824 (~748,5 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor de ejemplo en el comando de llama-server, `-c 32768`) |
| Tipos de cuantizacion | UD-IQ2_XXS (pesos) + Q3_K (tabla de busqueda Engram) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (6 particiones) |
| Tamano del repo | 249,8 GB |
| Pesos en memoria de GPU | 164,6 GB (153,3 GiB), mas contexto y buffers |
| Tabla de busqueda | 84,5 GB, en SSD |

## Arquitectura y entrenamiento

La model card solo etiqueta el modelo como `hybrid`, sin detallar si combina atencion con SSM, MoE u otro mecanismo. Los metadatos del Hub indican 748.494.643.824 parametros totales, y el texto de la release menciona "expertos" (con `--n-cpu-moe 40` todos los expertos, unos 157 GB, permanecen en RAM), lo que sugiere una arquitectura con componentes tipo mezcla de expertos, aunque el numero de parametros activos no se publica en la informacion disponible.

No hay datos en la informacion proporcionada sobre tokens de entrenamiento, composicion del dataset, ni si se empleo RLHF o DPO. La cuantizacion en si no implica reentrenamiento: la release copia byte a byte las filas de la tabla Q3_K de merve sobre el layout de los ficheros UD-IQ2_XXS de Unsloth, sin re-cuantizar ni aplicar matriz de importancia (imatrix) adicional en este paso. El autor verifico 48 filas muestreadas con una diferencia RMS relativa maxima de 0,17476 (limite 0,3).

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento agentico de multiples pasos: el modelo base puntua alto en Terminal-Bench 4.1, Terminal-Bench Science 0.1, SWE-sweep y OSWorld V2.1.
- Razonamiento matematico avanzado (THU-ResearchMath en los benchmarks del modelo original).
- Ejecucion de tareas en terminal y entornos de escritorio (OSWorld, Terminal-Bench).
- Capacidades conversacionales (tag `conversational`) y compatibilidad con endpoints (`endpoints_compatible`).
- Compatibilidad con plantilla Jinja (`--jinja` en llama-server), lo que habilita tool calling segun la plantilla del modelo base; no se detalla en la informacion disponible.
- Solo texto: no incluye proyector de vision.
- Etiquetas think: no mencionadas en la informacion disponible; la model card no las referencia.

## Casos de uso

- Automatizacion de tareas de terminal: el modelo base obtiene 61,1 en Terminal-Bench 4.1, por lo que puede usarse como agente que ejecuta comandos y resuelve tareas de sistema en un entorno controlado; la cuantizacion IQ2_XXS permite levantarlo en un servidor con 2x RTX PRO 6000.
- Agentes de escritorio: con 83,3 en OSWorld V2.1 (subconjunto offline oficial de 82 tareas), es adecuado para pilotar interfaces graficas mediante herramientas, siempre que se valide la degradacion por cuantizacion.
- Razonamiento matematico y cientifico asistido: 65,7 en THU-ResearchMath y 46,5 en Terminal-Bench Science 0.1 lo hacen util para prototipos de investigacion que requieren razonamiento simbolico y verificacion en terminal.
- Evaluacion de modelos en hardware limitado: con `--n-cpu-moe 40` y 192 GB de RAM mas una GPU de 24 GB, investigadores pueden correr un modelo de 748 B para comparar comportamiento frente a versiones menos comprimidas.
- Generacion de codigo en pipelines internos: el modelo soporta conversacion multi-turno con 32.768 tokens de contexto y plantilla Jinja, integrable en llama-server como backend compatible con API OpenAI.
- Documentacion tecnica bilingue en/zh: adecuado para equipos que trabajan con documentacion en ingles y chino, generando resumenes y traducciones tecnicas.
- Prototipado de agentes con tool calling: la compatibilidad con `--jinja` y `endpoints_compatible` facilita conectar herramientas externas, aunque la fiabilidad debe medirse en la version cuantizada.

## Benchmarks y rendimiento

Resultados publicados por DeepSeek para el modelo original (no medidos sobre estos ficheros GGUF):

| Benchmark | DeepSeek-V4.1-Flash-1214 | DeepSeek-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3* | 74,9* | 80,0 | 79,6 | 75,5* | 87,2* |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

*Subconjunto offline oficial de 82 tareas. El autor indica que la compresion fuerte reduce la calidad, pero no ha medido cuanto. No hay datos de velocidad ni de perplejidad para estos ficheros.

## Requisitos de hardware

- VRAM estimada: 164,6 GB (153,3 GiB) de pesos en GPU, mas contexto y buffers. Los expertos (~157 GB) pueden mantenerse en RAM con `--n-cpu-moe 40`, dejando unos 7,2 GiB de pesos en la tarjeta.
- Espacio en disco: 249,8 GB para los 6 ficheros; la tabla de busqueda (84,5 GB) se lee desde SSD durante la inferencia, por lo que se recomienda NVMe rapido.
- GPU recomendadas: 2x RTX PRO 6000 (192 GB) funciona; tambien una GPU de 24 GB combinada con 192 GB de RAM (la mayoria de expertos en RAM).
- Configuraciones que no caben: 24 GB + 128 GB de RAM (ligeramente insuficiente); Strix Halo o DGX Spark con 128 GB (los pesos superan la memoria); Mac de 192 GB solo ajustando el limite con `iogpu.wired_limit_mb`.
- Despliegue: llama.cpp (build del 26 de octubre de 2026 o posterior, primera con soporte para este modelo) mediante `llama-server` con `--jinja -c 32768 --temp 1.0 --top-p 1.0`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; no se han probado inferencias completas sobre estos ficheros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| DeepSeek-V4.1-Flash-1214 (original) | 748,5 B | no disponible | Terminal-Bench 4.1: 61,1; OSWorld: 83,3 | MIT | Hugging Face (oficial) |
| DeepSeek-V4.1-Flash-1214 UD-IQ2_XXS (Unsloth) | 748,5 B | 32.768 | No medido en la info | MIT | GGUF, 300,5 GB con tabla propia |
| Sakura UD-IQ2_XXS + Engram Q3_K | 748,5 B | 32.768 | No medido en la info | MIT | GGUF, 249,8 GB |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | Terminal-Bench 4.1: 39,2; OSWorld: 74,9 | no disponible | mencionado en benchmarks |

La alternativa mas directa es la release de Unsloth (300,5 GB), mas grande pero sin la tabla Q3_K reducida; Sakura ahorra 50,7 GB a cambio de una tabla de menor precision. El uso de parametros activos y contexto de los modelos comparados no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No probado por el autor: no se ha ejecutado inferencia completa ni medido calidad o velocidad sobre estos ficheros; solo se verifico integridad, estructura y filas muestreadas.
- Degradacion por cuantizacion IQ2_XXS: es una de las cuantizaciones mas agresivas disponibles; la tabla Q3_K reduce ademas precision. El efecto sobre calidad es desconocido y puede ser significativo.
- Riesgo de alucinacion: inherente al modelo base en tareas abiertas; no hay evaluacion de alucinacion en la informacion disponible.
- Idiomas limitados a en y zh; el rendimiento en castellano no esta documentado.
- Solo texto: sin vision ni audio (no incluye proyector de vision).
- Dependencia de hardware: requiere 192 GB de VRAM o RAM combinada de altas prestaciones y SSD NVMe rapido; no cabe en configuraciones de gama consumer tipicas.
- Build especifico: necesita llama.cpp del 26 de octubre de 2026 o posterior; versiones anteriores no cargaran el modelo.
- Atribucion: MIT, pero el autor debe conservar la atribucion de DeepSeek, Unsloth y merve.
- La tabla de busqueda reside en SSD: un almacenamiento lento degradara severamente el throughput.

## Enlaces

- Hugging Face: https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1214-Unsloth-UD-IQ2_XXS-Engram-Q3_K-GGUF
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Backbone Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Fuente de la tabla: https://huggingface.co/merve/DeepSeek-V4.1-Flash-1214-GGUF
