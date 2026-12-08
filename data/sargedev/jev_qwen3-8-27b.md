# SargeDev/Jev_Qwen3.8-27B

## Resumen

Jev_Qwen3.8-27B es un modelo de lenguaje de 26.896 millones de parametros (aproximadamente 27B) publicado por SargeDev, obtenido mediante la fusion completa en bf16 de un adaptador QLoRA sobre el modelo base huihui-ai/Huihui-Qwen3.8-27B-abliterated, que a su vez deriva de la familia Qwen3.8 del equipo Qwen. El adaptador se entreno sobre SargeDev/jev-distill-corpus-v3, un corpus de 45.000 filas de juicios en lenguaje natural destiladas de un corpus mayor de 740.957 decisiones tipadas con calibracion (noul / choice / score).

El objetivo del ajuste no es ampliar capacidades generales, sino especializar el estilo de respuesta hacia juicios breves y calibrados: emitir una decision clara, adjuntar un nivel de confianza honesto y reconocer explicitamente cuando un caso es un empate genuino. Segun la model card, el ajuste mejora la calibracion de respuestas si/no y de distribuciones entre multiples opciones frente al mismo modelo base en modo zero-shot, manteniendo intactas las capacidades generales del base gracias a que la fusion LoRA es de rango 64.

El modelo se distribuye con licencia Apache-2.0, en formato safetensors y bf16, con un repositorio de 53,8 GB. Esta etiquetado como text-classification y como decision-model, y declara soporte unicamente para ingles. Es relevante ahora porque propone un enfoque poco habitual: usar un LLM grande como motor de decision calibrada en lugar de como generador de texto libre, un patron util para sistemas de enrutado, triaje y evaluacion automatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.8; tag de arquitectura qwen3_5_text) |
| Parametros totales | 26.895.998.464 (aproximadamente 26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos publicados en bf16; el adaptador se entreno en 4-bit NF4 con doble cuantizacion (QLoRA). No se publican GGUF ni otras variantes |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.8, heredado del base abliterated de huihui-ai. Sobre ese base se entreno un adaptador QLoRA con cuantizacion 4-bit NF4 de doble cuantizacion, rango 64, alpha 128, optimizador paged_adamw_8bit y perdida calculada solo sobre la completacion (completion-only loss). El entrenamiento consistio en 900 pasos (aproximadamente 26.000 filas), con scheduler coseno hasta cero y una sola epoca, ejecutado en una NVIDIA GB10 de clase DGX Spark. Posteriormente el adaptador se fusiono completamente en bf16, de modo que el modelo distribuido no requiere cargar el adaptador por separado.

Los datos provienen de SargeDev/jev-distill-corpus-v3: 45.000 filas en lenguaje natural, estratificadas por tipo y familia, disjuntas del split usado para el juez en JSON. El corpus origen contiene 740.957 decisiones tipadas calibradas (noul / choice / score) destiladas de Jev 1.13 (System One). La innovacion principal no es arquitectonica sino de calibracion: el ajuste empuja al modelo a expresar incertidumbre de forma honesta en lugar de confianza ficticia, y a reconocer empates reales. La model card indica que el modelo se entreno con el modo thinking desactivado (enable_thinking=false) y recomienda servirlo asi; con thinking activado sigue funcionando pero antepone un bloque de etiquetas think.

## Capacidades

- Generacion de texto y razonamiento general heredados del base Qwen3.8-27B, incluyendo codigo y matematicas, aunque el ajuste no los refuerza especificamente.
- Decisiones calibradas si/no con nivel de confianza explicito.
- Decisiones entre multiples opciones (choice) con distribucion de probabilidad implicita.
- Puntuacion (score) de elementos segun criterios, derivada del esquema tipado del corpus.
- Reconocimiento explicito de empates genuinos, en lugar de forzar una respuesta.
- Modo thinking opcional (etiquetas think), aunque el comportamiento ajustado se obtiene con thinking desactivado.
- Plantilla de chat estilo Qwen3.5.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el modelo es solo texto.

## Casos de uso

- Triaje de tickets de soporte: el modelo puede clasificar una incidencia como urgente o no urgente y adjuntar una confianza calibrada, lo que permite enrutar automaticamente solo los casos con confianza alta y derivar el resto a revision humana.
- Enrutado de consultas en un pipeline RAG: dada una pregunta en ingles, decidir entre varias rutas (busqueda vectorial, base de datos, API externa) con una distribucion entre opciones, aprovechando la calibracion entrenada para evitar enrutados erroneos con alta confianza.
- Evaluacion automatica de respuestas: puntuar la calidad de una respuesta generada por otro modelo con el esquema score, usando la confianza declarada para filtrar evaluaciones poco fiables.
- Moderacion y clasificacion de contenido: decidir si un texto cumple una politica concreta (si/no) y marcar los casos dudosos como empate para revision, reduciendo falsos positivos en produccion.
- Sistemas de recomendacion con desempate: comparar dos o mas opciones candidatas y emitir una eleccion con spread de confianza, util en ranking de resultados o seleccion de variantes de prompt.
- Investigacion sobre calibracion en LLM: servir como modelo de referencia para estudiar si el ajuste fino con datos destilados de decisiones tipadas mejora la calibracion frente al base zero-shot en filas held-out.
- Agente de decision en entornos controlados: integrar el modelo como componente de juicio dentro de un sistema mayor (por ejemplo, un orquestador que decide si escalar una tarea), siempre con thinking desactivado para obtener el comportamiento ajustado.
- Analisis de encuestas o formularios abiertos: convertir respuestas en lenguaje natural en decisiones tipadas (si/no, eleccion multiple, puntuacion) con confianza asociada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente afirma que, en filas held-out del corpus, las respuestas si/no y las distribuciones entre opciones quedan mediblemente mas cerca de los objetivos de referencia que el mismo base en zero-shot, sin aportar cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 54 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 64-80 GB.
- VRAM estimada en cuantizacion 8-bit: alrededor de 27-30 GB, viable en una RTX 4090 de 24 GB solo con cuantizaciones mas agresivas.
- VRAM estimada en cuantizacion 4-bit: aproximadamente 15-18 GB, cabe en GPUs consumer de 24 GB (RTX 3090, RTX 4090) y en configuraciones de 16 GB con contexto corto.
- GPU recomendadas: A100 80 GB, H100 80 GB o GB10 (DGX Spark) para bf16; A100 40 GB o L40S para 8-bit; RTX 4090/3090 para 4-bit.
- Cabe en consumer GPU: si, con cuantizacion 4-bit en tarjetas de 16-24 GB; no en bf16.
- Opciones de despliegue: transformers (ejemplo oficial de la model card), vLLM o TGI para serving en bf16, llama.cpp u Ollama si se generan cuantizaciones GGUF (no publicadas por el autor).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SargeDev/Jev_Qwen3.8-27B | 26,9B | no disponible | Decision calibrada (destilacion QLoRA) | Apache-2.0 | Hugging Face, 53 descargas |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27B (aproximado) | no disponible | Base sin censura, uso general | no disponible en esta ficha | Hugging Face (modelo base) |
| Qwen3.8-27B (equipo Qwen) | 27B (aproximado) | no disponible | LLM generalista | no disponible en esta ficha | Hugging Face (upstream) |

La comparacion con alternativas especificas de decision calibrada no esta disponible en la informacion proporcionada. Frente a sus antecesores directos, la diferencia es el ajuste sobre el corpus de decisiones tipadas y la fusion en bf16 que elimina la dependencia del adaptador.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de un base abliterated, se eliminan mecanismos de rechazo, lo que puede aumentar la probabilidad de contenido sensible o inapropiado.
- Riesgo de alucinacion: el ajuste prioriza emitir una decision con confianza, lo que puede producir respuestas seguras pero incorrectas si la pregunta queda fuera de la distribucion del corpus de entrenamiento.
- Limitacion de idioma: declarado solo para ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni evaluado.
- Longitud de contexto: no documentada, lo que dificulta planificar su uso en tareas de contexto largo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar la licencia del modelo base y del corpus de destilacion por posibles condiciones adicionales no detalladas.
- Modo thinking: para reproducir el comportamiento ajustado debe servirse con thinking desactivado; con thinking activado el modelo antepone un bloque de etiquetas think y la calibracion puede degradarse.
- Despliegue: no hay cuantizaciones GGUF ni pesos en 4/8 bits publicados por el autor, por lo que el uso en hardware consumer exige cuantizar por cuenta propia.
- Madurez: el repositorio tiene 53 descargas y 1 like, sin resultados de benchmarks publicos, por lo que su validacion en produccion requiere evaluacion propia.
- Etiqueta de pipeline: esta marcado como text-classification, pero es un modelo generativo; las integraciones que esperen un clasificador clasico pueden requerir adaptacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SargeDev/Jev_Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
