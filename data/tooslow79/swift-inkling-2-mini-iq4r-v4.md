# TooSlow79/swift-inkling-2-mini-iq4r-v4

## Resumen

Swift Inkling 2 Mini IQ4R-V4 es una conversión comunitaria del modelo Swift Inkling 2 Mini, un ajuste fino realizado por UkisAI sobre Inkling 2 Mini de Thinking Machines, orientado a reducir el número de tokens de razonamiento generados. Esta versión concreta, publicada por TooSlow79, empaqueta el modelo en un único contenedor `.rad` de 14,43 GiB para el motor de inferencia radiance, diseñado específicamente para GPUs AMD con arquitectura RDNA4 y ROCm. El contenedor integra además el drafter especulativo DFlash2 de incoai y la torre de visión en bf16, lo que habilita entradas de imagen en las peticiones de chat.

La relevancia de esta ficha reside en su carácter de artefacto de despliegue: no introduce pesos nuevos, sino una receta de cuantización IQR-V4 (expertos en formato trellis de cuatro bits ajustados por GPTQ contra Hessians del propio modelo) con atención, cabezas y embeddings en int8, más un decodificador especulativo verificado por el modelo objetivo. El resultado es un modelo MoE de 128 expertos enrutados por capa (24 capas) servible con hasta 200.000 tokens de contexto, caché KV en int8 y decodificación especulativa adaptativa.

Al tratarse de una conversión de la comunidad, no está afiliada ni respaldada por UkisAI, Thinking Machines, incoai ni el proyecto radiance. La licencia es Apache 2.0, heredada del modelo base, y se aplica la política de uso aceptable de Thinking Machines. El repositorio tiene 15,5 GB y, en el momento de la consulta, cero descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, 24 capas, 128 expertos enrutados por capa; incluye torre de visión y drafter especulativo DFlash2 |
| Parametros totales | no disponible (el contenedor pesa 14,43 GiB en cuantización de 4 bits para expertos) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 200.000 tokens (`max-model-len: 200000` en la configuración de servicio) |
| Tipos de cuantizacion | Expertos en IQR-V4 (trellis de 4 bits, GPTQ con Hessians); atención, cabezas y embeddings en int8 con atención rotada; torre de visión en bf16; caché KV en int8 (también validado en bf16) |
| Idiomas soportados | no disponible (el corpus de calibración incluye textos en inglés, alemán, francés, ruso, japonés y chino, pero no se declara una lista oficial de idiomas) |
| Licencia | Apache 2.0, con política de uso aceptable de Thinking Machines aplicable |
| Formato de pesos | Contenedor `.rad` (radiance), 14,43 GiB; SHA-256 `12ad51b549f3e2f170ce454e3aeef06ed03bb265b46f2ac7322e3b0f92718f97` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 24 capas y 128 expertos enrutados por capa, según se deduce de la descripción de la receta de cuantización. Sobre esta base, UkisAI produjo Swift Inkling 2 Mini como un ajuste fino de Inkling 2 Mini de Thinking Machines orientado a un modo de razonamiento eficiente (menos tokens de pensamiento), pensado para un esfuerzo de razonamiento `max`. incoai aportó el drafter DFlash2, un modelo de decodificación especulativa entrenado sobre el Inkling 2 Mini original (no sobre Swift), cuyos borradores son verificados en cada paso por el modelo objetivo.

Esta conversión no entrena pesos nuevos: aplica la receta IQ4R-V4 de StillDeadcode, que cuantiza los expertos de las 24 capas en formato trellis de cuatro bits mediante GPTQ contra Hessians registrados a partir de los propios pesos de Swift Inkling 2 Mini. La calibración empleó 390 documentos y 578.984 tokens de datasets públicos: fineweb-edu y fineweb-2 (alemán, francés, ruso, japonés, chino), Wikipedia (inglés, alemán), código Python de codeparrot, trazas de razonamiento (OpenCodeReasoning, OpenR1-Math, OpenThoughts), llamadas a funciones de Hermes y UltraChat, renderizados con la plantilla de chat del propio modelo. Nueve de las 3.072 proyecciones down de expertos vieron pocas filas y usan el Hessian agrupado de su capa, tal como contempla la receta. La innovación técnica destacable es la combinación de cuantización trellis con decodificación especulativa adaptativa y caché KV en int8, todo orquestado por radiance.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente (menos tokens de razonamiento que el modelo base), orientado a esfuerzo `max`.
- Razonamiento multi-paso y sesiones agénticas largas, con ventana de hasta 200.000 tokens.
- Llamadas a herramientas (tool calling / function calling): la model card confirma que las completaciones de chat con tool calls funcionan, incluido el campo `reasoning_content`.
- Entrada de imágenes en peticiones de chat mediante la torre de visión en bf16 (`image_url`), con pipeline `image-text-to-text`.
- Decodificación especulativa con el drafter DFlash2 y ventana adaptativa (7 tokens especulativos configurados por defecto).
- Capacidades multilingües inferidas del corpus de calibración (inglés, alemán, francés, ruso, japonés, chino), aunque sin lista oficial declarada.
- Servicio compatible con chat completions que incluyen partes de imagen y contenido de razonamiento.

## Casos de uso

- Asistente de razonamiento con control de coste: el ajuste de UkisAI reduce los tokens de pensamiento, por lo que resulta adecuado para pipelines donde el razonamiento extendido encarece la factura; se serviría con `reasoning_content` y esfuerzo `max`.
- Agentes multi-paso con contexto largo: con 200.000 tokens de ventana y caché KV en int8, puede mantener sesiones agénticas prolongadas con historial extenso y llamadas a herramientas encadenadas.
- Automatización con tool calling: la verificación de cada borrador especulativo por el modelo objetivo y el soporte de function calling permiten integrarlo en flujos que consultan APIs o bases de datos.
- Análisis de documentos con imagen: la torre de visión en bf16 permite adjuntar capturas o figuras en peticiones de chat, útil para tareas de extracción o descripción combinadas con razonamiento textual.
- Despliegue en infraestructura AMD: es una de las pocas opciones empaquetadas para RDNA4 con ROCm; encaja en entornos con Radeon AI PRO R9700 donde no se dispone de GPUs NVIDIA.
- Evaluación de cuantización en producción: sirve como referencia para medir el impacto de IQR-V4 frente a bf16, ya que la model card publica métricas KL y acuerdo top-1 sobre un corpus retenido.
- Prototipado de decodificación especulativa: al integrar DFlash2 con ventana adaptativa, permite experimentar con throughput especulativo verificado sin montar el stack desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí publica métricas de fidelidad de cuantización (KL frente a los pesos de Swift Inkling 2 Mini en bf16, con caché KV int8) sobre 114 documentos retenidos y 118.633 posiciones:

| Categoría de posiciones | n | KL media | Mediana | p99 | Acuerdo top-1 |
|---|---|---|---|---|---|
| Texto plano (web, Wikipedia, código) | 62.275 | 0,0059 | 0,0021 | 0,055 | 96,95 % |
| Texto que escribe el modelo (pensamiento, respuestas, tool calls) | 36.258 | 0,0026 | 0,0005 | 0,027 | 98,34 % |
| Turnos de usuario, sistema y herramienta (leídos, nunca generados) | 20.100 | 0,2135 | 0,0115 | 4,02 | 88,10 % |
| Todo el corpus | 118.633 | 0,0400 | 0,0016 | 0,83 | 95,88 % |

Con caché KV en bf16, el mismo corpus obtiene 0,0388 global, 0,0056 en texto plano y 0,0025 en texto generado por el modelo. Estas cifras no son directamente comparables con las de otras tarjetas de contenedores Inkling, por usar corpus y referencia distintos. En velocidad, con 2× Radeon AI PRO R9700 (gfx1201, una tarjeta limitada a 210 W), `tp: 2`, caché KV int8, greedy y un solo flujo, un ensayo de ~1.200 tokens alcanza 153-177 tok/s incluyendo prefill, frente a 159-182 del contenedor base de StillDeadcode en la misma prueba.

## Requisitos de hardware

- VRAM estimada: el contenedor ocupa 14,43 GiB; con caché KV int8 y contexto de hasta 200.000 tokens, el consumo crece con la longitud de contexto. La configuración de referencia usa `tp: 2` sobre dos GPUs.
- GPU recomendadas: 2× Radeon AI PRO R9700 (gfx1201, RDNA4) con ROCm, que es el entorno probado. No se documentan otras GPU en la información disponible.
- GPU de consumo: no se confirma compatibilidad con GPUs consumer; el motor radiance está orientado a RDNA4 y ROCm, y no se mencionan soporte para NVIDIA ni para iGPUs.
- Opciones de despliegue: exclusivamente el motor radiance (versión 2.3.0 o superior por receta; probado solo con 2.4.1), mediante archivo `radiance.yaml` y el comando `radiance --config`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 153-177 tok/s en un ensayo de ~1.200 tokens con 2× R9700, `tp: 2`, int8 KV, greedy y un flujo; con 7 tokens especulativos y ventana adaptativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift Inkling 2 Mini IQ4R-V4 (esta ficha) | MoE, 24 capas, 128 expertos/capa (totales no disponibles) | 200.000 | 153-177 tok/s en 2× R9700; KL 0,0400 global | Apache 2.0 | Contenedor `.rad`, solo radiance |
| StillDeadcode/inkling-2-mini-iq4r-v4 | Mismo modelo base, receta IQ4R-V4 | no disponible | 159-182 tok/s en la misma prueba | Apache 2.0 | Contenedor `.rad` |
| incoai/Inkling-2-Mini-DFlash2 | Inkling 2 Mini con drafter DFlash2 | no disponible | no disponible | Apache 2.0 | Pesos del drafter |
| UkisAI/Swift-Inkling-2-Mini | Ajuste fino con menos tokens de pensamiento | no disponible | no disponible | Apache 2.0 | Pesos del modelo ajustado |

La comparativa se limita a los artefactos citados en la model card; no se dispone de datos de benchmarks frente a modelos de la competencia de otros proveedores.

## Limitaciones y advertencias

- Es una conversión comunitaria: no está afiliada ni respaldada por UkisAI, Thinking Machines, incoai ni el proyecto radiance, y no debe presentarse como oficial.
- Solo se ha probado con radiance 2.4.1; la receta exige 2.3.0 o superior y no se documenta compatibilidad con otros motores.
- El drafter DFlash2 se entrenó sobre el Inkling 2 Mini original, no sobre Swift; cada borrador se verifica contra el modelo objetivo, pero la tasa de aceptación puede diferir.
- La calidad de cuantización se midió solo hasta 1.500 tokens por documento; no se evaluaron contextos largos, sesiones agénticas prolongadas ni calidad de visión (solo pruebas de humo de chat, tool call e imagen).
- La KL media global (0,0400) está dominada por turnos que el modelo lee pero no genera; el autor no ha establecido la causa, y recomienda juzgar por las filas de texto plano y texto generado.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de sesgo ni de robustez en esta conversión.
- La política de uso aceptable de Thinking Machines se aplica al modelo base, además de la licencia Apache 2.0.
- La lista de idiomas soportados no está declarada oficialmente; el multilingüismo solo se infiere del corpus de calibración.
- El repositorio no registra descargas ni validación externa en el momento de la consulta, lo que limita la evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TooSlow79/swift-inkling-2-mini-iq4r-v4
- Modelo base ajustado: https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Modelo base original y drafter: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Receta de cuantización original: https://huggingface.co/StillDeadcode/inkling-2-mini-iq4r-v4
- Motor de inferencia radiance: https://codeberg.org/StillDeadcode/radiance
- Política de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
- Revisiones de origen: `ukisai/Swift-Inkling-2-Mini` b4c962b25540c023f77ff688919ffd2e454fb62a; `incoai/Inkling-2-Mini-DFlash2` 4f9088ea66c21f2b99ed657d1941c306b03e84d2
