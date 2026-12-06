# netprojects/DaisyRose-27B-LayerFit-MLX-2.5bit

## Resumen

DaisyRose-27B-LayerFit-MLX-2.5bit es una cuantizacion de 2,5 bits en formato MLX del modelo RadixArk/DaisyRose-27B, un ajuste de RL agentico sobre Qwen3.8-27B. La publica netprojects (Paris Michalas) con el objetivo de hacer viable un modelo de 27.781 millones de parametros en Macs de 16 GB de memoria unificada, con un peso en disco de 11,5 GB. No es un modelo nuevo: es un artefacto de compresion que preserva la torre de vision en bf16 y anade una cabeza de prediccion multi-token (MTP) a 4 bits para acelerar la decodificacion.

La innovacion central es LayerFit, una busqueda de precision mixta por capa: en lugar de asignar los mismos bits a todas las capas, mide la degradacion de cada bloque (MLP, atencion, atencion lineal, embeddings y cabeza de salida) y reparte el presupuesto de bits donde mas ayuda. Segun la model card, con el mismo tamano que una cuantizacion estandar de 2,5 bits, la concordancia top-1 con bf16 sube del 76,0 % al 83,4 % y el error KL cae un 52 % (de 0,3896 a 0,1879).

Es relevante ahora porque permite ejecutar un modelo multimodal de 27B con capacidades agenticas y de razonamiento en hardware Apple Silicon de gama consumer, usando herramientas estandar del ecosistema (mlx-lm, mlx-vlm, LM Studio) sin necesidad de formatos propietarios. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.8-27B, con torre de vision y cabeza MTP; pesos cuantizados con receta LayerFit por capa |
| Parametros totales | 27.781.427.952 (27,78B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2,5 bits con precision mixta por capa (LayerFit); torre de vision en bf16; cabeza MTP en 4 bits; existen builds 3-bit, 4-bit, 6-bit y 8-bit del mismo modelo |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (mlx, mlx-vlm, mlx-lm, LM Studio) |

## Arquitectura y entrenamiento

El modelo base es RadixArk/DaisyRose-27B, descrito en la model card como un ajuste de RL agentico de Qwen3.8-27B. La arquitectura hereda de Qwen3.8, que combina bloques de atencion y atencion lineal, e incluye una cabeza de prediccion multi-token (MTP) para decodificacion especulativa. Esta build conserva la torre de vision en bf16 (la misma que la build de 4 bits, verificada alli) y mantiene la cabeza MTP a 4 bits para acelerar la generacion.

El entrenamiento propiamente dicho corresponde al modelo base; esta publicacion no reentrena pesos. Lo que anade es el proceso LayerFit: una busqueda por capa que mide la sensibilidad de cada bloque a la cuantizacion y asigna bits de forma no uniforme dentro de un presupuesto fijo de tamano. La receta exacta esta en `layerfit-recipe.json` dentro del repositorio, y segun el autor se calculo sobre la base Qwen3.8-27B y se revalido sobre DaisyRose-27B. El resultado son 11,5 GB de pesos que caben en Macs de 16 GB.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking (la model card verifica 2/2 pruebas de thinking).
- Generacion de codigo (3/3 en la prueba de coding del autor).
- Tool calling / function calling (prueba de tool call superada).
- Entrada de imagen (image-text-to-text): descripcion de imagenes y consultas visuales mediante mlx-vlm.
- Ajuste agentico heredado del modelo base (RL orientado a agentes).
- Decodificacion especulativa mediante la cabeza MTP incluida.
- Capacidades multilingues: no disponible el detalle de idiomas.

## Casos de uso

- Asistente local en Mac de 16 GB: el modelo cabe en 11,5 GB y permite conversaciones multi-turno con contexto moderado sin conexion, usando LM Studio o mlx-lm como backend.
- Analisis de imagenes en local: con mlx-vlm se pueden enviar fotos o capturas y pedir descripciones, extraccion de texto o preguntas sobre el contenido, manteniendo la torre de vision en bf16 para no degradar la calidad visual.
- Automatizacion de tareas con tool calling: el modelo supera la prueba de tool call del autor, por lo que puede integrarse en flujos que invocan funciones externas (APIs, scripts, consultas a bases de datos) desde un portatil Apple Silicon.
- Generacion de codigo en el editor: con mlx-lm como servidor local y un cliente compatible con OpenAI, sirve para autocompletado y generacion de funciones en entornos sin GPU dedicada.
- Razonamiento asistido con modo thinking: util para depuracion de problemas, explicacion de errores o resolucion de problemas matematicos paso a paso en local, aceptando mayor latencia a cambio de calidad.
- Prototipado de agentes multi-paso: al ser un tune agentico de Qwen3.8 con MTP para decodificacion rapida, sirve para experimentar con bucles de planificacion y ejecucion en un equipo de desarrollo antes de desplegar en infraestructura mayor.
- Evaluacion de cuantizaciones: el repositorio incluye receta y metricas (concordancia top-1, KL) que permiten comparar el impacto de la compresion frente al build bf16 en tareas concretas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no son benchmarks estandar del modelo base, sino pruebas propias de esta build):

| Prueba | Resultado |
|---|---|
| GSM8K-50, thinking off | 45/50 |
| Coding | 3/3 |
| Tool call | pass |
| Thinking | 2/2 |
| Concordancia top-1 con bf16 (LayerFit 2,5-bit) | 83,4 % |
| Concordancia top-1 con bf16 (2,5-bit estandar) | 76,0 % |
| Error KL (LayerFit 2,5-bit) | 0,1879 |
| Error KL (2,5-bit estandar) | 0,3896 (52 % mas alto) |

Para los resultados de benchmarks del modelo base, el autor remite a la model card de RadixArk/DaisyRose-27B. No se han publicado en la informacion disponible resultados de MMLU, HumanEval u otros benchmarks estandar para esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria unificada: 11,5 GB de pesos; el autor recomienda que la descarga no supere aproximadamente el 60 % de la memoria del equipo, por lo que el objetivo declarado son Macs de 16 GB.
- Para 16 GB: build 2,5-bit (esta). El autor sugiere cerrar aplicaciones, mantener prompts de pocos miles de tokens y elevar el limite de memoria de la GPU con `sudo sysctl iogpu.wired_limit_mb=12800`.
- Para 24 GB: build 3-bit (13,1 GB).
- Para 32 GB: build 4-bit (16,5 GB).
- Para 48 GB o mas: builds 6-bit y 8-bit (LayerFit aporta poco por encima de 6 bits segun el autor).
- GPU: exclusivamente Apple Silicon (mlx). No hay soporte indicado para CUDA, A100, H100 ni RTX.
- Despliegue: mlx-vlm (multimodal), mlx-lm (texto), LM Studio. Formatos GGUF/vLLM/TGI no estan soportados por esta build.
- Latencia y throughput: no disponibles; la cabeza MTP a 4 bits esta pensada para acelerar la decodificacion mediante decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| DaisyRose-27B-LayerFit-MLX-2.5bit | 27,78B | no disponible | MLX safetensors | Apache-2.0 | Apple Silicon 16 GB |
| DaisyRose-27B-LayerFit-MLX-3bit | 27,78B | no disponible | MLX safetensors | Apache-2.0 | Apple Silicon 24 GB |
| DaisyRose-27B-LayerFit-MLX-4bit | 27,78B | no disponible | MLX safetensors | Apache-2.0 | Apple Silicon 32 GB |
| RadixArk/DaisyRose-27B (bf16) | 27,78B | no disponible | safetensors | Apache-2.0 | GPU con memoria abundante |

La comparacion relevante es interna a la familia de builds del mismo modelo: a menor numero de bits, menor huella pero mayor degradacion. Frente a alternativas de otros fabricantes en el mismo rango de tamano no hay datos de rendimiento en la informacion disponible.

## Limitaciones y advertencias

- Cuantizacion agresiva: 2,5 bits implica perdida de calidad medible; la concordancia top-1 con bf16 es del 83,4 %, es decir, aproximadamente una de cada seis predicciones difiere del modelo original.
- El autor califica esta build como "stretch" para 16 GB: requiere cerrar aplicaciones y limitar la longitud del prompt; no es adecuada para contextos largos en ese hardware.
- El modo thinking y las tareas de razonamiento prolongado generan muchos tokens y pueden agotar la memoria en equipos de 16 GB.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion puede amplificarlo en tareas de conocimiento factual.
- Idiomas soportados no documentados en esta build; el harness de evaluacion menciona pasajes en ingles, otros idiomas, codigo, tool calls y matematicas, pero sin detalle por idioma.
- Longitud de contexto no disponible; no se debe asumir la del modelo base sin verificacion.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar LICENSE y NOTICE; LayerFit es marca registrada de NetProjects y el autor declara no estar afiliado al publicador de RadixArk/DaisyRose-27B.
- Dependencia exclusiva del ecosistema MLX: no hay pesos GGUF ni soporte CUDA, lo que limita el despliegue a Apple Silicon.
- Solo 91 descargas y 0 likes en el momento de la consulta: comunidad pequena, poca validacion externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/DaisyRose-27B-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Build 3-bit: https://huggingface.co/netprojects/DaisyRose-27B-LayerFit-MLX-3bit
- Build 4-bit: https://huggingface.co/netprojects/DaisyRose-27B-LayerFit-MLX-4bit
- Build 6-bit: https://huggingface.co/netprojects/DaisyRose-27B-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/DaisyRose-27B-MLX-8bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
