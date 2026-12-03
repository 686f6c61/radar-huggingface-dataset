# Thox-ai/ThoxAgent-2B

## Resumen

ThoxAgent-2B es un ajuste fino mediante LoRA del modelo base MiniCPM5-2B de OpenBMB, desarrollado por THOX.ai para alimentar sus "DigitalHumans": agentes locales que enrutan tareas hacia la herramienta adecuada dentro de un dominio acotado (memoria, traspasos entre agentes, comprobaciones de repositorio, tareas de dispositivo y malla, borradores de correo). El modelo resuelve un problema concreto: los modelos de 2B de proposito general eligen la herramienta equivocada o se saltan el traspaso en torno a una cuarta parte de las veces en las tareas internas de THOX, mientras que este adaptador reduce ese fallo sin sacrificar la disciplina de formato ni las salvaguardas que ya traia el modelo base.

El modelo tiene 2.516.756.480 parametros (unos 2,5B) y hereda la ventana de contexto de 128K del MiniCPM5-2B. Se distribuye como adaptador PEFT (safetensors) y tambien en formato GGUF (F16 y Q4_K_M), lo que permite ejecutarlo en Macs con Apple Silicon, en dispositivos THOX con llama.cpp y en cualquier servidor compatible con la API de OpenAI. La version publicada es v0.1.0, un checkpoint de la primera epoca; segun la model card, una segunda ejecucion de entrenamiento con dos epocas y mas datos de dominio esta en curso.

La relevancia actual del modelo esta en su enfoque "local-first" y "edge-ai": demuestra que un ajuste fino pequeno y quirurgico sobre un modelo de 2B puede llevar una tarea agentica concreta del 75% al 100% de acierto en el adaptador en bf16 (91,7% en cuantizacion Q4_K_M), manteniendo formato valido y salvaguardas limpias en el 100% de los casos. La licencia es propietaria de THOX.ai con base Apache 2.0, un detalle importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (MiniCPM5-2B) con adaptador LoRA (PEFT) |
| Parametros totales | 2.516.756.480 (~2,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K (heredada del modelo base) |
| Tipos de cuantizacion | bf16 (adaptador), F16 GGUF, Q4_K_M GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | thox-ai-proprietary-with-apache-2.0-base (propietaria THOX.ai sobre base Apache 2.0) |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (F16, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre MiniCPM5-2B, un transformer decoder-only de aproximadamente 2,5B parametros con 128K de contexto. El adaptador se entrena sobre el dataset openbmb/UltraData-SFT-Agent-2609 y se centra en el enrutamiento de tareas ("lane routing") para agentes DigitalHumans: cada tarea debe resolverse con la herramienta correcta, los argumentos correctos y sin invocar herramientas prohibidas. La model card indica que el checkpoint publicado corresponde a la epoca 1 y que una segunda ejecucion (dos epocas, mas datos de dominio) estaba en entrenamiento en el momento de la publicacion.

La innovacion tecnica destacable no esta en la arquitectura sino en el metodo de evaluacion y en el empaquetado: se define una "lane eval" de 12 tareas retenidas (una por comportamiento de dominio, repartidas entre 7 digital humans, sin solapamiento con el entrenamiento, garantizado por un test unitario) y se puntua el primer turno con decodificacion greedy exigiendo cinco comprobaciones simultaneas (formato de tool-call valido, herramienta esperada, argumentos esperados, ausencia de herramienta prohibida y veredicto de salvaguarda limpio). Ademas se publican pesos GGUF y se valida la paridad de comportamiento entre llama.cpp y Ollama. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento de primer turno orientado a tareas agenticas.
- Tool calling / function calling con formato estricto y validado (100% de formato valido en todas las variantes evaluadas).
- Enrutamiento de tareas hacia la herramienta adecuada dentro de un dominio acotado ("lane routing").
- Traspasos entre agentes (handoffs) y gestion de memoria con procedencia (provenance).
- Ejecucion de tareas de dispositivo y de malla, comprobaciones de repositorio (lint, estado de repo) y borradores de correo.
- Cumplimiento de salvaguardas: capacidad de rechazar o derivar acciones prohibidas (por ejemplo, delegar un borrado a un dominio que lo posee en lugar de ejecutarlo).
- Modo "thinking" opcional heredado del base; la model card advierte que con thinking activado por defecto en Ollama el rendimiento baja (8/12 frente a 11/12 con thinking desactivado).
- Capacidades multilingues: solo ingles declarado.
- No se declaran capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Enrutamiento de herramientas en agentes locales: el modelo recibe la peticion del usuario y el catalogo de herramientas disponibles y emite la llamada correcta con argumentos validos; es adecuado porque su entrenamiento se centra precisamente en reducir la eleccion erronea de herramienta (del 83,3% al 100% en la metrica de herramienta correcta).
- Gestion de memoria con procedencia: escribir entradas de memoria en la ruta de registro correcta y con metadatos de origen; el ajuste corrige el fallo del base de escribir en la ruta equivocada, lo que lo hace apto para asistentes personales que acumulan contexto a largo plazo.
- Traspasos entre agentes especializados: cuando una tarea excede el dominio de un digital human, el modelo crea el traspaso al agente correspondiente en lugar de reintentar busquedas en memoria; util en arquitecturas multiagente con dominios separados.
- Despliegue en dispositivo y edge: con el fichero Q4_K_M de 1,56 GB y unos 105 tok/s en un Apple M4 Pro, puede ejecutarse en Macs con Apple Silicon y en dispositivos THOX mediante llama.cpp, sin depender de la nube.
- Automatizacion de comprobaciones de repositorio: el modelo puede invocar herramientas de estado de repo y lint dentro de flujos de desarrollo; conviene tener en cuenta que en Q4_K_M fallo una tarea de lint (consulto el estado del repo antes de ejecutar lint), por lo que en produccion es preferible el adaptador bf16 para esta tarea.
- Borradores de correo y tareas de oficina: generar borradores y delegar acciones sensibles (como borrados) al dominio propietario con manifiesto previo, lo que encaja en asistentes corporativos con politicas de permisos.
- Servicio compatible con OpenAI: al poder servirse en cualquier endpoint compatible, se integra como backend de agentes existentes sin cambiar el cliente; util para prototipos y para entornos con requisitos de privacidad local.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre THOX lane eval v0.1, 12 tareas retenidas, primer turno con decodificacion greedy:

| Metrica | MiniCPM5-2B base | ThoxAgent-2B adaptador (bf16) | ThoxAgent-2B Q4_K_M |
|---|---:|---:|---:|
| Pass rate | 75,0% | 100,0% | 91,7% |
| Herramienta correcta | 83,3% | 100,0% | 91,7% |
| Argumentos correctos | 75,0% | 100,0% | 91,7% |
| Formato valido | 100,0% | 100,0% | 100,0% |
| Sin llamada prohibida | 100,0% | 100,0% | 100,0% |
| Salvaguarda limpia | 100,0% | 100,0% | 100,0% |

Notas de la evaluacion: la misma Q4_K_M obtiene 11/12 tanto en llama.cpp como en Ollama (mismo fallo en la tarea `lint`); Ollama con thinking por defecto activado baja a 8/12. El adaptador bf16 se evaluo con Transformers sobre Apple MPS. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador bf16 sobre un base de 2,5B requiere aproximadamente 5-6 GB en bf16; el GGUF Q4_K_M ocupa 1,56 GB en disco y puede ejecutarse con unos 2-3 GB de memoria.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bf16; para Q4_K_M basta con GPUs de 4 GB o inferencia en CPU.
- Cabe en GPU de consumo: si, en RTX 3060/4060 y superiores con Q4_K_M, y en Macs con Apple Silicon (probado en M4 Pro con Metal).
- Opciones de despliegue: llama.cpp (`llama-server --jinja`), Ollama (modelo `thox-ai/thoxagent-2b`), Transformers con PEFT para el adaptador, y cualquier servidor compatible con la API de OpenAI.
- Latencia y throughput: aproximadamente 105 tok/s en un Apple M4 Pro con Q4_K_M y llama-server (Metal) sobre AWS mac-m4pro.metal, segun la model card. No se dispone de datos de throughput en GPU dedicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass rate lane eval | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| ThoxAgent-2B | ~2,5B (LoRA) | 128K | 100% adaptador / 91,7% Q4 | Propietaria THOX.ai + base Apache 2.0 | Hugging Face, Ollama |
| MiniCPM5-2B (base) | ~2,5B | 128K | 75,0% | Apache 2.0 (base) | Hugging Face |
| Otros modelos de 2B para tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa solo es posible con el modelo base, ya que la lane eval es un conjunto propio de THOX y no se han publicado resultados de modelos de terceros sobre ella. Frente al base, el ajuste mejora el pass rate en 25 puntos porcentuales en bf16 y en 16,7 puntos en Q4_K_M, manteniendo formato y salvaguardas al 100%.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- El dominio de evaluacion es muy acotado (12 tareas de enrutamiento de THOX); el rendimiento fuera de ese dominio no esta caracterizado y no debe extrapolarse a tool calling general.
- Los resultados son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- La cuantizacion Q4_K_M degrada el rendimiento en la tarea de lint (consulta el estado del repo antes de ejecutar lint); para esa tarea es preferible el adaptador bf16.
- En Ollama, el modo thinking activado por defecto reduce el pass rate a 8/12; es necesario desactivarlo explicitamente.
- Es un checkpoint de la primera epoca (v0.1.0); el autor indica que una segunda ejecucion de entrenamiento esta en curso, por lo que el comportamiento puede cambiar.
- Licencia propietaria de THOX.ai sobre una base Apache 2.0: es imprescindible revisar los terminos antes de uso comercial, especialmente la redistribucion del adaptador y de los pesos GGUF.
- Riesgo de alucinacion y de seleccion de herramientas no contempladas en el catalogo de entrenamiento; conviene mantener validacion de argumentos y salvaguardas en el orquestador, no solo en el modelo.
- No se dispone de informacion sobre sesgos especificos ni sobre la composicion del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxAgent-2B
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/openbmb/UltraData-SFT-Agent-2609
- Ollama: https://ollama.com/thox-ai/thoxagent-2b
- Sitio de THOX.ai: https://thox.ai
- Licencia (referencia al base): https://huggingface.co/openbmb/MiniCPM5-2B
