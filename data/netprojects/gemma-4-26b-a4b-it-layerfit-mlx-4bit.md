# netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-4bit

## Resumen

gemma-4-26B-A4B-it-LayerFit-MLX-4bit es una cuantizacion de 4 bits del modelo multimodal google/gemma-4-26B-A4B-it, un transformer de mezcla de expertos (MoE) de Google con 25.805.936.206 parametros totales y aproximadamente 3,8 mil millones de parametros activos por token, capaz de procesar texto e imagenes. La publica netprojects (Paris Michalas) bajo licencia Apache-2.0 y esta empaquetada en formato MLX para su ejecucion en Apple Silicon.

Su rasgo diferencial es LayerFit, una tecnica de cuantizacion de precision mixta que, en lugar de asignar el mismo numero de bits a todas las capas, mide la sensibilidad de cada componente (atencion, expertos, MLP y embeddings) a la cuantizacion agresiva y distribuye el presupuesto de bits donde mas reduce el error. El resultado ocupa 15,4 GB en disco y, segun el autor, conserva un 94,2 % de coincidencia top-1 con el modelo bf16 original, frente al 89,3-90,8 % de las cuantizaciones estandar de 4 bits.

Es relevante porque permite ejecutar un MoE multimodal de 26B parametros en un Mac con 24 GB de memoria unificada, algo inviable con los pesos en bf16, manteniendo una fidelidad notablemente superior a la de las cuantizaciones convencionales del mismo tamano. La model card incluye mediciones propias de fidelidad (top-1 y divergencia KL) y de GSM8K, pero no reproduce los benchmarks publicados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) multimodal, texto e imagen |
| Parametros totales | 25.805.936.206 (25,8B) |
| Parametros activos | 3,8B (segun la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con precision mixta por capa (LayerFit); existen builds de 3 y 2,5 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de Google con 25,8B parametros totales y unos 3,8B activos por token, con torre de vision para entrada de imagenes y plantilla de chat instructiva (sufijo "it"). La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO; esa informacion corresponde a la model card original de google/gemma-4-26B-A4B-it, que el autor enlaza y no reproduce.

La innovacion tecnica de este build es LayerFit: un procedimiento de busqueda por capa que mide la degradacion de cada bloque (atencion, expertos y MLP de cada capa, embeddings) al cuantizarlo a pocos bits y reasigna el presupuesto de precision para minimizar el error global manteniendo el mismo tamano de archivo. La torre de vision y los embeddings se conservan en bf16, por lo que la descarga (15,4 GB) es mayor que el peso del modelo de lenguaje cuantizado (14,2 GB). La receta exacta esta en el archivo `layerfit-recipe.json` del repositorio.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat instructiva.
- Entrada de imagenes (pipeline image-text-to-text) mediante `--image` en mlx-vlm.
- Razonamiento y matematicas: el autor reporta 48/50 en GSM8K con el modo de razonamiento desactivado.
- Generacion de codigo: la model card usa como ejemplo una funcion Python para detectar palindromos.
- Modo de razonamiento (thinking mode): mencionado en la model card original, con etiquetas think.
- Servidor compatible con la API de OpenAI mediante `mlx_vlm.server`.
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac: desplegar un chatbot multimodal de 26B en un MacBook con 24 GB de memoria unificada usando mlx-vlm, sin depender de la nube ni de GPUs dedicadas.
- Analisis de documentos con imagenes: enviar capturas, diagramas o paginas escaneadas junto con una pregunta de texto, aprovechando la torre de vision en bf16 y el modelo de lenguaje cuantizado.
- Prototipado de agentes en estaciones de trabajo Apple Silicon: levantar el servidor compatible con OpenAI en el puerto 8080 e integrarlo con frameworks de agentes que ya hablan ese protocolo.
- Generacion de codigo en local: usar el modelo para autocompletar y explicar funciones Python u otros lenguajes en entornos de desarrollo sin conexion.
- Evaluacion de tecnicas de cuantizacion: servir como referencia practica de precision mixta por capa, comparando su fidelidad top-1 y KL frente a builds estandar del mismo tamano.
- Investigacion sobre eficiencia: estudiar el compromiso entre tamano, fidelidad y rendimiento en un MoE multimodal, con builds alternativos de 2,5 y 3 bits del mismo autor para comparar.
- Docencia y demos: ejecutar un modelo multimodal grande en hardware de consumo para clases o talleres sin infraestructura de centro de datos.

## Benchmarks y rendimiento

Los datos siguientes son mediciones del autor sobre su propio arnes (pesos del modelo de lenguaje frente a su conversion bf16 en MLX, texto de plantilla de chat, acuerdo top-1 y KL sobre los tokens de respuesta, GSM8K con razonamiento desactivado), realizadas en un MacBook Pro M5 Max el 29 de noviembre de 2026. No son benchmarks oficiales del modelo base.

| Build (mismo test) | Pesos de texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 4-bit (este build) | 14,2 GB | 94,2 % | 0,0486 | 20/20 |
| Cuantizacion estandar 4-bit | 14,2 GB | 89,3 % | 0,1569 | 20/20 |
| mlx-community/gemma-4-26b-a4b-it-4bit | 14,2 GB | 89,5 % | 0,1568 | 20/20 |
| lmstudio-community QAT-MLX-4bit | 14,5 GB | 89,7 % | 0,1355 | 20/20 |
| lmstudio-community MLX-4bit | 14,5 GB | 90,8 % | 0,1282 | 20/20 |
| unsloth UD-MLX-4bit | 15,0 GB | 92,8 % | 0,0732 | 20/20 |

| Test retenido (chats nuevos + GSM8K 50) | Pesos de texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 4-bit (este build) | 14,2 GB | 94,6 % | 0,0260 | 48/50 |
| mlx-community 4bit | 14,2 GB | 89,2 % | 0,1088 | 48/50 |
| lmstudio-community QAT-MLX-4bit | 14,5 GB | 90,9 % | 0,0749 | 48/50 |
| lmstudio-community MLX-4bit | 14,5 GB | 91,0 % | 0,0804 | 48/50 |
| unsloth UD-MLX-4bit | 15,0 GB | 93,5 % | 0,0391 | 47/50 |
| bf16 original (referencia) | | 100 % | 0 | 48/50 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni otros benchmarks estandar del modelo base; el autor remite a la model card original para las puntuaciones publicadas.

## Requisitos de hardware

- Memoria recomendada por el autor: 24 GB de memoria unificada para este build de 4 bits; 24 GB para el de 3 bits y 16 GB para el de 2,5 bits.
- Tamano en disco: 15,4 GB (incluye torre de vision y embeddings en bf16).
- Plataforma: exclusivamente Apple Silicon mediante MLX y mlx-vlm; no es ejecutable en CUDA sin reconversion.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato es MLX.
- Cabe en Macs de gama alta con memoria unificada de 24 GB o superior; el autor lo probo en un MacBook Pro M5 Max.
- Despliegue: `mlx_vlm.generate` para inferencia por linea de comandos y `mlx_vlm.server` como servidor compatible con OpenAI.
- Version probada: mlx-vlm 0.7.11.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad top-1 vs bf16 | Tamano | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| LayerFit MLX 4-bit (este) | 25,8B totales / 3,8B activos | no disponible | 94,2 % | 15,4 GB | Apache-2.0 | Apple Silicon (MLX) |
| mlx-community MLX 4-bit | 25,8B totales / 3,8B activos | no disponible | 89,5 % | 14,2 GB de pesos de texto | Apache-2.0 | Apple Silicon (MLX) |
| lmstudio-community MLX 4-bit | 25,8B totales / 3,8B activos | no disponible | 90,8 % | 14,5 GB de pesos de texto | Apache-2.0 | Apple Silicon (MLX) |
| unsloth UD-MLX 4-bit | 25,8B totales / 3,8B activos | no disponible | 92,8 % | 15,0 GB de pesos de texto | Apache-2.0 | Apple Silicon (MLX) |

Todos los comparables son cuantizaciones del mismo modelo base, por lo que comparten arquitectura, parametros y capacidades; la diferencia esta en la fidelidad respecto a bf16 y en el tamano. No se dispone de comparaciones con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion de 4 bits: introduce degradacion respecto al bf16 original (94,2-94,6 % de coincidencia top-1 en las pruebas del autor), perceptible en tareas sensibles a la precision.
- Las metricas de fidelidad y GSM8K las publica el propio autor con su arnes; no han sido verificadas de forma independiente.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones idiomaticas del modelo base.
- Solo funciona en Apple Silicon con MLX; no hay pesos GGUF ni compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- La longitud de contexto no se especifica en la informacion disponible; conviene consultar la model card original antes de disenar flujos con contextos largos.
- El autor no esta afiliado a Google; para soporte o garantias debe acudirse al modelo base.
- Licencia Apache-2.0, que permite uso comercial, pero debe conservarse el archivo NOTICE con la descripcion de la conversion.
- LayerFit es una marca registrada de NetProjects; la receta de cuantizacion esta publicada en `layerfit-recipe.json`, pero su reutilizacion comercial puede requerir revision legal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Build LayerFit de 3 bits: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-3bit
- Build LayerFit de 2,5 bits: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-2.5bit
- Coleccion de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Cuantizacion de referencia mlx-community: https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit
- Cuantizacion QAT de lmstudio-community: https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit
- Cuantizacion de lmstudio-community: https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-MLX-4bit
- Cuantizacion UD de unsloth: https://huggingface.co/unsloth/gemma-4-26b-a4b-it-UD-MLX-4bit
- Sitio del autor: https://netprojects.com
