# trixyL/transformerlm-diff-32-mnist

## Resumen

TransformerLM (Diffusion 784, 32) - MNIST es un artefacto de entrenamiento publicado por el usuario trixyL en Hugging Face, derivado del repositorio de código abierto triloy8/transformerlm. Se trata de un modelo Transformer de difusión discreta enmascarada (objetivo tipo LLaDA) de pequeno tamano, entrenado sobre el conjunto de datos MNIST con las imagenes aplanadas en secuencias de 784 tokens (28x28 píxeles) y cuantizadas en 32 niveles discretos. El modelo incorpora generación condicional por clase mediante un etiqueta nula para classifier-free guidance (CFG).

El interés de este modelo no reside en su rendimiento como generador de imagenes de produccion, sino en su valor como referencia reproducible: el autor documenta el commit exacto del repositorio, la configuracion de ejecucion, el hardware empleado (una unica NVIDIA A40 de 48 GB) y un tiempo de entrenamiento de aproximadamente dos horas para 6.000 pasos. Esto lo convierte en un ejemplo didactico y verificable de como aplicar objetivos de difusión discreta a dominios no textuales con un presupuesto computacional muy reducido.

La relevancia actual es la de servir como banco de pruebas para investigacion en modelos de difusión aplicados a secuencias discretas, asi como para experimentar con decodificacion iterativa y CFG en un contexto controlado. No es un modelo de lenguaje general ni un generador de imagenes de alta fidelidad: es un checkpoint de investigacion con un alcance muy acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (objetivo LLaDA-style, difusión discreta enmascarada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 784 tokens (28x28 píxeles de MNIST aplanados) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32/bf16; no se documenta) |
| Idiomas soportados | en (etiqueta de la model card; el modelo no procesa texto natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye checkpoint de 6k pasos, estado del optimizador y estado RNG) |

## Arquitectura y entrenamiento

El modelo es un Transformer de difusión discreta con 12 capas, 8 cabezas de atencion, dimension de modelo (d_model) de 256 y dimension de feed-forward (d_ff) de 1024. La entrada son imagenes MNIST aplanadas en 784 tokens, cada uno representando un píxel cuantizado en 32 niveles discretos. El objetivo de entrenamiento es de tipo LLaDA (difusión enmascarada discreta), en el que el modelo aprende a reconstruir tokens enmascarados de forma iterativa. La generación es condicional por clase mediante una etiqueta nula que permite classifier-free guidance (CFG).

El entrenamiento se realizo sobre el dataset ylecun/mnist durante aproximadamente 6.000 pasos en una unica NVIDIA A40 (48 GB), con un tiempo de ejecucion de unas dos horas. El checkpoint publicado incluye los pesos en safetensors, el estado del optimizador y el estado del generador de numeros aleatorios (RNG), lo que facilita la reproducibilidad exacta. El commit del repositorio desde el que se entreno esta documentado explicitamente. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset mas alla de MNIST, ni si se aplicaron fases de RLHF o DPO (no aplicables en este contexto).

## Capacidades

- Generacion de imagenes de digitos manuscritos (MNIST) mediante decodificacion iterativa de difusión discreta.
- Generacion condicional por clase (digitos 0-9) con soporte de classifier-free guidance.
- Modelado de secuencias discretas de 784 tokens con 32 niveles por token.
- Reproduccion exacta del entrenamiento gracias a la inclusion de estado del optimizador y RNG.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No tiene capacidades multilingues ni de texto natural: la etiqueta "en" es heredada de la configuracion, no implica procesamiento de lenguaje.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales.

## Casos de uso

- Investigacion en difusión discreta: el modelo sirve como referencia reproducible para estudiar objetivos tipo LLaDA en secuencias discretas con un coste computacional minimo (dos horas en una A40).
- Docencia y formacion: permite ilustrar el funcionamiento de un Diffusion Transformer y de classifier-free guidance con un ejemplo completo, desde el codigo hasta los pesos.
- Pruebas de decodificacion iterativa: util para comparar estrategias de muestreo (numero de pasos, schedules de enmascaramiento) en un entorno controlado y de bajo coste.
- Benchmark de infraestructura: al ser un modelo pequeno con contexto fijo de 784 tokens, sirve para validar pipelines de entrenamiento y evaluacion en una sola GPU.
- Experimentos de cuantizacion y compresion: permite medir el impacto de distintas precisiones sobre un modelo de difusión discreta sin grandes recursos.
- Reproduccion de resultados: el checkpoint con estado de optimizador y RNG permite reanudar o auditar el entrenamiento exacto, util en estudios de reproducibilidad.
- Generacion de datos sinteticos de digitos: puede emplearse para aumentar conjuntos de datos de MNIST en experimentos de augmentation controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repo (0,8 GB) y la arquitectura (12 capas, d_model 256), la inferencia deberia caber holgadamente en GPUs consumer con 8 GB o menos, aunque no se documenta una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es probablemente suficiente; el entrenamiento se realizo en una NVIDIA A40 (48 GB).
- Cabe en GPU consumer: si, previsiblemente en RTX 3060/4060 y superiores, aunque no se confirma en la documentacion.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de difusión y no un LLM, estas herramientas no son directamente aplicables. El despliegue requeriria el codigo del repositorio triloy8/transformerlm.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TransformerLM (Diffusion 784, 32) - MNIST | no disponible (12 capas, d_model 256) | 784 tokens | Difusión discreta sobre MNIST | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se trata de un artefacto de investigacion de nicho sin benchmarks publicados que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Alcance extremadamente limitado: solo genera digitos manuscritos de MNIST; no es un modelo de lenguaje ni un generador de imagenes general.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad de generacion (FID, precision, recall) en la informacion disponible.
- Sesgos: el modelo hereda los sesgos y limitaciones del dataset MNIST, que contiene digitos manuscritos de una distribucion demografica concreta; no se documenta ningun analisis de sesgo.
- Riesgo de alucinacion: en el contexto de difusión, puede producir digitos plausibles pero incorrectos o ambiguos; no aplica el concepto de alucinacion textual.
- Limitaciones de contexto e idioma: contexto fijo de 784 tokens; la etiqueta "en" no implica capacidades linguisticas reales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo carece de utilidad comercial practica mas alla de la investigacion.
- Caveat para produccion: no es apto para produccion; es un checkpoint de investigacion con 6.000 pasos de entrenamiento y sin evaluacion formal.
- Dependencia del codigo externo: requiere el repositorio triloy8/transformerlm en el commit indicado para su uso correcto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trixyL/transformerlm-diff-32-mnist
- Repositorio de codigo: https://github.com/triloy8/transformerlm
- Commit de entrenamiento: https://github.com/triloy8/transformerlm/commit/84a190a106ecefb7cad49f47eac24963d97fe000
- Dataset MNIST: https://huggingface.co/datasets/ylecun/mnist
