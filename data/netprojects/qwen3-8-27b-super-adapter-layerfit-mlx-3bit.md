# netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-3bit

## Resumen

Qwen3.8-27B-super-adapter-LayerFit-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo harness-hub/Qwen3.8-27B-super-adapter, un merge de los adaptadores de agente de codigo pi, Hermes y OpenCode sobre la base Qwen3.8-27B. Lo publica netprojects (Paris Michalas) para ejecucion local en Apple Silicon, con un peso en disco de 13,1 GB que lo hace viable en Macs de 24 GB de memoria unificada.

La innovacion principal es LayerFit, una busqueda por capas que asigna presupuesto de bits de forma no uniforme: mide la degradacion de cada bloque (MLP, atencion, atencion lineal, embeddings y cabeza de salida) a baja precision y concentra los bits donde mas impacto tienen. Segun la model card, esto mejora la concordancia top-1 con bf16 del 84,6% al 88,7% y reduce el error KL de 0,1440 a 0,0900 (un 38% menos) frente a una cuantizacion estandar de 3 bits del mismo tamano.

El modelo conserva la torre de vision en bf16, mantiene un contexto declarado de 262K tokens e incluye la cabeza de prediccion multi-token (MTP) del modelo original cuantizada a 8 bits, lo que permite decodificacion especulativa. La licencia es Apache-2.0 y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal hibrida (tag qwen3_5), con torre de vision y cabeza MTP; cuantizacion MLX por capas (LayerFit) |
| Parametros totales | 28.206.101.232 (28,2 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (262K, segun model card) |
| Tipos de cuantizacion | 3 bits mixto por capas (LayerFit); torre de vision en bf16; cabeza MTP en 8 bits. Existen builds del mismo autor en 2, 2.5, 4, 6 y 8 bits |
| Idiomas soportados | no disponible (la model card menciona evaluacion con pasajes en ingles y otros idiomas, sin listado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (repo de 13,2 GB) |

## Arquitectura y entrenamiento

El modelo base es un merge de tres adaptadores de agente de codigo (pi, Hermes y OpenCode) sobre Qwen3.8-27B, orientado a servir a varios harnesses de agente con un unico conjunto de pesos. La arquitectura subyacente, segun los tags, corresponde a la familia qwen3_5, con bloques de atencion convencional y de atencion lineal, torre de vision para entrada de imagen y una cabeza de prediccion multi-token (MTP) que actua como modelo borrador para decodificacion especulativa.

Sobre esa base, netprojects aplica LayerFit: una busqueda por capas que evalua la sensibilidad de cada modulo (MLP, atencion, atencion lineal, embeddings y cabeza de salida) a baja precision y distribuye un presupuesto fijo de bits de forma desigual. La receta de bits se calculo sobre la base Qwen3.8-27B y se revalido sobre este modelo; el detalle esta en `layerfit-recipe.json` dentro del repositorio. El resultado mantiene el mismo tamano que una cuantizacion estandar de 3 bits pero con menor desviacion respecto a bf16. No se detallan en la informacion disponible los volumenes de tokens de entrenamiento del modelo base ni las etapas de RLHF o DPO aplicadas.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo thinking (la model card reporta 2/2 en pruebas de thinking).
- Generacion de codigo y tareas de agente de codigo, al incorporar los adaptadores pi, Hermes y OpenCode.
- Tool calling y function calling (la model card reporta 3/3 en pruebas de tool call y coding).
- Razonamiento matematico basico: 45/50 en GSM8K-50 con thinking desactivado.
- Entrada de imagen: pipeline image-text-to-text con torre de vision conservada en bf16.
- Decodificacion especulativa mediante la cabeza MTP incluida a 8 bits.
- Soporte multilingue parcial (la evaluacion de LayerFit incluye pasajes en varios idiomas, sin listado oficial).
- Contexto largo de hasta 262K tokens para documentos extensos o sesiones de agente prolongadas.

## Casos de uso

- Agente de codigo en local sobre Mac: el modelo integra los adaptadores de pi, Hermes y OpenCode, por lo que puede conectarse a distintos harnesses de agente sin cambiar de pesos, ejecutandose en un Mac de 24 GB.
- Asistente de programacion en IDE: con tool calling verificado y contexto de 262K, puede mantener el estado de un repositorio mediano dentro de la ventana y proponer ediciones con llamadas a herramientas.
- Analisis de documentos con imagenes: al conservar la torre de vision, admite capturas, diagramas y PDFs rasterizados junto con texto, util para revision de disenos o extraccion de datos de figuras.
- Automatizacion de tareas multi-paso: la cabeza MTP acelera la decodificacion en flujos de agente con muchas llamadas cortas, reduciendo la latencia percibida en bucles de razonamiento.
- Prototipado sin conexion: al ser un paquete MLX autonomo con licencia Apache-2.0, sirve para entornos aislados o con requisitos de privacidad donde no se puede usar un servicio en la nube.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye la receta LayerFit y comparativas frente a cuantizacion estandar, lo que lo hace util como referencia para estudiar el impacto de la precision mixta por capas.
- Chat multilingue de proposito general: el contexto largo y el modo thinking permiten conversaciones multi-turno con historial extenso en un equipo de sobremesa.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| GSM8K-50 (thinking off) | 45/50 |
| Tool call y coding (3 pruebas) | 3/3 correctas |
| Thinking (2 pruebas) | 2/2 correctas |
| Concordancia top-1 con bf16 (LayerFit 3-bit) | 88,7% |
| Concordancia top-1 con bf16 (3-bit estandar) | 84,6% |
| Error KL (LayerFit 3-bit) | 0,0900 |
| Error KL (3-bit estandar) | 0,1440 (38% superior) |

Los datos de concordancia y KL provienen del harness propio del autor (solo pesos de lenguaje, comparados contra su merge en bf16 de harness-hub/Qwen3.8-27B-super-adapter, con pasajes en ingles, otros idiomas, codigo, tool calls y matematicas). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 13,1 GB de pesos; el autor recomienda un Mac de 24 GB para dejar margen a macOS y a prompts largos.
- GPU compatibles: exclusivamente Apple Silicon (MLX). No esta pensado para CUDA.
- Cabe en GPU de consumo: si, en Macs con 24 GB o mas de memoria unificada. Para 16 GB existe el build de 2 bits (9,1 GB, solo texto) y el de 2,5 bits (11,5 GB).
- Opciones de despliegue: mlx-lm (texto), mlx-vlm (texto e imagen) y LM Studio; el formato es MLX estandar.
- Ajuste adicional: el autor sugiere `sudo sysctl iogpu.wired_limit_mb=12800` para ampliar el limite de memoria de GPU en configuraciones justas (se pierde al reiniciar).
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa con MTP deberia reducirlos frente a generacion autoregresiva pura, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-super-adapter LayerFit MLX 3-bit (este) | 28,2B | 262K | 3 bits mixto, 13,1 GB | Apache-2.0 | Hugging Face, MLX |
| Qwen3.8-27B-super-adapter LayerFit MLX 4-bit (mismo autor) | 28,2B | 262K | 4 bits, 16,5 GB | Apache-2.0 | Hugging Face, MLX |
| Qwen3.8-27B-super-adapter LayerFit MLX 2-bit (mismo autor) | 28,2B | 262K | 2 bits, 9,1 GB, solo texto | Apache-2.0 | Hugging Face, MLX |
| harness-hub/Qwen3.8-27B-super-adapter (base) | 28,2B | no disponible | bf16 (sin cuantizar) | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce degradacion respecto a bf16: la concordancia top-1 medida es del 88,7%, no del 100%.
- Los benchmarks reportados son pruebas reducidas (GSM8K-50, 3 pruebas de tool call, 2 de thinking) y del harness propio del autor; no equivalen a evaluaciones estandarizadas.
- El modelo esta limitado a Apple Silicon y al ecosistema MLX; no hay pesos GGUF ni soporte CUDA en este repositorio.
- El listado oficial de idiomas no esta disponible; el rendimiento fuera del ingles no esta cuantificado.
- Al ser un merge de adaptadores de agente, puede heredar sesgos y comportamientos de los datasets de instruccion de pi, Hermes y OpenCode, no documentados en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje, sin mitigaciones declaradas en la model card.
- La licencia Apache-2.0 permite uso comercial, pero el autor declara no estar afiliado a Alibaba Cloud, al equipo Qwen ni a harness-hub; conviene revisar LICENSE y NOTICE del repositorio.
- LayerFit es una marca registrada de NetProjects; la receta de cuantizacion concreta esta en `layerfit-recipe.json` y su reutilizacion puede requerir atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Build de 2 bits: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-2bit
- Build de 2,5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-2.5bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-4bit
- Build de 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-8bit
- Coleccion de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
