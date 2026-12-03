# PeterPetir/Qwen3.5-4B-Local-Q4KM-GGUF

## Resumen

Qwen3.5-4B-Local-Q4KM-GGUF es una cuantizacion en formato GGUF del modelo Qwen3.5-4B (4.205.751.296 parametros), publicada por el usuario PeterPetir bajo licencia Apache 2.0. Se trata de un release orientado a inferencia 100% en CPU: el fichero Q4_K_M ocupa 2.51 GiB y esta disenado para funcionar con 8 GB de RAM sin GPU, con una ventana de contexto probada de 8192 tokens. El modelo base es un transformer hibrido de la familia Qwen3.5, con arquitectura `qwen35` que combina capas Gated DeltaNet y GQA.

La particularidad de esta publicacion es que no se limita a redistribuir el modelo: el autor lo presenta como parte de un stack de agente local, emparejado con una CLI en Rust llamada `rusdi` (2.1 MB) que anade tool calling nativo compatible con OpenAI, proteccion anti-bucle en tres capas y formateo ASCII de matematicas en terminal. La cuantizacion mantiene en Q6_K los tensores mas sensibles (`token_embd.weight`, `attn_v` y `ffn_down`) mientras aplica Q4_K_M al resto, con un coste efectivo de 5.13 bits por peso.

Es relevante ahora porque demuestra que un modelo de 4B puede ejecutar flujos de agente con tool calling en hardware de consumo sin GPU, algo que hasta hace poco requeria al menos una GPU dedicada o modelos significativamente mas pequenos. El repositorio incluye binarios precompilados para Linux x86_64, un Modelfile para Ollama y guias de configuracion de contexto y KV cache segun la RAM disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen35` (hibrida: Gated DeltaNet + GQA, ratio 3:1) |
| Parametros totales | 4.205.751.296 (4,21B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens probados (hasta 65536 segun RAM con KV cache q8_0) |
| Tipos de cuantizacion | Q4_K_M (5.13 BPW efectivos), con `token_embd.weight`, `attn_v` y `ffn_down` en Q6_K |
| Idiomas soportados | en, id |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `Qwen3.5-4B-HauhauCS-Aggressive-Q4_K_M.gguf`, 2.51 GiB) |

## Arquitectura y entrenamiento

La arquitectura declarada es `qwen35`, una variante hibrida en la que el 75% de las capas (24 de 32) son capas Gated DeltaNet de memoria constante y solo el 25% restante (8 de 32) emplean atencion con KV cache convencional (GQA). Esta distribucion es la que permite manejar contextos largos con un consumo de RAM contenido: el KV cache solo crece sobre una cuarta parte de las capas, y con cuantizacion q8_0 y `flash-attn` activado el autor reporta un uso de aproximadamente 4.9 GB de RAM para 8192 tokens de contexto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base Qwen3.5-4B paso por fases de RLHF o DPO. El autor indica que esta cuantizacion se genero a partir de una variante ya modificada del modelo base, `Qwen3.5-4B-Uncensored-HauhauCS-Aggressive`, partiendo de precision Q6_K. La innovacion tecnica destacable de la publicacion no esta en el entrenamiento sino en el empaquetado: la preservacion selectiva de tensores sensibles en Q6_K dentro de un fichero Q4_K_M, y el harness `rusdi` que anade proteccion anti-bucle y tool calling nativo sobre `llama-server --jinja`.

## Capacidades

- Generacion de texto conversacional en ingles e indonesio.
- Tool calling nativo compatible con OpenAI (`tool_calls` como `finish_reason`), con herramientas predefinidas `read_file`, `list_dir` y `run_python` en sandbox (sin `run_shell`).
- Ejecucion de flujos de agente multi-paso a traves de la CLI `rusdi`.
- Proteccion anti-bucle en tres capas para evitar repeticiones patologicas en generacion.
- Formateo instantaneo de matematicas en ASCII en la CLI, sin LaTeX en bruto.
- Modo thinking desactivable mediante `chat_template_kwargs: {"enable_thinking": false}` (etiquetas think), recomendado para evitar bucles.
- Inferencia 100% en CPU con cuantizacion KV cache q8_0 y flash attention.
- Compatibilidad con endpoints OpenAI a traves de `llama-server`.

## Casos de uso

- Agente local de gestion de ficheros: la CLI `rusdi` expone `read_file` y `list_dir` como herramientas nativas, de modo que el modelo puede inspeccionar un repositorio y responder preguntas sobre su contenido sin salir de la maquina ni enviar datos a la nube.
- Automatizacion de analisis de datos en local: con la herramienta `run_python` en sandbox, el modelo puede ejecutar scripts de calculo sobre ficheros locales y devolver resultados, util para entornos con requisitos de privacidad.
- Asistente de terminal para desarrolladores sin GPU: con 2.51 GiB de fichero y 8 GB de RAM minimos, se puede desplegar en portatiles modestos o servidores de bajo coste para tareas de generacion de texto y resumen de codigo.
- Prototipado de pipelines de tool calling: al exponer una API compatible con OpenAI via `llama-server`, sirve como sustituto local de APIs comerciales durante el desarrollo de agentes, sin coste por token.
- Chat multi-turno con contexto moderado: los 8192 tokens probados permiten mantener conversaciones con historial y esquemas de herramientas en sesiones de trabajo, con la posibilidad de subir a 16384 o 32768 tokens en equipos con 16 GB de RAM.
- Despliegue en dispositivos Apple Silicon: el autor documenta compilacion del harness desde fuente para macOS y ARM64, lo que permite ejecutar el agente en portatiles M1 o superiores sin GPU dedicada.
- Entornos aislados o air-gapped: al ser un unico fichero GGUF con binario precompilado, se puede trasladar a maquinas sin conexion para tareas de generacion y analisis de texto.

## Benchmarks y rendimiento

El autor reporta datos de throughput en CPU segun la configuracion de contexto, pero no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Configuracion | Contexto | RAM aproximada | Throughput reportado |
|---|---|---|---|
| CPU, 8 GB RAM con navegador/IDE abiertos | 3072-4096 | ~4.0 GB | 7.9-10.5 t/s |
| CPU, 8 GB RAM en terminal dedicada | 8192 | ~4.9 GB | no disponible |
| CPU, 16 GB RAM | 16384-32768 | no disponible | no disponible |
| CPU, 32 GB+ RAM | 32768-65536 | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB, el release es explicitamente CPU-only.
- GPU recomendadas: ninguna requerida; el autor menciona la opcion de anadir `-ngl 99` en `llama-server` para descargar capas a GPU si se dispone de ella, pero no detalla VRAM necesaria.
- CPU: minimo 4 nucleos x86_64 con AVX2 o ARM64; recomendado Intel i5/i7 de 10a generacion o superior, Ryzen 5+ o Apple Silicon M1+.
- RAM: minimo 8 GB (contexto 3072-8192 con KV q8_0); recomendado 12-16 GB para evitar swap con navegador e IDE abiertos.
- Almacenamiento: 4 GB libres en SSD como minimo, 6 GB+ en NVMe recomendado.
- Cabe en cualquier equipo de consumo sin GPU dedicada; tambien en GPU de consumo si se descargan capas, aunque no se documenta el reparto.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `--jinja`, `--flash-attn on`, `--cache-type-k q8_0`, `--cache-type-v q8_0`), Ollama (mediante `Modelfile` incluido) y la CLI `rusdi` (binario Linux x86_64 o compilacion desde fuente con Cargo).
- Latencia y throughput: 7.9-10.5 tokens/s en CPU con 8 GB de RAM y contexto 3072-4096; no se documenta throughput para contextos mayores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Enfoque |
|---|---|---|---|---|
| Qwen3.5-4B-Local-Q4KM-GGUF (este) | 4,21B | 8192 probados (hasta 65536) | GGUF, Apache 2.0 | CPU-only, agente local con tool calling |
| Qwen3.5-9B-Shrunk-OutQ6K-GGUF (mismo autor) | no disponible | no disponible | GGUF, no disponible | Release previo de 9B del mismo autor |
| Qwen/Qwen3.5-4B (modelo base) | 4,21B | no disponible | safetensors, no disponible | Pesos originales sin cuantizar |

No se dispone de datos de benchmarks ni de comparativas con modelos de otros autores en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- El modelo base es una variante "uncensored" (`Qwen3.5-4B-Uncensored-HauhauCS-Aggressive`), lo que implica que se han relajado los filtros de seguridad; no es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de bucles de generacion con el modo thinking activado; el autor recomienda desactivarlo con `enable_thinking: false` y aplicar `repeat_penalty = 1.05`. La proteccion anti-bucle solo esta implementada en la CLI `rusdi`, no en `llama-server` ni en Ollama.
- Soporte idiomatico limitado a ingles e indonesio; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Solo se han probado 8192 tokens de contexto; las configuraciones superiores (16384-65536) se presentan como recomendaciones por RAM, no como valores validados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la variante uncensored pueden arrastrar obligaciones o restricciones adicionales no detalladas en esta ficha.
- El binario `rusdi` solo se distribuye precompilado para Linux x86_64; macOS, Windows y ARM64 requieren compilar desde fuente con Rust.
- El throughput en CPU (7.9-10.5 t/s) es bajo para aplicaciones interactivas exigentes; no apto para serving de alta concurrencia.
- No hay datos publicados de benchmarks estandar, por lo que la calidad real del modelo en tareas de razonamiento o codigo no puede verificarse de forma independiente con la informacion disponible.
- El repositorio tiene muy poca traccion (1159 descargas, 1 like) y un unico autor; no hay validacion de la comunidad sobre la calidad de la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/PeterPetir/Qwen3.5-4B-Local-Q4KM-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del harness `rusdi` y benchmarks: https://github.com/peterpetir123/qwen3.5-4b-local-agent
- Portfolio del autor: https://peterpetir123.github.io
- Release previo de 9B: https://huggingface.co/PeterPetir/Qwen3.5-9B-Shrunk-OutQ6K-GGUF
