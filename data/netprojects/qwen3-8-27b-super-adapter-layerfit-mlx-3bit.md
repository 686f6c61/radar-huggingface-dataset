# netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-3bit

## Resumen

Qwen3.8-27B-super-adapter-LayerFit-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo harness-hub/Qwen3.8-27B-super-adapter, un merge de adaptadores de agentes de codigo (pi, Hermes y OpenCode) sobre Qwen3.8-27B. Lo publica netprojects (Paris Michalas) y esta disenado especificamente para Apple Silicon, con un tamano en disco de 13,1 GB que encaja en Macs de 24 GB de memoria unificada.

La innovacion principal es LayerFit, un metodo de cuantizacion de precision mixta que asigna mas bits a las capas donde el modelo sufre mas al reducir precision (bloques MLP, atencion, atencion lineal, embeddings y cabeza de salida), manteniendo el mismo presupuesto de tamano. Segun el autor, frente a una cuantizacion estandar de 3 bits mejora la coincidencia top-1 con bf16 del 84,6% al 88,7% y reduce el error KL un 38%.

Es relevante porque permite ejecutar localmente un modelo de 27B con capacidad de agente, codigo y vision en hardware de consumo de Apple, conservando la torre de vision en bf16, una ventana de contexto de 262K y la cabeza de prediccion multi-token (MTP) en 8 bits para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5 / Qwen3.8) con bloques de atencion lineal, torre de vision y cabeza MTP; cuantizacion MLX de precision mixta (LayerFit) |
| Parametros totales | 27B (segun el nombre del modelo base; no disponible el desglose verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 3 bits (LayerFit, precision mixta); torre de vision en bf16; cabeza MTP en 8 bits. Existen builds 2-bit, 2.5-bit, 4-bit, 6-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible (la evaluacion del autor incluye ingles, otros idiomas, codigo, tool calls y matematicas) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors); compatible con mlx-lm, mlx-vlm y LM Studio |

## Arquitectura y entrenamiento

El modelo base es un merge de tres adaptadores de agentes de codigo (pi, Hermes y OpenCode) sobre Qwen3.8-27B, pensado para servir a varios harnesses de agentes con un solo modelo. La arquitectura es de tipo transformer con bloques de atencion lineal (segun los tags qwen3_5 y la descripcion de LayerFit), torre de vision y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa.

Esta build concreta no se ha entrenado: es una cuantizacion post-entrenamiento de 3 bits generada con LayerFit. El metodo mide la sensibilidad de cada componente (MLP, atencion, atencion lineal, embeddings y cabeza de salida de cada capa) a la reduccion de bits y reparte el presupuesto donde mas ayuda. La receta de bits se tomo de la busqueda de LayerFit para la base Qwen3.8-27B y se reverifico sobre este modelo; la receta exacta esta en `layerfit-recipe.json`. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de 262K tokens.
- Razonamiento con modo de pensamiento (etiquetas think), verificado 2/2 en las pruebas del autor.
- Generacion y edicion de codigo orientada a agentes de programacion (adaptadores pi, Hermes y OpenCode).
- Tool calling / function calling, verificado junto con codigo 3/3 en las pruebas del autor.
- Capacidades de agente y razonamiento multi-paso mediante harnesses de agentes.
- Vision: entrada de imagen y texto (pipeline image-text-to-text), con la torre de vision en bf16.
- Matematicas: GSM8K-50 con pensamiento desactivado, 45/50 aciertos.
- Decodificacion especulativa mediante la cabeza MTP incluida en 8 bits.
- Idiomas: no disponible el listado oficial.

## Casos de uso

- Asistente de programacion local en Mac: con tool calling y adaptadores de agentes de codigo, se puede usar como copiloto en LM Studio o via mlx-lm para generar, refactorizar y revisar codigo sin salir del equipo.
- Agentes autonomos multi-paso: la ventana de 262K tokens y el soporte de tool calling permiten mantener el estado de tareas largas (leer ficheros, ejecutar comandos, iterar) en un harness como OpenCode o Hermes.
- Analisis de imagenes y documentos: la torre de vision en bf16 permite describir imagenes, extraer texto de capturas o interpretar diagramas junto a preguntas en texto.
- Razonamiento matematico asistido: el modo de pensamiento y el resultado de 45/50 en GSM8K-50 lo hacen util para resolver problemas paso a paso en local.
- Desarrollo con decodificacion especulativa: la cabeza MTP en 8 bits acelera la generacion en tareas de codigo donde la latencia importa, usando el mismo modelo como draft.
- Prototipado de pipelines de IA en Apple Silicon: al cargarse con mlx-lm y mlx-vlm estandar, sirve para validar flujos de agente y vision antes de desplegar en servidor.
- Uso offline y privado: al ejecutarse integramente en el Mac, es adecuado para procesar codigo o documentos confidenciales sin enviar datos a la nube.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion (no son benchmarks oficiales del modelo base):

| Prueba | Resultado |
|---|---|
| GSM8K-50 (pensamiento desactivado) | 45/50 |
| Tool call y codigo | 3/3 (pass) |
| Pensamiento (thinking) | 2/2 (pass) |
| Entrada de imagen | misma torre de vision que la build de 4 bits (verificada alli) |

Comparativa de cuantizacion con el mismo presupuesto de tamano (solo pesos de lenguaje, frente al merge bf16 del autor):

| Metodo | Coincidencia top-1 con bf16 | Error KL |
|---|---|---|
| 3 bits estandar | 84,6% | 0,1440 |
| LayerFit 3 bits | 88,7% | 0,0900 (38% menor) |

No se han publicado resultados de benchmarks del modelo base en la informacion disponible; el autor remite a la model card de harness-hub/Qwen3.8-27B-super-adapter.

## Requisitos de hardware

- Memoria unificada: 24 GB de Mac para esta build de 13,1 GB en disco (el autor recomienda que la descarga no supere aproximadamente el 60% de la memoria).
- Alternativas del mismo autor: 2 bits (9,1 GB, solo texto) y 2.5 bits (11,5 GB) para 16 GB; 4 bits (16,5 GB) para 32 GB; 6 y 8 bits para 48 GB o mas.
- GPU: exclusivamente Apple Silicon (MLX); no hay versiones CUDA en esta build.
- Ajuste opcional en 16 GB: `sudo sysctl iogpu.wired_limit_mb=12800` para ampliar la memoria asignada a la GPU (hasta reiniciar).
- Despliegue: mlx-vlm (imagen y texto), mlx-lm (texto) y LM Studio.
- Decodificacion especulativa: `--draft-model` apuntando al mismo modelo con `--draft-kind mtp`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-super-adapter-LayerFit-MLX-3bit | 27B | 262K | MLX 3 bits, Apple Silicon | Apache-2.0 | Esta build, 13,1 GB |
| Qwen3.8-27B-super-adapter-LayerFit-MLX-4bit | 27B | 262K | MLX 4 bits, Apple Silicon | Apache-2.0 | 16,5 GB, para Macs de 32 GB |
| harness-hub/Qwen3.8-27B-super-adapter | 27B | no disponible | Pesos sin cuantizar (merge bf16) | Apache-2.0 | Modelo base; benchmarks del publicador en su card |
| Qwen3.8-27B (original) | 27B | no disponible | no disponible | Apache-2.0 | Modelo original de Alibaba Cloud / Qwen; no afiliado a netprojects |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva de 3 bits: aunque LayerFit reduce la perdida frente a 3 bits estandar, la coincidencia top-1 con bf16 es del 88,7%, por lo que hay degradacion respecto al modelo sin cuantizar.
- Solo Apple Silicon: el formato MLX no se ejecuta en GPUs NVIDIA ni en CPU x86 sin conversion.
- En Macs de 16 GB con la build de 2.5 bits el autor recomienda cerrar aplicaciones y limitar los prompts a unos pocos miles de tokens, lo que reduce el contexto usable frente a los 262K teoricos.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo base es un merge de adaptadores de agentes y no se documentan evaluaciones de seguridad.
- Idiomas soportados: no disponibles de forma oficial.
- La evaluacion de LayerFit la realiza el propio autor sobre su merge bf16, no es una evaluacion independiente.
- Licencia Apache-2.0 permite uso comercial; se recomienda revisar LICENSE y NOTICE del repositorio.
- El autor declara no estar afiliado a Alibaba Cloud, al equipo Qwen ni a harness-hub; LayerFit es una marca registrada de NetProjects.

## Enlaces

- [netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-3bit](https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-3bit)
- [Modelo base: harness-hub/Qwen3.8-27B-super-adapter](https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter)
- [Build 2-bit](https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-2bit)
- [Build 2.5-bit](https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-2.5bit)
- [Build 4-bit](https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-4bit)
- [Build 6-bit](https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-6bit)
- [Build 8-bit](https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-8bit)
- [Coleccion LayerFit MLX builds](https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5)
- [Perfil del autor: netprojects](https://huggingface.co/netprojects)
- [NetProjects](https://netprojects.com)
