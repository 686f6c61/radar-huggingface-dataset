# prismdata/Perdix-Coder-30B-GGUF

## Resumen

Perdix-Coder-30B-GGUF es una distribucion en formato GGUF de un modelo afinado de codigo y llamadas a herramientas desarrollado por prismdata. Parte de una base de 30.000 millones de parametros (Meta Muse Glimmer 1.5 30B) sobre la que se aplica un ajuste especifico orientado a traducir peticiones de desarrollo, principalmente en coreano, en llamadas a funciones con argumentos precisos.

Su propuesta de valor es la fidelidad en la generacion de argumentos: patrones de ficheros, cadenas entrecomilladas y valores numericos. Sobre 59 peticiones coreanas especificas el modelo selecciona la herramienta esperada en el 100 % de los casos y acierta el conjunto completo de argumentos en el 93,22 %, frente al 86,44 % y 71,19 % de la version V1. Ademas incluye un adaptador LoRA de rango 8 (426 KB) y un modelo borrador para decodificacion especulativa, ambos empaquetados en el mismo repositorio.

Es relevante porque aborda un problema practico de los agentes de codigo: que el modelo no parafrasee ni altere los argumentos de una herramienta, algo critico cuando el host ejecuta comandos sobre el sistema de ficheros. La licencia Apache 2.0 facilita su uso comercial e integracion en servidores compatibles con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, afinado con LoRA sobre Meta Muse Glimmer 1.5 30B (detalles de capas no disponibles) |
| Parametros totales | No disponible (el repositorio indica 30B en el nombre; el alcance del recuento de parametros no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 16.384 tokens (valor de configuracion de la ejecucion evaluada con `-c 16384`) |
| Tipos de cuantizacion | Q4_K (GGUF principal); pesos de atencion y cache KV en q8_0 durante la evaluacion |
| Idiomas soportados | Coreano y ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); LoRA en GGUF; modelo borrador DFlash-2 en GGUF |

## Arquitectura y entrenamiento

El modelo se construye en dos etapas sobre Meta Muse Glimmer 1.5 30B. En la primera se ajusta la compuerta de atencion final (attention gate) del ultimo bloque en un Apple M5 con 24 GB de memoria unificada, dando lugar a la version V1 en GGUF Q4_K de 15,73 GB con esa compuerta en FP16. En la segunda, con V1 congelado, se entrena un LoRA de 212.992 parametros sobre la proyeccion descendente del ultimo feed-forward (FFN-51), con rango 8, alpha 8 y escala 1.0, a partir de 700 ejemplos de entrenamiento y 134 de validacion; el checkpoint seleccionado es el de la epoca 4 de 6.

El despliegue evaluado usa llama.cpp con una plantilla de chat propia (`perdix.jinja`) y decodificacion especulativa con un borrador DFlash-2 Q4_K de 1,88 GB (`--spec-type draft-dflash2`, hasta 7 tokens de borrador). La plantilla incluye un parametro de esfuerzo de razonamiento (`--reasoning-effort low`) y el modelo puede emitir etiquetas think. No se detallan en la informacion disponible la composicion completa del dataset de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Llamada a herramientas y funciones (tool calling y function calling) con argumentos en JSON, orientada a instrucciones XML y esquemas de herramienta.
- Conservacion de patrones de fichero, texto entrecomillado y argumentos numericos sin parafrasearlos.
- Razonamiento de un paso por llamada (el modelo devuelve la primera llamada de cada herramienta).
- Modo de razonamiento configurable por esfuerzo (etiquetas think; valor usado en evaluacion: `low`).
- Compatible con la API de chat completions de OpenAI a traves de llama-server.
- Decodificacion especulativa soportada mediante el borrador DFlash-2 incluido.

## Casos de uso

- Agente de codigo en terminal: el modelo traduce ordenes en coreano o ingles como «busca los ficheros `*.conf` en `/app`» a la llamada `glob` con patron y ruta exactos, evitando expandir patrones a subdirectorios.
- Asistentes de edicion en IDE: integrado tras una capa que valide rutas, tipos de argumento y permisos, genera llamadas a herramientas de lectura y modificacion de ficheros con valores precisos.
- Automatizacion de flujos de consulta de datos: las peticiones con filtros numericos o cadenas entrecomilladas se convierten en argumentos sin reescritura, lo que reduce errores en consultas contra servicios mock o reales.
- Servidor local compatible con OpenAI: se despliega con `llama-server` y `--chat-template-file perdix.jinja` para sustituir a un端点 remoto en entornos internos con GPU NVIDIA DGX o Apple M5.
- Soporte bilingue coreano-ingles en herramientas de desarrollo: equipos que emiten ordenes en coreano pueden usar un modelo con evaluacion medida en ese idioma (KMMLU) y en ingles (MMLU, HumanEval+).
- Evaluacion de fiabilidad de argumentos en pipelines: el repositorio incluye `eval/summary.csv`, `BENCHMARKS.md` y `examples/glob.json` para reproducir las comprobaciones de caja de arena antes de poner el modelo en produccion.
- Prototipado con decodificacion especulativa: usar el borrador DFlash-2 para reducir latencia de generacion en entornos donde se prioriza el tiempo de respuesta sobre el consumo de VRAM adicional.

## Benchmarks y rendimiento

| Evaluacion | Perdix V1 | Perdix-Coder |
|---|---:|---:|
| Seleccion de herramienta (59 peticiones) | 86,44 % | 100,00 % |
| Herramienta y argumentos (59 peticiones) | 71,19 % | 93,22 % |
| Comprobaciones en caja de arena (59 peticiones) | 67,80 % | 91,53 % |
| MMLU | 79,52 % | 79,56 % |
| CodeMMLU | 67,64 % | 67,56 % |
| HumanEval+ pass@1 | 91,46 % | 92,07 % |
| KMMLU | 57,93 % | 57,73 % |

Las pruebas de herramientas evaluan una primera llamada por herramienta sobre 59 peticiones coreanas; los fallos previos informaron el entrenamiento, por lo que las cifras describen ese conjunto concreto. Los benchmarks publicos se ejecutaron con un prompt fijo en un NVIDIA DGX. La evaluacion de herramientas uso instrucciones XML y esquemas.

## Requisitos de hardware

- VRAM estimada para el modelo principal Q4_K (15,73 GB) mas cache KV en q8_0 y borrador DFlash-2 Q4_K (1,88 GB): el propio repositorio describe una ejecucion verificada en un NVIDIA DGX y el entrenamiento de la compuerta final en un Apple M5 con 24 GB de memoria unificada.
- GPU recomendadas: NVIDIA DGX (configuracion evaluada); Apple M5 con 24 GB de memoria unificada para etapas de ajuste.
- Cabe en GPU de consumo: no hay datos especificos para RTX 4090 u otras tarjetas consumer en la informacion disponible; el tamano del GGUF principal (15,73 GB) mas el borrador (1,88 GB) y la cache KV exigen una GPU con al menos ~20 GB en regimen de inferencia con especulacion.
- Opciones de despliegue: llama.cpp (`llama-server`) en la revision `4ce0974e706b419540b3b3e94d08210963761654`; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles. La configuracion evaluada usa `-ngl 99`, `-b 256`, `-ub 256`, `-np 1`, `-fa on` y decodificacion especulativa con hasta 7 tokens de borrador.
- La ejecucion sin decodificacion especulativa se obtiene omitiendo las opciones `-md` y `--spec-type`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Idiomas | Licencia |
|---|---|---|---|---|---|
| Perdix-Coder-30B-GGUF | ~30B (no verificado) | 16.384 | Si, con LoRA especifico | ko, en | Apache 2.0 |
| Perdix V1 (30B) | ~30B (no verificado) | No disponible | Si, sin adaptador | ko, en | Apache 2.0 |
| Meta Muse Glimmer 1.5 30B GGUF | 30B | No disponible | No especificado | No disponible | Apache 2.0 con politica de uso upstream |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo puede alterar desplazamientos de caracteres, anadir campos opcionales o parafrasear texto destinado a almacenamiento: hay que validar los valores de los argumentos aunque el nombre de la herramienta sea correcto.
- La suite de evaluacion no establece fiabilidad en agentes de multiples pasos; las comprobaciones de ejecucion usaron fixtures aislados y servicios mock.
- La precision en conocimiento coreano cae 0,20 puntos porcentuales respecto a V1 (KMMLU 57,73 % frente a 57,93 %); KMMLU solo mide conocimiento de opcion multiple y no fluidez conversacional.
- Solo se soportan coreano e ingles; el rendimiento en castellano no esta evaluado.
- La herramienta anfitriona debe validar rutas, tipos de argumento y permisos antes de ejecutar comandos o modificar ficheros.
- La licencia Apache 2.0 aplica al modelo ajustado, pero la politica de uso upstream de Meta Muse Glimmer 1.5 30B debe respetarse.
- El recuento de parametros no esta verificado; no debe inferirse el tamano exacto de pesos ni la VRAM a partir del nombre del repositorio.
- La ejecucion evaluada depende de una revision concreta de llama.cpp; otras versiones pueden cambiar el comportamiento de la plantilla o de la decodificacion especulativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prismdata/Perdix-Coder-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/tree/916bf4e6737f6e99751310a7d4c569f21da516aa
- Politica de uso upstream: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Revision de llama.cpp evaluada: https://github.com/ggml-org/llama.cpp/tree/4ce0974e706b419540b3b3e94d08210963761654
- README en coreano, informes de benchmarks, ficheros de evaluacion, plantilla `perdix.jinja`, ejemplo `examples/glob.json`, adaptador LoRA `adapters/Perdix-FFN51-LoRA.gguf`, borrador `draft/DFlash-2-Q4_K.gguf`, `SHA256SUMS`, `MODIFICATIONS.md`, `USAGE_POLICY.md` y `LICENSE`, todos dentro del repositorio de Hugging Face.
