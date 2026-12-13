# Xylolabs/ETA0-27B-MLX-8bit

## Resumen
ETA0-27B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo OpenMOSS-Team/ETA0-27B, un modelo de agente encarnado (embodied agent) de 27.000 millones de parametros desarrollado por el equipo OpenETA del Shanghai Innovation Institute. El modelo base es un derivado afinado de Qwen3.8-27B y esta disenado para leer multiples vistas de camara y el estado de un robot, razonar sobre el siguiente paso y emitir llamadas a herramientas estructuradas que un bucle de control externo ejecuta y devuelve como observaciones.

Esta version concreta, publicada por Xylolabs, aplica una cuantizacion de 8 bits sobre los pesos de texto mediante Full-Hessian OBS, refit Gauss-Seidel y reconstruccion por bloques, manteniendo intactos los pesos BF16 de la torre de vision (27 capas, 333 tensores). El resultado ocupa 29,70 GB y conserva una divergencia KL media de 0,011014 frente a la referencia BF16, con una tasa de acierto del 98 % en verificacion top-1.

La relevancia del modelo radica en su enfoque: es un modelo de vision-lenguaje-accion (VLA) orientado a control robotico mediante tool calling, con resultados publicados en benchmarks de simulacion como LIBERO (89,75 % de exito) y LIBERO-Pro (82,38 %). La cuantizacion MLX 8-bit facilita su despliegue en hardware Apple Silicon, aunque las mediciones de precision se realizaron en una GPU NVIDIA H200 con el backend CUDA de MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje-accion) basada en Qwen3.8-27B, con torre de vision de 27 capas y modulo de prediccion multi-token (MTP) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica tambien variantes de 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), vision en BF16 (`model-vision.safetensors`) |

## Arquitectura y entrenamiento
El modelo base ETA0-27B es un transformer multimodal derivado de Qwen3.8-27B, con una torre de vision de 27 capas que procesa multiples vistas de camara y un modulo de prediccion multi-token (MTP) entrenado. El checkpoint publicado corresponde al paso JSON 2279 del proceso de entrenamiento del equipo OpenETA. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset; si se indica que es un afinado sobre Qwen3.8-27B orientado a tareas de agente encarnado con emision de tool calls estructuradas.

La cuantizacion realizada por Xylolabs emplea Full-Hessian OBS (Optimal Brain Surgeon), refit Gauss-Seidel y reconstruccion por bloques para los pesos de texto, mientras que los pesos de la torre de vision se mantienen sin modificar en BF16. Cabe senalar que el checkpoint original incluye pesos `mtp.layers.0.*` con todos los valores a cero, por lo que la version cuantizada omite los pesos MTP. El autor declara que la inferencia con entrada de imagen no fue ejecutada durante la validacion.

## Capacidades
- Razonamiento multimodal sobre multiples vistas de camara y estado del robot.
- Emision de llamadas a herramientas estructuradas (tool calling) en formato XML, verificado en las pruebas del autor.
- Razonamiento multi-paso con bucle de observacion-accion: el modelo consulta el resultado de sus acciones y ajusta el siguiente paso.
- Modo de razonamiento (thinking) con etiquetas think, empleado en 7 de las 40 pruebas de verificacion.
- Generacion de texto conversacional.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de agentes encarnados en simulacion robotica (LIBERO, LIBERO-Pro, RoboCasa Cosmos).

## Casos de uso
- Control de robots en simulacion: el modelo recibe vistas de camara y estado del robot, razona el siguiente paso y emite tool calls que un bucle externo (OpenETA) ejecuta, devolviendo observaciones para el siguiente turno. Adecuado por su entrenamiento especifico en tareas LIBERO y RoboCasa.
- Investigacion en agentes encarnados: permite reproducir y extender los resultados publicados en LIBERO (89,75 %) y LIBERO-Pro (82,38 %) usando el repositorio OpenETA para el bucle de control y el entorno.
- Prototipado en Apple Silicon: la cuantizacion MLX 8-bit (29,70 GB) permite ejecutar el modelo en hardware Apple con memoria unificada suficiente, sin necesidad de GPU dedicada.
- Evaluacion de tecnicas de cuantizacion: el autor publica variantes de 3, 4, 6 y 8 bits con metricas KL y top-1, lo que permite comparar el compromiso entre tamano y fidelidad en pipelines de investigacion.
- Desarrollo de pipelines de tool calling estructurado: el modelo emite llamadas XML verificadas, util para integrar agentes que necesitan invocar funciones externas de forma fiable.
- Analisis de escenas multi-camara: la torre de vision de 27 capas procesa varias vistas simultaneamente, util en tareas de percepcion robotica o supervision industrial.
- Generacion de texto y conversacion general: aunque orientado a agentes, conserva las capacidades del modelo base Qwen3.8-27B para tareas de texto.

## Benchmarks y rendimiento
Resultados de simulacion del modelo base (checkpoint BF16, segun la model card del autor):

| Benchmark | Episodios exitosos / validos | Tasa de exito | Tiempo medio por episodio exitoso |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75 % | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38 % | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30 % | 19 min 20 s |
| Total | 1.307 / 1.638 | 79,79 % | — |

Desglose en LIBERO: 100/100 en Spatial, 98/100 en Object, 96/100 en Goal y 65/100 en LIBERO-10.

Metricas de cuantizacion de la version MLX 8-bit (medidas en NVIDIA H200 con backend CUDA de MLX, referencia BF16 con llama.cpp):

| Metrica | Valor |
|---|---:|
| Tamano | 29,70 GB |
| WikiText-2 KL | 0,000693 |
| WikiText-2 top-1 | 98,39 % |
| Chat KL | 0,031664 |
| Chat top-1 | 98,08 % |
| Held-out KL | 0,000685 |
| Held-out top-1 | 98,81 % |
| KL media | 0,011014 |
| Verificacion de respuestas | 39/40 (BF16: 38/40; 0/38 perdidas, 0 regresiones) |

## Requisitos de hardware
- VRAM estimada para inferencia en 8 bits: aproximadamente 30 GB para los pesos (29,70 GB de repo), mas overhead de activaciones y cache KV.
- GPU recomendadas: NVIDIA H200 (usada para las mediciones), A100 80 GB, H100. En Apple Silicon, se requiere memoria unificada de al menos 32 GB, preferiblemente 48-64 GB para margen.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) solo con cuantizaciones menores (4 bits: 17,38 GB; 3 bits: 14,57 GB); la version de 8 bits no cabe en 24 GB.
- Opciones de despliegue: `mlx-lm` (libreria oficial del modelo, con `mlx_lm.generate`), backend CUDA de MLX. No se mencionan vLLM, llama.cpp ni TGI para esta version.
- Latencia y throughput: no disponibles. El tiempo medio por episodio exitoso en simulacion (6-19 minutos) incluye simulacion e inferencia, no es una medida aislada del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---:|---|---|---|
| ETA0-27B-MLX-8bit | 27,36 B | no disponible | KL media 0,011; LIBERO 89,75 % | apache-2.0 | safetensors MLX |
| ETA0-27B-MLX-6bit | 27,36 B | no disponible | KL media 0,018; 23,42 GB | apache-2.0 | safetensors MLX |
| ETA0-27B-MLX-4bit | 27,36 B | no disponible | KL media 0,072; 17,38 GB | apache-2.0 | safetensors MLX |
| ETA0-27B-MLX-3bit | 27,36 B | no disponible | KL media 0,168; 14,57 GB | apache-2.0 | safetensors MLX |

No se dispone de datos de modelos alternativos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias
- Los resultados de simulacion no garantizan tasas de exito en robots fisicos; el propio autor lo advierte explicitamente.
- Las metricas de cuantizacion se midieron en NVIDIA H200 con backend CUDA de MLX, no en Apple Silicon; el rendimiento en hardware Apple puede diferir.
- La inferencia con entrada de imagen no fue ejecutada durante la validacion de la cuantizacion; solo se verifico la carga y generacion de texto.
- Los pesos MTP del modelo original estan a cero y se omiten en esta version, por lo que no se dispone de prediccion multi-token.
- Riesgo de alucinacion en tool calls: no se documenta una tasa de llamadas malformadas mas alla de la prueba XML cualitativa.
- No se detallan sesgos conocidos ni limitaciones de idioma en la informacion disponible.
- Licencia apache-2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base y de los datasets de entrenamiento.
- El modelo esta orientado a agentes encarnados; su uso como modelo de texto general puede no estar optimizado.
- Solo 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion externa practicamente inexistente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-MLX-8bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Variante 3 bits: https://huggingface.co/Xylolabs/ETA0-27B-MLX-3bit
- Variante 4 bits: https://huggingface.co/Xylolabs/ETA0-27B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/ETA0-27B-MLX-6bit
- Proyecto y demos OpenETA: https://openmoss.ai/OpenETA/
- Codigo OpenETA: https://github.com/OpenMOSS/OpenETA
- Coleccion de modelos OpenETA: https://huggingface.co/collections/OpenMOSS-Team/openeta
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
