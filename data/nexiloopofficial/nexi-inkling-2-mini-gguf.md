# nexiloopofficial/nexi-inkling-2-mini-GGUF

## Resumen

Nexi-inkling-2-mini-GGUF es un espejo de conveniencia publicado por el usuario nexiloopofficial en Hugging Face de una cuantizacion extrema UD-IQ2_XXS del modelo Inkling-2-Mini, un mixture-of-experts en bucle (looped-MoE) de 26.400 millones de parametros desarrollado por Thinking Machines. El repositorio no contiene un modelo entrenado por NEXI, sino el checkpoint de referencia empleado en sus experimentos medidos de mejora. La cuantizacion, realizada por un cuantizador de la comunidad, comprime los pesos a aproximadamente 2 bits para reducir el tamano del repositorio a 8,5 GB.

El modelo esta orientado a tareas de razonamiento y agenticas, con soporte declarado para inferencia en CPU mediante llama.cpp. Es relevante ahora porque permite ejecutar un MoE de 26,4B en hardware muy limitado, aunque el propio autor advierte de una perdida de calidad medible frente a la cuantizacion Q4_K_M (16,6 GB). La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts en bucle (looped-MoE), Inkling-2-Mini |
| Parametros totales | 26.070.390.272 (~26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ2_XXS (~2 bits, experimental); existe build Q4_K_M de 16,6 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts con arquitectura en bucle (looped-MoE) de 26,4B parametros, desarrollado por Thinking Machines. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion destacable de esta publicacion es la cuantizacion UD-IQ2_XXS, una compresion de aproximadamente 2 bits con matriz de importancia (imatrix) que prioriza la calidad dentro de un presupuesto de bits extremadamente bajo.

El repositorio incluye, como material complementario, un dataset de mejora (nexiloopofficial/inkling-2-mini-improvement-kit) con trazas de razonamiento validadas, pares de diseno y filas de tool calling para post-entrenamiento, con resultados medidos documentados en el repositorio NEXI de GitHub.

## Capacidades

- Generacion de texto conversacional (tag "conversational").
- Razonamiento y tareas agenticas, segun la model card.
- Tool calling / function calling, respaldado por las filas de tool calling del kit de mejora.
- Inferencia en CPU mediante llama.cpp (tag "cpu-inference").
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidades multilingues: no disponible.
- Vision, audio o modo thinking explicito: no disponible.

## Casos de uso

- Razonamiento offline en equipos sin GPU: el modelo puede ejecutarse en CPU con llama.cpp gracias a la cuantizacion de ~2 bits y al formato GGUF, siendo adecuado para entornos con memoria muy restringida.
- Prototipado de agentes en local: el soporte de tool calling permite construir flujos multi-paso en una maquina de desarrollo sin acelerador dedicado.
- Evaluacion de cuantizaciones extremas: sirve como checkpoint de referencia para comparar la perdida de calidad de IQ2_XXS frente a Q4_K_M en tareas de razonamiento.
- Post-entrenamiento y ajuste fino: el dataset de mejora asociado permite afinar el modelo con trazas de razonamiento y pares de tool calling.
- Despliegue en contenedores con limite de memoria: los 8,5 GB del repositorio facilitan empaquetar el modelo en imagenes o entornos con cuotas estrictas.
- Experimentacion academica con MoE en bucle: permite estudiar el comportamiento de una arquitectura looped-MoE a bajo coste de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que se midieron ambos builds (IQ2_XXS y Q4_K_M) y que los numeros estan en docs/INKLING-2-MINI-PLAN.md del repositorio NEXI, pero no se incluyen cifras en la informacion proporcionada. Se menciona una velocidad de inferencia en CPU del orden de ~1 tok/s en Q4, sin datos concretos para IQ2_XXS.

## Requisitos de hardware

- VRAM/RAM estimada: ~8,5 GB para el build IQ2_XXS; ~16,6 GB para el build Q4_K_M.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; el enfoque declarado es inferencia en CPU.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), endpoints compatibles.
- Latencia y throughput: ~1 tok/s en CPU para el build Q4; no disponible para IQ2_XXS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| nexi-inkling-2-mini-GGUF (IQ2_XXS) | ~26,4B (MoE) | no disponible | Apache-2.0 | GGUF | Cuantizacion ~2 bits, 8,5 GB |
| Inkling-2-Mini Q4_K_M | ~26,4B (MoE) | no disponible | Apache-2.0 | GGUF | 16,6 GB, recomendado por el autor |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Perdida de calidad medible frente a Q4_K_M: el autor recomienda usar IQ2_XXS solo cuando el build Q4 (16,6 GB) no quepa.
- Cuantizacion experimental: ~2 bits puede degradar el razonamiento y la fidelidad de las respuestas.
- No es un modelo entrenado por NEXI: es un espejo de conveniencia; los creditos corresponden a Thinking Machines (base) y al cuantizador de la comunidad.
- Idiomas soportados no documentados: riesgo de comportamiento deficiente fuera del idioma de entrenamiento.
- Longitud de contexto no disponible: no se puede planificar el uso en conversaciones largas sin verificar el modelo base.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base de Thinking Machines.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/nexiloopofficial/nexi-inkling-2-mini-GGUF
- Dataset de mejora: https://huggingface.co/datasets/nexiloopofficial/inkling-2-mini-improvement-kit
- Documentacion NEXI (plan y mediciones): https://github.com/PupppyLoverr/NEXI-Models-Drivers/blob/main/docs/INKLING-2-MINI-PLAN.md
