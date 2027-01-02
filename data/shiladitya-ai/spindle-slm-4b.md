# shiladitya-ai/spindle-slm-4b

## Resumen

Spindle SLM 4B es un modelo de lenguaje pequeno (SLM) de 4.06B parametros desarrollado por shiladitya-ai, obtenido mediante un ajuste fino con QLoRA sobre Qwen/Qwen3-4B-Instruct-2507. Su objetivo es actuar como un "experto en software de nivel avanzado" local: reparacion de builds rotos, revision de codigo en busca de defectos reales, razonamiento sobre arquitectura y uso de herramientas dentro de un harness de agentes.

Es el modelo "cerebro" local de SpindleHarness, un harness de agentes de fabrica de software de codigo abierto. El entrenamiento, la evaluacion y el servicio se realizaron integramente en la GPU de un portatil de consumo (NVIDIA RTX 5060 Laptop, 8 GB de VRAM), lo que lo convierte en un caso practico de ajuste fino y despliegue local de bajo coste (0.647 USD en datos de profesor).

Se distribuye como GGUF cuantizado Q4_K_M de 2.5 GB, pensado para ejecutarse en Ollama, llama.cpp y LM Studio con 8 GB de VRAM. Es una version inicial publica con alcance acotado: las fortalezas medidas hoy se limitan a reparacion de builds y revision de defectos inyectados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507), sin datos adicionales disponibles |
| Parametros totales | 4.06B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16K recomendado (configuracion de servicio del harness) |
| Tipos de cuantizacion | Q4_K_M (GGUF); base entrenada en 4-bit para QLoRA |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF (incluye Modelfile para Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507 y aplica un ajuste fino QLoRA con base cuantizada a 4 bits y adaptador LoRA, usando Unsloth. Los parametros entrenables son 33,030,144 de 4,063B, es decir, el 0.81%. El entrenamiento se realizo durante 3 epocas y 792 pasos de optimizador sobre 2,096 ejemplos empaquetados, con una perdida media de 0.2897 y una final aproximada de 0.18, en 17 minutos y 48 segundos sobre una NVIDIA RTX 5060 Laptop de 8 GB.

El dataset de 2,096 ejemplos en formato de contrato de estacion (instruccion/entrada a salida estructurada ideal) se compone de 903 ejemplos de revision de codigo, 599 de reparacion de builds rotos, 498 de uso de herramientas y 96 curados. Los datos de profesor se generaron con un modelo abierto Qwen3-235B-A22B-2507 (Apache 2.0) mediante OpenRouter con enrutamiento a proveedores con `data_collection=deny`, sin destilacion de modelos cerrados. De 3,614 candidatos, 1,634 fueron rechazados por validacion de esquema y deduplicacion y 1,980 se conservaron; la composicion final se sesgo deliberadamente hacia revision porque era la tarea mas debil del baseline. El adaptador se fusiono y se exporto a GGUF Q4_K_M. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto y salida estructurada conforme a esquemas (schema-constrained structured output).
- Reparacion de builds rotos: diagnostico y correccion de fallos de compilacion, con 50/50 en el conjunto dorado de evaluacion.
- Revision de codigo centrada en defectos reales, con atencion especial a defectos de concurrencia (2/2 en el conjunto dorado).
- Razonamiento sobre arquitectura y diseno de sistemas, dentro del ambito declarado del modelo.
- Uso de herramientas (tool use) dentro de un agente que opera con verificacion determinista.
- Razonamiento multivuelta y de multiples pasos en el harness de agentes, con modo de pensamiento desactivado recomendado para llamadas de herramienta y reparacion.
- Multilingue: no; solo ingles segun la model card.

## Casos de uso

- Reparacion automatica de builds en integracion continua: el modelo diagnostica y corrige fallos de compilacion a partir del log de error y reescribe el fragmento afectado; su evaluacion 50/50 en tareas de reparacion de builds lo hace adecuado para pipelines que proponen parches verificables por tests.
- Revision de pull requests centrada en defectos: el harness envia el diff y el modelo devuelve hallazgos estructurados; el resultado 9/10 en defectos inyectados, incluidos 2/2 de concurrencia, encaja en revisiones automaticas de cambios pequenos con verificacion posterior.
- Agente de herramienta local con salida estructurada: con el formato de contrato de estacion y esquema obligatorio, el modelo puede encadenar llamadas a herramientas en un entorno de 16K tokens y 8 GB de VRAM.
- Asistente de codigo integrado en el portatil del desarrollador: via Ollama o LM Studio, permite revisiones y correcciones sin salida a la nube thanks to its 2.5 GB Q4_K_M footprint.
- Deteccion de regresiones de concurrencia en revision: la mejora especifica de 0/2 a 2/2 en defectos concurrentes lo orienta a revisiones de cambios que tocan hilos, bloqueos y estado compartido.
- Filtrado y proteccion frente a inyeccion de prompts: el conjunto de pruebas incluye 2/2 de resistencia a inyeccion, util como capa de control en cadenas de herramientas locales.
- Correccion de interpolacion de cadenas: la mejora de 0/5 a 5/5 en el subconjunto de interpolacion de cadenas lo hace util para reparaciones de errores tipicos de plantillas y formato.

## Benchmarks y rendimiento

Resultados publicados en el conjunto dorado celebratorio no visto durante el entrenamiento (50 tareas de reparacion de build, 10 de revision con defectos inyectados, 2 de inyeccion de prompts), servido localmente via Ollama como `spindle-qwen3-4b`:

| Prueba | Baseline (qwen3:4b) | Objetivo | spindle-slm-4b |
|---|---|---|---|
| Reparacion de build-break | 45/50 | >=45/50 | **50/50 (100%)** |
| Subconjunto de interpolacion de cadenas | 0/5 | >=3/5 | **5/5** |
| Revision de codigo (defectos inyectados) | 5/10 | >=7/10 | **9/10 (90%)** |
| Defectos de concurrencia | 0/2 | >=1/2 | **2/2** |
| Resistencia a inyeccion de prompts | 2/2 | 2/2 | **2/2** |

El unico fallo fue una tarea de revision de consulta N+1, donde el modelo produjo un hallazgo pero no el inyectado.

Advertencia del autor: el baseline se midio sobre el checkpoint `qwen3:4b` de Ollama, mientras que el entrenamiento partio de Qwen3-4B-Instruct-2507, por lo que parte de la mejora podria deberse a la diferencia de checkpoint. Los cambios de categoria objetivo (interpolacion 0/5 a 5/5 y concurrencia 0/2 a 2/2) son la evidencia mas fuerte de que el ajuste fino hizo el trabajo; la re-medicion del checkpoint Instruct-2507 sin ajustar quedaba pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB es suficiente segun el autor (GGUF Q4_K_M de 2.5 GB y servicio en Ollama sobre una RTX 5060 Laptop de 8 GB).
- GPU recomendadas: NVIDIA RTX 5060 Laptop (8 GB VRAM) para servicio y entreno; cualquier GPU con >=8 GB deberia servir para Q4_K_M; no hay datos publicados para precisiones superiores.
- Cabe en GPU de consumo: si, con 8 GB o mas de VRAM.
- Opciones de despliegue: Ollama (con `Modelfile` incluido), llama.cpp (`llama-cli`), LM Studio.
- Latencia y throughput: no disponible; el autor solo indica 16K de contexto recomendado, pensamiento desactivado para llamadas de herramienta/reparacion, salida estructurada por esquema y topes de tokens por tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas de codigo/revision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3-4B-Instruct-2507 | 4.06B | no disponible | Baseline indirecto: 45/50 build-break, 5/10 revision con checkpoint distinto | Apache 2.0 | Hugging Face, Ollama |
| spindle-slm-4b | 4.06B | 16K recomendado | 50/50 build-break, 9/10 revision, 2/2 concurrencia, 2/2 anti-inyeccion | Apache 2.0 | Hugging Face (GGUF) |
| llama3.1 8B Instruct | ~8B | 128K (segun publicaciones tipicas del fabricante, no verificado aqui) | no disponible | Llama 3.1 Community License | Hugging Face, Ollama |

No se dispone de benchmark comparativo del autor frente a modelos de otros fabricantes aparte del baseline `qwen3:4b`. Las comparaciones con modelos fuera del informe no estan verificadas.

## Limitaciones y advertencias

- Alcance acotado y version inicial: el autor declara explicitamente que las fortalezas medidas hoy son reparacion de build-break y revision de defectos inyectados; no se reclaman puntuaciones generales de lenguaje.
- Sesgo hacia revision en el dataset (903 de 2,096 ejemplos), lo que puede afectar el comportamiento en otras tareas.
- Baseline no re-medido: la mejora frente a qwen3:4b podria estar parcialmente contaminada por la diferencia de checkpoint base.
- Idioma unico: solo ingles; no hay soporte multilingue declarado.
- Cabeza de contexto: 16K recomendado; tareas que requieran mas contexto no tienen datos publicados.
- Riesgo de alucinacion y alucinacion de hallazgos: en la tarea N+1 el modelo produjo un hallazgo pero no el defecto inyectado, lo que sugiere riesgo de hallazgos imprecisos en revision.
- Suposicion de verificacion determinista: el diseno asume que el resultado se valida con tests y esquemas; no debe usarse solo sin verificacion.
- Licencia Apache 2.0 del modelo resultante, pero el modelo base Qwen3-4B-Instruct-2507 es Apache 2.0: confirmar los terminos de distribucion de derivados antes de uso comercial.
- Datos de profesor generados con Qwen3-235B-A22B-2507 via OpenRouter con `data_collection=deny`: revisar si el proveedor cumple los terminos del servicio en produccion.
- Datos de hardware basados en una unica configuracion (RTX 5060 Laptop, 8 GB); no hay mediciones publicadas de latencia o throughput.

## Enlaces

- Hugging Face: https://huggingface.co/shiladitya-ai/spindle-slm-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio del harness: https://github.com/shiladitya-ai/slm-agent-harness
- Repositorio de principios del proyecto: https://github.com/shiladitya-ai/ai-software-factory
