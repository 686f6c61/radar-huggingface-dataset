# yomgui1/GLM-5.3-Flash-Basalt

## Resumen

GLM-5.3-Flash-Basalt es un artefacto de pesos publicado en Hugging Face por el usuario yomgui1 bajo licencia MIT. Segun la model card, se trata de una variante BF16 derivada del modelo GLM-5.3-Flash, distribuida originalmente por unsloth en formato GGUF y BF16. El repositorio ocupa 7,9 GB, lo que resulta coherente con un modelo de aproximadamente 4 mil millones de parametros en precision BF16 (2 bytes por parametro), aunque el numero exacto de parametros no se declara explicitamente en la informacion disponible.

La model card no describe el modelo en terminos funcionales: no incluye arquitectura, contexto, idiomas, ni casos de uso. El contenido se limita a un informe de evaluacion de perplejidad. Concretamente, se reporta una perplejidad base de 3,2276 medida con llama.cpp sobre todas las posiciones, y de 3,2260 medida con la herramienta tools/ppl_gate.py sobre las filas puntuadas. La evaluacion se realizo sobre wikitext-2 (wiki.test.raw), con 100 fragmentos de 512 tokens, lo que suma 25.500 filas puntuadas.

El interes de esta ficha es limitado pero concreto: sirve como referencia de un checkpoint BF16 con una medicion de perplejidad reproducible y un hash sha256 publicado (374d93d6e2719f2de50cfb0076d2c040f9039f1ad6fb0e029cf8bc073f98de48). No hay informacion sobre rendimiento en tareas, alineamiento, ni calidad conversacional. Cualquier uso en produccion requeriria validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no la describe; el nombre sugiere la familia GLM, sin confirmar) |
| Parametros totales | no disponible (el tamano del repo, 7,9 GB en BF16, es compatible con ~4 mil millones de parametros, pero no se declara) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en este repositorio; el autor referencia una version GGUF de unsloth, cuantizaciones concretas no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | BF16 (safetensors presumiblemente, no confirmado); existe variante GGUF en el repositorio de unsloth referenciado |

## Arquitectura y entrenamiento

No disponible. La model card no documenta la arquitectura del modelo base GLM-5.3-Flash, ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras etapas de alineamiento. El unico dato tecnico verificable es que este repositorio contiene pesos en BF16 derivados de la distribucion de unsloth.

La informacion de evaluacion indica el procedimiento de medicion: llama-perplexity con los parametros -c 512, -b 2048, -ub 2048, -ngl 2 y --n-cpu-moe 99. El flag --n-cpu-moe sugiere una arquitectura con componentes de mezcla de expertos (MoE) descargados a CPU, aunque no se confirma el numero de expertos ni los parametros activos. Esta inferencia es tentativa y no debe tomarse como especificacion confirmada.

## Capacidades

- No se documentan capacidades funcionales en la informacion disponible.
- No hay confirmacion de soporte de generacion de codigo, matematicas, vision, audio ni modo de razonamiento extendido.
- No hay confirmacion de tool calling ni function calling.
- No hay confirmacion de capacidades de agente o razonamiento multi-paso.
- El unico dato objetivo es la perplejidad sobre wikitext-2 en ingles, lo que sugiere competencia en modelado de lenguaje en ese dominio, sin garantias sobre otras tareas.

## Casos de uso

- Evaluacion de perplejidad como referencia: el checkpoint sirve para reproducir la medicion publicada (PPL 3,2276 en llama.cpp) y comparar variantes de cuantizacion o ajustes de inferencia contra una linea base BF16 verificable por hash.
- Verificacion de integridad de pesos: el sha256 publicado permite comprobar que los pesos descargados coinciden con los evaluados, util en pipelines de auditoria de modelos.
- Investigacion sobre cuantizacion: al existir una version GGUF del mismo modelo base, este BF16 actua como referencia de alta precision para medir la degradacion introducida por cuantizaciones de menor bit.
- Pruebas de infraestructura de inferencia: el tamano de 7,9 GB permite validar despliegues en llama.cpp con descarga de capas MoE a CPU (--n-cpu-moe), util para entornos con VRAM limitada.
- Fines educativos: como ejemplo de model card centrada en metricas de evaluacion reproducibles en lugar de descripciones funcionales.
- Base para validacion propia: cualquier equipo que quiera usar la familia GLM-5.3-Flash debe ejecutar su propia bateria de tareas, ya que este repositorio no aporta evidencia al respecto.

## Benchmarks y rendimiento

| Metrica | Valor | Metodo |
|---|---|---|
| Perplejidad (todas las posiciones) | 3,2276 | llama.cpp, wikitext-2, 100 chunks de 512 tokens |
| Perplejidad (filas puntuadas) | 3,2260 | tools/ppl_gate.py |
| Filas puntuadas | 25.500 | 100 chunks x 512 tokens |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos BF16 ocupan 7,9 GB; la inferencia completa en GPU requiere al menos ese espacio mas overhead de contexto y cache KV, por lo que se recomienda 12-16 GB de VRAM para contextos moderados.
- El procedimiento de evaluacion publicado usa -ngl 2 con --n-cpu-moe 99, es decir, solo 2 capas en GPU y el resto de componentes MoE en CPU, lo que permite ejecucion en equipos con VRAM muy limitada a costa de latencia.
- GPU consumer: cabe en tarjetas de 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) si se mantiene la estrategia de descarga parcial a CPU; en 24 GB (RTX 4090) es plausible una carga mayor en GPU, aunque no se documenta.
- GPU de datacenter: A100 y H100 son sobradas para el modelo completo en BF16; no hay datos de throughput publicados.
- Despliegue: llama.cpp es el runtime documentado (llama-perplexity); Ollama y vLLM no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables, ni especificaciones del modelo base que permitan establecer una comparacion rigurosa con alternativas de la misma categoria o tamano.

## Limitaciones y advertencias

- La model card no documenta sesgos, datos de entrenamiento ni procesos de alineamiento; no es posible evaluar riesgos de sesgo con la informacion disponible.
- Riesgo de alucinacion: no cuantificado; sin datos de evaluacion en tareas generativas no puede estimarse.
- No hay informacion sobre idiomas soportados; la unica evaluacion es en ingles (wikitext-2), por lo que el rendimiento en castellano es desconocido.
- La licencia MIT permite uso comercial, pero el autor del repositorio no es necesariamente el titular de los derechos del modelo base GLM-5.3-Flash; conviene verificar la licencia del modelo original antes de un uso en produccion.
- El repositorio no tiene descargas ni likes y fue creado y actualizado el mismo dia (28 de noviembre de 2026), lo que indica ausencia de validacion por parte de la comunidad.
- El flag --n-cpu-moe sugiere una arquitectura MoE, pero no se confirma; no debe asumirse sin verificar la configuracion del modelo.
- No hay garantia de que los pesos funcionen correctamente fuera del procedimiento de evaluacion descrito; se recomienda validacion propia antes de cualquier despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yomgui1/GLM-5.3-Flash-Basalt
- Repositorio de referencia citado (unsloth, GLM-5.3-Flash-GGUF/BF16): no se proporciona URL directa en la informacion disponible
- Paper, blog o demo oficiales: no disponibles
