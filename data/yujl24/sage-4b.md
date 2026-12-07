# yujl24/SAGE-4B

## Resumen

SAGE-4B es un checkpoint de tipo orquestador desarrollado por el grupo de investigación de Yuji Wang, Jilin Yu y Xiaoyu Wang (con Yansong Tang como autor de correspondencia), presentado para el track técnico principal de AAAI-27. Se trata de un fine-tuning del modelo multimodal Qwen/Qwen3.5-4B orientado a una tarea muy concreta: el razonamiento visual agéntico con delegación de herramientas. En lugar de responder directamente a preguntas sobre imágenes, SAGE-4B planifica una inspección visual, selecciona una skill y delega las imágenes relevantes a un subagente que usa herramientas, para después integrar las observaciones devueltas y decidir el siguiente paso o dar la respuesta final.

El modelo tiene 4.659.865.088 parámetros (aproximadamente 4,66 mil millones) y se distribuye en formato BF16 con safetensors, junto con tokenizer, chat template y procesador visual. La arquitectura subyacente es la de Qwen3.5-4B, un transformer multimodal de tipo image-text-to-text, sobre el que se ha aplicado un LoRA de rango 64 y alpha 128 fusionado en 248 proyecciones del backbone lingüístico en BF16.

Su relevancia radica en que aborda un patrón emergente en sistemas multimodales: separar el razonamiento de alto nivel (orquestación) de la percepción especializada (subagentes con herramientas). El modelo se publica bajo una licencia propia de uso exclusivamente investigador (`sage-research-use`), lo que limita su adopción comercial, y el repositorio cuenta con cero descargas y cero likes en el momento de la consulta, lo que indica una publicación muy reciente o de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Qwen3.5-4B) con adaptador LoRA fusionado |
| Parametros totales | 4.659.865.088 (aprox. 4,66 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en BF16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | `sage-research-use` (uso exclusivamente investigador); el modelo base Qwen se distribuye bajo Apache 2.0 |
| Formato de pesos | safetensors (BF16); incluye subcarpeta `adapter/` con pesos LoRA originales en safetensors |

## Arquitectura y entrenamiento

SAGE-4B parte de Qwen/Qwen3.5-4B (commit `851bf6e8`), un transformer multimodal que procesa entradas de imagen y texto y genera texto. Sobre ese backbone se entrenó un LoRA de rango 64 y alpha 128 que se fusionó posteriormente en 248 proyecciones del backbone lingüístico en BF16, dando lugar al checkpoint completo que se publica. El repositorio conserva además el adaptador LoRA original (`sft762`) en la subcarpeta `adapter/`, lo que permite reproducir la inferencia en modo adaptador o reanudar el fine-tuning con PEFT pasando `is_trainable=True`.

El entrenamiento se realizó sobre el dataset SAGE-SFT-8K, compuesto por 8.121 trayectorias de delegación. La innovación técnica central no es arquitectónica sino de flujo: el modelo actúa como orquestador que planifica, selecciona una skill y delega la inspección de imágenes a un subagente congelado (un Qwen3.5) que dispone de sus propias herramientas y endpoint. El subagente devuelve observaciones (por ejemplo, un recorte ampliado de una región de la imagen) que el orquestador usa como evidencia para el siguiente paso. No se documentan en la información disponible detalles sobre número total de tokens de entrenamiento, composición del dataset más allá del recuento de trayectorias, ni si hubo fases de RLHF o DPO.

## Capacidades

- Razonamiento visual agéntico: planifica inspecciones visuales en varios pasos y decide cuándo delegar y cuándo responder.
- Delegación a subagentes con herramientas: selecciona una skill y envía imágenes relevantes a un subagente que las procesa (recorte, ampliación, análisis) y devuelve observaciones.
- Respuesta a preguntas visuales (VQA): responde preguntas sobre el contenido de imágenes, incluyendo detalles finos como colores o texto en regiones concretas.
- Integración de evidencia multimodal: incorpora los recortes y observaciones devueltos por el subagente para fundamentar la respuesta final.
- Modo thinking opcional: el chat template admite `enable_thinking=False` para respuestas directas, lo que sugiere soporte de etiquetas think cuando se activa.
- Compatibilidad con endpoints OpenAI: el modelo se puede servir con SGLang como endpoint compatible con la API de OpenAI, actuando como orquestador contra un endpoint separado para el subagente.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling directo del propio modelo: no documentado; la delegación se implementa a nivel de flujo con subagentes y endpoints, no como function calling nativo descrito en la model card.

## Casos de uso

- Inspección visual de documentos y etiquetas: el orquestador puede delegar al subagente el recorte y ampliación de regiones concretas (por ejemplo, la matrícula de un vehículo o el texto de una etiqueta) para leer detalles que un modelo de un solo paso pasaría por alto.
- Verificación de detalles en imágenes de alta resolución: en lugar de procesar la imagen completa, SAGE-4B planifica qué región inspeccionar y delega el recorte, lo que resulta útil en control de calidad industrial o inspección de producto.
- Asistencia en tareas de percepción remota o cartografía: el orquestador puede pedir al subagente que amplíe zonas específicas de una imagen aérea para confirmar la presencia de un elemento antes de responder.
- Automatización de flujos de análisis de imágenes médicas o científicas (con las cautelas de licencia): el patrón de delegación con evidencia devuelta permite trazar qué región de la imagen sustentó cada conclusión, algo valioso en entornos donde se exige justificación.
- Investigación en agentes multimodales: sirve como checkpoint de referencia para estudiar orquestación, selección de skills y delegación a subagentes en tareas de razonamiento visual, dado que se publican pesos, adaptador y dataset de entrenamiento.
- Reproducción de experimentos académicos: al conservar el adaptador LoRA original y el dataset SAGE-SFT-8K, permite reproducir el entrenamiento y las evaluaciones descritas en el paper (AAAI-27).
- Prototipado de asistentes que combinan un modelo planificador ligero (4B) con un subagente más potente: el orquestador se sirve con SGLang y el subagente con su propio endpoint, lo que facilita separar costes y escalar cada componente por separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que el paper reporta medias de ocho ejecuciones para cada emparejamiento orquestador/subagente, pero el mapeo entre el checkpoint de entrenamiento archivado y las ejecuciones individuales de evaluación está pendiente, y los resultados concretos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 9,3 GB solo para los pesos (4,66 B × 2 bytes), más overhead de activaciones, KV cache y procesador visual; en la práctica se recomienda al menos 12-16 GB para contexto moderado.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 para despliegues de producción; una RTX 4090 (24 GB) es suficiente para BF16 con margen.
- GPU de consumo: cabe en GPUs consumer de 16 GB o más en BF16; en GPUs de 8-12 GB sería necesario recurrir a cuantización, que no está documentada oficialmente para este checkpoint.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText` con `device_map="auto"`), SGLang (`python -m sglang.launch_server --model-path yujl24/SAGE-4B --port 8006`) y PEFT para el modo adaptador. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El flujo completo requiere al menos dos servicios (orquestador y subagente), por lo que la latencia extremo a extremo depende de la suma de ambos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAGE-4B | 4,66 B | No disponible | Image-text-to-text con delegación agéntica | `sage-research-use` (solo investigación) | Hugging Face, pesos BF16 y adaptador LoRA |
| Qwen/Qwen3.5-4B (base) | Aprox. 4 B | No disponible | Image-text-to-text | Apache 2.0 | Hugging Face |
| SAGE-9B (mismo grupo) | No disponible | No disponible | Image-text-to-text con delegación agéntica | No disponible | Hugging Face |

La comparación más directa es con el propio modelo base Qwen3.5-4B, del que SAGE-4B hereda arquitectura y pesos y al que añade la capacidad de orquestación y delegación. SAGE-9B es la variante de mayor tamaño del mismo proyecto, pero no se dispone de sus especificaciones detalladas en la información proporcionada. No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Licencia restrictiva: la contribución de fine-tuning se libera bajo `sage-research-use`, exclusivamente para investigación; el uso comercial requiere atender a los términos de `LICENSE.md` y, en su caso, a la licencia Apache 2.0 del modelo base Qwen.
- Dependencia de infraestructura externa: el flujo de delegación necesita un subagente congelado (Qwen3.5) con su propio endpoint, además del orquestador; no es un modelo autónomo de un solo servicio.
- Reproducibilidad parcial: la model card reconoce que el mapeo entre el checkpoint de entrenamiento archivado y las ejecuciones individuales de evaluación está pendiente, lo que dificulta reproducir exactamente los números del paper.
- Riesgo de alucinación: como todo modelo generativo multimodal, puede producir respuestas plausibles pero incorrectas, especialmente si el subagente devuelve observaciones ambiguas o erróneas; el patrón de delegación mitiga pero no elimina este riesgo.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar un rendimiento multilingüe uniforme.
- Contexto: no se documenta la longitud de contexto, dato crítico para planificar conversaciones multi-turno o imágenes de alta resolución.
- Madurez: el repositorio registra cero descargas y cero likes, y el paper está anunciado como "arXiv coming soon"; se trata de una publicación muy reciente sin validación independiente conocida.
- Cuantizaciones: no se publican versiones GGUF, AWQ ni GPTQ, lo que limita el despliegue en hardware de gama baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yujl24/SAGE-4B
- Dataset de entrenamiento SAGE-SFT-8K: https://huggingface.co/datasets/yujl24/SAGE-SFT-8K
- Variante SAGE-9B: https://huggingface.co/yujl24/SAGE-9B
- Repositorio de código SAGE: https://github.com/VoyageWang/SAGE
- Quick start del proyecto: https://github.com/VoyageWang/SAGE#quick-start
- Resultados del paper: https://github.com/VoyageWang/SAGE#paper-results
- Citación: https://github.com/VoyageWang/SAGE#citation
- Modelo base Qwen/Qwen3.5-4B (commit `851bf6e8`): https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Términos de la licencia SAGE: https://huggingface.co/yujl24/SAGE-4B/blob/main/LICENSE.md
- Licencia Qwen del modelo base: https://huggingface.co/yujl24/SAGE-4B/blob/main/LICENSE-Qwen
- Página del autor Yuji Wang: https://voyagewang.github.io/
- GitHub de Jilin Yu: https://github.com/576469377
- Hugging Face de Xiaoyu Wang: https://huggingface.co/Kira-wang
- Página de Tianrui Zhu: https://xilluill.github.io/
- GitHub de Jiajun Dong: https://github.com/ChrisDong-THU
- Página de Yi Liu: https://liuyi.ai/
- ORCID de Dianhai Yu: https://orcid.org/0000-0002-0163-2603
- Página de Yansong Tang: https://andytang15.github.io/
