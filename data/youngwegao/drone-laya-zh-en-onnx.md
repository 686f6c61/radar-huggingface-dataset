# YoungweGao/drone-laya-zh-en-onnx

## Resumen

Drone Laya ZH-EN ONNX es un modelo de decisión ligero y bilingüe (chino e inglés) publicado por YoungweGao, afinado a partir de `convaiinnovations/laya`, que a su vez deriva de `jhu-clsp/mmBERT-base`. No es un modelo generativo de propósito general, sino un conjunto de cabezas de clasificación ("System-1") diseñadas para resolver puntos de decisión concretos dentro de un banco de trabajo de investigación llamado Drone: clasificación de capacidades, enrutado de intención, despacho de bots especialistas, control de recuperación de memoria y cribado de rutinas programadas.

El modelo se distribuye exclusivamente en formato ONNX FP16 con datos externos, pensado para inferencia en CPU sin Python mediante `onnxruntime-node` u `onnxruntime` con carga por `mmap`. El repositorio ocupa 0,4 GB y el artefacto principal (`laya.fp16.onnx` más `laya.fp16.onnx.data`) suma unos 327 MB. El vocabulario se ha podado de forma declarada como sin pérdida desde 256.000 hasta 58.724 tokens, con cobertura completa de bytes de reserva.

Su relevancia actual radica en el enfoque: en lugar de competir en razonamiento general, ofrece cabezas de decisión pequeñas y rápidas (latencia de 56 a 159 ms en tareas de ruta caliente sobre un Apple M1 Pro) que pueden integrarse en pipelines de agentes para tareas de enrutado y filtrado, reduciendo el coste de invocar modelos grandes en cada paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de mmBERT-base) con cabezas de clasificación múltiples |
| Parametros totales | no disponible (repo de 0,4 GB; artefacto ONNX de 327,47 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (ONNX); no se documentan otras |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX externo (`laya.fp16.onnx` + `laya.fp16.onnx.data`) |

## Arquitectura y entrenamiento

El modelo parte de `convaiinnovations/laya`, un modelo multilingüe basado en `jhu-clsp/mmBERT-base`, y añade cabezas de decisión supervisadas para siete puntos de control del banco de trabajo Drone: `catalog-classify.v1` (15 dominios), `turn-routing.v1` (16 dominios), `bot-dispatch.v1` (9 rutas), `recall-gate.v1` (3 cabezas), `recall-rerank.v1`, `memory-write-gate.v1` (2 cabezas) y `routine-screening.v1` (3 niveles). El vocabulario se podó de 256.000 a 58.724 tokens (-77,1%) manteniendo el cierre exacto de fusiones BPE y un fallback completo de 256 bytes, de modo que no se generan tokens desconocidos en entradas Unicode o emoji.

El corpus de entrenamiento declarado es de nivel `clean-open`, con 1.531 filas de entrenamiento y 387 de validación, procedentes de fuentes abiertas con licencias MIT y Apache, más semillas científicas bilingües de autoría propia. El autor afirma explícitamente que no se han usado conversaciones privadas ni notas personales. No se documentan detalles sobre RLHF, DPO, número de tokens de entrenamiento ni composición exacta del dataset más allá de esa descripción.

## Capacidades

- Clasificación de capacidades de investigación en 15 dominios (`catalog-classify.v1`).
- Enrutado de intención previo al turno en 16 dominios (`turn-routing.v1`).
- Despacho de bots especialistas en 9 rutas (`bot-dispatch.v1`).
- Control de recuperación de conocimiento con tres cabezas: bóveda, sesión y temporal (`recall-gate.v1`).
- Reranking de relevancia de resúmenes candidatos (`recall-rerank.v1`).
- Control de escritura en memoria con dos cabezas: `MEMORY.md` y propuesta de bóveda (`memory-write-gate.v1`).
- Cribado de valor de rutinas programadas en tres niveles (`routine-screening.v1`).
- Soporte bilingüe chino-inglés.
- Inferencia en CPU sin Python mediante `onnxruntime` u `onnxruntime-node`, con carga por `mmap`.
- No se documentan capacidades de generación de texto libre, tool calling genérico, visión ni audio.

## Casos de uso

- Enrutado de intención en asistentes de investigación: el modelo clasifica la intención del usuario en 16 dominios antes de invocar un modelo grande, reduciendo llamadas innecesarias y coste por turno.
- Despacho de agentes especialistas: con 9 rutas definidas, permite seleccionar el bot o playbook adecuado en un sistema multiagente sin necesidad de un LLM generativo en el bucle de decisión.
- Filtrado de escritura en memoria: las cabezas `worthMemory` y `worthVault` deciden si una interacción merece persistirse, evitando contaminar la memoria del agente con contenido irrelevante.
- Control de recuperación (RAG): `recall-gate` decide si hace falta consultar la bóveda, la sesión o el índice temporal, y `recall-rerank` ordena los candidatos recuperados antes de pasarlos al modelo generador.
- Clasificación de catálogo de herramientas: `catalog-classify` asigna automáticamente skills, herramientas o servidores MCP a uno de 15 dominios, útil para mantener catálogos etiquetados en plataformas de agentes.
- Cribado de rutinas programadas: `routine-screening` evalúa en tres niveles si una tarea programada aporta valor, lo que permite priorizar o descartar ejecuciones en sistemas de automatización.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con `onnxruntime-node` y un pico de memoria de aproximadamente 684 MB, encaja en estaciones de trabajo, portátiles o contenedores ligeros.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de validación `clean-open` (387 filas), comparando el modelo base en zero-shot con el modelo afinado:

| Cabeza de decisión | Base zero-shot | Modelo afinado |
|---|---|---|
| `memory-write-gate.worthMemory` | 67,8% | 100,0% |
| `memory-write-gate.worthVault` | 59,8% | 100,0% |
| `recall-gate.needVault` | 25,7% | 100,0% |
| `recall-gate.needTemporal` | 84,8% | 97,9% |
| `recall-rerank.relevant` | 55,2% | 96,6% |
| `recall-gate.needSessionRecall` | 41,9% | 95,8% |
| `bot-dispatch.route` (9 rutas) | 26,3% | 90,7% |
| `routine-screening.worth` (3 niveles) | 30,6% | 77,8% |
| `catalog-classify.domain` (15 dominios) | 24,5% | 69,4% |
| `turn-routing.domain` (16 dominios) | 16,3% | 68,8% |

Estos datos provienen exclusivamente de la model card del autor y no se han verificado de forma independiente. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Almacenamiento en disco: aproximadamente 327,5 MB para el artefacto ONNX FP16 más unos 3,0 MB para `tokenizer.json`.
- Memoria en proceso aislado: pico de aproximadamente 684 MB en actividad; 0 MB y 0,0% de CPU tras la salida del worker inactivo.
- Inferencia en CPU: no requiere GPU; funciona con `onnxruntime` u `onnxruntime-node` con carga por `mmap`.
- Latencia declarada en Apple M1 Pro (8 núcleos de rendimiento): 56 a 159 ms en tareas de ruta caliente (`routine-screening`, `recall-rerank`, `memory-write-gate`, `recall-gate`), con 0,37 ms de sobrecarga IPC.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU. No se documentan requisitos de VRAM.
- Opciones de despliegue: `onnxruntime` (Python) y `onnxruntime-node` (Node.js) con `session.intra_op.allow_spinning = "0"` para evitar consumo de CPU en reposo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: no disponible más allá de las latencias por petición indicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Contexto | Notas |
|---|---|---|---|---|---|---|
| Drone Laya ZH-EN ONNX | Clasificador de decisión multi-cabeza | zh, en | Apache-2.0 | ONNX FP16 | no disponible | Afinado sobre `convaiinnovations/laya` |
| `convaiinnovations/laya` | Modelo base multilingüe | multilingüe | Apache-2.0 | no disponible | no disponible | Base del modelo; sin cabezas de decisión Drone |
| `jhu-clsp/mmBERT-base` | Encoder multilingüe | multilingüe | Apache-2.0 | safetensors (previsible) | no disponible | Base de Laya; sin afinado para decisión |

No se dispone de datos comparativos de rendimiento frente a alternativas en la información proporcionada. La comparación se limita a linaje, licencia y formato.

## Limitaciones y advertencias

- El modelo es un clasificador de decisión, no un generador: no produce texto libre ni responde preguntas de forma abierta.
- El conjunto de validación es pequeño (387 filas) y los resultados provienen del propio autor; no hay verificación independiente.
- Las precisiones más bajas se dan en clasificación de dominio (`catalog-classify` 69,4%, `turn-routing` 68,8%) y en `routine-screening` (77,8%), lo que puede limitar su uso en producción sin umbrales de confianza adicionales.
- Los 100,0% en algunas cabezas sugieren posible sobreajuste o un conjunto de validación poco representativo; conviene validar con datos propios antes de desplegar.
- Soporte limitado a chino e inglés; no se documentan otros idiomas.
- No se documentan sesgos conocidos, pero al derivar de un encoder multilingüe puede heredar sesgos de `mmBERT-base`.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza.
- Licencia Apache-2.0 permite uso comercial, pero se debe preservar la atribución a `NandhaKishorM/laya` y `jhu-clsp/mmBERT-base`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por la comunidad.
- La fecha de creación indicada (2026-12-08) es futura respecto a la fecha habitual de consulta; conviene verificar la integridad de los ficheros mediante `manifest.json` (longitudes y SHA-256) antes de usarlos.

## Enlaces

- Hugging Face: https://huggingface.co/YoungweGao/drone-laya-zh-en-onnx
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Modelo base de Laya: https://huggingface.co/jhu-clsp/mmBERT-base
- Atribución adicional: https://huggingface.co/NandhaKishorM/laya
