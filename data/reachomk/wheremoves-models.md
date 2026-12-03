# reachomk/wheremoves-models

## Resumen

WhereMoves models es una coleccion de cuatro checkpoints orientados a robotica y publicada por el usuario reachomk bajo el identificador `reachomk/wheremoves-models`. El nucleo del proyecto son dos selectores de puntos (uno estandar y otro condicionado por lenguaje) construidos sobre un backbone ViT-Small/16 preentrenado con DINOv3 de Meta, junto con dos componentes de politica para el entorno de simulacion RoboCasa: un modelo de prediccion de trayectorias (trajectory WAM) y una politica de acciones. El modelo se distribuye en formato safetensors sobre PyTorch y ocupa 1,3 GB en el repositorio.

El problema que aborda es la seleccion de puntos de interes sobre imagenes RGB para tareas roboticas, es decir, decidir que regiones de una escena manipulable son relevantes para la accion posterior. La variante condicionada por lenguaje anade instrucciones en lenguaje natural, lo que permite guiar la seleccion de puntos mediante comandos textuales. Los dos modulos de RoboCasa completan el pipeline: el trajectory WAM predice 32 desplazamientos 3D futuros por punto consultado y la politica de acciones genera 32 acciones roboticas de siete dimensiones, devolviendo las 16 primeras para ejecucion.

Es relevante por su enfoque modular y por reutilizar pesos DINOv3, un backbone de vision autosupervisado ampliamente adoptado en robotica por su calidad de representaciones densas. No obstante, se trata de un lanzamiento con cero descargas y un solo "like" en el momento de la consulta, sin resultados de benchmarks publicados ni documentacion de rendimiento, por lo que debe evaluarse como un artefacto de investigacion incipiente mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-Small/16 (DINOv3) como backbone para los selectores de puntos; modulos adicionales para trayectoria y politica de acciones en RoboCasa |
| Parametros totales | no disponible (el backbone ViT-Small/16 tiene del orden de 21-22 M de parametros, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible (la variante condicionada por lenguaje acepta instrucciones, pero no se especifican idiomas) |
| Licencia | dinov3-license (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

Los selectores de puntos parten de `timm/vit_small_patch16_dinov3.lvd1689m`, un Vision Transformer pequeno con parches de 16x16 y pesos DINOv3 preentrenados de forma autosupervisada. Sobre ese backbone se anaden cabezas de seleccion de puntos que reciben una imagen RGB de consulta y un numero solicitado de puntos; la variante de lenguaje incorpora ademas una instruccion textual como condicionamiento. Ambos selectores se entrenaron durante dos epocas y los pesos publicados corresponden al paso 301.470, es decir, los checkpoints finales de ese entrenamiento. El dataset empleado es `reachomk/wheremoves-data`, referenciado en la model card pero sin estadisticas de tamano, composicion ni numero de tokens o muestras.

Los modulos de RoboCasa siguen un esquema distinto. El trajectory WAM (paso 100.000) predice 32 desplazamientos 3D futuros por cada punto consultado, lo que sugiere un modelo de dinamica o world model de trayectorias a corto plazo. La politica de acciones (paso 40.000) genera 32 acciones de siete dimensiones por prediccion y devuelve solo las 16 primeras para su ejecucion, un patron habitual de action chunking con horizonte de ejecucion reducido. Ambos ficheros contienen los pesos EMA usados en los rollouts, lo que indica entrenamiento con media exponencial de pesos para estabilizar la evaluacion. No se documenta si hubo RLHF, DPO ni tecnicas de alineacion, ni se detalla la composicion del dataset de entrenamiento.

## Capacidades

- Seleccion de puntos sobre imagenes RGB: dado un numero solicitado de puntos, el selector estandar devuelve las coordenadas consideradas relevantes en la escena.
- Seleccion condicionada por lenguaje: la variante de lenguaje acepta una instruccion textual adicional para guiar que puntos seleccionar.
- Prediccion de trayectorias 3D: el trajectory WAM genera 32 desplazamientos futuros en 3D por punto consultado, util para anticipar movimiento en entornos manipulativos.
- Generacion de acciones roboticas: la politica de RoboCasa produce 32 acciones de siete dimensiones y entrega las 16 primeras para ejecucion en el simulador.
- Integracion con RoboCasa: los modulos de trayectoria y politica estan disenados para el entorno de simulacion RoboCasa, no para un robot fisico generico.
- Sin soporte documentado de tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM; no es un modelo de lenguaje general.
- Capacidades multilingues: no disponibles; la condicion textual existe pero no se especifican idiomas ni calidad por idioma.

## Casos de uso

- Seleccion de puntos de agarre en manipulacion robotica: el selector estandar recibe la imagen de la escena y un numero de puntos, y devuelve candidatos sobre los que un modulo de agarre puede calcular poses; es adecuado porque reduce el espacio de busqueda visual antes de planificar.
- Manipulacion guiada por instrucciones: la variante de lenguaje permite frases como indicar que objeto coger, seleccionando puntos coherentes con la instruccion; encaja en interfaces humano-robot donde el operador describe la tarea en texto.
- World model para planificacion a corto plazo: el trajectory WAM predice 32 desplazamientos 3D por punto, lo que permite simular la evolucion de la escena y evaluar trayectorias antes de ejecutar.
- Politica de control en simulacion RoboCasa: la politica de acciones genera chunks de 32 acciones y ejecuta las 16 primeras, un esquema util para entrenamiento por imitacion y evaluacion de agentes en entornos simulados.
- Generacion de datos sinteticos de entrenamiento: combinando selector, WAM y politica se pueden generar rollouts etiquetados en simulacion para aumentar datasets de robotica.
- Investigacion en representaciones visuales densas: al reutilizar DINOv3, el modelo sirve como banco de pruebas para estudiar si las features autosupervisadas transferibles mejoran la seleccion de puntos frente a alternativas supervisadas.
- Prototipado de pipelines de robotica en laboratorio: los cuatro checkpoints cubren seleccion, prediccion y accion, lo que permite montar un pipeline completo con un solo repositorio y validar ideas rapidamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 1,3 GB, pero incluye cuatro checkpoints; cada uno por separado es mucho menor. Un ViT-Small/16 en fp32 ronda los 80-90 MB de pesos, aunque los modulos adicionales y el estado del optimizador no se detallan.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM deberia bastar para inferencia de un ViT-Small/16; no se documentan requisitos oficiales.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas como RTX 3060, RTX 4060 o superiores, dado el tamano reducido del backbone; sin confirmacion del autor.
- Opciones de despliegue: PyTorch nativo y timm para cargar el backbone DINOv3; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que ademas estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WhereMoves models | no disponible (backbone ViT-Small/16) | no aplica | Seleccion de puntos, trayectoria y politica en robotica | dinov3-license | Hugging Face, 0 descargas |
| DINOv3 (Meta) | familia completa, desde ViT-S hasta ViT-7B | no aplica | Vision autosupervisada general | DINOv3 License | Pesos publicos de Meta |
| Modelos de politica robotica tipo diffusion policy | variable | no aplica | Generacion de acciones | variable | Multiples repositorios |

La comparacion directa es limitada: WhereMoves no publica metricas y su ambito es un pipeline especifico para RoboCasa, mientras que DINOv3 es un backbone general y las diffusion policies son una familia de metodos. No disponible una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni metricas roboticas como tasas de exito en RoboCasa, por lo que el rendimiento real es desconocido.
- Documentacion minima: la model card no detalla el dataset de entrenamiento, la composicion de `reachomk/wheremoves-data` ni la metodologia de evaluacion.
- Licencia restrictiva: la dinov3-license impone condiciones adicionales al uso comercial; debe revisarse el fichero LICENSE.md antes de cualquier despliegue en producto.
- Riesgo de sobreajuste al simulador: los modulos de RoboCasa se entrenaron y evaluaron en simulacion, y no hay evidencia de transferencia a robots fisicos.
- Idiomas no especificados: la variante condicionada por lenguaje no documenta que lenguas soporta ni su calidad fuera del ingles.
- Sesgos: no documentados; al depender de DINOv3 y de un dataset propio no publicado, pueden heredar sesgos visuales del preentrenamiento y del dataset de robotica.
- Riesgo de alucinacion en el sentido de predicciones erroneas de puntos o trayectorias sin señal de confianza calibrada.
- Madurez baja: cero descargas y un solo "like" en el momento de la consulta, sin issues ni comunidad que valide los pesos.
- Fechas de creacion y actualizacion (noviembre de 2026) y pasos de entrenamiento muy altos (301.470) que conviene verificar contra el repositorio real antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/reachomk/wheremoves-models
- Pesos del selector estandar: https://huggingface.co/reachomk/wheremoves-models/blob/main/standard/model.safetensors
- Pesos del selector condicionado por lenguaje: https://huggingface.co/reachomk/wheremoves-models/blob/main/language/model.safetensors
- Pesos del trajectory WAM de RoboCasa: https://huggingface.co/reachomk/wheremoves-models/blob/main/robocasa/trajectory-wam/model.safetensors
- Pesos de la politica de acciones de RoboCasa: https://huggingface.co/reachomk/wheremoves-models/blob/main/robocasa/policy/model.safetensors
- Metadatos de checkpoints: https://huggingface.co/reachomk/wheremoves-models/blob/main/checkpoints.json
- Config del trajectory WAM: https://huggingface.co/reachomk/wheremoves-models/blob/main/robocasa/trajectory-wam/config.json
- Config de la politica de acciones: https://huggingface.co/reachomk/wheremoves-models/blob/main/robocasa/policy/config.json
- Licencia DINOv3: https://huggingface.co/reachomk/wheremoves-models/blob/main/LICENSE.md
- Dataset: https://huggingface.co/datasets/reachomk/wheremoves-data
- Backbone base en timm: https://huggingface.co/timm/vit_small_patch16_dinov3.lvd1689m
