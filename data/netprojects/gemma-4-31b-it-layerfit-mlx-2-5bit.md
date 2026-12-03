# netprojects/gemma-4-31B-it-LayerFit-MLX-2.5bit

## Resumen

gemma-4-31B-it-LayerFit-MLX-2.5bit es una cuantizacion mixta en formato MLX del modelo denso google/gemma-4-31B-it de Google, orientada a inferencia local en Apple Silicon. La publica netprojects (Paris Michalas), un tercero no afiliado a Google, y emplea una tecnica propia denominada LayerFit: una busqueda por capa que asigna mas bits a las partes del modelo mas sensibles a la cuantizacion (atencion, MLP, embeddings) y menos a las que la toleran mejor, dentro de un presupuesto de tamano fijo.

El modelo base es un transformer denso de 31.273.088.876 parametros con entrada de imagen y texto (pipeline image-text-to-text), lo que permite conversacion multimodal. Esta build concreta ocupa 14,1 GB en disco, de los cuales 12,9 GB corresponden a los pesos del modelo de lenguaje; el resto lo forman el vision tower y los embeddings en bf16. Segun el autor, esta pensada para Macs con 24 GB de memoria unificada.

Su relevancia es practica: permite ejecutar un modelo de 31B multimodo en un portatil Apple Silicon con 24 GB, un escenario en el que una cuantizacion uniforme de 2,5 bits degrada notablemente la calidad. El autor reporta que LayerFit a 2,5 bits conserva un 87,1 % de acuerdo top-1 con bf16 frente al 77,5 % de una cuantizacion estandar del mismo tamano, y que en la prueba held-out sube al 87,8 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto e imagen), base google/gemma-4-31B-it |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 2,5 bits mixto por capa (LayerFit), pesos MLX; vision tower y embeddings en bf16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx, mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 31B con capacidad de entrada de imagen y texto. La build que nos ocupa no reentrena el modelo: parte de google/gemma-4-31B-it y aplica una cuantizacion de precision mixta. La innovacion es LayerFit, un procedimiento de busqueda por capa que mide la sensibilidad de cada componente (atencion, MLP y expertos de cada capa, embeddings) a la reduccion de bits y distribuye el presupuesto de tamano donde mas ayuda. Tras la busqueda, las escalas se pulen mediante destilacion desde bf16 con la tecnica DWQ, manteniendo el mismo numero de bits y formato.

El resultado es una build de 2,5 bits efectivos con 12,9 GB de pesos de lenguaje, comparable en tamano a una cuantizacion estandar de 2,5 bits pero con mayor fidelidad respecto al original. El repositorio incluye el archivo `layerfit-recipe.json` con la receta exacta. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO); la model card remite a la card original de Google para esos datos.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat.
- Entrada de imagen junto con texto (image-text-to-text), con vision tower en bf16.
- Razonamiento con modo thinking, segun la card original de Google (la build mantiene las etiquetas think del modelo base).
- Generacion de codigo y resolucion de problemas matematicos (el autor evalua con GSM8K).
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada; depende del modelo base y debe verificarse en la card de google/gemma-4-31B-it.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Servidor compatible con la API de OpenAI mediante `mlx_vlm.server`.

## Casos de uso

- Asistente de codigo en local sobre Mac: con 14,1 GB en disco y 24 GB de memoria unificada, se puede ejecutar un modelo de 31B para autocompletar, explicar y generar funciones Python sin conexion a la nube, usando `mlx_vlm.generate`.
- Prototipado de aplicaciones multimodales: el modelo acepta imagenes y texto, lo que permite construir demos de descripcion de imagenes, extraccion de datos de capturas o preguntas sobre documentos escaneados directamente en un portatil Apple Silicon.
- Servidor de inferencia compatible con OpenAI: `mlx_vlm.server` expone un endpoint en el puerto 8080 que se puede integrar en herramientas que ya hablan la API de OpenAI, util para entornos de desarrollo y pruebas internas.
- Evaluacion de tecnicas de cuantizacion: investigadores que comparan esquemas de precision mixta pueden usar esta build junto con la de 3 y 4 bits del mismo autor y el `layerfit-recipe.json` para reproducir las mediciones de top-1 y KL.
- Razonamiento y matematicas en entornos con recursos limitados: el autor reporta 47/50 en GSM8K (items 20-69, thinking off) en la prueba held-out, suficiente para tareas de resolucion de problemas aritmeticos en local.
- Desarrollo sin conexion y privacidad: al ejecutarse integramente en el dispositivo, es adecuado para procesar conversaciones o imagenes con datos sensibles que no deben salir del equipo.
- Laboratorio de agentes: si el modelo base soporta tool calling, esta build permite probar flujos de agente multi-paso en hardware de consumo Apple, aunque el rendimiento en tareas de agente no esta medido en la informacion disponible.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. La metrica "Top-1 vs bf16" mide el acuerdo de token top-1 con la conversion bf16 propia del autor; "Error (KL)" es la divergencia KL sobre los tokens de respuesta. GSM8K con thinking desactivado.

| Build (test interno: respuestas de chat) | Pesos de texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 2.5-bit (esta build) | 12,9 GB | 87,1 % | 0,3219 | 20/20 |
| Estandar 2.5-bit (mismos bits en todas las capas) | 12,9 GB | 77,5 % | 0,9041 | 20/20 |
| unsloth/gemma-4-31b-it-UD-MLX-3bit | 19,5 GB | 90,6 % | 0,1851 | 20/20 |

| Held-out (chats nuevos + GSM8K 50) | Pesos de texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 2.5-bit (esta build) | 12,9 GB | 87,8 % | 0,1728 | 47/50 |
| unsloth/gemma-4-31b-it-UD-MLX-3bit | 19,5 GB | 91,5 % | 0,0801 | 47/50 |
| bf16 original (referencia) | — | 100 % | 0 | 47/50 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, etc.) para esta build; la card remite a la card original de Google para las puntuaciones publicadas del modelo base. Mediciones realizadas en un MacBook Pro M5 Max el 29 de noviembre de 2026.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 24 GB de memoria en el Mac es el requisito sugerido por el autor para esta build; el modelo ocupa 14,1 GB en disco.
- GPU recomendadas: Apple Silicon con memoria unificada; el autor probo en un MacBook Pro M5 Max. No es compatible con CUDA ni con GPUs NVIDIA (A100, H100, RTX 4090) porque el formato es MLX.
- Cabe en consumer hardware Apple: si, en Macs con 24 GB o mas de memoria unificada. La build de 4 bits del mismo autor requiere 24 GB (ajustado) o 32 GB.
- Opciones de despliegue: mlx-vlm (probado con la version 0.7.11) mediante `mlx_vlm.generate` y `mlx_vlm.server` (API compatible con OpenAI). No aplica vLLM, llama.cpp, Ollama ni TGI, que no soportan pesos MLX de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pesos de texto | Top-1 vs bf16 (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LayerFit MLX 2.5-bit (esta build) | 31,27B | no disponible | 12,9 GB | 87,8 % | Apache-2.0 | Hugging Face, 59 descargas |
| LayerFit MLX 3-bit (netprojects) | 31,27B | no disponible | 14,6 GB (repo) | no disponible | Apache-2.0 | Hugging Face |
| LayerFit MLX 4-bit (netprojects) | 31,27B | no disponible | 18,4 GB (repo) | no disponible | Apache-2.0 | Hugging Face |
| unsloth/gemma-4-31b-it-UD-MLX-3bit | 31B | no disponible | 19,5 GB | 91,5 % | no disponible en la informacion | Hugging Face |

Las builds de 3 y 4 bits del mismo autor son las alternativas mas directas: mas grandes y presumiblemente mas fieles al original, pero con mayores requisitos de memoria. La build de unsloth a 3 bits obtiene mejor fidelidad (91,5 % top-1, KL 0,0801) a costa de 19,5 GB de pesos de texto.

## Limitaciones y advertencias

- Es una cuantizacion agresiva a 2,5 bits: el acuerdo top-1 con bf16 es del 87,8 % en held-out, por lo que se pierde calidad respecto al original. Para tareas sensibles a la fidelidad exacta conviene la build de 3 o 4 bits.
- El error KL en held-out (0,1728) es mas del doble que el de la build de unsloth a 3 bits (0,0801), lo que indica mayor divergencia en la distribucion de tokens.
- Las metricas del autor proceden de su propio harness y su propia conversion bf16 de referencia, no de evaluaciones independientes; deben interpretarse con cautela.
- Solo funciona en Apple Silicon con MLX; no hay pesos GGUF ni compatibilidad con CUDA, lo que limita su uso en servidores convencionales.
- Sesgos conocidos: no documentados en la informacion proporcionada; hereda los del modelo base google/gemma-4-31B-it.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; previsible en un modelo de este tamano y mayor por la cuantizacion a 2,5 bits.
- Idiomas soportados y longitud de contexto: no disponibles en la informacion proporcionada; consultar la card original de Google.
- Licencia Apache-2.0, igual que el modelo base, lo que permite uso comercial; aun asi, conviene revisar el archivo NOTICE y los terminos del modelo base de Google.
- El autor no esta afiliado a Google; LayerFit es una marca registrada de NetProjects. La build tiene muy poca traccion (59 descargas, 0 likes) y no ha sido validada por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Build LayerFit 4 bits: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-4bit
- Build LayerFit 3 bits: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-3bit
- Build de comparacion unsloth 3 bits: https://huggingface.co/unsloth/gemma-4-31b-it-UD-MLX-3bit
- Coleccion de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Sitio del autor: https://netprojects.com
