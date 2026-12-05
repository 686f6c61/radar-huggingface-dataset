# netprojects/SenseNova-Loop-9B-LayerFit-MLX-4bit

## Resumen

SenseNova-Loop-9B-LayerFit-MLX-4bit es una cuantizacion de 4 bits del modelo SenseNova-Loop-9B de SenseNova, adaptada especificamente para Apple Silicon mediante la libreria MLX. El modelo base es un transformer con arquitectura de bucles (looped transformer) de aproximadamente 9.000 millones de parametros, orientado a razonamiento y generacion de texto, que incorpora ademas una torre de vision para entrada de imagenes y una cabeza MTP (multi-token prediction) para decodificacion especulativa.

La particularidad de esta build es el metodo LayerFit, desarrollado por NetProjects (Paris Michalas): en lugar de aplicar la misma precision a todas las capas, realiza una busqueda por capa que asigna mas bits a las partes del modelo mas sensibles a la cuantizacion (atencion, bloques de atencion lineal, MLP, embeddings y cabeza de salida) dentro de un presupuesto de tamano fijo. El resultado es un artefacto de 6,4 GB en disco que, segun el autor, se aproxima mas al modelo en bf16 que una cuantizacion estandar de 4 bits del mismo tamano.

Es relevante para desarrolladores que quieran ejecutar un modelo de razonamiento de ~9B con capacidades multimodales en un Mac con 16 GB de memoria unificada, sin depender de GPU dedicadas. La licencia es Apache-2.0, heredada del modelo base, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), con atencion lineal y atencion completa, torre de vision y cabeza MTP |
| Parametros totales | 8.956.949.376 (~8,96B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (esta build); el autor publica tambien 3, 6, 8 bits y bf16 |
| Idiomas soportados | no disponible (la model card menciona evaluacion en "varios idiomas" sin listarlos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con `vision.safetensors` en bfloat16 |
| Tamano en disco | 6,4 GB (repo 6,5 GB) |
| Memoria recomendada | 16 GB en Mac |
| Libreria | mlx-lm >= 0.32, Python >= 3.11 |

## Arquitectura y entrenamiento

El modelo base SenseNova-Loop-9B emplea una arquitectura de transformer con bucles: un mismo bloque de capas se reutiliza varias veces, lo que aumenta la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. Combina atencion completa con bloques de atencion lineal, y anade una torre de vision para procesar imagenes y una cabeza MTP (multi-token prediction) que permite decodificacion especulativa. La model card de esta build no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se reproducen aqui.

La innovacion de esta build concreta es LayerFit: un procedimiento de busqueda por capa que mide la sensibilidad de cada componente (atencion, atencion lineal, MLP, embeddings, cabeza de salida) a la cuantizacion de 4 bits y distribuye el presupuesto de bits de forma no uniforme. Las normas en float32, los routers de bucle, la torre de vision y la cabeza MTP se mantienen sin cuantizar. La receta exacta se publica en `layerfit-recipe.json`. Segun el autor, con el mismo tamano que su build estandar de 4 bits, LayerFit obtiene un 89,1% de coincidencia top-1 con bf16 frente al 87,5% de la estandar, y una KL de 0,0860 frente a 0,1081 (un 20% menor).

## Capacidades

- Generacion de texto y razonamiento, con modo thinking opcional (`enable_thinking=True`).
- Entrada de imagenes mediante la torre de vision, con limite por defecto de aproximadamente 1 megapixel por imagen (hasta 16,7 MP configurable, con mayor consumo de memoria).
- Decodificacion especulativa mediante la cabeza MTP, accesible a traves del runtime `sensenova-loop-mlx`.
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Capacidades multilingues: la model card menciona evaluacion en varios idiomas, pero no especifica cuales.
- Soporte de servidor local mediante `mlx_lm.server`.
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente de razonamiento local en Mac: con 6,4 GB en disco y 16 GB de memoria recomendada, permite ejecutar un modelo de ~9B con modo thinking en un portatil Apple Silicon sin GPU dedicada.
- Analisis de imagenes en local: la torre de vision permite describir fotografias, capturas o diagramas desde la linea de comandos con `scripts/generate_vision.py`, util para prototipos de vision por computador sin enviar datos a la nube.
- Prototipado de aplicaciones conversacionales: `mlx_lm.server` expone una API compatible con el flujo de mlx-lm, lo que facilita integrar el modelo en un backend de chat para pruebas de concepto.
- Procesamiento por lotes de texto en estaciones de trabajo Apple: al ser una build MLX optimizada, es adecuada para tareas de resumen, clasificacion o extraccion sobre corpus moderados ejecutadas localmente.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye la receta LayerFit y builds en 3, 4, 6, 8 bits y bf16, lo que permite reproducir experimentos de degradacion por cuantizacion sobre el mismo modelo base.
- Desarrollo de pipelines multimodales con decodificacion especulativa: el runtime `sensenova-loop-mlx` v0.3.0 permite combinar entrada de imagen y la cabeza MTP para acelerar la generacion en entornos de investigacion.
- Educacion e investigacion en arquitecturas con bucles: al ser un modelo abierto con licencia Apache-2.0, sirve para estudiar el comportamiento de transformers con pesos compartidos entre iteraciones.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la comparacion interna de LayerFit frente a la build estandar de 4 bits del mismo autor, medidos en un MacBook Pro M5 Max el 27 de noviembre de 2026:

| Metrica | 4-bit estandar | LayerFit 4-bit |
|---|---|---|
| Coincidencia top-1 con bf16 | 87,5% | 89,1% |
| Divergencia KL frente a bf16 | 0,1081 | 0,0860 |
| GSM8K (30 preguntas, thinking off) | 29/30 | 28/30 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) del modelo base ni de esta build en la informacion disponible.

## Requisitos de hardware

- Memoria: 16 GB de memoria unificada recomendados para la build de 4 bits (6,4 GB en disco).
- GPU: disenado para Apple Silicon (probado en MacBook Pro M5 Max); no se documenta soporte para GPU NVIDIA.
- Consumer GPU: no aplica en el sentido habitual; el objetivo son chips Apple M-series. La build de 3 bits (5,3 GB) puede funcionar con 8 GB de memoria, aunque el autor la califica de "justa".
- Despliegue: `mlx-lm` (>= 0.32) para texto y servidor; runtime `sensenova-loop-mlx` v0.3.0 para vision y decodificacion MTP. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La informacion disponible solo permite comparar con las otras builds del mismo autor sobre el mismo modelo base:

| Build | Tamano | Memoria Mac sugerida | Notas |
|---|---|---|---|
| LayerFit 4-bit (esta) | 6,4 GB | 16 GB | Mejor fidelidad que la estandar de 4 bits |
| 3-bit | 5,3 GB | 8 GB (justo) o 16 GB | Menor huella, mayor perdida de precision |
| 6-bit / 8-bit / bf16 | mayores | no disponible | Builds estandar del autor |

No se dispone de datos para comparar con modelos alternativos de otros autores (parametros, contexto, rendimiento o licencia) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce degradacion respecto a bf16; el propio autor reporta un 89,1% de coincidencia top-1, no el 100%.
- En GSM8K la build LayerFit obtiene 28/30 frente a 29/30 de la estandar de 4 bits, por lo que la mejora en fidelidad global no se traduce necesariamente en todas las tareas.
- La longitud de contexto no esta documentada en la informacion disponible; conviene verificarla en la model card del modelo base antes de usarla en produccion.
- Los idiomas soportados no se enumeran; la evaluacion menciona "varios idiomas" sin detallar cuales.
- La entrada de imagenes a resolucion completa (16,7 MP) requiere mucha mas memoria que el limite por defecto de ~1 MP.
- El soporte de tool calling, agentes y function calling no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de sesgo en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero el autor advierte que no esta afiliado a SenseNova; LayerFit es una marca registrada de NetProjects.
- Requiere Python >= 3.11 y mlx-lm >= 0.32; la vision y la decodificacion MTP necesitan el runtime externo `sensenova-loop-mlx`, no incluido en mlx-lm.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/SenseNova-Loop-9B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Build 3-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-LayerFit-MLX-3bit
- Build 6-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-8bit
- Build bf16: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-bf16
- Build estandar 4-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-4bit
- Runtime sensenova-loop-mlx v0.3.0: https://github.com/internet-projects/sensenova-loop-mlx/releases/tag/v0.3.0
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- NetProjects: https://netprojects.com
