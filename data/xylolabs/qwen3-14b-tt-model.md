# Xylolabs/Qwen3-14B-tt-model

## Resumen
Xylolabs/Qwen3-14B-tt-model es un paquete de ejecucion ("tt-model") preparado por Xylolabs para correr el modelo Qwen/Qwen3-14B sobre un unico chip Tenstorrent Blackhole. No es un entrenamiento nuevo: reempaqueta los pesos originales de Qwen3-14B (licencia Apache-2.0) en un formato bfp4 empaquetado y los acompaña de kernels y un servidor compatible con la API de chat de OpenAI.

El problema que resuelve es la portabilidad: permite ejecutar un modelo de 14.000 millones de parametros en hardware Tenstorrent (TT-QuietBox 2, chips p150 y p300c) sin GPU NVIDIA, mediante `tt-model-manager`, TT-NN 0.83.0 y SFPI 7.96.0 sobre Linux x86-64. El modelo base Qwen3-14B es un transformer denso de la familia Qwen3, con modo de razonamiento ("thinking") que en este paquete esta desactivado por defecto.

Es relevante ahora por su publicacion muy reciente (20 de diciembre de 2026) y por ser un ejemplo temprano de cuantizacion bfp4 nativa para Tensix, con metricas de rendimiento medidas y publicadas: 47,3 tok/s en decodificacion y 2.638 tok/s en prefilling sobre un chip Blackhole p300c con limite de 180 W.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3-14B) |
| Parametros totales | 14.000 millones (14B, segun el nombre del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la ficha; el benchmark de decodificacion se midio con 4.096 tokens de contexto |
| Tipos de cuantizacion | bfp4 (block floating point de 4 bits, empaquetado en el export `bfp4-packed/`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (tanto el codigo del bundle como los pesos) |
| Formato de pesos | Export `bfp4-packed/` del repositorio Xylolabs/Qwen3-14B-Tenstorrent-Tensix (formato propietario para Tenstorrent, no GGUF ni safetensors) |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen/Qwen3-14B, un transformer denso de la familia Qwen3 desarrollada por Alibaba. Este repositorio no entrena ni ajusta el modelo: es un artefacto de despliegue que reempaqueta los pesos del modelo base en un formato bfp4 (block floating point de 4 bits) pensado para ejecutarse en los nucleos Tensix de Tenstorrent. Los detalles de arquitectura interna (numero de capas, dimensiones de atencion, tipo de atencion) y los datos de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO) no se detallan en la informacion disponible y corresponderian a la model card original de Qwen3-14B.

La innovacion tecnica de este paquete es la cadena de ejecucion: usa `tensix-runner` y `tensix-kernels` (v0.4.0, con commits fijados en `install.sh`), TT-NN 0.83.0, SFPI 7.96.0 y decodificacion trazada (traced decode). El servidor expone mensajes de chat en formato OpenAI y aplica la plantilla de chat del checkpoint. La primera ejecucion compila los kernels del dispositivo en la cache del bundle. El modo de razonamiento de Qwen3 esta desactivado por defecto y se activa enviando `"chat_template_kwargs": {"enable_thinking": true}` en la peticion.

## Capacidades
- Generacion de texto en modo chat, con plantilla de conversacion del checkpoint y soporte de mensajes estilo OpenAI.
- Razonamiento opcional mediante el modo "thinking" de Qwen3 (activado por peticion con `enable_thinking: true`).
- Tool calling / function calling: la actualizacion del 30 de diciembre de 2026 indica que las llamadas a herramientas conservan los tipos de los argumentos.
- Streaming de respuestas con soporte de listas y ocultacion de cadenas de parada (stop strings).
- Capacidades heredadas del modelo base Qwen3-14B (generacion, instrucciones, matematicas basicas: el ejemplo de la ficha es "What is 17 * 24?"), aunque no se detallan en la informacion disponible.
- Deteccion de puerto ocupado antes de cargar el modelo, como mejora operativa del servidor.

## Casos de uso
- Inferencia local sobre hardware Tenstorrent: servir Qwen3-14B en un chip Blackhole unico (TT-QuietBox 2 o p150) con `tt-model serve`, evitando GPU NVIDIA y con un consumo medido de 82 W medios y 1,70 J por token.
- Integracion en aplicaciones con interfaz OpenAI: el servidor acepta mensajes de chat en ese formato, por lo que clientes y SDKs existentes pueden apuntar al puerto 20000 sin cambios de protocolo.
- Asistentes con tool calling: las llamadas a funciones conservan los tipos de argumento, lo que permite encadenar herramientas en flujos de agentes sobre el servidor local.
- Evaluacion y prototipado en entornos de investigacion: el paquete simplifica la reproduccion con comandos `tt-model pull` y `tt-model serve`, y el benchmark de la ficha sirve como referencia de rendimiento reproducible.
- Procesamiento por lotes del lado del cliente (prompt de 512 tokens a 2.638 tok/s de prefill): util para tareas de resumen o clasificacion con entradas medianas y salidas cortas, donde el prefill domina el coste.
- Despliegue en entornos con restricciones termicas o electricas: el limite de 180 W del QuietBox 2 y el consumo de 82 W medidos lo hacen apto para escritorios o laboratorios con presupuesto electrico ajustado.
- Automatizacion de agentes de programacion: la ficha incluye un prompt listo para que un agente de codigo instale y arranque el modelo mediante `tt-model`.

## Benchmarks y rendimiento

Mediciones publicadas en la ficha, tomadas el 28 de diciembre de 2026 en un chip Blackhole p300c de un TT-QuietBox 2 (limite 180 W), con tensix-runner y tensix-kernels v0.4.0, ttnn 0.83.0, un usuario, decodificacion trazada y CPU boost desactivado. Mediana de tres ejecuciones sobre tres textos en prosa, con minimo y maximo entre parentesis.

| Prueba | Tok/s |
|---|---|
| Prompt de 512 tokens | 2.638 (2.622 a 2.643) |
| Decodificacion, 128 tokens desde el inicio | 47,3 (47,2 a 47,4) |
| Decodificacion, 128 tokens tras 4.096 tokens | 42,4 (42,4 a 42,4) |

Consumo: el chip consumio 82 W de media durante una decodificacion de 512 tokens, equivalente a 1,70 J por token. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria: no disponible de forma explicita. Con cuantizacion bfp4, los pesos de 14B ocupan teoricamente unos 7 GB, pero la ficha no confirma el uso real de memoria del chip ni de la RAM del host.
- Hardware objetivo: un chip Tenstorrent Blackhole (modelos p150 o p300c citados en la ficha), integrado en un TT-QuietBox 2 o equivalente.
- Host: Linux x86-64. `install.sh` instala TT-NN 0.83.0 y SFPI 7.96.0.
- No cabe en GPU consumer: el paquete esta orientado a Tenstorrent, no a CUDA. El modelo base Qwen3-14B podria ejecutarse en GPUs con suficiente memoria mediante otros formatos que este repositorio no ofrece.
- Despliegue: `tt-model-manager` (`tt-model pull ... --with-weights` y `tt-model serve ... --port 20000`), con tensix-runner y tensix-kernels v0.4.0. La primera ejecucion compila kernels en la cache del bundle.
- Latencia y throughput: 2.638 tok/s de prefill (512 tokens) y 47,3 tok/s de decodificacion (128 tokens, desde el inicio), con 1,70 J por token en un chip p300c con limite de 180 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-14B-tt-model | 14B denso, bfp4 | no disponible | 47,3 tok/s decode, 2.638 tok/s prefill en Blackhole | Apache-2.0 | Hugging Face + tt-model |
| Qwen/Qwen3-14B (base) | 14B denso | no disponible en la ficha | no disponible | Apache-2.0 | Hugging Face |
| Xylolabs/Qwen3-14B-Tenstorrent-Tensix | 14B denso, bfp4 | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento ni de contexto de alternativas no Tenstorrent, por lo que la comparativa de calidad queda como no disponible.

## Limitaciones y advertencias
- Es un artefacto de despliegue, no un modelo nuevo: hereda integramente las limitaciones, sesgos y tasas de alucinacion de Qwen/Qwen3-14B, que no se documentan en esta ficha.
- Dependencia dura de hardware: solo funciona con un chip Tenstorrent Blackhole en Linux x86-64; no hay version para GPU, Apple Silicon ni CPU. Requiere TT-NN 0.83.0 y SFPI 7.96.0, que fija `install.sh`.
- Compilacion inicial: la primera puesta en marcha compila los kernels del dispositivo en la cache del bundle, lo que anade tiempo de arranque.
- Cuantizacion bfp4: no se publican evaluaciones de degradacion de calidad frente a los pesos originales en bf16, por lo que la perdida de precision en tareas sensibles es desconocida.
- Idioma y cobertura: los idiomas soportados no estan declarados en la ficha; no se garantiza comportamiento en castellano.
- Contexto: no se declara la ventana de contexto; las mediciones llegan hasta 4.096 tokens, pero eso no implica que sea el maximo soportado.
- Licencia permeto de uso comercial bajo Apache-2.0, tanto codigo como pesos, pero se debe conservar el aviso de licencia y no hay garantias explicitas.
- Marca: proyecto comunitario independiente, sin afiliacion, aval ni patrocinio de Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de esa empresa.
- Estado temprano: repositorio con 0 descargas y 1 "me gusta", actualizacion mas reciente el 29 de diciembre de 2026 y un changelog del 30 de diciembre que recomienda descargar de nuevo el bundle, senal de que el formato y el servidor aun cambian con frecuencia.
- El modo de razonamiento esta desactivado por defecto; para tareas que lo requieran hay que activarlo explicitamente.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-14B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Export bfp4-packed: https://huggingface.co/Xylolabs/Qwen3-14B-Tenstorrent-Tensix/tree/ef29a5673ca8e1e0bf3da3e0096936c382f60d42/bfp4-packed
- Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-14b-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de branding/assets: https://github.com/XylolabsInc/tensix-bfp-gptq
