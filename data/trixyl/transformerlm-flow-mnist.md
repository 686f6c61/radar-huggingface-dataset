# trixyL/transformerlm-flow-mnist

## Resumen

TransformerLM (Flow 784, 256) - MNIST es un modelo generativo de imagenes de tipo DiT (Diffusion Transformer) entrenado con el objetivo de flow matching sobre el conjunto de datos MNIST. Lo desarrolla el usuario trixyL como parte del proyecto open source triloy8/transformerlm, y se distribuye en Hugging Face bajo licencia Apache 2.0. No es un modelo de lenguaje en sentido estricto: es un transformer pequeno que modela la distribucion de imagenes de digitos manuscritos de 28x28 pixeles representadas como una secuencia fija de 784 valores en escala de grises de 8 bits.

El modelo resuelve la generacion condicional de digitos MNIST mediante class-conditional generation con etiqueta nula para classifier-free guidance (CFG). Su relevancia es principalmente educativa y de investigacion: sirve como referencia minima y reproducible de un pipeline completo de flow matching con arquitectura transformer, entrenado en una sola GPU NVIDIA A40 en aproximadamente 3 horas. Con 8 capas, 16 cabezas, d_model de 256 y d_ff de 1024, es un ejemplo compacto para estudiar difusion y flow matching sin la complejidad de modelos de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT-style flow-matching Transformer (image_dit) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 784 valores (28x28 pixeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint completo con estado de optimizador y RNG) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo DiT (Diffusion Transformer) con 8 capas, 16 cabezas de atencion, dimension de modelo d_model = 256 y dimension de feed-forward d_ff = 1024. El objetivo de entrenamiento es flow matching, una formulacion continua de modelos generativos equivalente a difusion en la que se aprende un campo vectorial que transporta ruido hacia datos. La entrada es una imagen MNIST aplanada de 784 valores (28x28 pixeles con valores de 8 bits, 256 niveles), tratada como una secuencia de contexto fija.

El condicionamiento por clase se implementa con etiqueta nula para classifier-free guidance (CFG), lo que permite controlar la clase de digito generado y ajustar la fuerza del condicionamiento en inferencia. El entrenamiento se realizo sobre el dataset ylecun/mnist completo en una unica NVIDIA A40 de 48 GB durante aproximadamente 3 horas. El repositorio incluye el checkpoint completo de 8k pasos con pesos safetensors, estado del optimizador y estado RNG, la configuracion de la ejecucion, y alias de checkpoint best (`v007000`) y latest (`v008000`).

## Capacidades

- Generacion de imagenes de digitos manuscritos MNIST (28x28, escala de grises de 8 bits).
- Generacion condicional por clase (digitos 0-9) mediante etiquetas de clase.
- Classifier-free guidance (CFG) con etiqueta nula para ajustar la fidelidad al condicionamiento.
- Muestreo por flow matching (integracion del campo vectorial aprendido).
- No soporta generacion de texto, codigo, matematicas ni vision general.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking ni capacidades de audio.
- El campo "language: en" de la model card es un metadato del repositorio; el modelo no procesa lenguaje natural.

## Casos de uso

- Docencia e investigacion en modelos generativos: el modelo permite reproducir de principio a fin un pipeline de flow matching con transformer en una sola GPU, ideal para explicar difusion, CFG y arquitecturas DiT en cursos o laboratorios.
- Generacion sintetica de datos MNIST: puede usarse para aumentar conjuntos de entrenamiento de clasificadores de digitos con muestras condicionadas por clase, util cuando se necesita balancear clases escasas.
- Estudio de classifier-free guidance: al incluir etiqueta nula, permite experimentar con distintos valores de escala de guia y medir su efecto en diversidad y fidelidad de las muestras.
- Benchmark de infraestructura de entrenamiento: su coste bajo (~3 horas en A40) lo convierte en una carga de trabajo reproducible para validar pipelines de entrenamiento, checkpoints y reanudacion con estado RNG y de optimizador.
- Pruebas de integracion de safetensors: el repositorio incluye pesos en safetensors con estado de optimizador y RNG, lo que sirve para validar flujos de carga, versionado de checkpoints y alias best/latest en herramientas de MLOps.
- Experimentos de arquitectura DiT a escala reducida: con 8 capas y d_model 256, es un banco de pruebas asequible para comparar variantes de atencion, normalizacion o schedules de flow matching antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como FID, precision de muestreo ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (1.0 GB, que incluye pesos, estado de optimizador y RNG) y la arquitectura (8 capas, d_model 256), la inferencia cabe holgadamente en GPUs consumer.
- GPU recomendadas para entrenamiento: NVIDIA A40 de 48 GB (hardware usado por el autor, ~3 horas de entrenamiento).
- GPU consumer: por el tamano reducido del modelo, es previsible que quepa en GPUs consumer como RTX 3090, RTX 4090 o inferiores, aunque no se han publicado requisitos minimos exactos.
- Opciones de despliegue: no disponible; la model card no menciona vLLM, llama.cpp, Ollama ni TGI, y estos frameworks estan orientados a modelos de lenguaje, no a DiT de imagenes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. Como referencia cualitativa, el modelo pertenece a la familia de DiT aplicados a MNIST, pero no se dispone de datos de parametros, contexto ni rendimiento de alternativas para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Dominio muy restringido: solo genera imagenes de digitos MNIST de 28x28 en escala de grises; no es util para imagenes naturales ni para tareas de lenguaje.
- Riesgo de alucinacion en el sentido generativo: al ser un modelo generativo, puede producir muestras poco plausibles o artefactos, especialmente con escalas de CFG extremas.
- El campo de idioma "en" es un metadato del repositorio y no implica capacidades linguisticas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no esta pensado para produccion real dada su naturaleza de artefacto de entrenamiento.
- El repositorio incluye estado de optimizador y RNG junto con los pesos, lo que incrementa el tamano (1.0 GB) y requiere filtrar los tensores necesarios para inferencia.
- No se han publicado metricas de calidad (FID u otras), por lo que no hay evidencia cuantitativa de rendimiento.
- El pipeline de Hugging Face no esta definido ("no disponible"), lo que puede complicar el uso directo con las utilidades estandar de la libreria transformers.

## Enlaces

- Hugging Face: https://huggingface.co/trixyL/transformerlm-flow-mnist
- Repositorio del proyecto: https://github.com/triloy8/transformerlm
- Dataset: https://huggingface.co/datasets/ylecun/mnist
