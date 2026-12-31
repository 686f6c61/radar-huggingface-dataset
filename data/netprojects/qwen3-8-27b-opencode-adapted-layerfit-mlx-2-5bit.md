# netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-2.5bit

## Resumen

Qwen3.8-27B-opencode-adapted-LayerFit-MLX-2.5bit es una cuantizacion de 2,5 bits en formato MLX del modelo harness-hub/Qwen3.8-27B-opencode-adapted, una adaptacion de Qwen3.8-27B orientada a tareas de agente y programacion con OpenCode. Lo publica el usuario netprojects (NetProjects, Paris Michalas) y esta pensado para ejecutarse en Apple Silicon, concretamente en Macs de 16 GB de memoria unificada. La cuantizacion emplea LayerFit, una busqueda por capas que asigna mas bits a las partes del modelo mas sensibles a la cuantizacion y menos a las mas tolerantes, manteniendo el mismo presupuesto de tamano que una cuantizacion uniforme.

El repositorio ocupa 11,5 GB en disco, conserva la torre de vision en bf16 y mantiene una ventana de contexto de 262K tokens. Incluye tambien la cabeza de prediccion multi-token (MTP) del modelo original cuantizada a 4 bits, utilizable para decodificacion especulativa con mlx-vlm. Es un build de tipo "stretch" para 16 GB: el autor advierte que conviene cerrar aplicaciones y limitar los prompts a unos pocos miles de tokens.

La relevancia practica es que permite ejecutar un modelo de 27B con capacidades de vision y agente en hardware consumer de Apple sin salir del ecosistema MLX (mlx-lm, mlx-vlm, LM Studio), a costa de una perdida de fidelidad respecto al bf16 que el autor cuantifica en un 83,3% de acuerdo top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloques de atencion lineal (familia Qwen3.5, tag `qwen3_5`); incluye torre de vision y cabeza MTP |
| Parametros totales | 27B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 2,5 bits mixta por capas (LayerFit); torre de vision en bf16; cabeza MTP en 4 bits |
| Idiomas soportados | no disponible (la evaluacion del autor incluye ingles, otros idiomas, codigo, tool calls y matematicas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base es harness-hub/Qwen3.8-27B-opencode-adapted, una adaptacion de Qwen3.8-27B para el flujo de trabajo de OpenCode. Los tags indican arquitectura de la familia Qwen3.5 con bloques de atencion lineal, torre de vision (pipeline `image-text-to-text`) y una cabeza de prediccion multi-token (MTP). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion destacable de este build es LayerFit: en lugar de aplicar la misma precision a todas las capas, mide la sensibilidad de cada bloque (MLP, atencion, atencion lineal, embeddings y cabeza de salida) y reparte el presupuesto de bits donde mas reduce el error. El autor reporta, con el mismo tamano y el mismo test, un acuerdo top-1 con bf16 del 83,3% frente al 76,2% de una cuantizacion uniforme de 2,5 bits, y una KL de 0,1865 frente a 0,3827 (un 51% menor). La receta exacta de bits por capa esta en `layerfit-recipe.json` del repositorio.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (sin lista oficial de idiomas).
- Razonamiento con modo thinking (el autor reporta 2/2 en pruebas de thinking).
- Generacion y edicion de codigo, con soporte de tool calling (3/3 en pruebas de tool call y coding).
- Matematicas: 45/50 en GSM8K-50 con thinking desactivado.
- Entrada de imagen: pipeline image-text-to-text con torre de vision en bf16.
- Flujos de agente y razonamiento multi-paso, orientado a OpenCode.
- Prediccion multi-token (MTP) para decodificacion especulativa mediante `--draft-kind mtp` en mlx-vlm.

## Casos de uso

- Asistente de programacion en local en un Mac de 16 GB: el modelo puede generar y revisar codigo con tool calling dentro de OpenCode o LM Studio, aprovechando la cuantizacion de 11,5 GB para no agotar la memoria unificada.
- Automatizacion de agentes de codigo en pipelines: la cabeza MTP permite decodificacion especulativa y reduce la latencia en tareas de generacion larga de codigo.
- Analisis de capturas y diagramas tecnicos: la torre de vision en bf16 permite pasar imagenes (por ejemplo, errores de compilacion o diagramas de arquitectura) junto con el prompt.
- Resolucion de problemas matematicos de nivel escolar: 45/50 en GSM8K-50 sin modo thinking, adecuado para calculos y comprobaciones rapidas.
- Procesamiento de documentos largos: la ventana de 262K tokens permite resumir o consultar repositorios y documentos extensos, aunque en 16 GB el autor recomienda limitar los prompts a unos pocos miles de tokens.
- Prototipado de asistentes conversacionales multilingues en escritorio: el modelo base admite conversacion multi-turno y varios idiomas, aunque no hay lista oficial de idiomas soportados.
- Evaluacion e investigacion de cuantizacion: el repositorio incluye la receta LayerFit y metricas de fidelidad, util para comparar tecnicas de cuantizacion mixta.

## Benchmarks y rendimiento

Datos publicados por el autor del build (no hay resultados oficiales del modelo base en la informacion disponible):

| Prueba | Resultado |
|---|---|
| GSM8K-50 (thinking off) | 45/50 |
| Tool call y coding | 3/3 (pass) |
| Thinking | 2/2 (pass) |
| Entrada de imagen | misma torre de vision que el build de 4 bits (verificado alli) |
| Acuerdo top-1 con bf16 (2,5 bits uniforme) | 76,2% |
| Acuerdo top-1 con bf16 (LayerFit 2,5 bits) | 83,3% |
| KL frente a bf16 (2,5 bits uniforme) | 0,3827 |
| KL frente a bf16 (LayerFit 2,5 bits) | 0,1865 (51% menor) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 11,5 GB en disco; el autor indica que el build es para Macs de 16 GB y que la descarga no deberia superar aproximadamente el 60% de la memoria.
- GPU recomendadas: Apple Silicon con 16 GB o mas de memoria unificada. No esta pensado para GPU NVIDIA ni CUDA.
- Cabe en GPU consumer: si, en Macs de 16 GB (build "stretch"); existen builds alternativos de 2 bits (9,1 GB, solo texto) para 16 GB, 3 bits (13,1 GB) para 24 GB, 4 bits (16,5 GB) para 32 GB y 6/8 bits para 48 GB o mas.
- Opciones de despliegue: mlx-lm, mlx-vlm y LM Studio (formato MLX estandar).
- Ajuste recomendado en 16 GB: cerrar aplicaciones, prompts de pocos miles de tokens y `sudo sysctl iogpu.wired_limit_mb=12800` (hasta el reinicio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Este build (LayerFit MLX 2.5bit) | 27B | 262K | 2,5 bits, 11,5 GB | Apache-2.0 | Vision en bf16, MTP 4 bits, para 16 GB Mac |
| netprojects LayerFit MLX 2bit | 27B | 262K | 2 bits, 9,1 GB | Apache-2.0 | Solo texto, para 16 GB |
| netprojects LayerFit MLX 4bit | 27B | 262K | 4 bits, 16,5 GB | Apache-2.0 | Para 32 GB |
| netprojects MLX 6bit / 8bit | 27B | 262K | 6/8 bits | Apache-2.0 | Para 48 GB o mas; LayerFit aporta poco a partir de 6 bits |
| harness-hub/Qwen3.8-27B-opencode-adapted | 27B | 262K | bf16 (sin cuantizar) | Apache-2.0 | Modelo base; resultados propios en su model card |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bits degrada la fidelidad: el acuerdo top-1 con bf16 es del 83,3%, por lo que puede fallar en tareas sensibles a precision.
- Build "stretch" para 16 GB: requiere cerrar aplicaciones y limitar los prompts; con prompts largos o contexto de 262K puede agotar la memoria.
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a llama.cpp sin reconversion.
- No hay lista oficial de idiomas soportados ni datos de sesgos; el autor solo indica que la evaluacion incluye varios idiomas.
- Riesgo de alucinacion inherente a modelos de 27B cuantizados; no hay datos de evaluacion de alucinacion.
- La licencia Apache-2.0 permite uso comercial, pero el autor aclara que no esta afiliado a Alibaba Cloud, al equipo Qwen ni a harness-hub; LayerFit es marca registrada de NetProjects.
- Los datos de parametros totales (27B) provienen del nombre del modelo y no han sido verificados.
- No se han publicado resultados de benchmarks estandar ni de latencia/throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Build 2 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-2bit
- Build 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-3bit
- Build 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit
- Build 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Build 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
