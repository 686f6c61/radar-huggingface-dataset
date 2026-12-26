# trixyL/transformerlm-diff-32-mnist

## Resumen

`trixyL/transformerlm-diff-32-mnist` es un Diffusion Transformer de pequeno tamano entrenado para generacion condicional de imagenes de digitos MNIST mediante difusion discreta enmascarada. Lo desarrolla el usuario de Hugging Face `trixyL` y sigue un objetivo de tipo LLaDA, donde cada imagen de 28x28 se representa como una secuencia de 784 tokens discretizados en 32 niveles. El modelo condiciona la generacion por clase e incluye una etiqueta nula para aplicar classifier-free guidance (CFG).

Es un experimento academico mas que un modelo de produccion: no esta disenado para texto, codigo ni tareas generales de lenguaje, sino para estudiar difusion discreta sobre un dataset muy pequeno y controlado. Su relevancia radica en que demuestra un pipeline completo de difusion discreta con Transformer escalable a un solo A40, con checkpoint, estado del optimizador y configuracion de entrenamiento incluidos en el repositorio.

El repositorio ocupa 0,8 GB e incluye pesos en safetensors y el checkpoint de 6 000 pasos. La licencia Apache 2.0 permite uso, modificacion y redistribucion sin restricciones relevantes para experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (objetivo de difusion discreta enmascarada, estilo LLaDA) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 784 tokens (imagen 28x28) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 12 |
| Cabezas de atencion | 8 |
| d_model | 256 |
| d_ff | 1024 |
| Niveles discretos | 32 |
| Pasos de entrenamiento | 6 000 |
| Dataset | ylecun/mnist |

## Arquitectura y entrenamiento

El modelo es un Transformer de difusion con 12 capas, 8 cabezas de atencion, dimension de modelo 256 y dimension de feed-forward 1024. Cada imagen MNIST de 28x28 pixeles se tokeniza como una secuencia de 784 tokens con 32 niveles discretos por pixel. El entrenamiento sigue un objetivo de difusion discreta enmascarada de tipo LLaDA: se corrompen tokens aleatoriamente con un token de mascara y el modelo aprende a reconstruirlos condicionado por la clase, con la posibilidad de usar una etiqueta nula para classifier-free guidance.

El entrenamiento se realizo sobre el dataset `ylecun/mnist`, con una duracion aproximada de 2 horas en una unica NVIDIA A40 de 48 GB, hasta un total de 6 000 pasos. El repositorio incluye el checkpoint completo con pesos safetensors, estado del optimizador, estado del generador aleatorio y la configuracion de ejecucion, lo que permite reproducir o reanudar el entrenamiento. No se documentan tecnicas adicionales como metodos de muestreo especificos, calibracion de CFG ni variantes de atencion eficiente.

## Capacidades

- Generacion de imagenes de digitos manuscritos 28x28 del dominio MNIST.
- Generacion condicional por clase de digito (0 a 9) mediante etiqueta de condicionamiento.
- Soporte de classifier-free guidance mediante etiqueta nula.
- Difusion discreta enmascarada con 32 niveles de intensidad por pixel, con masking iterativo para el muestreo.
- No soporta generacion de texto, codigo, matematicas ni conversacion.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades de vision general mas alla de reconstruir imagenes MNIST.
- Capacidad multilingue: no aplica; la etiqueta de idioma es `en` pero no procesa lenguaje natural.

## Casos de uso

- Investigacion en difusion discreta: el modelo sirve como banco de pruebas para estudiar el objetivo LLaDA, el muestreo enmascarado y el efecto del CFG con un coste computacional muy bajo (2 horas en una A40).
- Reproduccion de experimentos de generacion discreta: al incluir checkpoint, estado del optimizador y configuracion, se puede reproducir exactamente el entrenamiento y comparar variantes de muestreo.
- Docencia de modelos generativos: MNIST permite explicar difusion discreta, condicionamiento por clase y CFG sin requerir infraestructura grande.
- Base para transferencia a dominios de imagenes binarias o de baja resolucion: la formulacion de 784 tokens y 32 niveles es adaptable a otros datasets de imagenes pequenas.
- Evaluacion de estrategias de decodificacion: se pueden comparar politiques de unmasking (orden aleatorio, por confianza, por posicion) sin coste de entrenamiento.
- Pruebas de pipelines de entrenamiento con safetensors: el repo sirve como ejemplo minimo de guardado de pesos, optimizador y RNG para reproducibilidad.
- Generacion de datos sinteticos de digitos para augmentacion en tareas de clasificacion de MNIST con pocas muestras, siempre de forma experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad (FID, exact match de digito, precision de clasificacion condicionada) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 12 capas, d_model 256 y 784 tokens, el modelo es pequeno y cabe con holgura en cualquier GPU consumer; el peso del repo (0,8 GB) incluye optimizador y estados, no solo pesos de inferencia.
- Entrenamiento documentado: una NVIDIA A40 de 48 GB durante ~2 horas para 6 000 pasos.
- GPU recomendadas: para inferencia, cualquier GPU con al menos 2-4 GB de VRAM; para entrenamiento completo, una A40 (48 GB) o tarjetas de 24 GB como una RTX 3090 o RTX 4090 con ajuste de batch.
- Cabe en GPU consumer: si, dado el tamano reducido del modelo.
- Opciones de despliegue: no estan documentadas en la model card. No se publican integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trixyL/transformerlm-diff-32-mnist | no disponible | 784 tokens | Difusion discreta en MNIST | Apache 2.0 | Hugging Face |
| LLaDA (referencia de objetivo) | no disponible en esta fuente | no disponible | Difusion discreta de lenguaje | no disponible | no disponible |

No se dispone de datos publicados de otros modelos directamente comparables en la informacion proporcionada. Cualquier comparacion de rendimiento seria especulativa y no se incluye.

## Limitaciones y advertencias

- Dominio extremadamente acotado: solo genera imagenes 28x28 similares a MNIST; no es un modelo de proposito general.
- No procesa lenguaje natural pese a la etiqueta `en`; no debe usarse para tareas de texto.
- No se publican metricas de calidad; el estado real del muestreo y la fidelidad de los digitos generados no estan verificados en la informacion disponible.
- Riesgo de sobreajuste al dataset MNIST y de generar digitos poco variados o modos colapsados tras 6 000 pasos, no evaluado.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el valor practico comercial es limitado por el dominio.
- Modelo de investigacion con 0 descargas y sin pipeline definido en Hugging Face (`pipeline: no disponible`); no hay garantia de mantenimiento.
- No se documentan sesgos especificos, pero el dataset MNIST tiene la distribucion estadistica clasica de digitos manuscritos estadounidenses y no representa otros estilos de escritura.
- No incluye herramientas de seguridad, filtros ni guias de despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trixyL/transformerlm-diff-32-mnist
- Dataset MNIST: https://huggingface.co/datasets/ylecun/mnist
