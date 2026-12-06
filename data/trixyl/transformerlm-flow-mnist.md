# trixyL/transformerlm-flow-mnist

## Resumen

TransformerLM (Flow 784, 256) - MNIST es un modelo generativo de imagenes de tipo DiT (Diffusion Transformer) entrenado con el objetivo de flow matching sobre el conjunto de datos MNIST. Lo desarrolla el usuario trixyL y forma parte de los artefactos de entrenamiento del repositorio de codigo abierto triloy8/transformerlm. No es un modelo de lenguaje: se trata de un transformer pequeno que opera sobre secuencias de 784 valores (las 28x28 pixeles de una imagen MNIST) y genera digitos manuscritos condicionados por clase, con soporte de classifier-free guidance mediante una etiqueta nula.

El modelo es relevante como referencia reproducible y didactica: publica pesos en safetensors junto con el estado del optimizador, el estado del generador aleatorio y la configuracion de ejecucion, ademas del commit exacto de entrenamiento. Su escala es minima (8 capas, 16 cabezas, d_model de 256, d_ff de 1024) y fue entrenado en una unica NVIDIA A40 (48 GB) en aproximadamente 3 horas, lo que lo convierte en un banco de pruebas accesible para experimentar con flow matching y arquitecturas transformer aplicadas a generacion de imagenes.

No dispone de pipeline declarado en Hugging Face, no acumula descargas y el repo ocupa 1,0 GB, coherente con checkpoints completos de entrenamiento mas que con pesos unicamente de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo DiT (Diffusion Transformer) para imagenes, con flow matching |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 784 valores (28x28 pixeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta declarada; el modelo no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint completo con estado del optimizador y RNG) |
| Capas | 8 |
| Cabezas de atencion | 16 |
| d_model | 256 |
| d_ff | 1024 |
| Objetivo de entrenamiento | Flow matching |
| Dataset | ylecun/mnist (valores de pixel de 8 bits, 256 niveles) |
| Hardware de entrenamiento | 1x NVIDIA A40 (48 GB) |
| Tiempo de entrenamiento | ~3 horas |
| Pasos de entrenamiento | 8.000 (checkpoint completo); alias best v007000, latest v008000 |

## Arquitectura y entrenamiento

El modelo es un transformer de 8 capas con 16 cabezas de atencion, dimension de modelo 256 y dimension de feed-forward 1024, configurado como un DiT para generacion de imagenes. En lugar de la formulacion clasica de difusion con prediccion de ruido, se entrena con flow matching, que aprende un campo de velocidad que transporta una distribucion simple (habitualmente ruido gaussiano) hacia la distribucion de datos. La entrada es una secuencia fija de 784 valores que representa la imagen de 28x28 pixeles en valores completos de 8 bits (256 niveles), no binarizados.

La generacion es condicional por clase con classifier-free guidance, empleando una etiqueta nula durante el entrenamiento para permitir el guiado en inferencia. El entrenamiento se realizo sobre MNIST completo en una sola NVIDIA A40 durante unas 3 horas, alcanzando 8.000 pasos. El repositorio publica el checkpoint completo con pesos, estado del optimizador y estado del generador aleatorio, la configuracion de la ejecucion y alias para el mejor checkpoint (v007000) y el ultimo (v008000), ademas del commit exacto del codigo fuente para reproducibilidad. No se documentan innovaciones adicionales como atencion lineal o decodificacion especulativa.

## Capacidades

- Generacion de imagenes de digitos manuscritos (28x28) mediante muestreo por flow matching.
- Generacion condicional por clase (0-9) con classifier-free guidance.
- Generacion no condicionada mediante la etiqueta nula.
- Reproduccion exacta del entrenamiento gracias a los estados de optimizador y RNG incluidos.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues reales: la etiqueta "en" es administrativa y el modelo no procesa lenguaje.
- No incorpora vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en flow matching: el modelo sirve como referencia minima y reproducible para estudiar como un transformer aprende campos de velocidad sobre datos de baja dimension, comparando con formulaciones de difusion clasicas.
- Docencia y formacion: por su tamano (8 capas, d_model 256) y su coste de entrenamiento (~3 horas en una A40), es adecuado para cursos practicos sobre modelos generativos y arquitecturas DiT.
- Pruebas de classifier-free guidance: permite experimentar con distintas escalas de guiado y etiquetas nulas para analizar el equilibrio entre diversidad y fidelidad en la generacion condicional.
- Validacion de pipelines de entrenamiento: los estados de optimizador y RNG publicados permiten reanudar el entrenamiento de forma determinista y verificar la reproducibilidad de frameworks propios.
- Generacion sintetica de datos MNIST: puede producir muestras etiquetadas por clase para aumentar conjuntos de datos de clasificacion de digitos en experimentos controlados.
- Benchmark de infraestructura: al ser un modelo pequeno con requisitos conocidos, sirve para medir throughput y latencia de frameworks de inferencia o de entrenamiento antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano de la arquitectura (8 capas, d_model 256, contexto 784) es previsible que quepa holgadamente en cualquier GPU consumer, aunque no se documenta una cifra.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el entrenamiento se realizo en una NVIDIA A40 (48 GB), pero el modelo en si es mucho mas pequeno que ese margen.
- Cabe en GPU consumer: si, previsiblemente en tarjetas tipo RTX 3060, RTX 4060 o superiores, aunque no se confirma en la model card.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de imagen y no de lenguaje, requeriria el codigo de triloy8/transformerlm o una implementacion propia.
- Latencia y throughput estimados: no disponibles.
- Almacenamiento: el repo ocupa 1,0 GB por incluir checkpoints completos con estado del optimizador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TransformerLM (Flow 784, 256) - MNIST | no disponible (8 capas, d_model 256) | 784 valores | Generacion de imagenes MNIST con flow matching | Apache 2.0 | Hugging Face, repo de 1,0 GB |
| DiT (paper original, Peebles y Xie) | variable (S/B/L/XL) | parches de imagen | Generacion de imagenes con difusion | codigo abierto | Repositorio de investigacion |
| Modelos de difusion para MNIST (p. ej. DDPM) | tipicamente redes convolucionales pequenas | 28x28 pixeles | Generacion de digitos MNIST | variable | Multiples implementaciones publicas |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio extremadamente restringido: solo genera digitos manuscritos de 28x28 en escala de grises; no es util para imagenes generales.
- No es un modelo de lenguaje: no procesa ni genera texto pese a la etiqueta "en" y al nombre "transformerlm".
- Sin pipeline declarado en Hugging Face y sin descargas: la integracion con herramientas estandar no esta garantizada.
- No se documentan sesgos especificos, pero al entrenarse solo con MNIST hereda la distribucion y los posibles sesgos de ese conjunto (estilos de escritura, balance de clases).
- Riesgo de alucinacion no aplica en el sentido de texto, pero si puede generar digitos poco plausibles o artefactos, especialmente con escalas de CFG altas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo carece de valor comercial practico por su alcance limitado.
- No se publican metricas de calidad (FID u otras), por lo que no hay evidencia cuantitativa de rendimiento.
- El checkpoint incluye estado del optimizador y RNG, lo que infla el tamano del repo (1,0 GB) frente a lo que ocuparian solo los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/trixyL/transformerlm-flow-mnist
- Repositorio de codigo: https://github.com/triloy8/transformerlm
- Commit de entrenamiento: https://github.com/triloy8/transformerlm/commit/01459662f08e83abc997966415d648563860859e
- Dataset: https://huggingface.co/datasets/ylecun/mnist
