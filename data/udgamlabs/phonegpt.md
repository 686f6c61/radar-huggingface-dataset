# udgamlabs/PhoneGPT

## Resumen

PhoneGPT es un modelo de lenguaje a nivel de caracter de 1.214.976 parametros desarrollado por Udgam Labs, un laboratorio independiente de investigacion en IA. No es un modelo pensado para uso productivo: se publica como registro de un experimento de entrenamiento realizado integramente en la CPU de un Samsung Galaxy F62 de 2021, en modo avion y sin conexion a la nube, retransmitido en directo por YouTube y X el 5 de noviembre de 2026.

El modelo parte de pesos aleatorios y aprende exclusivamente de aproximadamente 1 MB del corpus Tiny Shakespeare (el 90% inicial). Su arquitectura es un transformer tipo GPT al estilo nanoGPT con 6 capas, 4 cabezas de atencion, anchura 128 y longitud de contexto de 128 caracteres. El objetivo declarado del experimento era alcanzar una perdida de validacion de 1.4697, la mejor cifra publicada en el README de nanoGPT, y se quedo a 0.0047 de conseguirlo.

Su relevancia es divulgativa y educativa: demuestra que es posible entrenar un modelo de lenguaje desde cero en hardware movil de consumo, documenta el proceso con checkpoints intermedios y sirve como material para estudiar la evolucion de un modelo de caracteres paso a paso. El propio autor advierte que "escribe sinsentidos con forma de Shakespeare" y que no debe emplearse para ninguna tarea real de escritura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT (estilo nanoGPT), 6 capas, 4 cabezas de atencion, anchura 128 |
| Parametros totales | 1.214.976 (1.21M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 caracteres |
| Tipos de cuantizacion | No disponible (checkpoints en formato binario propio del entrenador, sin cuantizacion publicada) |
| Idiomas soportados | Ingles (en), limitado al registro del corpus Tiny Shakespeare |
| Licencia | MIT |
| Formato de pesos | `.bin` propietario del entrenador (`live_stepNNNNNN.bin`), no compatible con `transformers`; requiere los programas en C del repositorio de GitHub |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con atencion multi-cabeza clasica, 6 capas, 4 cabezas, dimension de modelo 128 y contexto de 128 caracteres. No incorpora innovaciones como atencion lineal, SSM ni decodificacion especulativa; es una implementacion deliberadamente minimalista al estilo nanoGPT, aunque el autor aclara que no es nanoGPT propiamente dicho.

El entrenamiento se realizo con `phone_gpt.c`, un entrenador en C adaptado de llm.c de Andrej Karpathy (quien no participa en el proyecto). Se ejecutaron 24.000 pasos con semilla 20261105 sobre los 2 nucleos grandes de CPU del Exynos 9825 del telefono, a aproximadamente 1,5 segundos por paso, durante 10 horas y 45 minutos. Los datos son unicamente el 90% inicial de Tiny Shakespeare (unos 1 MB); no se usaron otros datos ni pesos de otros modelos. No consta RLHF, DPO ni ajuste posterior de ningun tipo.

## Capacidades

- Generacion de texto a nivel de caracter en ingles, con salida que imita la forma del teatro isabelino (nombres de personajes, dialogos, versos).
- Modelado de secuencias de hasta 128 caracteres de contexto.
- Aprendizaje de patrones ortograficos y de puntuacion propios del corpus Tiny Shakespeare.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: solo ingles y limitado al registro del corpus.
- No dispone de modo thinking, vision, audio ni ninguna capacidad multimodal.
- No realiza razonamiento, matematicas ni generacion de codigo funcional.

## Casos de uso

- Material didactico para estudiar la evolucion de un modelo de lenguaje: los 25 checkpoints publicados (del paso 0 al 24.000) permiten observar como mejora la perdida y la calidad del texto entre etapas, util en cursos de introduccion a deep learning.
- Reproduccion de un experimento de entrenamiento en hardware movil: el tutorial del blog y el codigo en C permiten replicar el proceso en un telefono Android con Zig instalado.
- Demostracion de entrenamiento on-device sin nube: sirve para ilustrar tecnicas de entrenamiento en modo avion con recursos muy limitados (2 nucleos de CPU, 1 MB de datos).
- Analisis de sobreajuste en modelos pequenos: la curva de perdida documentada (mejora hasta el paso 18.000 y posterior ascenso de 0.0154 hasta el 24.000) es un ejemplo concreto de overfitting para estudiar en clase.
- Verificacion de integridad de checkpoints: el archivo `hashes.csv` con SHA-256 de cada checkpoint permite practicar flujos de verificacion de artefactos de modelos.
- Ejercicio de ingenieria de bajo nivel: la compilacion del muestreador en C con `zig cc` y la lectura del formato binario propio son un caso practico de toolchains alternativas y formatos de pesos no estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta perdida de validacion sobre el 10% reservado de Tiny Shakespeare, calculada sobre todas las ventanas del split:

| Paso | 16.000 | 17.000 | 18.000 | 19.000 | 20.000 | 24.000 |
|---|---:|---:|---:|---:|---:|---:|
| Horas transcurridas | 7,2 | 7,6 | 8,1 | 8,5 | 9,0 | 10,75 |
| Perdida de validacion | 1,4782 | 1,4744 | **1,4663** | 1,4748 | 1,4785 | 1,4817 |

Objetivo fijado de antemano: 1,4697 o menos en dos checkpoints consecutivos. No se alcanzo: la mejor pareja consecutiva fue 1,4744 y 1,4663, a 0,0047 del umbral. El autor advierte que la comparacion con nanoGPT no es homogenea (A100 frente a 2 nucleos de CPU, 10,65M frente a 1,21M de parametros, contexto 256 frente a 128, mejor checkpoint muestreado frente a todas las ventanas del split).

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo (1,21M de parametros, unos 5 MB por checkpoint) cabe en memoria RAM convencional y no requiere GPU.
- GPU recomendadas: ninguna necesaria. El entrenamiento original se hizo en CPU movil; una GPU moderna completaria el entrenamiento en minutos.
- Cabe en cualquier GPU de consumo e incluso en dispositivos moviles y sistemas embebidos.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que los pesos estan en formato binario propio. El unico camino es compilar el muestreador en C del repositorio de GitHub con Zig (`zig cc -O3 -ffast-math -o phone_sample phone_sample.c -lpthread -lm`).
- Latencia y throughput: no disponibles de forma sistematica; el entrenamiento corrio a unos 1,5 segundos por paso en el Exynos 9825. La inferencia de 500 caracteres con el muestreador en C es inmediata en cualquier ordenador moderno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Datos | Hardware de entrenamiento | Licencia |
|---|---:|---:|---|---|---|
| PhoneGPT (Udgam Labs) | 1,21M | 128 caracteres | Tiny Shakespeare (~1 MB) | Samsung Galaxy F62, 2 nucleos CPU | MIT |
| nanoGPT (Karpathy) | 10,65M | 256 caracteres | Tiny Shakespeare | 1x A100 | MIT |
| Modelos de caracteres tipo char-rnn | Variable (tipicamente <10M) | Variable | Tiny Shakespeare u otros | CPU/GPU | MIT |

La comparacion directa con nanoGPT no es equivalente en hardware ni en tamano, tal como reconoce el propio autor. Frente a char-rnn, la diferencia principal es la implementacion en C y el caracter documental del experimento. No se dispone de datos de benchmarks comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No tiene utilidad practica: lee y escribe caracteres sueltos, conoce un unico texto pequeno y sus palabras y frases a menudo carecen de sentido.
- No alcanzo el objetivo de perdida fijado (se quedo a 0,0047); un solo checkpoint por debajo del umbral no cumple la regla establecida de dos consecutivos.
- Riesgo alto de sobreajuste: la perdida subio 0,0154 entre los pasos 18.000 y 24.000, aunque no se verifico con otra ejecucion.
- El resultado 1,4663 es el mejor de 24 puntuaciones sobre el mismo texto, lo que favorece ligeramente al modelo.
- Es una unica ejecucion en un unico telefono; no hay replicas independientes.
- Las cifras de `results/live_log.txt` y de las cabeceras de `results/live_samples.txt` son comprobaciones rapidas sobre una muestra pequena y leen mas bajo que las puntuaciones oficiales; para comparar debe usarse `results/scores.csv`.
- Limitacion idiomatica severa: solo ingles y solo el registro del corpus Tiny Shakespeare.
- Aunque la licencia es MIT y permite uso comercial, el modelo no es apto para produccion por su calidad, su contexto de 128 caracteres y su formato de pesos no estandar.
- El nombre PhoneGPT no guarda relacion con la aplicacion iPhone de IA offline del mismo nombre.

## Enlaces

- Hugging Face: https://huggingface.co/udgamlabs/PhoneGPT
- Blog y tutorial: https://udgamlabs.com/blog/phonegpt
- Codigo en GitHub: https://github.com/udgamlabs/phonegpt
- Grabacion del directo en YouTube: https://www.youtube.com/watch?v=gXQFqCBB91U
- Pagina del modelo en Udgam Labs: https://udgamlabs.com/models/phonegpt
- Sitio de Udgam Labs: https://udgamlabs.com
- nanoGPT (referencia): https://github.com/karpathy/nanoGPT
- llm.c (base del entrenador): https://github.com/karpathy/llm.c
- Tiny Shakespeare (dataset): https://github.com/karpathy/char-rnn
- Zig (toolchain necesaria): https://ziglang.org/download/
