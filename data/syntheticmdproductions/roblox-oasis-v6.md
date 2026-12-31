# SyntheticMDProductions/Roblox-Oasis-V6

## Resumen

Roblox Oasis V6 es un modelo de mundo generativo experimental desarrollado por SyntheticMDProductions que produce un flujo de video interactivo tipo Roblox en respuesta a entradas de teclado y camara. No es Roblox ni un motor 3D: cada fotograma de juego se genera mediante difusion condicionada por acciones, partiendo de ruido aleatorio o de una captura del usuario. Con 61,26 millones de parametros, arquitectura de transformer espacio-temporal causal y una resolucion nativa de 256 × 144, el modelo busca 12 fotogramas por segundo en una GPU de consumo.

El modelo combina un autoencoder de imagen TAESD preentrenado y congelado con un transformer autorregresivo entrenado desde cero mediante diffusion forcing, con niveles de ruido por fotograma y prediccion de velocidad. Mantiene una memoria visual de 12 fotogramas recientes y adaptadores aprendidos de recuperacion de keyframes, ademas de 14 valores de accion por fotograma (movimiento, salto, camara, botones y flag de entrada valida).

Su relevancia actual radica en que demuestra que un world model interactivo y jugable localmente puede caber en 61 millones de parametros y ejecutarse en una RTX 3060 de 12 GB, con modos de inferencia acelerados (Exact, Balanced, Fast) que alcanzan entre 4,4 y 12,1 FPS sin reducir los 10 pasos de denoising objetivo. Es un lanzamiento experimental, con 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer espacio-temporal causal, 9 bloques, ancho 512, 8 cabezas de atencion |
| Parametros totales | 61.255.184 (61,26 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 12 fotogramas de historial visual y de acciones, mas recuperacion aprendida de keyframes |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el release indica BF16 con CUDA) |
| Idiomas soportados | No disponible (modelo de generacion de video, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,3 GB) |

## Arquitectura y entrenamiento

El world model es un transformer espacio-temporal causal propio, entrenado desde cero en varias etapas de entrenamiento visual y despues ajustado para condicionamiento por acciones. El autoencoder de imagen TAESD esta preentrenado y congelado; el modelo autorregresivo no es un fine-tune de un generador de video preentrenado. La rejilla latente es de 4 × 18 × 32 y el objetivo de entrenamiento es diffusion forcing con niveles de ruido por fotograma y prediccion de velocidad. Las caracteristicas de accion son 14 valores por fotograma (movimiento, salto, camara, botones y flag de entrada valida).

El conjunto de datos fuente filtrado contenia 283.156 fotogramas aceptados de aproximadamente 338.000. Tras preservar la continuidad cronologica, imponer intervalos de accion validos y reservar grabaciones completas, el fine-tune final de control uso 169.583 fotogramas de entrenamiento temporalmente validos y 146.807 ventanas continuas. El fine-tune de control realizo 235.126 actualizaciones de optimizador en aproximadamente 8 horas. La memoria visual se implementa con 12 fotogramas recientes y adaptadores de recuperacion de keyframes.

## Capacidades

- Generacion de video interactivo condicionado por acciones de teclado y camara (W/A/S/D, espacio, flechas, arrastre de raton, rueda de zoom, Shift/Ctrl/clic izquierdo).
- Generacion de escena desde ruido aleatorio o desde una captura de pantalla local del usuario.
- Inferencia local sin servicio online; el reproductor de escritorio incluido no requiere ADAM.
- Cuatro modos de inferencia: Original (referencia sin acelerar), Exact (aceleracion con CUDA graphs, identico en pixeles en dos comprobaciones de 24 fotogramas), Balanced (recomendado) y Fast.
- Memoria visual de 12 fotogramas con recuperacion aprendida de keyframes de largo plazo.
- Salida nativa de 256 × 144 a una tasa objetivo de 12 FPS, con tope de reproduccion a 12 FPS en el reproductor.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es un modelo exclusivamente de generacion de video.

## Casos de uso

- Prototipado de world models interactivos: el modelo permite experimentar con generacion de video condicionada por acciones en una GPU de consumo, sirviendo de base para investigar diffusion forcing y memoria visual a corto plazo.
- Demostraciones de investigacion en generacion de video autorregresiva: su arquitectura causal espacio-temporal y su objetivo de diffusion forcing lo hacen util como banco de pruebas reproducible para comparar esquemas de ruido por fotograma.
- Exploracion de escenas generativas: la opcion de generar una escena desde ruido o desde una captura permite estudiar como el modelo predice la evolucion de un entorno a partir de una semilla o imagen inicial.
- Evaluacion de aceleracion por CUDA graphs y caches de historial: los modos Exact, Balanced y Fast ofrecen un caso concreto para medir el compromiso entre fidelidad y FPS en un transformer de difusion pequeno.
- Educacion y divulgacion sobre modelos de mundo: al ser un reproductor local con controles de teclado y camara, sirve para explicar de forma tangible que es un world model generativo frente a un motor 3D o una grabacion.
- Pruebas de integracion de pipelines de difusion en PyTorch: el repositorio incluye requisitos, reproductor y pesos en safetensors, lo que facilita montar un entorno CUDA y validar el flujo completo de inferencia.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento en el reproductor de desarrollo con una RTX 3060 de 12 GB, a 256 × 144, 10 pasos de denoising y memoria activada. Son benchmarks con generador ya calentado, no tasas garantizadas en cualquier equipo.

| Modo de inferencia | FPS generados aproximados | Comportamiento |
|---|---:|---|
| Original | 2,5 | Referencia sin acelerar |
| Exact | 4,4 | Aceleracion con CUDA graphs, identico en pixeles a Original en dos comprobaciones de 24 fotogramas |
| Balanced | 9,8 | Dos niveles de ruido en cache de historial causal; recomendado |
| Fast | 12,1 | Un nivel de ruido en cache de historial |

En la prueba de humo del lanzamiento independiente, tres semillas de ruido corrieron a 10,39-10,50 FPS en modo Balanced; el worker del reproductor alcanzo 9,41 FPS durante una prueba corta. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA con soporte CUDA y BF16; el lanzamiento se probo en Windows 11 con una RTX 3060 de 12 GB y Python 3.10.
- Inferencia en CPU y sin CUDA no soportada en este lanzamiento.
- VRAM estimada: no disponible de forma explicita; el modelo pesa 61,26 M de parametros en safetensors (repo de 0,3 GB) y se ejecuta en una GPU de 12 GB, por lo que cabe en GPUs de consumo con al menos esa capacidad.
- GPUs recomendadas: RTX 3060 de 12 GB como referencia probada; otras NVIDIA compatibles pueden funcionar, segun el autor.
- Opciones de despliegue: reproductor de escritorio incluido (player.py o Run Oasis V6.bat en Windows) con PyTorch CUDA; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 2,5 FPS en modo Original, 4,4 en Exact, 9,8 en Balanced y 12,1 en Fast sobre RTX 3060 de 12 GB; el reproductor limita la reproduccion a 12 FPS. El FPS real puede ser menor durante la carga y la captura de grafos.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, se trata de un world model de video de 61,26 M de parametros con contexto de 12 fotogramas y licencia Apache 2.0, pero no hay cifras de otros modelos en la informacion para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como experimental y con 0 descargas y 1 like en el momento de la consulta, lo que refleja una validacion comunitaria muy limitada.
- La precision de acciones concretas depende de la escena generada y de los ejemplos de entrenamiento; no hay garantia de que una accion produzca el efecto esperado.
- Los modos Balanced y Fast aproximan el calendario de ruido del historial, por lo que las escenas pueden evolucionar de forma distinta a Original; reducir los pasos de denoising puede mermar sustancialmente la estabilidad.
- Si la aceleracion por CUDA graphs no esta disponible, el reproductor cae al sampler original (2,5 FPS).
- Solo se soporta inferencia CUDA con BF16; no hay soporte de CPU ni de GPUs no NVIDIA en este lanzamiento.
- No es Roblox, ni un motor 3D, ni reproduccion de gameplay pregrabado; no debe presentarse como sustituto de un motor de juego.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion visual o limitaciones idiomaticas, al no ser un modelo de texto.
- La licencia Apache 2.0 permite uso comercial, pero el estado experimental y la ausencia de benchmarks estandar desaconsejan su uso en produccion sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/SyntheticMDProductions/Roblox-Oasis-V6
- Selector oficial de instalacion de PyTorch: https://pytorch.org/get-started/locally/
- Ejemplos y video de gameplay generado: referenciados en la model card como `examples/generated_examples.png` y `examples/generated_gameplay.mp4` dentro del repositorio.
