# sarissio/d1-2B-RAD

## Resumen

d1-2B-RAD es una conversion cuantizada a 8 bits del modelo LiquidAI/d1-2B, publicada por el usuario sarissio para su uso en el motor Radiance y en la plataforma Sarissio. Se trata de un modelo de decision —no de chat— disenado para responder preguntas de tipo si/no, eleccion entre opciones y puntuacion, expuesto a traves del endpoint `/v1/systemone`. El modelo original procede de Liquid AI, la misma compania responsable de la familia LFM, y se distribuye bajo la LFM Open License v1.0.

La relevancia de esta publicacion radica en que ofrece una version optimizada en almacenamiento (2.1 GB en formato `.rad`) de un modelo de 2B parametros y 128k tokens de contexto, orientada a entornos de servidor donde se quiere evitar el coste computacional de un modelo generativo conversacional. No obstante, el propio autor indica que el modelo no ha sido probado todavia, y la model card no incluye datos de benchmarks ni de evaluacion. Ademas, esta version elimina las modalidades de imagen y video del modelo original, soportando solo texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de LiquidAI/d1-2B (no se detalla en la model card; probablemente transformer o hibrida de la familia LFM) |
| Parametros totales | 2B (segun el identificador y el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 128k |
| Tipos de cuantizacion | 8-bit en formato `.rad` |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (other) |
| Formato de pesos | `.rad` (motor Radiance) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura en la model card proporcionada. Dado que el modelo base es LiquidAI/d1-2B, es razonable asumir que emplea la arquitectura de la familia LFM de Liquid AI, aunque no se confirma explicitamente. El proceso de conversion documentado consiste en transformar los pesos originales a formato `.rad` y cuantizarlos a 8 bits, descartando las cabezas o adaptadores de imagen y video del modelo original.

Tampoco hay datos sobre el corpus de entrenamiento, numero de tokens, tecnicas de alineacion (RLHF, DPO) o innovaciones especificas. El autor declara explicitamente que no ha probado el modelo ("we have not tested it yet"), por lo que no existe informacion fiable sobre la fidelidad de las respuestas tras la cuantizacion.

## Capacidades

- Modelo de decision en modo `/v1/systemone`: responde preguntas binarias (si/no), de eleccion entre opciones y de puntuacion.
- Procesamiento de texto unicamente; no incluye capacidades de imagen ni video en esta build.
- Contexto de hasta 128k tokens, adecuado para clasificar o decidir sobre documentos largos.
- No esta pensado como modelo conversacional generativo.
- No se menciona soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues especificas.
- No se documenta modo de razonamiento (etiquetas think) ni otras capacidades especiales.

## Casos de uso

- Clasificacion documental binaria: dado un contrato o informe de hasta 128k tokens, el modelo puede responder si cumple una politica o contiene una clausula determinada, usando el endpoint `/v1/systemone`.
- Enrutamiento de solicitudes: ante una peticion entrante, el modelo elige entre varias categorias o departamentos, lo que permite construir un router de bajo coste comparado con un modelo generativo.
- Puntuacion de relevancia en buscadores: asignar una puntuacion a pares consulta/documento para reordenar resultados en pipelines de recuperacion.
- Moderacion de contenido: dada una publicacion, decidir si cumple o no las normas de la comunidad mediante preguntas de si/no.
- Control de calidad en produccion: decidir si una salida generada por otro modelo cumple criterios predefinidos antes de publicarla, actuando como juez binario.
- Filtrado en procesos ETL: clasificar registros o mensajes en lote con reglas de decision, aprovechando el bajo coste de inferencia de 8 bits.
- Toma de decisiones en agentes: servir como subcomponente que responde "continuar o parar" en bucles automatizados, sin necesidad de generar texto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 2-3 GB para los pesos en 8 bits, mas la memoria del contexto (que crece con la ventana de 128k tokens).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para contexto corto; para aprovechar 128k de contexto se recomienda una GPU de 24 GB o superior (RTX 4090, A5000, L40S, A100, H100).
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas (RTX 3060, RTX 4060, RTX 4070) para contextos moderados.
- Opciones de despliegue: el autor indica el motor Radiance y la plataforma Sarissio (`sarissio pull d1-2b`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sarissio/d1-2B-RAD | 2B | 128k | `.rad` (8-bit) | LFM Open License v1.0 | Hugging Face |
| LiquidAI/d1-2B | 2B | 128k | pesos originales (no detallado) | LFM Open License v1.0 | Hugging Face |
| Modelos de decision de la familia LFM (p. ej. LFM2-350M, LFM2-1.2B con modo decision) | 0,35B-1,2B | variable | safetensors/GGUF | LFM Open License v1.0 | Hugging Face |

La comparativa con otros modelos de decision de terceros no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara que el modelo no ha sido probado, por lo que su calidad tras la cuantizacion a 8 bits es incierta.
- No es un modelo de chat: usarlo con APIs conversacionales puede producir resultados inesperados; debe invocarse en `/v1/systemone`.
- Perdida de capacidades multimodales: esta build no procesa imagen ni video.
- Riesgo de alucinacion y de sesgos inheridos del modelo base: no se ha documentado ningun analisis.
- Idiomas soportados no disponibles; no se garantiza un rendimiento adecuado fuera del ingles o de los idiomas del modelo original.
- Restriccion de licencia: la LFM Open License v1.0 no autoriza uso comercial a organizaciones con ingresos anuales de 10 millones de dolares o mas.
- Esta build no esta fabricada ni respaldada por Liquid AI; el soporte y mantenimiento dependen del autor de la conversion.
- Dependencia de un motor concreto (Radiance/Sarissio), lo que limita la portabilidad a stacks estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sarissio/d1-2B-RAD
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Licencia: https://huggingface.co/LiquidAI/d1-2B/blob/main/LICENSE
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Plataforma Sarissio: https://sarissio.com
