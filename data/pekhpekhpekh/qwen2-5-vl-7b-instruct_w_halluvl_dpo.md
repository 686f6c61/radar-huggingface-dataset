# PekhPekhPekh/qwen2.5-vl-7b-instruct_w_halluvl_dpo

## Resumen

qwen2.5-vl-7b-instruct_w_halluvl_dpo es un ajuste fino (fine-tuning) del modelo multimodal Qwen2.5-VL-7B-Instruct de Alibaba Qwen, publicado por el usuario PekhPekhPekh. El objetivo concreto del ajuste es reducir las alucinaciones inducidas por el prompt en modelos de vision-lenguaje (LVLM), es decir, los casos en los que una pregunta capciosa o sugestiva del usuario hace que el modelo describa elementos que no estan presentes en la imagen. El trabajo se enmarca en el articulo de NeurIPS 2026 titulado "When Prompts Override Vision: Prompt-Induced Hallucinations in LVLMs".

El ajuste se realizo mediante DPO (Direct Preference Optimization) con un parametro beta de 0,1, aplicando LoRA sobre el modelo de lenguaje (rango 64, alpha 128, batch de 16, learning rate 2e-6, una epoca) sobre 20.000 pares de preferencia generados por Qwen2-VL-7B-Instruct. Los pesos LoRA se fusionaron posteriormente en el modelo completo, de modo que el resultado es un checkpoint denso de 8.292.166.656 parametros (aproximadamente 8,3 mil millones) listo para usarse con transformers.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de mitigacion de alucinaciones aplicable a cualquier LVLM; por otro, advierte de que se trata de un modelo de investigacion con solo 4 descargas y sin datos publicados de benchmarks, por lo que su uso en produccion debe evaluarse con cautela. Mantiene la licencia Apache 2.0 del modelo base y la arquitectura Qwen2.5-VL original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL): vision encoder + LLM decoder con atencion completa |
| Parametros totales | 8.292.166.656 (aprox. 8,3 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B-Instruct, un transformer multimodal que combina un codificador de vision con un decodificador de lenguaje de la familia Qwen2.5. Sobre esa base, el autor aplico DPO con LoRA exclusivamente sobre el modelo de lenguaje: rango 64, alpha 128, batch size 16, learning rate 2e-6 y una sola epoca. El conjunto de preferencia consta de 20.000 pares generados por Qwen2-VL-7B-Instruct, y cada par se pondera por su "informatividad", definida como la brecha semantica entre la respuesta elegida y la rechazada. Tras el entrenamiento, los pesos LoRA se fusionaron en el modelo completo, por lo que no hay adaptadores separados.

La innovacion principal no esta en la arquitectura sino en el procedimiento de alineacion: el articulo de referencia estudia las alucinaciones inducidas por el prompt, un fenomeno en el que la formulacion de la pregunta sesga al modelo hacia objetos o atributos inexistentes en la imagen. El ajuste DPO ponderado busca penalizar precisamente esas respuestas complacientes con el prompt. No se documentan en la informacion disponible detalles sobre el dataset de imagenes original, el numero de tokens de entrenamiento ni si hubo etapas adicionales de RLHF mas alla del DPO descrito.

## Capacidades

- Generacion de texto e imagen-a-texto (image-text-to-text) conversacional multi-turno.
- Descripcion y comprension de imagenes, incluyendo objetos, atributos y relaciones espaciales.
- Reduccion especifica de alucinaciones inducidas por el prompt, segun el objetivo declarado del ajuste.
- Razonamiento visual basico y respuesta a preguntas sobre imagenes (VQA).
- Soporte de plantilla de chat mediante `apply_chat_template` y procesamiento de imagenes y videos con `qwen_vl_utils`.
- Capacidades heredadas del modelo base Qwen2.5-VL-7B-Instruct (codigo, matematicas, tool calling, agentes), aunque no se verifican de forma especifica en la model card.
- Procesamiento de video: la funcion `process_vision_info` devuelve tanto imagenes como videos, lo que sugiere soporte de entrada de video heredado del base.

## Casos de uso

- Moderacion y verificacion de descripciones de imagenes: el modelo puede usarse para comprobar si una descripcion generada por otro sistema menciona objetos que no aparecen en la imagen, gracias a su entrenamiento contra alucinaciones inducidas por el prompt.
- Asistentes de accesibilidad: generar descripciones alternativas de imagenes para personas con discapacidad visual, donde la fidelidad a la imagen es critica y una alucinacion puede inducir a error grave.
- Analisis de documentos escaneados y formularios: extraer informacion visual respondiendo a preguntas concretas, con menor riesgo de inventar campos o valores no presentes.
- Control de calidad en catalogos de producto: verificar que las fichas y descripciones de articulos coinciden con las fotografias, detectando atributos inventados (colores, materiales, componentes).
- Investigacion en alineacion de LVLM: servir como checkpoint de referencia para reproducir o comparar la tecnica HalluVL-DPO frente a otros metodos de mitigacion de alucinaciones.
- Prototipado de pipelines de vision-lenguaje en entornos de investigacion: al ser un checkpoint denso de 8,3 mil millones de parametros con licencia Apache 2.0, puede desplegarse en GPUs de gama alta para experimentos controlados.
- Asistencia en entornos medicos o industriales de bajo riesgo: como segundo revisor de descripciones visuales, siempre con supervision humana, dado que el ajuste prioriza la fidelidad a la imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas especificas de alucinacion (como POPE, Chair o AMBER) para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 16,6 GB solo de pesos, mas memoria para el codificador de vision y el cache KV; en la practica se recomiendan 24 GB o mas.
- VRAM estimada con cuantizacion a 8 bits: en torno a 9-10 GB de pesos; con 4 bits, en torno a 5-6 GB, mas overhead.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para despliegue en produccion; RTX 4090 (24 GB) para fp16 con secuencias moderadas.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) en fp16 con contexto limitado, y en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (soporte nativo, segun la model card), text-generation-inference (TGI, etiqueta `text-generation-inference` presente), endpoints compatibles; vLLM y llama.cpp no se confirman en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-vl-7b-instruct_w_halluvl_dpo | 8,3 mil millones | no disponible | LVLM con DPO anti-alucinacion | Apache 2.0 | Hugging Face (4 descargas) |
| Qwen2.5-VL-7B-Instruct (base) | 8,3 mil millones | no disponible | LVLM generalista | Apache 2.0 | Hugging Face (ampliamente usado) |
| Qwen2-VL-7B-Instruct | 8,3 mil millones | no disponible | LVLM generalista (generador de los pares de preferencia) | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos citados en la informacion disponible; no se dispone de datos de rendimiento comparado ni de otros LVLM de la misma categoria para contrastar.

## Limitaciones y advertencias

- Modelo de investigacion con solo 4 descargas y 0 likes: no hay evidencia de validacion independiente ni de uso en produccion.
- No se publican benchmarks ni metricas de alucinacion que cuantifiquen la mejora frente al modelo base; la eficacia del ajuste no esta verificada de forma externa.
- El DPO se aplico solo sobre el modelo de lenguaje; el codificador de vision no se ajusto, por lo que las alucinaciones de origen puramente visual pueden persistir.
- Los pares de preferencia fueron generados por Qwen2-VL-7B-Instruct, lo que puede introducir sesgos del generador en la senal de entrenamiento.
- Riesgo de alucinacion residual: aunque el objetivo es reducirlo, el modelo sigue siendo un LVLM y puede inventar contenido, especialmente con prompts ambiguos o imagenes de baja calidad.
- Idiomas soportados no documentados; se desconoce el comportamiento multilingue tras el ajuste.
- Licencia Apache 2.0 permite uso comercial, pero al ser un fine-tuning de investigacion conviene auditar su comportamiento antes de desplegarlo en produccion.
- Sin datos de contexto maximo, cuantizacion validada ni latencia; el despliegue requiere pruebas propias.
- Fecha de creacion y actualizacion (diciembre de 2026) y referencia a NeurIPS 2026: verificar la vigencia de la publicacion antes de citarla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PekhPekhPekh/qwen2.5-vl-7b-instruct_w_halluvl_dpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Articulo de referencia: Khayatan et al., "When Prompts Override Vision: Prompt-Induced Hallucinations in LVLMs", NeurIPS 2026 (sin URL directa en la informacion disponible).
