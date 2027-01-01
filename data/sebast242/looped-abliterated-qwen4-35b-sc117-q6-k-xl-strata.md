# sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-Q6-K-XL-STRATA

## Resumen

Repositorio de model card para un kit de ejecucion local en Windows del modelo Qwen4-35B-A3B en su variante "abliterated" de SC117, cuantizada en UD-Q6_K_XL y combinada con el adaptador Strata Loop. No contiene pesos propios: el INSTALL.cmd del kit descarga y verifica 52,2 GB de shards GGUF originales desde el repositorio base SC117/Qwen4-35B-A3B-abliterated-UD-GGUF. El autor, sebast242, publica el empaquetado, la configuracion y los benchmarks locales bajo Strata 0.2.47.

El interes practico es que documenta una puesta en marcha reproducible en un equipo de consumo con GPU NVIDIA de 16 GB de VRAM y 32 GB de RAM, con un contexto de arranque de 32.768 tokens y un benchmark declarado a ventana completa de 138.240 tokens. Los datos publicados muestran un modo de doble pasada (Loop x2, el valor por defecto) y un modo de pasada unica (x1) con mayor rendimiento: 683,3 tok/s de lectura y 39,7 tok/s de generacion en x1 frente a 384,2 tok/s y 22,6 tok/s en x2.

La arquitectura declarada en el nombre del modelo es de tipo MoE (35B totales, A3B) y el stack de inferencia es propietario del ecosistema Strata (motor CUDA 13 "q4-lite", consola Strata y API local OpenAI-compatible en 127.0.0.1:8194). La cuantizacion UD-Q6_K_XL se presenta como la opcion de mayor precision de la familia de kits, con mayor consumo de disco y de memoria que IQ4 o Q5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (denominacion Qwen4-35B-A3B; detalles de capas, atencion y expertos no disponibles) |
| Parametros totales | 35B (segun el nombre del modelo; no hay desglose publicado) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere aproximadamente 3B activos, dato no confirmado en la informacion disponible) |
| Longitud de contexto | 32.768 tokens de contexto de arranque; benchmark declarado a ventana completa de 138.240 tokens |
| Tipos de cuantizacion | UD-Q6_K_XL (GGUF); kits hermanos en IQ4 y Q5 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (shards originales de 52,2 GB descargados aparte; el repo no duplica los pesos) |
| Adaptador adicional | Strata Loop (adaptador oficial del repositorio strata-engine/Qwen4-35B-A3B-Strata) |
| Motor de inferencia | Strata 0.2.47 / Control 0.1.99 / motor CUDA 13 q4-lite 0.1.99 |
| API local | http://127.0.0.1:8194/v1 (ID de modelo: qwen4-35b-a3b-aether-abliterated-ud-q6_k_xl) |
| Sistema objetivo | Windows de 64 bits con driver NVIDIA compatible con CUDA 13 |

## Arquitectura y entrenamiento

El modelo base es un Qwen4-35B-A3B en variante "abliterated" producida por SC117, es decir, una modificacion de los pesos orientada a eliminar la direccion de rechazo. La informacion disponible no detalla el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo fases de RLHF o DPO. Tampoco se documenta la configuracion interna del MoE (numero de expertos, tamano de los mismos, topologia de enrutamiento).

El elemento diferencial del kit es el adaptador Strata Loop. La model card lo describe como un modo de razonamiento con dos configuraciones: Loop x2 con "Auto drafting", que es el valor por defecto, y pasada unica x1, con mayor rendimiento. El instalar v1.4 fuerza un minimo de `--spec 2` cuando no se usa el adaptador Loop, mantiene `STRATA_PREFILL_LAYER_MAJOR=0` en T1 y emplea `--prefill auto` en T1 y T2; T3 no cambia. La model card advierte de que el plan de lanzamiento de T3 se verifico, pero la estabilidad a ventana completa no esta garantizada. No se publican detalles del algoritmo de decodificacion especulativa asociado a "Auto drafting".

## Capacidades

- Generacion de texto y razonamiento en modo "Looped": el kit aplica dos pasadas con drafting automatico.
- Modo de pasada unica (x1) para mayor throughput cuando se prioriza la latencia sobre la profundidad de razonamiento.
- Ejecucion local en Windows con API HTTP compatible con el esquema `/v1` (integracion con clientes estilo OpenAI).
- Contexto largo: ventana de arranque de 32.768 tokens e informes de ejecucion a 138.240 tokens en el modo benchmark.
- Variante "abliterated": los pesos estan modificados para reducir rechazos; no implica capacidades adicionales de conocimiento.
- Control de prefill por capas y por niveles (T1/T2/T3) y ajuste de estrategia de especulacion desde el instalador.
- Tareas ejecutadas en el benchmark declarado: la llamada "Moltbook task", con navegacion web ocasional.
- No hay informacion sobre tool calling, function calling, soporte de agentes, vision, audio, modo thinking con etiquetas think o capacidades multilingues especificas.

## Casos de uso

- Asistente local con contexto largo en estacion de trabajo Windows: el kit arranca con 32.768 tokens y el benchmark se ejecuto con ventana de 138.240 tokens, lo que permite procesar repositorios medianos, transcripciones largas o expedientes documentales en una sola conversacion.
- Redaccion asistida y analisis documental sin salida de datos: la API local en `127.0.0.1:8194/v1` permite conectar clientes existentes sin enviar contenido a servicios externos, util en entornos con requisitos de confidencialidad.
- Generacion de contenido sin fricciones de rechazo: la variante abliterated encaja en tareas editoriales o de investigacion sobre temas sensibles donde las salvaguardas del modelo original bloquearian respuestas legitimas; exige revision humana por la reduccion de mecanismos de rechazo.
- Experimentacion con adaptadores Loop y configuraciones de prefill: el kit expone variables de entorno y perfiles JSON permitiendo comparar x1 frente a x2 o medir el efecto de `STRATA_PREFILL_LAYER_MAJOR`, util para equipos que investigan tecnicas de drafting.
- Evaluacion reproducible en hardware de consumo: con GPU de 16 GB de VRAM y 32 GB de RAM se obtiene un entorno cuantificado para comparar cuantizaciones Q6 frente a IQ4 y Q5 dentro de la misma familia de kits.
- Prototipado de agentes con navegacion web: el benchmark declarado combina la tarea Moltbook con navegacion ocasional, escenario tipico de pipelines de investigacion donde el modelo lee paginas y sintetiza resultados en contexto largo.

## Benchmarks y rendimiento

Benchmarks locales declarados por el autor con UD-Q6_K_XL en RTX 5070 Ti (16 GB VRAM), 32 GB de RAM, Windows, perfil XHigh y ventana de 138.240 tokens. Configuracion de prueba: Strata 0.2.45 / motor 0.1.97 (version anterior). Todos los modos ejecutan la misma tarea Moltbook con navegacion web ocasional.

| Pasadas | Lectura (tok/s) | Generacion (tok/s) | RAM (GiB) |
|---|---:|---:|---:|
| x1 | 683,3 | 39,7 | 26,0 |
| x2 | 384,2 | 22,6 | 25,6 |

Notas publicadas: la lectura excluye tokens reutilizados de cache; la generacion usa la media declarada por Strata Console; la RAM refleja el uso total del sistema en el momento de la captura. No hay resultados de MMLU, HumanEval, GSM8K ni comparaciones publicadas con otros modelos.

## Requisitos de hardware

- VRAM: al menos 16 GB es el entorno validado (RTX 5070 Ti). El kit usa motor CUDA 13 y 52,2 GB de shards GGUF en disco, por lo que parte de los pesos reside en memoria del sistema.
- RAM: se recomienda un minimo de 32 GB; el benchmark declara 25,6 a 26,0 GiB de uso total del sistema en ejecucion.
- Disco: al menos 90 GB libres en un SSD con permisos de escritura para extraer el kit y descargar los 52,2 GB de pesos.
- GPU: se requiere una GPU NVIDIA con driver compatible con CUDA 13; la model card no documenta compatibilidad con AMD, Apple Silicon ni inferencia solo en CPU.
- Ajuste de memoria: el contexto de arranque de 32.768 tokens es reducible si la memoria es limitada; el propio autor advierte que la estabilidad a ventana completa en T3 no esta garantizada.
- Despliegue: Windows de 64 bits mediante INSTALL.cmd y START.cmd del kit v1.4, o arranque de Strata desde ShaetherLm (Settings, Connection, Strata) con el perfil JSON generado. No se documenta uso con vLLM, llama.cpp, Ollama o TGI.
- Puertos: el servidor usa el puerto 8194 por defecto, compartido tambien por el kit IQ4; hay que cerrar el servidor IQ4 antes de lanzar el Q6.
- Latencia y throughput: segun la tabla previa, 39,7 tok/s de generacion en x1 y 22,6 tok/s en x2; 683,3 y 384,2 tok/s de lectura respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este kit (UD-Q6_K_XL, Loop) | 35B MoE (A3B) | Q6_K_XL | 32.768 arranque / 138.240 benchmark | 39,7 tok/s gen (x1) y 22,6 tok/s gen (x2) en RTX 5070 Ti | no disponible | repo de model card con 0 descargas |
| SC117 Qwen4-35B-A3B-abliterated UD-GGUF | 35B MoE (A3B) | UD-GGUF (incluye UD-Q6_K_XL) | no disponible | no disponible | no disponible | repositorio base de pesos en Hugging Face |
| Strata Loop adapter oficial (strata-engine) | adaptador sobre el mismo base | no aplica | no disponible | no disponible | no disponible | Hugging Face |
| Kits IQ4 / Q5 de la familia ShaetherLm | 35B MoE (A3B) | IQ4 / Q5 | 32.768 arranque | no disponible en esta ficha | no disponible | releases de ShaetherLm 1.8.0 |

No se dispone de datos para comparar con otros modelos MoE de la misma categoria fuera de esta familia.

## Limitaciones y advertencias

- Licencia no disponible: el repositorio no declara licencia, por lo que cualquier uso comercial exige verificar previamente los terminos del modelo base de SC117 y del adaptador de strata-engine.
- El repositorio es una model card, no las ponderaciones: el tamano del repo es 0,0 GB y los pesos se descargan externamente; sin el INSTALL.cmd no hay modelo utilizable.
- La variante abliterated modifica los pesos para reducir rechazos, lo que puede incrementar respuestas a peticiones daninas y requerir filtros y revision humana en productos.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas de seguridad, sesgo ni fidelidad factual para este modelo ni para su base.
- Rendimiento medido unicamente en una configuracion concreta (RTX 5070 Ti, 32 GB RAM, motor 0.1.97, perfil XHigh); los numeros no son extrapolables a otras GPUs ni versiones de motor.
- La estabilidad con ventana completa no esta garantizada en el nivel T3 segun el propio autor; el minimo de `--spec 2` se impone como precaucion en ausencia de Loop.
- Colision de puertos con el kit IQ4 (ambos usan 8194) si se ejecutan sin cerrar el servidor anterior.
- Dependencia de Windows de 64 bits, driver NVIDIA compatible con CUDA 13 y ~90 GB libres en SSD; no hay soporte documentado para otros sistemas.
- Idiomas soportados no declarados: no hay garantia de calidad fuera del idioma en que se haya entrenado el modelo base.
- Sin datos de tool calling ni soporte de agentes verificado; el benchmark descrito no aporta evidencia sobre ese tipo de uso.

## Enlaces

- Hugging Face: https://huggingface.co/sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-Q6-K-XL-STRATA
- Pesos base (SC117, UD-Q6_K_XL): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Arbol de pesos UD-Q6_K_XL: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/tree/main/UD-Q6_K_XL
- Adaptador Strata Loop oficial: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Release de ShaetherLm 1.8.0 y kits de Windows: https://github.com/sebast242-creator/ShaetherLm/releases/tag/1.8.0
- Guia del kit Windows: https://github.com/sebast242-creator/Qwen4-35B-Abliterated-Q6-Loop-Strata-for-Windows
- Strata 0.2.47 / Control 0.1.99 y motor CUDA 13 0.1.99: https://github.com/Niko1221/Strata/releases/tag/v0.2.47
- Consola de benchmark x1: https://raw.githubusercontent.com/sebast242-creator/ShaetherLm/efc831f056f4915bf6d13d5b8f6a9a26da0674de/benchmarks/qwen4-35b/ud-q6-k-xl-x1.png
- Consola de benchmark x2: https://raw.githubusercontent.com/sebast242-creator/ShaetherLm/efc831f056f4915bf6d13d5b8f6a9a26da0674de/benchmarks/qwen4-35b/ud-q6-k-xl-x2.png
