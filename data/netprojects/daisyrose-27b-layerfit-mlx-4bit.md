# netprojects/DaisyRose-27B-LayerFit-MLX-4bit

## Resumen

DaisyRose-27B-LayerFit-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo RadixArk/DaisyRose-27B, un ajuste por RL agentico del Qwen3.8-27B publicado por RadixArk. La build la firma NetProjects (Paris Michalas) y esta pensada especificamente para Apple Silicon: ocupa 16,5 GB en disco y esta dirigida a Macs con 32 GB de memoria unificada. El modelo conserva la torre de vision en bf16 y el pipeline image-text-to-text del original, por lo que acepta entradas de imagen y texto.

La innovacion principal de esta build es LayerFit, una busqueda de precision mixta por capa que asigna mas bits a las partes del modelo que mas sufren con cuantizacion baja (MLP, atencion, bloques de atencion lineal, embeddings y cabeza de salida) manteniendo el mismo presupuesto de tamano. Segun la model card, esto mejora la concordancia top-1 con bf16 del 93,0% al 94,0% y reduce el error KL un 34% frente a una cuantizacion estandar de 4 bits del mismo tamano.

Es relevante para desarrolladores que quieren ejecutar un modelo de ~28.000 millones de parametros con vision y tool calling en un Mac de gama alta sin GPU dedicada, usando herramientas estandar del ecosistema MLX (mlx-lm, mlx-vlm, LM Studio). El modelo base es un tune agentico con soporte de modo thinking, llamadas a herramientas y prediccion multi-token (MTP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.8-27B (con torre de vision y cabeza MTP); pesos en MLX |
| Parametros totales | 28.206.101.232 (~28,2 mil millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con precision mixta por capa (LayerFit); torre de vision en bf16; cabeza MTP en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx; compatible con mlx-lm, mlx-vlm y LM Studio) |

## Arquitectura y entrenamiento

El modelo base, RadixArk/DaisyRose-27B, es un ajuste por aprendizaje por refuerzo (RL) orientado a uso agentico del Qwen3.8-27B, que a su vez es un transformer denso de la familia Qwen3 con soporte de atencion lineal en algunos bloques, torre de vision y una cabeza de prediccion multi-token (MTP) para decodificacion especulativa. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni la metodologia exacta de RLHF/DPO del modelo original.

Esta build concreta no reentrena el modelo: aplica una receta de cuantizacion LayerFit encontrada para la base Qwen3.8-27B y revalidada sobre DaisyRose-27B. La receta asigna bits por capa midiendo la degradacion de cada bloque (MLP, atencion, atencion lineal, embeddings y cabeza de salida) y distribuyendo el presupuesto de tamano donde mas ayuda. La receta exacta esta en `layerfit-recipe.json` del repositorio. Se conserva la cabeza MTP a 8 bits para acelerar la decodificacion mediante decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo thinking disponible (etiquetas think).
- Entrada de imagen y texto (pipeline image-text-to-text); la torre de vision se mantiene en bf16.
- Llamadas a herramientas (tool calling / function calling); la model card reporta "tool call: pass" en su prueba.
- Razonamiento multi-paso y uso agentico, heredado del ajuste RL del modelo base.
- Generacion de codigo y matematicas (la build reporta Coding 3/3 y GSM8K-50 con thinking desactivado en 44/50).
- Decodificacion especulativa mediante la cabeza MTP incluida a 8 bits.
- Capacidades multilingues: no disponible (la model card menciona pruebas con pasajes en ingles, otros idiomas, codigo, tool calls y matematicas, pero no enumera idiomas).

## Casos de uso

- Asistente local en Mac: ejecutar un modelo de ~28B con vision y razonamiento en un Mac de 32 GB mediante mlx-vlm o LM Studio, sin GPU dedicada ni conexion a la nube.
- Descripcion y analisis de imagenes: usar el pipeline image-text-to-text para generar descripciones, extraer texto o responder preguntas sobre capturas y fotografias.
- Agentes con herramientas en local: integrar el tool calling en flujos que consulten APIs o ejecuten funciones, aprovechando el ajuste agentico del modelo base.
- Generacion de codigo en el editor: usar el modelo con mlx-lm para autocompletado y generacion de funciones, con decodificacion MTP para reducir latencia.
- Razonamiento matematico asistido: activar el modo thinking para problemas de varios pasos y desactivarlo para respuestas rapidas, segun la tarea.
- Prototipado y evaluacion sin infraestructura: probar prompts, recetas de cuantizacion y flujos agenticos en un portatil antes de desplegar en servidores.
- Procesamiento por lotes de documentos con imagenes: extraer y resumir informacion de PDFs escaneados o capturas usando la entrada multimodal.

## Benchmarks y rendimiento

Datos publicados en la model card de esta build (no son benchmarks completos del modelo base):

| Prueba | Resultado |
|---|---|
| GSM8K-50, thinking off | 44/50 |
| Coding | 3/3 |
| Tool call | pass |
| Thinking | 2/2 |
| Image input | pass |
| Concordancia top-1 con bf16 (solo pesos de lenguaje) | 94,0% (LayerFit 4-bit) frente a 93,0% (4-bit estandar) |
| Error KL frente a bf16 | 0,0236 (LayerFit) frente a 0,0358 (4-bit estandar), 34% menor |

Para los resultados de benchmarks del publicador original, la model card remite a la ficha de RadixArk/DaisyRose-27B, que no se incluye en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 16,5 GB en disco; pensado para Macs con 32 GB de memoria unificada, dejando margen para macOS y prompts largos.
- Builds alternativas del mismo modelo: 2,5 bits (11,5 GB) para 16 GB en modo ajustado, 3 bits (13,1 GB) para 24 GB, y builds de 6 y 8 bits para 48 GB o mas.
- GPU: no aplica a GPU dedicadas; esta disenado para Apple Silicon (memoria unificada). No se indica compatibilidad con A100, H100 ni RTX.
- Cabe en consumer GPU: no es el objetivo; el formato MLX esta orientado a Mac. En Mac de 16 GB solo la build de 2,5 bits en modo ajustado.
- Despliegue: mlx-vlm (multimodal), mlx-lm (texto) y LM Studio; tambien formato MLX estandar cargable por herramientas compatibles.
- Ajuste de memoria en Mac: la model card sugiere `sudo sysctl iogpu.wired_limit_mb=12800` para builds ajustadas (vigente hasta reiniciar).
- Latencia y throughput: no disponible; la model card solo indica que la cabeza MTP a 8 bits acelera la decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia |
|---|---|---|---|---|
| DaisyRose-27B-LayerFit-MLX-4bit (esta build) | ~28,2B | no disponible | MLX, Apple Silicon, 16,5 GB | Apache-2.0 |
| DaisyRose-27B-LayerFit-MLX-3bit | ~28,2B | no disponible | MLX, Apple Silicon, 13,1 GB | Apache-2.0 |
| DaisyRose-27B-MLX-6bit / 8bit | ~28,2B | no disponible | MLX, Apple Silicon | Apache-2.0 |
| RadixArk/DaisyRose-27B (original) | ~28B | no disponible | safetensors, bf16 | Apache-2.0 |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce degradacion respecto a bf16: la concordancia top-1 medida es del 94,0%, no del 100%.
- Las pruebas de la build son de muestra pequena (GSM8K-50, Coding 3/3, Thinking 2/2), por lo que no constituyen una evaluacion robusta.
- Sesgos conocidos: no disponible; no se documentan en la model card.
- Riesgo de alucinacion: inherente al modelo base; no se cuantifica en la informacion disponible.
- Longitud de contexto e idiomas soportados: no disponibles; conviene verificar en la ficha del modelo base antes de usarlo en produccion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse LICENSE y NOTICE del repositorio.
- Solo para Apple Silicon: el formato MLX no es portable a CUDA ni a CPU convencional sin conversion.
- En Macs de 32 GB hay que vigilar el uso de memoria con prompts largos; la build de 4 bits deja poco margen si se abren otras aplicaciones.
- LayerFit es una marca registrada de NetProjects; esta build no esta afiliada al publicador del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/DaisyRose-27B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Build de 2,5 bits: https://huggingface.co/netprojects/DaisyRose-27B-LayerFit-MLX-2.5bit
- Build de 3 bits: https://huggingface.co/netprojects/DaisyRose-27B-LayerFit-MLX-3bit
- Build de 6 bits: https://huggingface.co/netprojects/DaisyRose-27B-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/DaisyRose-27B-MLX-8bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
