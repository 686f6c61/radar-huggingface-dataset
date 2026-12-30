# Xylolabs/Qwen3.5-27B-tt-model

## Resumen
Qwen3.5-27B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de texto Qwen/Qwen3.5-27B (27.000 millones de parametros) sobre hardware Tenstorrent Blackhole, en concreto una unica chip P150 con 32 GB de GDDR6. No se trata de un modelo entrenado desde cero, sino de un bundle de scripts, servidor compatible con la API de OpenAI y pesos cuantizados en formato bfp4 que se sirven a traves de ttnn 0.83.0, tensix-runner y tensix-kernels.

El paquete resuelve un problema concreto de despliegue: llevar un modelo de 27B a aceleradores Tenstorrent con inferencia de un solo usuario (max_num_seqs: 1), contexto por defecto de 4.224 tokens y una ventana de pesos de 20,62 GB en el repositorio de pesos asociado. Incluye el soporte de tool calling y un modo de razonamiento desactivado por defecto que se activa mediante el parametro enable_thinking del template de chat.

Es relevante ahora porque amplia el catalogo de modelos de texto de gran tamano ejecutables en Blackhole fuera del ecosistema GPU tradicional (NVIDIA/AMD), con metricas de rendimiento publicadas por perfil de hardware (p150, p300, p300x2) y una licencia permisiva Apache-2.0 tanto para scripts como para pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base Qwen3.5-27B, transformer de generacion de texto) |
| Parametros totales | 27B (segun nombre del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | 4.224 tokens por defecto en el servidor incluido |
| Tipos de cuantizacion | bfp4-packed (formato BFP4 de Tenstorrent) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y servidor: Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos con licencia upstream apache-2.0) |
| Formato de pesos | bfp4-packed (20,62 GB), cargados desde Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix (revision 7b9d4cdd90b2) |

Otros datos tecnicos relevantes: runtime ttnn 0.83.0, SFPI 7.96.0 provisto por install.sh, TT-KMD >= 2.11, Linux x86_64, y una chip Tenstorrent Blackhole (32 GB GDDR6). El servidor HTTP es compatible con OpenAI.

## Arquitectura y entrenamiento
El modelo base es Qwen/Qwen3.5-27B, un transformer de generacion de texto. Xylolabs no documenta en la model card la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF, DPO u otras tecnicas de alineamiento sobre el modelo base. Lo que si documenta es la ruta de cuantizacion: los pesos originales de Qwen3.5-27B se transforman a un formato bfp4 empaquetado (bfp4-packed) que se ejecuta sobre la pila de Tenstorrent.

La innovacion tecnica destacable es la propia pila de ejecucion. El bundle usa tensix-runner y tensix-kernels (commits fijados en install.sh) para compilar kernels TT-NN por longitud de prompt en la cache .tt-cache del primer arranque. El servidor es compatible con OpenAI, soporta tool calling con tipado de argumentos en las llamadas a herramientas segun el changelog del 2026-12-30, y expone un modo de razonamiento opcional mediante enable_thinking. El decode es "plain decode sin MTP" (multi-token prediction), segun las notas del perfil de rendimiento. Tambien segun el changelog, el streaming conserva listas y oculta cadenas de stop, y la ocupacion de un puerto se reporta antes de cargar el modelo.

## Capacidades
- Generacion de texto en entrada texto y salida texto.
- Soporte de tool calling / function calling, con conservacion de tipos de argumento en las llamadas a herramientas (segun el changelog del 2026-12-30).
- Modo de razonamiento (etiquetas think) desactivado por defecto; se activa enviando `"chat_template_kwargs": {"enable_thinking": true}` en la peticion.
- Compatibilidad con la API de OpenAI a traves del servidor HTTP incluido en el bundle.
- Ejecucion de un unico usuario concurrente (`max_num_seqs: 1`), con contexto por defecto de 4.224 tokens.
- Capacidades derivadas del modelo base Qwen3.5-27B (razonamiento, codigo, matematicas, multilingues, etc.): la model card no detalla cuales se conservan tras la cuantizacion bfp4.

## Casos de uso
- Despliegue local en hardware Tenstorrent Blackhole: el bundle permite ejecutar Qwen3.5-27B en una unica chip P150 (32 GB) sin depender de GPUs NVIDIA o AMD, con un servidor OpenAI-compatible listo para consumir mediante `tt-model serve`.
- Prototipos y entornos de investigacion con poca concurrencia: con `max_num_seqs: 1` y contexto de 4.224 tokens, el caso natural es un usuario experimental que evalua la fidelidad de Qwen3.5-27B en BFP4 frente al modelo base.
- Asistentes conversacionales de un solo hilo: el servidor expone template de chat y permite activar el modo de razonamiento (etiquetas think) via `enable_thinking`, lo que sirve para comparar respuestas con y sin razonamiento explicito en tareas de un paso.
- Integracion con agentes y herramientas: el soporte de tool calling con tipos de argumento conservados permite exponer APIs locales como funciones, util en demos de agentes o pipelines multi-paso de bajo volumen.
- Evaluacion de rendimiento en Blackhole: el perfil p150 reporta TTFT de 506,9 ms, prefill de 1.010 tok/s y decode de 21,28 tok/s con ISL 512 y OSL 128, datos utiles para dimensionar despliegues con 1, 2 o 4 chips (perfiles p150, p300 y p300x2).
- Generacion de codigo en entornos air-gapped: al ser un bundle con pesos descargados, `tt-model pull --with-weights` y servidor local, es adecuado para el desarrollo de tareas de codigo en redes aisladas donde no se puede usar un endpoint en nube.
- Servidor de inferencia para aplicaciones de un solo tenant: el servidor HTTP compatible con OpenAI actua como backend local para aplicaciones con un unico usuario.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks del modelo en la informacion disponible. La model card unicamente aporta metricas de rendimiento por perfil de hardware, no de calidad:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 506,9 | 1.010,0 | 21,28 | 82,9 | 3,784 | 1 chip, bfp4-packed (d4096: 20,72) |
| p300 | 512 | 128 | 1 | 347,7 | 1.472,4 | 30,60 | 142,2 | 4,299 | 2 chips, bfp4-packed (d4096: 30,05) |
| p300x2 | 512 | 128 | 1 | 237,3 | 2.158,0 | 51,32 | 234,4 | 4,563 | 4 chips, bfp4-packed (d4096: 50,77) |

Mediciones sobre Blackhole p300c (TT-QuietBox 2, TDP 180 W, batch 1, decode plano sin MTP, ttnn 0.83.0, telemetria hwmon a 4 Hz).

## Requisitos de hardware
- Una chip Tenstorrent Blackhole con 32 GB de GDDR6 como minimo para el perfil p150.
- Memoria de pesos: 20,62 GB en bfp4-packed, cargables desde Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix (revision 7b9d4cdd90b2).
- Plataforma: Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 (se provisiona en el venv durante install.sh), ttnn 0.83.0.
- No es compatible con GPU convencionales (RTX, A100, H100) ni con cabinas consumer en el sentido habitual: el bundle esta escrito para la pila de Tenstorrent/TT-NN. En una GPU estandar se usaria el modelo base Qwen3.5-27B con cuantizaciones de vLLM o llama.cpp, pero eso no forma parte de este paquete.
- Opciones de despliegue incluidas: servidor HTTP compatible con OpenAI (`tt-model serve --port 20000`), cli `tt-model` y `tt-model check --tools` para validar tool calling.
- Latencia y throughput: TTFT de 506,9 ms y 21,28 tok/s de generacion en p150; 347,7 ms y 30,60 tok/s en p300; 237,3 ms y 51,32 tok/s en p300x2 (ISL 512, OSL 128, un usuario). Prefill de 1.010 tok/s en p150, 1.472,4 en p300 y 2.158 en p300x2.
- Primer arranque: compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que introduce una latencia inicial adicional no cuantificada.

## Comparativa con modelos similares

| Modelo / variante | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-27B-tt-model (este) | 27B | 4.224 tokens (default) | bfp4-packed, Tenstorrent Blackhole P150 | Apache-2.0 | Hugging Face, bundle tt-model |
| Qwen/Qwen3.5-27B (base) | 27B | no disponible | pesos originales, GPU convencional | apache-2.0 | Hugging Face |
| Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix | 27B | no disponible | bfp4-packed, pesos para Tenstorrent | apache-2.0 | Hugging Face |

La model card no indica modelos comparables dentro del ecosistema Tenstorrent ni alternativas publicadas por el autor, por lo que el resto de la comparativa queda como no disponible.

## Limitaciones y advertencias
- Un unico usuario concurrente (`max_num_seqs: 1`): no sirve para cargas multi-tenant ni batching de produccion.
- Contexto por defecto de 4.224 tokens: por debajo de lo habitual en modelos de 27B actuales; no se documenta si es ampliable en configuracion.
- Cuantizacion agresiva a bfp4: sin datos de benchmarks de calidad, no se puede medir la perdida frente al modelo base en MMLU, HumanEval u otras evaluaciones.
- El decode es plano, sin MTP, segun las notas de rendimiento, lo que limita el throughput a 21,28 tok/s en p150 con batch 1.
- El bundle es un proyecto comunitario independiente no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Requisitos estrictos: Linux x86_64, TT-KMD >= 2.11, Blackhole P150 y compilacion inicial de kernels en .tt-cache; no hay soporte documentado para GPU NVIDIA/AMD ni para macOS o Windows.
- Idiomas soportados no documentados en la ficha de este bundle; habria que consultar el modelo base.
- No se documenta el contenido exacto del template de chat ni el comportamiento de turnos multi-paso con tool calling mas alla de lo indicado en el changelog.
- Aunque la licencia es Apache-2.0, la reproducibilidad depende de commits fijados de tensix-runner y tensix-kernels que pueden cambiar de disponibilidad.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-tt-model
- Modelo base Qwen/Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- Pesos Tenstorrent Tensix (bfp4-packed): https://huggingface.co/Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-27b-tt-model/
- tenstorrent/tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
