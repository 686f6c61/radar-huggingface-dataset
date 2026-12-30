# peonist-ai/halogen-qwen4-35b-a3b-ht4

## Resumen

halogen-qwen4-35b-a3b-ht4 es una cuantizacion en 4 bits de Qwen/Qwen4-35B-A3B empaquetada en el formato propietario `.hgn` del motor de inferencia halogen, desarrollado por peonist-ai. El modelo esta pensado exclusivamente para GPUs integradas AMD Strix Halo (arquitectura gfx1151, tambien comercializada como Ryzen AI Max+ 395), un segmento que hasta ahora carecia de soporte optimizado en los motores mainstream.

El repositorio no contiene pesos compatibles con transformers, vLLM o llama.cpp: incluye el checkpoint en formato HT (trellis-coded, 4 bits por peso), una tabla de lookup de n-gramas que el modelo consulta en la capa 1, una cabeza drafter entrenada para decodificacion especulativa, un drafter de bloques DFlash2 y una torre de vision opcional. El checkpoint principal ocupa 18,4 GB y el paquete completo suma 41,0 GB.

Su relevancia es doble: por un lado, demuestra que un MoE de 35.000 millones de parametros totales puede servirse en un equipo de escritorio con 128 GB de memoria unificada a velocidades de 161 tokens por segundo en decodificacion greedy con un solo stream, y 436 tokens por segundo agregados con 64 streams. Por otro lado, valida un formato de cuantizacion propio con contexto de 262.144 tokens y concurrencia multi-stream por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en Qwen/Qwen4-35B-A3B, en formato propietario `.hgn` con pesos trellis-coded (HT) |
| Parametros totales | ~35.000 millones (segun el identificador del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (valor por defecto del servidor halogen) |
| Tipos de cuantizacion | 4 bits por peso en trunk y expertos enrutados (formato HT). Existe una variante 5 bits (~5 GB mayor) en `peonist-ai/halogen-qwen4-35b-a3b-ht5` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base); el drafter de bloques DFlash2 tiene su propia licencia (`LICENSE-DFlash2`) |
| Formato de pesos | `.hgn` (checkpoint halogen), `.hgn` para tabla n-gramas, drafters y torre de vision; carpeta `tokenizer/` compatible con la upstream |

Detalle de ficheros del repositorio:

| Fichero | Tamano |
|---|---|
| `qwen4-35b-a3b-ht4.hgn` | 18.395.858.880 bytes (~18,4 GB) |
| `qwen4-35b-a3b-ht4-ngram.hgn` | 20.480.459.136 bytes (~20,5 GB) |
| `qwen4-35b-a3b-drafter-v2.hgn` | 510.166.272 bytes (~510 MB) |
| `qwen4-35b-a3b-drafter-v1.hgn` | 55.716.032 bytes (~56 MB) |
| `qwen4-35b-a3b-vision.hgn` | 893.196.800 bytes (~893 MB) |
| `qwen4-35b-a3b-dflash2-ht5-mixed.hgn` | 304.629.120 bytes (~305 MB) |
| `qwen4-35b-a3b-dflash2-mixed.hgn` | 304.629.120 bytes (~305 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B y la repaqueta con dos piezas propias de halogen: un formato de almacenamiento HT en el que el trunk y los expertos enrutados se guardan con codificacion trellis a 4 bits por peso, y una tabla de lookup de n-gramas que el modelo consulta desde la capa 1. Esa tabla se lee desde disco a traves de la cache de ficheros y nunca permanece residente en memoria. La cuantizacion es, por tanto, una transformacion estructural del checkpoint, no un simple reencodado de pesos: el motor de inferencia halogen es el unico que puede interpretar el formato.

En la parte de decodificacion acelerada se incluyen varias cabezas auxiliares. Por un lado, una cabeza drafter entrenada (drafter-v2, 510 MB) que permite decodificacion especulativa con hasta 8 streams simultaneos. Por otro, un drafter de bloques DFlash2 (305 MB, entrenado adicionalmente por peonist-ai en una mezcla de 4 y 8 bits) que se activa con la variable `HALOGEN_DRAFTER=block` a partir de halogen 0.24.0. Tambien se ofrece un pinpoint de prompt lookup bajo muestreo que preserva exactamente la distribucion de salida.

No constan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en modo chat y en modo razonamiento, con niveles `reasoning_effort` heredados de la plantilla del modelo base.
- Decodificacion especulativa con drafter entrenado (hasta 8 streams) y con drafter de bloques DFlash2 (opcional, modo `HALOGEN_DRAFTER=block`).
- Prompt lookup bajo muestreo con preservacion exacta de la distribucion de salida.
- Soporte de tool calling: la model card afirma explicitamente que las llamadas a herramientas funcionan.
- Soporte de vision opcional: la torre de vision (`qwen4-35b-a3b-vision.hgn`, 893 MB) se activa con `HALOGEN_VISION_TOWER=1` a partir de halogen 0.22.2.
- Concurrencia multi-stream: el modo de concurrencia esta activo por defecto y sirve de 17 a 64 streams en una sola pasada de decodificacion.
- Contexto largo nativo de 262.144 tokens por defecto, con configuracion de KV pool ampliable (hasta 393.216 posiciones con `HALOGEN_KV_SLOTS=64` y `HALOGEN_KV_POOL_POSITIONS=393216`).
- API compatible con OpenAI en el puerto 8731, con identificador de modelo `halogen-qwen4-35b-a3b`.

## Casos de uso

- Inferencia local privada en estacion de trabajo personal: un Ryzen AI Max+ 395 con 128 GB de memoria unificada puede servir el modelo sin GPU discreta ni conexion a internet, manteniendo los datos en sitio. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.
- Servidor de agentes de codigo concurrentes: con decodificacion multi-stream a 238 tok/s agregados con 8 streams greedy, el modelo puede atender en paralelo varios agentes de edicion de codigo que comparten el mismo proceso y la misma KV cache.
- Atendimiento de codigo sobre repositorios largos: el contexto por defecto de 262.144 tokens permite cargar ficheros completos o grandes secciones de un repo sin chunking, algo relevante para tareas de revision, resumen o generacion guiada por contexto.
- Asistente con tool calling en pipelines locales: la API OpenAI-compatible en el puerto 8731 permite integrar el modelo en clientes existentes (bibliotecas tipo OpenAI SDK, frameworks de agentes) que llamen a funciones locales como shell, ficheros o APIs internas.
- Analisis de imagenes en local: con la torre de vision activada, el modelo puede procesar capturas de pantalla, diagramas o documentos escaneados en un unico servicio, evitando el envio de imagenes a terceros.
- Servicio de chat multi-sesion de baja latencia: con la configuracion de 64 slots KV, el motor decodifica 436 tok/s greedy agregados, adecuado para un asistente interno con decenas de usuarios simultaneos en un solo nodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). Lo que si se publican son mediciones de throughput y prefill del propio motor sobre un Ryzen AI Max+ 395 con 128 GB y la imagen 0.22.0, con drafter activado y configuracion `HALOGEN_KV_SLOTS=64` y `HALOGEN_KV_POOL_POSITIONS=393216`, medidas sobre el socket interno del motor (sin frontend HTTP):

| Metrica | Tokens por segundo |
|---|---|
| 1 stream, decode greedy | 161 |
| 1 stream, decode con muestreo | 134 |
| 8 streams, decode (total) greedy | 238 |
| 8 streams, decode (total) con muestreo | 219 |
| 64 streams, decode (total) greedy | 436 |
| 64 streams, decode (total) con muestreo | 408 |
| Prefill a 32k tokens | 3.300 |

Las mediciones de decode usan prompts de 3.840 tokens procedentes de conversaciones de codigo y agentes, con un prompt distinto por stream.

## Requisitos de hardware

- Hardware objetivo: GPU integrada AMD Strix Halo (gfx1151, Ryzen AI Max+ 395). La model card describe el despliegue como exclusivo para esa plataforma; no se declara soporte para otras GPU.
- Memoria de pesos: unos 17 GiB fijados por el servidor con la configuracion por defecto (4 slots, 262.144 tokens de contexto) sobre un checkpoint de 18,4 GB en disco.
- Memoria para KV pool y memoria de trabajo: aproximadamente 25 GiB reservados por el servidor con los valores por defecto.
- Cache de ficheros de la tabla n-gramas: hasta 20,5 GB adicionales en disco o cache de ficheros; la tabla nunca se mantiene residente.
- Drafter: 510 MB para la cabeza especulativa v2; 305 MB para el drafter de bloques DFlash2; 893 MB para la torre de vision.
- Configuracion de referencia: un Ryzen AI Max+ 395 con 128 GB de memoria unificada.
- Despliegue: imagen de contenedor `ghcr.io/peonist-ai/halogen-flash-server:0.27.0` (requiere halogen 0.22.0 o superior para el checkpoint, 0.22.4 para el drafter v2, 0.24.0 para el drafter de bloques y la variante 5 bits). El contenedor se ejecuta con Podman o Docker, con acceso a `/dev/kfd` y `/dev/dri` y permisos de grupo adecuados (`--group-add keep-groups` en Podman; `--group-add video --group-add render` en Docker).
- No hay soporte en vLLM, llama.cpp, Ollama ni transformers. El propio autor indica que estos pesos no cargaran en esos motores.

## Comparativa con modelos similares

No hay datos publicados de benchmarks del modelo cuantizado, por lo que la comparativa se limita a datos estructurales conocidos del repositorio y del modelo base:

| Modelo | Parametros totales | Contexto | Formato | Licencia | Motor compatible |
|---|---|---|---|---|---|
| halogen-qwen4-35b-a3b-ht4 | ~35.000 M (MoE) | 262.144 | `.hgn`, 4 bits HT | Apache 2.0 | halogen 0.22.0+ |
| halogen-qwen4-35b-a3b-ht5 | ~35.000 M (MoE) | 262.144 | `.hgn`, 5 bits HT | Apache 2.0 | halogen 0.24.0+ |
| Qwen/Qwen4-35B-A3B | ~35.000 M (MoE) | no disponible | safetensors (original) | Apache 2.0 | transformers, vLLM, llama.cpp |
| Qwen3.8-Flash-Next / Qwen3.8-27B | no disponible | no disponible | compatibles con halogen | no disponible | halogen 0.22.0+ |

Las alternativas que el propio autor menciona como similares (Qwen3.8-Flash-Next, Qwen3.8-27B) se sirven con la misma imagen de halogen y el servidor selecciona el motor segun el checkpoint, pero no se detallan sus especificaciones en la informacion disponible.

## Limitaciones y advertencias

- Formato propietario: los pesos `.hgn` no cargan en transformers, vLLM ni llama.cpp. La unica via de uso es el motor halogen. Esto bloquea el uso del modelo fuera de la plataforma objetivo.
- Plataforma exclusiva: el modelo esta diseñado para Strix Halo (gfx1151). No hay soporte declarado en NVIDIA, Apple o GPU discretas AMD.
- Origen de la cuantizacion: es una cuantizacion a 4 bits del modelo base; no hay evaluacion publicada del impacto en calidad frente al original. El autor ofrece una variante 5 bits como alternativa mas fiel, con unos 5 GB adicionales de disco.
- Sesgos y alucinacion: no hay informacion publicada sobre sesgos, tasa de alucinacion ni evaluaciones de seguridad del modelo base Qwen4-35B-A3B en esta ficha.
- Idiomas: la lista de idiomas soportados no esta disponible; no se puede verificar cobertura mas alla del comportamiento del modelo base.
- Licencias: el checkpoint principal hereda Apache 2.0, pero el drafter de bloques DFlash2 tiene su propia licencia (`LICENSE-DFlash2`), que debe revisarse antes de reutilizarlo o redistribuirlo.
- Concurrencia: la decodificacion especulativa con drafter entrenado esta limitada a 8 streams; a partir de ahi el motor decodifica en una sola pasada sin esa aceleracion.
- Uso en produccion: aunque la licencia permite uso comercial, la plataforma de ejecucion (Strix Halo) es hardware de sobremesa y la memoria unificada se comparte entre CPU y GPU, lo que exige monitorizar el consumo de KV pool y cache de ficheros.
- Vision: la torre de vision no se carga por defecto; requiere `HALOGEN_VISION_TOWER=1` y halogen 0.22.2 o superior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Variante 5 bits: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht5
- Motor halogen-flash-server: https://github.com/peonist-ai/halogen-flash-server
- Documentacion de host setup: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
- Documentacion de entrada de imagenes: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/images.md
- Imagen de contenedor: ghcr.io/peonist-ai/halogen-flash-server:0.27.0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
