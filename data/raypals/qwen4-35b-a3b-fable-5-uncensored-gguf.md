# RayPals/Qwen4-35B-A3B-Fable-5-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Fable-5-Uncensored-GGUF es una cuantizacion en formato GGUF de un modelo derivado de Qwen/Qwen4-35B-A3B, un transformer de arquitectura MoE (mixture of experts) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Sobre la base se aplico un LoRA de destilacion para codigo y depuracion ("Fable 5") que posteriormente se fusiono en BF16, y finalmente se elimino el comportamiento de rechazo mediante abliteracion con Oathburn v2.2.0rc2 (ablacion de rango arbitrario con busqueda Optuna de 100 ensayos, capas 6 a 30).

El resultado es un modelo orientado a generacion de codigo sin filtros de rechazo, distribuido en tres cuantizaciones (Q2_K, IQ3_S y Q4_K_M) junto con una tabla "engram/PLE" separada que llama.cpp exige para arrancar. Su relevancia practica reside en que permite ejecutar un MoE de 35B en GPU de consumo (desde 12 GB de VRAM con `--cpu-moe`) manteniendo las capacidades del fine-tune de codigo, y en que documenta de forma transparente el proceso de abliteracion y sus metricas de evaluacion.

La ficha se publica con fecha de creacion 18 de diciembre de 2026, sin descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | ~3.000 millones (~3B) |
| Longitud de contexto | No disponible en la informacion (el ejemplo de uso emplea `-c 32768`) |
| Tipos de cuantizacion | Q2_K (13,5 GB), IQ3_S (15,8 GB), Q4_K_M (22,0 GB); tabla PLE en IQ4_NL (11,5 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); tabla PLE separada en GGUF |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Version minima de llama.cpp | b12969 o superior (soporte Qwen4 + `--ple`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos: 35B parametros totales con unos 3B activos por token, lo que reduce el coste computacional por paso de decodificacion a pesar del tamano total. Una peculiaridad estructural de Qwen4 es la separacion de las embeddings por capa ("engram") en una tabla independiente de aproximadamente 20.500 millones de valores, que llama.cpp no puede cargar desde el GGUF principal y requiere pasar con `--ple`. Esta tabla es identica entre variantes de Qwen4-35B-A3B y no se modifica durante la abliteracion.

El entrenamiento del modelo final se construyo en tres etapas: (1) base Qwen/Qwen4-35B-A3B bajo Apache-2.0; (2) fusion en BF16 del adaptador LoRA "Fable 5" de destilacion de codigo, entrenado sobre el dataset DSFFGFG456/fable-5-coding-and-debugging-traces (CC BY 4.0); (3) abliteracion con Oathburn v2.2.0rc2 (Arbitrary-Rank Ablation) mediante busqueda Optuna de 100 ensayos, seleccionando el ensayo 3 sobre las capas 6 a 30. La conversion a GGUF se realizo con `convert_hf_to_gguf.py --no-ple`, y la cuantizacion a Q2_K, IQ3_S y Q4_K_M. No se documenta el numero de tokens de entrenamiento del modelo base ni la composicion completa del dataset original.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Generacion de codigo y depuracion, reforzadas por el adaptador de destilacion Fable 5 (traces de coding y debugging).
- Soporte de tool calling nativo en `llama-server` mediante el flag `--jinja`.
- Capacidad de ejecucion en CPU/GPU hibrida gracias a `--cpu-moe`, que mantiene los expertos en RAM del sistema.
- Comportamiento sin rechazo: responde a peticiones que el modelo base rechazaria (1/100 rechazos frente a 93/100 antes de la abliteracion segun las metricas del autor).
- Capacidad multilingue limitada: la model card declara unicamente ingles (`en`).
- No se documentan capacidades de vision, audio ni modo "thinking".

## Casos de uso

- **Asistencia a la programacion en local**: el modelo puede generar y depurar codigo en un flujo de conversacion multi-turno, aprovechando el fine-tune Fable 5 sobre trazas de coding y debugging. Su tamano activo (~3B) permite respuestas interactivas en hardware de gama media.
- **Automatizacion de agentes con tool calling**: integrado en `llama-server` con `--jinja`, puede invocar funciones y encadenar varios pasos de razonamiento, lo que lo hace util para agentes que consultan APIs o ejecutan herramientas en pipelines locales.
- **Entornos con restricciones de contenido**: para casos donde el rechazo del modelo base bloquea tareas legitimas (analisis de seguridad, generacion de exploits en entornos controlados, redaccion de contenido sensible con fines editoriales), la abliteracion elimina esa friccion.
- **Despliegue en GPU de consumo**: con la cuantizacion IQ3_S (15,8 GB) y `--cpu-moe` en una GPU de 12 GB mas 32 GB de RAM del sistema, es viable ejecutar el modelo en estaciones de trabajo sin aceleradores de datacenter.
- **Prototipado de pipelines de codigo en CI/CD**: el soporte de tool calling y la compatibilidad con llama.cpp permiten integrarlo en scripts de revision o generacion de tests dentro de un flujo automatizado.
- **Investigacion sobre abliteracion y alineacion**: el repositorio documenta el proceso completo (Oathburn, busqueda Optuna, metricas de KL y rechazos) y sirve como referencia reproducible para estudiar la eliminacion de comportamiento de rechazo.
- **Generacion de texto en ingles sin conexion**: al ser un GGUF ejecutable con llama.cpp, puede desplegarse en entornos aislados sin acceso a red, siempre que el hardware cumpla los requisitos de RAM.

## Benchmarks y rendimiento

El autor no publica una suite completa de benchmarks. Las unicas metricas disponibles son las del proceso de abliteracion:

| Metrica | Antes | Despues |
|---|---|---|
| Rechazos (mlabonne/harmful_behaviors, 100 prompts) | 93/100 | 1/100 |
| Divergencia KL frente al modelo fusionado (mlabonne/harmless_alpaca) | 0 (por definicion) | 0,0987 |

El autor indica que una KL baja implica que el comportamiento general y las capacidades apenas cambian respecto al destilado Fable 5 censurado, y que solo se ataco el comportamiento de rechazo. No hay datos de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: Q2_K (13,5 GB) con 8 GB de GPU + 32 GB de RAM; IQ3_S (15,8 GB) con 12 GB de GPU + 32 GB de RAM; Q4_K_M (22,0 GB) con 16 GB+ de GPU + 32 GB de RAM.
- **Tabla PLE obligatoria**: 11,5 GB en IQ4_NL, residente en RAM del sistema; sin ella llama.cpp no arranca.
- **RAM total practica**: tamano de la cuantizacion + 11,5 GB de tabla PLE + cache KV; 32 GB de RAM del sistema es el minimo practico.
- **GPU recomendadas**: el autor sugiere 8 GB, 12 GB y 16 GB+ segun cuantizacion. No se mencionan modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- **Opcion `--cpu-moe`**: obligatoria en tarjetas de 12 GB (sin ella, `-ngl 99` agota la VRAM); en tarjetas mayores se puede experimentar sin ella.
- **Opciones de despliegue**: llama.cpp (llama-server), con version b12969 o superior; no se documentan vLLM, Ollama ni TGI.
- **Latencia y throughput**: no disponibles; el autor advierte de una carga inicial lenta por la lectura de la tabla PLE de 11,5 GB en RAM.
- **Contexto de ejemplo**: `-c 32768` en la invocacion de llama-server.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Fable-5-Uncensored-GGUF (este) | 35B totales / ~3B activos | No disponible en la informacion | Apache-2.0 | Abliterado, fine-tune de codigo, GGUF con tabla PLE separada |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | No disponible en la informacion | Apache-2.0 | Modelo base sin abliterar ni destilado de codigo |
| cfzx008/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | 35B totales / ~3B activos | No disponible en la informacion | Apache-2.0 | Destilado de codigo Fable 5 sin abliteracion |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada, por lo que no es posible establecer diferencias de rendimiento cuantitativas. Cualquier otro modelo comparable (por ejemplo, MoE de tamano similar de otros desarrolladores) no aparece referenciado en la documentacion disponible.

## Limitaciones y advertencias

- **Contenido sin filtro**: el modelo cumple peticiones que el base rechazaria; el autor declara explicitamente que el usuario es responsable del uso y del cumplimiento legal aplicable.
- **Riesgo de alucinacion**: no se documentan evaluaciones de fidelidad factual; al ser un modelo abliterado y destilado en codigo, la fiabilidad fuera de ese dominio no esta verificada.
- **Solo ingles**: la model card declara `en` como unico idioma; el rendimiento en castellano u otros idiomas no esta garantizado.
- **Dependencia de la tabla PLE**: sin `Qwen4-35B-A3B-PLE-IQ4_NL.gguf` y el flag `--ple`, llama.cpp no arranca; requiere version b12969 o superior.
- **Metricas limitadas**: las unicas cifras publicadas son las del proceso de abliteracion (rechazos y KL); no hay benchmarks de capacidad general, codigo o matematicas.
- **Carga inicial lenta**: la lectura de la tabla PLE de 11,5 GB en RAM introduce una latencia de arranque significativa.
- **Licencia**: Apache-2.0 permite uso comercial, pero la redistribucion debe mantener la atribucion a Qwen, al adaptador Fable 5 y a la tabla PLE original; el proyecto no esta afiliado a Anthropic, Qwen ni Alibaba.
- **Sin datos de despliegue alternativo**: no se documenta compatibilidad con vLLM, TGI u Ollama, solo con llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RayPals/Qwen4-35B-A3B-Fable-5-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador Fable 5 de codigo: https://huggingface.co/cfzx008/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Dataset de trazas: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
- Tabla engram/PLE: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Shared-Engram-PLE
- Oathburn (herramienta de abliteracion): https://github.com/Oathbreaker-AI/oathburn
- Dataset de evaluacion de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluacion de KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
