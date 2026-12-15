# softandsweet/qwen-qwen-image-2-1-rngd-fxbex

## Resumen

Fury Image Replay 2.1 es un paquete de inferencia empaquetado por el usuario `softandsweet` que permite ejecutar el modelo de generacion de imagenes Qwen-Image-2.1 (Qwen/Qwen-Image-2.1, checkpoint `d26bb612`) sobre aceleradores NPU Furiosa RNGD mediante el runtime `fxbX`. No es un modelo nuevo: es una conversion a formato `FuryNo5`/`.fxbx` con kernels compilados para NPU, orientada a reproducir la pipeline de texto-a-imagen en hardware Furiosa en lugar de CPU/GPU.

El paquete no incluye los pesos originales. En la primera ejecucion descarga los ficheros de texto, transformer y VAE del repositorio original de Qwen, los verifica con SHA-256 y los carga; el paquete en si ocupa aproximadamente 148 MB (el repositorio de Hugging Face declara 1,1 GB en total). Genera imagenes RGBA de 512x512 a partir de una frase, con 40 pasos fijos, sin CFG y con batch 1.

Su relevancia es acotada pero especifica: demuestra que el modelo Qwen-Image-2.1 puede ejecutarse de forma integra (text encoder, prefix KV, 40 pasos de difusion y VAE) en una NPU Furiosa RNGD sin fallback a CPU, con un PSNR RGB frente a la pipeline CPU original de 40,78 / 49,94 / 29,42 dB en tres prompts de prueba. La licencia es Qwen Research License, solo para investigacion y evaluacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (Qwen-Image-2.1) empaquetado para NPU Furiosa RNGD en formato FuryNo5/fxbX; arquitectura interna del modelo base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | No aplica como contexto de texto: el grafo de texto se rellena a 128 tokens en total y la entrada (sin mensaje de sistema) tiene un maximo de 64 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card esta en coreano e ingles; no se declaran idiomas del modelo) |
| Licencia | Qwen Research License Agreement (uso no comercial, investigacion y evaluacion) |
| Formato de pesos | Paquete `.fxbx` (FuryNo5) con kernels compilados; los pesos originales se descargan del checkpoint Qwen/Qwen-Image-2.1@d26bb612 y se verifican con SHA-256 |

Datos adicionales del empaquetado:

| Parametro | Valor |
|---|---|
| Resolucion de salida | 512x512, RGBA PNG |
| Pasos de difusion | 40 fijos |
| CFG | desactivado |
| Batch | 1 |
| Edicion de imagen | no soportada en este release |
| Resolucion 1024 | no soportada en este release |
| Tamano del paquete | ~148 MB (repo HF: 1,1 GB) |
| SDK requerido | 2026.4.0 |
| Runtime requerido | fxbX 0.9.5 o superior |
| Versiones verificadas | Torch 2.10.0+cpu, Transformers 5.20.2, Diffusers 0.43.0 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen-Image-2.1 de Qwen, un modelo de difusion texto-a-imagen. Esta ficha no dispone de informacion sobre el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens de imagen, ni sobre si se aplico RLHF, DPO u otra fase de alineamiento. Tampoco se detalla la arquitectura interna del transformer de difusion ni del text encoder.

La innovacion de este release es de despliegue, no de modelado: el autor ha convertido el checkpoint Qwen/Qwen-Image-2.1 (`d26bb61231c349cf6b7896fa83353113880e1ba3`) a un formato propio llamado FuryNo5 y lo ha empaquetado con kernels compilados para la NPU Furiosa RNGD. En ejecucion, el text encoder, el prefix KV, los 40 pasos de calculo de imagen y el VAE corren en la NPU; la tokenizacion, las tablas de posicion, el ruido inicial, la transferencia y el padding de tensores y la conversion a PNG se hacen en el host. El texto se rellena a 128 tokens en total y la entrada util se limita a 64 tokens excluyendo el mensaje de sistema.

El autor reporta que en una prueba de aceptacion con tres frases, usando la misma semilla y el mismo ruido que la pipeline CPU original, se obtuvieron PSNR RGB de 40,78, 49,94 y 29,42 dB, con comparacion visual de composicion y texto. El propio autor advierte de que se trata de una prueba pequena de aceptacion y no de un benchmark general de calidad de imagen.

## Capacidades

- Generacion de imagenes texto-a-imagen a 512x512 en formato RGBA PNG a partir de una descripcion en lenguaje natural.
- Ejecucion integra en NPU Furiosa RNGD: text encoder, prefix KV, 40 pasos de difusion y VAE, sin fallback a CPU en las pruebas reportadas.
- Renderizado de texto dentro de la imagen: el autor menciona comparacion visual de "letras" en la validacion, aunque no se cuantifica la calidad de renderizado de texto.
- Control de semilla (`seed`) para reproducibilidad.
- Servido local mediante `fxbx serve` con endpoint HTTP `/predict` que acepta `prompt`, `seed`, `size`, `steps` y `output`.
- Ejecucion por linea de comandos con `fxbx run ... --sample`.
- Capacidades no soportadas en este release: edicion de imagen, generacion a 1024, CFG, batch mayor que 1 y numero de pasos distinto de 40.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni multilinguesismo especifico.

## Casos de uso

- Evaluacion de hardware Furiosa RNGD: el paquete sirve para medir el rendimiento real de una NPU RNGD en una carga de difusion completa, con metricas ya reportadas (unos 54-59 s por peticion con profiling, de los cuales unos 25 s son los 40 pasos de calculo, y unos 105 s de tiempo total en frio incluyendo carga). Es adecuado porque expone el reparto exacto entre trabajo en NPU y trabajo en host.
- Pruebas de regresion numerica frente a la pipeline CPU: al fijar semilla y ruido y comparar PSNR RGB contra la ejecucion CPU de referencia, se puede usar como test de integracion para validar cambios de driver, SDK o runtime fxbX.
- Prototipado de generacion de ilustraciones 512x512 en entornos de investigacion: con prompts de hasta 64 tokens y 40 pasos fijos, encaja en experimentos academicos de generacion de imagenes donde no se requiere alta resolucion ni edicion.
- Generacion de imagenes con texto incrustado para pruebas de robustez: el modelo base Qwen-Image-2.1 permite incluir rotulos en el prompt (el ejemplo de la model card pide un cartel de madera con "QWEN 2.1"), util para evaluar la fidelidad de renderizado de texto en un entorno NPU.
- Integracion en un servicio HTTP interno de investigacion: `fxbx serve` expone `/predict` y permite lanzar peticiones desde Python con `requests`, lo que facilita conectar el modelo a notebooks o scripts de evaluacion sin reescribir la pipeline.
- Validacion de cadena de suministro de pesos: el flujo de descarga con verificacion SHA-256 del paquete `.fxbx` y de los ficheros originales de Qwen es adecuado para entornos donde se exige trazabilidad de artefactos antes de ejecutar modelos de terceros.
- Banco de pruebas de latencia en frio y en caliente: el autor reporta 22 s de carga inicial del modelo residente y 105 s de tiempo total en frio, datos utiles para dimensionar entornos de servicio con NPU RNGD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU, HumanEval u otros) en la informacion disponible. Los unicos datos numericos son los de la validacion del autor:

| Metrica | Valor | Contexto |
|---|---|---|
| PSNR RGB vs. pipeline CPU (prompt 1) | 40,78 dB | Misma semilla y ruido, 512x512, 40 pasos |
| PSNR RGB vs. pipeline CPU (prompt 2) | 49,94 dB | Misma semilla y ruido, 512x512, 40 pasos |
| PSNR RGB vs. pipeline CPU (prompt 3) | 29,42 dB | Misma semilla y ruido, 512x512, 40 pasos |
| Tiempo por peticion (servidor 3, con profiling) | ~54-59 s | Incluye carga de texto y etapa prefix |
| Tiempo de los 40 pasos de calculo | ~25 s | Servidor 3 |
| Carga inicial del modelo residente | ~22 s | Adicional |
| Tiempo total en frio (CLI, servidor 5) | ~105 s | Incluye carga de paquete y ejecucion |
| Tareas NPU oficiales | 701.982 | Servidor 5 |
| Fallback a CPU / recompilaciones observadas | 0 | Servidor 5 |

El autor indica explicitamente que se trata de una prueba de aceptacion pequena y no de un benchmark general de calidad de imagen.

## Requisitos de hardware

- Acelerador: NPU Furiosa RNGD con driver y SDK compatibles (SDK 2026.4.0). No es un modelo ejecutable en GPU convencional mediante este paquete.
- VRAM: no disponible. El paquete no declara requisitos de memoria del acelerador ni del host.
- GPU recomendadas: no aplica a este release; el runtime fxbX esta orientado a NPU Furiosa RNGD. No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible para este paquete. La pipeline original Qwen-Image-2.1 en CPU se usa como referencia de comparacion, pero no se detallan sus requisitos.
- Espacio en disco: ~148 MB del paquete `.fxbx` mas el espacio adicional necesario para descargar y cachear los ficheros de texto, transformer y VAE del repositorio original de Qwen.
- Opciones de despliegue: runtime `fxbx` (CLI `fxbx run`, `fxbx serve` con endpoint `/predict`, `fxbx inspect`, `fxbx validate`, `fxbx predict` con `inputs.json`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~54-59 s por peticion con profiling (unos 25 s de los 40 pasos), ~22 s de carga inicial del modelo residente y ~105 s de tiempo total en frio, segun el autor. Throughput no disponible; batch fijo de 1.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de Qwen-Image-2.1 en la informacion proporcionada, por lo que la comparativa se limita a los aspectos documentados del empaquetado.

| Modelo | Tipo | Resolucion | Pasos / CFG | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|---|
| Fury Image Replay 2.1 (este paquete) | Paquete fxbX sobre Qwen-Image-2.1 | 512x512 RGBA | 40 fijos, sin CFG | Qwen Research License (no comercial) | NPU Furiosa RNGD | Hugging Face, runtime fxbX 0.9.5+ |
| Qwen/Qwen-Image-2.1 (original) | Modelo de difusion texto-a-imagen | no disponible en la informacion | no disponible | Qwen Research License | Pipeline CPU documentada como referencia; GPU no disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: Qwen Research License Agreement, solo para investigacion y evaluacion no comercial. Cualquier uso comercial requiere una licencia separada del proveedor original de Qwen.
- Dependencia de hardware muy especifica: requiere un host Furiosa RNGD con driver, SDK 2026.4.0 y runtime fxbX 0.9.5 o superior. No hay evidencia de que funcione en GPU o CPU mediante este paquete.
- Dependencia de descarga en la primera ejecucion: los pesos no estan incluidos; hay que descargar texto, transformer y VAE del repositorio original de Qwen y verificar su SHA-256, lo que exige espacio adicional y conectividad.
- Resolucion y funcionalidad limitadas: solo 512x512, sin edicion de imagen, sin 1024, sin CFG y con 40 pasos fijos y batch 1.
- Longitud de prompt muy corta: la entrada se limita a 64 tokens excluyendo el mensaje de sistema, con grafo de texto rellenado a 128 tokens. Prompts largos o con muchas restricciones se truncaran.
- Calidad de imagen no evaluada con benchmarks: los unicos datos son tres PSNR frente a la pipeline CPU, y el propio autor advierte de que no constituyen un benchmark general. El PSNR de 29,42 dB en uno de los prompts indica divergencia apreciable en ese caso.
- Riesgo de alucinacion visual y de texto: como todo modelo de difusion texto-a-imagen, puede generar contenido incoherente o texto mal formado; no se documenta ninguna mitigacion.
- Sesgos: no se documenta analisis de sesgos del modelo base ni del empaquetado.
- Seguridad de la cadena de suministro: el paquete contiene kernels compilados y codigo de modelo empaquetado; el autor recomienda cargar solo paquetes de confianza. La model card incluye la nota "Not NPU inference verification. Review all included licenses."
- Idiomas: no se declaran idiomas soportados; la model card esta en coreano e ingles y no se especifica el comportamiento multilingue de los prompts.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/softandsweet/qwen-qwen-image-2-1-rngd-fxbex
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1 (checkpoint `d26bb61231c349cf6b7896fa83353113880e1ba3`)
- Resumen de validacion: https://huggingface.co/softandsweet/qwen-qwen-image-2-1-rngd-fxbex/resolve/main/validation/validation-summary.json
- Imagen comparativa CPU / RNGD: https://huggingface.co/softandsweet/qwen-qwen-image-2-1-rngd-fxbex/resolve/main/validation/fox-comparison.png
- Runtime fxbX: https://github.com/smallstep-zzz/fxbX
- Paquete de release (SHA-256 `b62c95f5498b7da89b1e9774aeb9ac6c36db96b7c8bcdf5e4ebf741e5b024ee5`): https://huggingface.co/softandsweet/qwen-qwen-image-2-1-rngd-fxbex/resolve/main/releases/2026.4.0-qwenimage21-512-fxbx1/b62c95f5498b7da89b1e9774aeb9ac6c36db96b7c8bcdf5e4ebf741e5b024ee5/Fury-Image-Replay-2.1.fxbx
