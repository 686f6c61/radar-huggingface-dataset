# PekhPekhPekh/qwen2-vl-7b-instruct_halluvl_dpo

## Resumen

qwen2-vl-7b-instruct_halluvl_dpo es un ajuste fino del modelo multimodal Qwen2-VL-7B-Instruct de Alibaba, publicado por el usuario PekhPekhPekh. El objetivo concreto del ajuste es reducir las alucinaciones inducidas por el prompt en modelos de vision-lenguaje (LVLM), es decir, los casos en los que el texto de la pregunta condiciona al modelo a describir objetos o atributos que no aparecen en la imagen. El trabajo se enmarca en el articulo de NeurIPS 2026 "When Prompts Override Vision: Prompt-Induced Hallucinations in LVLMs", cuyos autores firman la model card.

Tecnicamente se trata de un ajuste por DPO (Direct Preference Optimization) con beta 0.1 aplicado mediante LoRA sobre el modelo de lenguaje, con rango 128, alpha 256, batch de 64, learning rate 2e-6 y una epoca sobre 20.000 pares de preferencia generados por el propio Qwen2-VL-7B-Instruct. Los pesos LoRA se han fusionado en el modelo completo, por lo que el checkpoint resultante es un modelo denso de 8.291.375.616 parametros (8,29 mil millones) con licencia Apache 2.0.

Es relevante para quien necesite un LVLM de tamano medio con menor tasa de alucinacion inducida por el prompt, manteniendo la interfaz estandar de transformers y Qwen2-VL. El modelo es muy reciente (creado el 1 de diciembre de 2026) y tiene una adopcion practicamente nula en Hugging Face (3 descargas, 0 likes), por lo que debe tratarse como un checkpoint de investigacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Qwen2-VL (vision encoder ViT + modelo de lenguaje Qwen2 denso, con mecanismo de atencion M-RoPE para posiciones 2D/3D) |
| Parametros totales | 8.291.375.616 (8,29 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2-VL-7B-Instruct soporta contexto largo, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al ser compatible con transformers y safetensors, admite las cuantizaciones habituales de la libreria (por ejemplo 8 bits o 4 bits via bitsandbytes), aunque no se documentan en la model card |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2-VL-7B-Instruct, un transformer multimodal que combina un codificador visual con un modelo de lenguaje denso Qwen2 de aproximadamente 7 mil millones de parametros. Sobre esa base se aplico un ajuste fino por DPO con beta 0.1, usando LoRA sobre el modelo de lenguaje con rango 128 y alpha 256, batch size 64, learning rate 2e-6 y una sola epoca. El dataset de preferencia consta de 20.000 pares generados por el propio Qwen2-VL-7B-Instruct, orientados a penalizar respuestas que confirman atributos sugeridos por el prompt pero ausentes en la imagen. Los pesos LoRA se fusionaron en el modelo final, de modo que el checkpoint es un modelo completo y no un adaptador.

La innovacion tecnica no esta en la arquitectura (que se mantiene identica al modelo base) sino en el procedimiento de alineacion: el articulo de referencia estudia las alucinaciones provocadas por el enunciado de la pregunta y propone el conjunto HalluVL-DPO como senal de preferencia para corregirlas. No se documentan en la informacion disponible detalles sobre el volumen total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas adicionales de RLHF o SFT mas alla del DPO descrito.

## Capacidades

- Generacion de texto e imagen-a-texto: responde preguntas sobre imagenes, describe escenas y extrae informacion visual.
- Razonamiento visual: al heredar Qwen2-VL-7B-Instruct, conserva capacidad de razonamiento sobre contenido visual y textual combinado.
- Reduccion de alucinacion inducida por el prompt: el ajuste DPO esta especificamente disenado para no confirmar objetos o atributos sugeridos por la pregunta cuando no estan en la imagen.
- Conversacion multi-turno: pipeline image-text-to-text con plantilla de chat compatible con el procesador de Qwen2-VL.
- Soporte de video: la funcion process_vision_info del ecosistema Qwen2-VL gestiona imagenes y videos, por lo que el modelo puede procesar entradas de video.
- Tool calling / function calling: no documentado en la model card; no se confirma su soporte tras el ajuste.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para este checkpoint.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking o vision extendida: no disponible.

## Casos de uso

- Moderacion y verificacion de contenido visual: el modelo puede comprobar si una imagen contiene realmente el objeto o atributo que afirma un texto asociado, gracias a su resistencia a confirmar sugerencias del prompt.
- Descripcion de imagenes para accesibilidad: generar alt-text fiable en el que no se inventen elementos ausentes, un escenario donde la alucinacion inducida por preguntas del usuario es especialmente danina.
- Analisis de documentos e imagenes tecnicas: responder preguntas sobre diagramas o capturas evitando confirmar componentes que el usuario sugiere pero que no aparecen.
- Asistencia en diagnostico visual preliminar (con supervision humana): reduccion de falsos positivos cuando el operador formula preguntas dirigidas del tipo "veo una fractura, confirmas?", donde el sesgo de confirmacion es critico.
- Control de calidad en e-commerce: verificar que las fotos de producto muestran los atributos declarados en la ficha, sin que el texto de la ficha contamine la percepcion visual.
- Investigacion en alineacion de LVLM: servir como checkpoint de referencia o linea base para estudiar tecnicas de DPO contra alucinaciones, dado que el articulo y el procedimiento son publicos.
- Pipelines de inspeccion industrial asistida: validar presencia o ausencia de defectos en imagenes cuando el operario plantea hipotesis que podrian sesgar al modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas especificas de alucinacion (como POPE, HallusionBench o MMHal-Bench) para este checkpoint, por lo que no es posible cuantificar la mejora frente al modelo base con los datos proporcionados.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 16,6 GB solo para los pesos (coincide con el tamano del repo), mas overhead de activaciones y cache KV; en la practica se recomiendan 24 GB o mas para inferencia comoda.
- VRAM estimada en cuantizacion 8 bits: en torno a 8-9 GB de pesos, mas overhead; cabe en GPUs de 16 GB con margen ajustado.
- VRAM estimada en cuantizacion 4 bits: en torno a 4-5 GB de pesos; viable en GPUs consumer de 8-12 GB, aunque no se documenta soporte oficial de cuantizacion para este checkpoint.
- GPU recomendadas: A100 40/80 GB, H100 para despliegue de alta concurrencia; RTX 4090 (24 GB) para inferencia en bf16 de una sola peticion; RTX 3090/4080 (16-24 GB) en cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090 sin cuantizar y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: transformers (soporte nativo documentado), text-generation-inference (tag endpoints_compatible), y en principio vLLM o llama.cpp si incorporan soporte para la arquitectura Qwen2-VL, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2-vl-7b-instruct_halluvl_dpo | 8,29 mil millones | no disponible | LVLM con DPO anti-alucinacion inducida por prompt | Apache 2.0 | Hugging Face, 3 descargas |
| Qwen/Qwen2-VL-7B-Instruct (base) | ~8,29 mil millones | contexto largo (no confirmado aqui) | LVLM generalista | Apache 2.0 | Ampliamente disponible |
| Otros LVLM de ~7B (por ejemplo familia LLaVA o InternVL) | ~7-8 mil millones | variable | LVLM generalistas | variable (a menudo no comercial) | Ampliamente disponibles |

La comparacion cuantitativa de rendimiento no es posible porque no se publican benchmarks de este checkpoint. Frente al modelo base, la diferencia esperada es una menor tasa de alucinacion inducida por el prompt a costa de un posible cambio en el comportamiento conversacional general, no cuantificado en la informacion disponible.

## Limitaciones y advertencias

- Adopcion practicamente nula: 3 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion independiente.
- Sin benchmarks publicados: no se puede verificar la magnitud real de la reduccion de alucinaciones ni posibles regresiones en otras tareas.
- Riesgo de alucinacion residual: el ajuste DPO reduce un tipo concreto de alucinacion (inducida por el prompt), pero no elimina las alucinaciones visuales espontaneas.
- Sesgos conocidos: no documentados en la model card; hereda los sesgos del dataset de preferencia generado por el propio modelo base, con el riesgo de amplificar patrones del generador.
- Idiomas: no se especifican los idiomas soportados tras el ajuste; el entrenamiento DPO podria haber alterado el equilibrio multilingue del modelo base.
- Contexto: no se confirma la longitud de contexto efectiva en este checkpoint.
- Licencia: Apache 2.0 permite uso comercial, pero al derivar de Qwen2-VL conviene revisar las condiciones del modelo base y del articulo asociado.
- Caveat para produccion: al ser un checkpoint de investigacion con pesos fusionados y sin versiones GGUF/AWQ publicadas, la integracion en stacks de inferencia optimizados puede requerir trabajo adicional de conversion.
- Fecha de creacion futura respecto a la mayoria de referencias publicas: conviene verificar la procedencia y reproducibilidad del checkpoint antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PekhPekhPekh/qwen2-vl-7b-instruct_halluvl_dpo
- Modelo base: https://huggingface.co/Qwen/Qwen2-VL-7B-Instruct
- Articulo de referencia: "When Prompts Override Vision: Prompt-Induced Hallucinations in LVLMs", Khayatan et al., NeurIPS 2026 (no se proporciona URL directa en la informacion disponible)
- Repositorio y demos del paper: no disponibles en la informacion proporcionada
