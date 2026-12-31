# netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-2.5bit

## Resumen

Qwen3.8-27B-super-adapter-LayerFit-MLX-2.5bit es una cuantizacion de 2,5 bits en formato MLX del modelo harness-hub/Qwen3.8-27B-super-adapter, un merge de adaptadores de agentes de codigo (pi, Hermes y OpenCode) sobre la base Qwen3.8-27B. Lo publica netprojects (Paris Michalas) y esta pensado para ejecutarse en Apple Silicon, concretamente en Macs de 16 GB de memoria unificada. El repositorio ocupa 11,5 GB en disco.

La innovacion principal es LayerFit, una busqueda por capas que reparte el presupuesto de bits de forma desigual entre bloques MLP, atencion, atencion lineal, embeddings y cabeza de salida, en lugar de aplicar la misma precision a todas las capas. Segun el autor, con el mismo tamano que una cuantizacion 2,5 bits estandar, LayerFit alcanza un 83,2 % de coincidencia top-1 con bf16 frente al 76,0 % de la estandar, y reduce el error KL de 0,3839 a 0,1847 (un 52 % menos).

El modelo conserva la torre de vision en bf16, mantiene un contexto de 262K tokens e incluye la cabeza de prediccion multi-token (MTP) del modelo base cuantizada a 4 bits. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (tag qwen3_5) con atencion lineal y prediccion multi-token (MTP); pipeline image-text-to-text |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado; el nombre indica 27B en el modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 2,5 bits mixta (LayerFit, precision por capa); torre de vision en bf16; cabeza MTP en 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors); compatible con mlx-lm, mlx-vlm y LM Studio |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del merge harness-hub/Qwen3.8-27B-super-adapter, que combina adaptadores de agentes de codigo (pi, Hermes y OpenCode) sobre Qwen3.8-27B. La arquitectura subyacente es de tipo Qwen3.5, con bloques de atencion lineal ademas de atencion estandar, y dispone de una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa usando el propio modelo como draft. La torre de vision se mantiene en bf16 para no degradar la entrada de imagen.

El proceso de cuantizacion LayerFit mide la sensibilidad de cada componente del modelo (MLP, atencion y atencion lineal de cada capa, embeddings y cabeza de salida) a baja precision y asigna mas bits donde mas ayuda dentro del mismo presupuesto de tamano. La receta de bits se calculo sobre la base Qwen3.8-27B y se volvio a comprobar sobre este merge; el archivo `layerfit-recipe.json` contiene la receta exacta. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Razonamiento con modo thinking (etiquetas think), verificado en 2 de 2 pruebas segun el autor.
- Generacion de codigo y tareas de programacion, con pruebas de codigo y tool call 3/3 superadas.
- Soporte de tool calling / function calling orientado a agentes.
- Multiples harness de agentes en un solo modelo (pi, Hermes, OpenCode).
- Entrada de imagen (image-text-to-text) mediante la torre de vision en bf16.
- Matematicas basicas: 45/50 en GSM8K-50 con thinking desactivado.
- Decodificacion especulativa mediante la cabeza MTP incluida a 4 bits.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de codigo local en un Mac de 16 GB: el modelo puede ejecutarse con mlx-lm o LM Studio y actuar como agente sobre repositorios, usando tool calling para leer y editar archivos sin salir del equipo.
- Asistente de programacion en el editor: con 262K tokens de contexto puede cargar archivos grandes o varios modulos a la vez y responder con codigo coherente con el proyecto.
- Analisis de capturas y diagramas: la torre de vision en bf16 permite pasar imagenes (capturas de errores, diagramas de arquitectura) junto con texto para obtener explicaciones o parches.
- Automatizacion de tareas de terminal: los adaptadores de harness permiten usar el modelo como backend de agentes tipo OpenCode o Hermes para ejecutar flujos multi-paso con llamadas a herramientas.
- Prototipado offline sin conexion: al caber en un portatil Apple Silicon, sirve para desarrollo en entornos sin acceso a la nube o con requisitos de privacidad.
- Generacion acelerada con MTP: en tareas de codigo o texto largo, la decodificacion especulativa con la cabeza MTP reduce la latencia percibida en Macs con GPU integrada.
- Resolucion de problemas matematicos y razonamiento paso a paso: el modo thinking y el rendimiento en GSM8K lo hacen util para asistencia educativa o comprobaciones rapidas.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Coincidencia top-1 con bf16 (2,5 bits estandar) | 76,0 % |
| Coincidencia top-1 con bf16 (LayerFit 2,5 bits) | 83,2 % |
| Error KL (2,5 bits estandar) | 0,3839 |
| Error KL (LayerFit 2,5 bits) | 0,1847 (52 % menor) |
| GSM8K-50, thinking off | 45/50 |
| Tool call y coding | 3/3 pass |
| Thinking | 2/2 pass |
| Entrada de imagen | Torre de vision identica a la build de 4 bits (verificada alli) |

Los datos de coincidencia y error KL proceden del harness propio del autor sobre pesos de lenguaje, comparados con su merge bf16 de harness-hub/Qwen3.8-27B-super-adapter, con pasajes en ingles, otros idiomas, codigo, tool calls y matematicas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 11,5 GB de descarga; el autor recomienda que la descarga sea como maximo el 60 % de la memoria del equipo, por lo que esta build apunta a Macs de 16 GB en modo "stretch".
- GPU recomendadas: Apple Silicon con 16 GB o mas de memoria unificada. Para 16 GB se sugiere cerrar otras aplicaciones, limitar prompts a unos miles de tokens y ampliar el limite de memoria GPU con `sudo sysctl iogpu.wired_limit_mb=12800` (hasta reiniciar).
- Alternativas por memoria: 2-bit (9,1 GB, solo texto) para 16 GB; 3-bit (13,1 GB) para 24 GB; 4-bit (16,5 GB) para 32 GB; 6-bit y 8-bit para 48 GB o mas.
- No esta pensado para GPU NVIDIA; el formato es MLX, no GGUF ni safetensors estandar de PyTorch.
- Despliegue: mlx-lm (texto), mlx-vlm (texto e imagen), LM Studio; decodificacion especulativa con `--draft-kind mtp`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (LayerFit MLX 2.5-bit) | 27B en el base (no verificado) | 262K | 2,5 bits mixta, vision bf16, MTP 4 bits | Apache-2.0 | Hugging Face, 11,5 GB |
| netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-2bit | 27B en el base | 262K | 2 bits, solo texto | Apache-2.0 | Hugging Face, 9,1 GB |
| netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-4bit | 27B en el base | 262K | 4 bits | Apache-2.0 | Hugging Face, 16,5 GB |
| harness-hub/Qwen3.8-27B-super-adapter | 27B en el base | No disponible | bf16 (base) | Apache-2.0 | Hugging Face |

La comparativa se limita a las builds del mismo autor y al modelo base, ya que no hay datos de modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bits implica perdida de calidad frente a bf16: un 16,8 % de no coincidencia top-1 en las pruebas del autor.
- En Macs de 16 GB es una build "stretch": requiere cerrar aplicaciones, prompts cortos y ajustar el limite de memoria GPU; con prompts largos o contexto de 262K puede no caber.
- El recuento de parametros del repositorio no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir de el.
- No hay informacion sobre sesgos, idiomas soportados ni datos de entrenamiento del modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en tareas de codigo y tool calling conviene validar las salidas.
- La licencia Apache-2.0 permite uso comercial, pero el autor declara no estar afiliado a Alibaba Cloud, al equipo Qwen ni a harness-hub; LayerFit es marca registrada de NetProjects.
- La torre de vision no se verifico en esta build concreta: el autor remite a la build de 4 bits para esa comprobacion.
- El modelo solo es utilizable en el ecosistema MLX/Apple Silicon; no hay pesos GGUF ni soporte para CUDA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Build 2-bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-2bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-3bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-4bit
- Build 6-bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-8bit
- Coleccion de builds LayerFit: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
