# trixyL/transformerlm-diff-32-mnist

## Resumen

TransformerLM (Diffusion 784, 32) - MNIST es un modelo de difusion discreta enmascarada de tipo Transformer, desarrollado por el usuario trixyL como artefacto de entrenamiento del proyecto triloy8/transformerlm. Se trata de un modelo experimental de muy pequeno tamano (12 capas, d_model 256) entrenado sobre el conjunto de datos MNIST con imagenes binarizadas a 32 niveles, tratando cada imagen de 28x28 como una secuencia de 784 tokens.

El modelo emplea un objetivo de difusion discreta al estilo LLaDA, con generacion condicionada por clase mediante classifier-free guidance (CFG) y una etiqueta nula. Su relevancia es principalmente educativa y de investigacion: sirve como referencia reproducible y ligera para estudiar objetivos de difusion discreta en lugar de los habituales modelos autorregresivos o de difusion continua.

El repositorio contiene los artefactos de un checkpoint de 6.000 pasos (pesos en safetensors, estado del optimizador y estado del generador aleatorio), junto con la configuracion de ejecucion. Fue entrenado en una unica GPU NVIDIA A40 (48 GB) en aproximadamente 2 horas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (objetivo de difusion discreta enmascarada, estilo LLaDA) |
| Parametros totales | no disponible (repositorio de 0,8 GB; incluye pesos, optimizador y estado RNG) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 784 tokens (imagen 28x28) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun metadatos; el modelo opera sobre tokens de imagen, no texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer con 12 capas, 8 cabezas de atencion, dimension de modelo (d_model) de 256 y dimension de feed-forward (d_ff) de 1024. Emplea un objetivo de difusion discreta enmascarada similar al de LLaDA: los tokens de la imagen se enmascaran de forma progresiva y el modelo aprende a reconstruirlos. Cada imagen de MNIST (28x28 pixeles) se representa como una secuencia de 784 tokens, con los valores de pixel binarizados a 32 niveles.

El entrenamiento se realizo sobre el dataset ylecun/mnist con generacion condicionada por clase, usando una etiqueta nula para classifier-free guidance (CFG). Se ejecuto durante unos 6.000 pasos en una unica NVIDIA A40 (48 GB) con un tiempo de ejecucion aproximado de 2 horas. El repositorio incluye el estado completo del optimizador y del generador aleatorio, lo que permite reanudar el entrenamiento. No se dispone de informacion sobre el numero total de tokens procesados ni sobre la composicion detallada del dataset mas alla de MNIST.

## Capacidades

- Generacion de imagenes de digitos manuscritos (MNIST) mediante difusion discreta enmascarada.
- Generacion condicionada por clase (digito 0-9) con classifier-free guidance.
- Reconstruccion de tokens de imagen enmascarados (objetivo de denoising).
- No soporta generacion de texto, razonamiento, codigo ni matematicas: opera exclusivamente sobre tokens de imagen.
- No dispone de soporte de tool calling, function calling ni comportamiento de agente.
- Capacidades multilingues: no aplica (no es un modelo de lenguaje natural; los metadatos indican "en" pero la entrada son tokens de imagen).
- No dispone de modo de razonamiento (thinking) ni de capacidades de vision, audio o video en el sentido habitual de un VLM.

## Casos de uso

- Investigacion sobre difusion discreta: el modelo sirve como banco de pruebas ligero y reproducible para comparar objetivos de difusion enmascarada (LLaDA) frente a modelos autorregresivos o de difusion continua en un problema controlado como MNIST.
- Docencia y aprendizaje: por su tamano reducido (12 capas, d_model 256) y su entrenamiento en ~2 horas en una A40, es adecuado para explicar en clase como funciona un Diffusion Transformer y el classifier-free guidance.
- Generacion condicional de digitos: permite generar muestras de un digito concreto (0-9) usando la etiqueta de clase y CFG, util para estudiar el efecto del peso de guia en la diversidad y fidelidad de las muestras.
- Reanudacion de entrenamiento: al incluir estado del optimizador y RNG, permite experimentar con curricula de enmascaramiento, cambios de schedule o ajustes de hiperparametros partiendo del checkpoint de 6.000 pasos.
- Estudio de representaciones internas: con 784 tokens de contexto y 12 capas, es viable analizar mapas de atencion y representaciones latentes en un entorno de bajo coste computacional.
- Prototipado de pipelines de difusion discreta: sirve para validar codigo de inferencia (schedule de mascaras, numero de pasos de denoising, CFG) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,8 GB, que incluye optimizador y estado RNG) y la arquitectura (12 capas, d_model 256), los pesos son del orden de decenas de MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente; el entrenamiento se realizo en una NVIDIA A40 (48 GB), pero no es un requisito para inferencia.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores); incluso en CPU es viable para inferencia puntual.
- Opciones de despliegue: no se especifican en la informacion disponible; al ser un modelo de investigacion con pesos safetensors y codigo en el repositorio triloy8/transformerlm, el despliegue se realizaria mediante el propio codigo del proyecto. No hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de comparativas publicadas en la informacion proporcionada. Como referencia cualitativa de la misma categoria (difusion discreta enmascarada), podria compararse con LLaDA, aunque este es un modelo de lenguaje de gran escala y no un modelo de imagen MNIST; no se dispone de metricas para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TransformerLM (Diffusion 784, 32) - MNIST | no disponible | 784 tokens | Generacion de imagenes MNIST | apache-2.0 | Hugging Face (trixyL) |
| LLaDA | no disponible en esta ficha | no disponible en esta ficha | Modelo de lenguaje con difusion enmascarada | no disponible en esta ficha | no disponible en esta ficha |

## Limitaciones y advertencias

- Dominio muy restringido: solo genera imagenes de digitos manuscritos de MNIST (28x28, 32 niveles); no es util para texto, codigo ni otras tareas.
- Tamano y entrenamiento limitados: 6.000 pasos en una unica A40; la calidad de las muestras no esta documentada con metricas (FID, precision/recall, etc.).
- Riesgo de alucinacion en el sentido de generar digitos fuera de distribucion o muestras poco realistas; no hay evaluacion publicada al respecto.
- Los metadatos indican idioma "en", pero el modelo no procesa lenguaje natural; no debe interpretarse como un modelo multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un artefacto de investigacion sin garantias, no se recomienda su uso en produccion sin validacion propia.
- El repositorio incluye estado del optimizador y RNG, lo que aumenta el tamano (0,8 GB) respecto a los pesos puros; conviene tenerlo en cuenta al descargar o desplegar.
- No hay informacion sobre cuantizacion ni sobre soporte en frameworks de inferencia estandar.

## Enlaces

- Hugging Face: https://huggingface.co/trixyL/transformerlm-diff-32-mnist
- Repositorio del proyecto: https://github.com/triloy8/transformerlm
- Dataset: https://huggingface.co/datasets/ylecun/mnist
