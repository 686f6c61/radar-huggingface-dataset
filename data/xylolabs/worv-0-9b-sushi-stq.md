# Xylolabs/WoRV-0-9B-Sushi-STQ

## Resumen

WoRV-0-9B Sushi STQ es una version cuantizada del modelo vision-lenguaje WoRV-0-9B de worv-ai, publicada por Xylolabs. El modelo original es un VLM de 9.000 millones de parametros disenado para el control nativo de robots: el modelo controla un robot a traves de su propio texto, manteniendo una unica conversacion multi-turno por episodio, segun el articulo WoRV-0 asociado (arXiv:2612.47164).

Esta variante aplica cuantizacion Sushi STQ con un nominal de 6,0 bits por peso: las capas de texto usan codificacion trellis, el embedding y la cabeza de salida se mantienen en 8 bits y la torre de vision permanece en BF16. El resultado son 8,39 GB de pesos (7,36 GB de capas de texto, sin contar la torre de vision ni los archivos MTP) frente a los pesos BF16 originales, con una perdida de calidad medida de KL medio de 0,0012 y una precision top-1 del 98,18 % en wiki, 97,57 % en chat y 99,66 % en texto held-out respecto al modelo BF16.

Su relevancia es doble: por un lado, demuestra que un VLM de 9B puede comprimirse a ~6 bits por peso con perdida casi nula de precision; por otro, todo el flujo de ejecucion se ha validado en NVIDIA H200 con pesos desempaquetados, pero el runtime de referencia (Sushi, fork con parche de loader) esta construido para Apple Silicon, de modo que su despliegue en produccion requiere revisar la ruta de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (torre de vision + capas de texto; arquitectura interna exacta no disponible) |
| Parametros totales | 9B (segun nombre y model card del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo de ejecucion (`--ctx-size 4096`); maximo oficial no disponible |
| Tipos de cuantizacion | Sushi STQ a 6,0 bits nominales por peso (capas de texto con trellis coding, embedding y output head a 8 bits, torre de vision en BF16) |
| Idiomas soportados | Ingles y coreano (prompts ejecutados segun la model card); el campo de idiomas en Hugging Face figura como no disponible |
| Licencia | Apache-2.0 (pesos); el parche de loader usa MIT |
| Formato de pesos | safetensors / paquetes STQ propietarios en el directorio `6.0/` |

## Arquitectura y entrenamiento

El modelo base WoRV-0-9B es un vision-language model de 9B pensado para control de robots, donde el modelo genera en su propio texto las acciones de control dentro de una conversacion multi-turno por episodio (descripcion tomada de la model card upstream). La model card indica que el checkpoint lleva una cabeza MTP (multi-token prediction) cuyos paquetes se almacenan a 4 bits, pero que el loader parcheado no carga; en ejecucion se recomienda el flag `--no-mtp`.

La cuantizacion aplicada por Xylolabs es Sushi STQ a 6,0 bits nominales. Segun la model card, las capas de texto emplean codificacion trellis, los pesos de embedding y de la cabeza de salida se mantienen en 8 bits y la torre de vision se conserva en BF16. No se detallan los datos de entrenamiento del modelo original (tamano del dataset, tokens, si hubo RLHF o DPO), ni innovaciones adicionales como atencion lineal o decodificacion especulativa, mas alla de la mencionada cabeza MTP.

La validacion de la cuantizacion se hizo en NVIDIA H200 desempaquetando los pesos de `6.0`, midiendo KL y top-1 frente a BF16 sobre wiki, chat y texto held-out, y ejecutando 200 preguntas fijas de respuesta unica con decodificacion greedy: 172 correctas con la version 6.0 frente a 171 del BF16 original.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`).
- Razonamiento y control mediante texto: el modelo base esta disenado para emitir acciones de control de robot en una conversacion multi-turno por episodio.
- Soporte multilingue limitado a ingles y coreano en las pruebas reportadas.
- Soporte de vision: la torre de vision se mantiene en BF16 y la ejecucion de referencia se lanza con el flag `--vision`.
- Cabeza MTP incluida en los paquetes (4 bits), aunque el loader parcheado no la carga (`--no-mtp`).
- Tool calling / function calling: no disponible (no se menciona en la model card).
- Modo thinking o razonamiento explicito con etiquetas: no disponible (no se menciona).

## Casos de uso

- Control de robots en simulacion: el modelo recibe observaciones visuales y genera en texto las acciones del episodio, manteniendo memoria a lo largo de la conversacion multi-turno; es el caso de uso original del modelo base WoRV-0.
- Investigacion en cuantizacion de VLM: sirve como referencia reproducible para evaluar el impacto de STQ a 6 bits frente a BF16 con metricas KL y top-1 publicadas (wiki, chat, held-out).
- Despliegue con presupuesto de memoria ajustado: los 8,39 GB de pesos permiten cargar un VLM de 9B en GPUs con menos VRAM que la version BF16, un caso habitual en laboratorios con H200 u A100 compartidas.
- Evaluacion comparativa de runtimes: los datos de la model card (KL 0,0012, 172/200 correctas) permiten comprobar el comportamiento de un loader alternativo frente al runtime Sushi de referencia.
- Prototipado de agentes visuales en ingles y coreano: conversaciones con imagenes y contexto de hasta 4096 tokens, adecuado para tareas de inspeccion o descripcion.
- Validacion en Apple Silicon: el flujo de compilacion documentado (MLX, Metal Toolchain, Zig) permite experimentar con el modelo en Macs, aunque la model card advierte de que ningun tamano publicado se ha ejecutado en macOS.

## Benchmarks y rendimiento

| Build | Pesos (GB) | Texto (GB) | KL medio | Wiki top-1 | Chat top-1 | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs STQ 6.0 (`6.0/`) | 8,39 | 7,36 | 0,0012 | 98,18 % | 97,57 % | 99,66 % |

Ademas, en 200 preguntas fijas de respuesta unica con decodificacion greedy en NVIDIA H200 y pesos desempaquetados, la version 6.0 acerto 172 y el BF16 171. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8,39 GB de pesos (7,36 GB de capas de texto) mas la torre de vision en BF16 y la cache KV; la model card no da una cifra de VRAM total. Con `--kv-quant 16` y `--ctx-size 4096` el overhead adicional es reducido.
- GPU recomendadas: NVIDIA H200 es la unica GPU donde se han validado los pesos desempaquetados. No hay datos de otras GPU.
- GPU de consumo: no se reporta ningun resultado en GPU consumer; la model card indica que ningun tamano publicado se ha ejecutado en un Mac.
- Opciones de despliegue: runtime Sushi (fork de beamivalice con parche `runtime/worv-stq-dense.patch`, commit `38f5b8183fea`), compilado con Zig 0.17.1 y MLX/Metal para Apple Silicon. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WoRV-0-9B Sushi STQ (este) | 9B | 4096 (ejemplo de ejecucion) | STQ 6,0 bits, safetensors/paquetes | Apache-2.0 (pesos), MIT (parche) | Hugging Face, 0 descargas, 0 likes |
| worv-ai/WoRV-0-9B (base) | 9B | no disponible | BF16 | no disponible en la informacion | Hugging Face, commit `e68921399c` |
| Otros VLM de 9B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte explicitamente de que ningun tamano publicado se ha ejecutado en un Mac, a pesar de que el build esta orientado a Apple Silicon con macOS SDK 26.2 o superior, Metal Toolchain y Zig 0.17.1.
- La cabeza MTP a 4 bits se almacena en los paquetes pero el loader parcheado no la carga; el ejemplo de ejecucion usa `--no-mtp`.
- La validacion de calidad se limita a textos en ingles y coreano; el resto de idiomas no esta verificado.
- El proceso de desempaquetado y evaluacion se documento en NVIDIA H200, pero el runtime de referencia es un fork con parche no oficial; su uso en produccion exige revisar el codigo y la compatibilidad con el commit fijado de Sushi.
- Riesgo de alucinacion propio de los VLM: la model card no informa de evaluaciones de seguridad, sesgos ni filtrado de salidas.
- Licencias: los pesos son Apache-2.0, pero el parche de loader es MIT y existen NOTICE adicionales para el modelo y el runtime que deben revisarse antes de redistribuir.
- El repo tiene 0 descargas y 0 likes, y la fecha de creacion es el 1 de enero de 2027; la comunidad apenas ha validado esta cuantizacion.
- La cuantizacion STQ usa un formato de paquetes no estandar fuera del runtime Sushi, lo que dificulta la portabilidad a vLLM, llama.cpp u otros servidores.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/WoRV-0-9B-Sushi-STQ
- Modelo base: https://huggingface.co/worv-ai/WoRV-0-9B/tree/e68921399c2fa5dc4192989da80001312ca2a0d0
- Model card upstream: https://huggingface.co/worv-ai/WoRV-0-9B/blob/e68921399c2fa5dc4192989da80001312ca2a0d0/README.md
- Articulo: https://arxiv.org/abs/2612.47164
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/worv-0-9b-sushi-stq/
- Runtime Sushi: https://github.com/beamivalice/sushi/commit/38f5b8183fead6e43b9b3bd029203da238fcf72b
