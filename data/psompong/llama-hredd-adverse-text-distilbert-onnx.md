# PSompong/llama-hredd-adverse-text-distilbert-onnx

## Resumen

El modelo `llama-hredd-adverse-text-distilbert-onnx` es un clasificador de texto compacto desarrollado por PSompong que detecta categorías de daños a los derechos humanos y al medio ambiente en textos de "adverse media" (noticias negativas y alegaciones) para la debida diligencia de proveedores en el marco HREDD (Human Rights and Environmental Due Diligence). Se trata de un estudiante DistilBERT destilado a partir de un profesor Llama 3.3 70B y cuantizado a int8, empaquetado en formato ONNX para ejecutarse íntegramente en el navegador mediante transformers.js, sin clave de API ni servidor.

El modelo resuelve un problema concreto: priorizar dónde debe dirigirse la atención humana en la evaluación de riesgos de una cadena de suministro. No emite un veredicto ni una clasificación de nivel de riesgo, sino una de las 16 categorías de daño de una taxonomía HREDD de 18 categorías (el nivel Low/Medium/High/Critical se deriva aguas abajo mediante una rúbrica de severidad externa). Es relevante ahora porque permite un cribado por lotes completamente offline y en el cliente, con un tamaño de repositorio de 0,1 GB, lo que lo hace viable en entornos con restricciones de privacidad o conectividad.

La arquitectura es un transformer encoder DistilBERT-base-uncased (6 capas, ~66 millones de parámetros) con una cabeza de clasificación de 16 clases, entrenado sobre datos en inglés y distribuido bajo licencia Apache 2.0. El contexto efectivo está limitado por la ventana de DistilBERT (512 tokens), adecuado para titulares y fragmentos cortos de alegaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT-base-uncased) con cabeza de clasificación |
| Parámetros totales | ~66 millones (DistilBERT-base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (ventana estándar de DistilBERT, no confirmada explícitamente en la model card) |
| Tipos de cuantización | int8 (ONNX quantized); solo se distribuye `onnx/model_quantized.onnx` |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (int8 cuantizado), tokenizer de Transformers |

## Arquitectura y entrenamiento

El modelo es un DistilBERT-base-uncased (arquitectura transformer encoder de 6 capas, ~66M de parámetros) al que se le añade una cabeza de clasificación de 16 clases. Se entrenó mediante destilación de conocimiento a partir de un profesor Llama 3.3 70B, según indica la model card; el profesor de entrenamiento queda fijado en los pesos y no cambia con las actualizaciones del profesor en producción (la demo en vivo usa actualmente `qwen/qwen3.8-27b` como profesor alojado, tras la retirada de `qwen/qwen3.6-27b` por parte de Groq el 2026-09-14). El resultado se cuantizó a int8 y se exportó a ONNX para inferencia en navegador.

La taxonomía de salida es un subconjunto entrenado de 16 clases de una taxonomía HREDD de 18 categorías: biodiversidad, trabajo infantil, deforestación, discriminación, incidente mortal, trabajo forzoso, libertad de asociación, violencia de género, residuos peligrosos, `none`, seguridad y salud no mortal, represalias, contaminación tóxica, trata de personas, robo de salarios y agotamiento de agua. Las categorías de banda `elevated` y `limited` existen en la taxonomía pero quedan fuera de la cabeza entrenada y el modelo nunca puede emitirlas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de texto en inglés en 16 categorías de daño HREDD (más la clase `none`).
- Detección de indicadores de trabajo forzoso, robo de salarios, trabajo infantil, trata, represalias y libertad de asociación.
- Detección de daños ambientales: contaminación tóxica, residuos peligrosos, deforestación, pérdida de biodiversidad y agotamiento de agua.
- Procesamiento de titulares y fragmentos cortos de alegaciones o noticias negativas.
- Inferencia offline en navegador mediante transformers.js con `dtype: "q8"`.
- Inferencia en Python mediante onnxruntime.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades de visión, audio ni modo de razonamiento extendido.
- Monolingüe (inglés); no se declaran capacidades multilingües.

## Casos de uso

- Cribado por lotes de noticias adversas de proveedores: el modelo clasifica grandes volúmenes de titulares y alegaciones en las 16 categorías de daño, priorizando qué proveedores requieren revisión humana en un flujo de debida diligencia HREDD.
- Evaluación de riesgos en el navegador sin servidor: al ejecutarse con transformers.js y pesos int8 de 0,1 GB, permite a un analista clasificar textos localmente sin enviar datos sensibles a una API externa, útil en entornos con restricciones de privacidad.
- Triaje de alertas en cadena de suministro: integrado en un pipeline de monitorización, el modelo filtra noticias y emite una categoría de daño para que el equipo de sostenibilidad priorice las alertas High o Critical antes de la revisión manual.
- Cumplimiento ESG y reporting: clasificación de incidentes documentados (vertidos, accidentes laborales, discriminación) para alimentar informes de debida diligencia y auditorías internas con categorías homogéneas.
- Fallback en sistemas con profesor alojado: cuando el profesor de mayor tamaño no está disponible, este estudiante sirve como lector offline de respaldo en la herramienta de cribado de proveedores.
- Prototipado rápido de clasificadores de daño: al ser un modelo pequeño y cuantizado, sirve como base para experimentar con taxonomías de riesgo en derechos humanos sin infraestructura de GPU.
- Filtrado previo en pipelines de datos: descartar o marcar textos benignos (`none`) antes de pasarlos a modelos mayores, reduciendo coste computacional.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) sobre conjuntos de oro retenidos, con ONNX int8 cuantizado:

| Métrica | Conjunto | Valor |
|---|---|---|
| Detección completa de oro (n=30) | HREDD 30-case held-out gold | 0,667 |
| Detección de trabajo (n=23) | HREDD 30-case held-out gold | 0,652 |
| Detección ambiental (n=7) | HREDD 30-case held-out gold | 0,714 |
| Recall Critical del trío severo (n=18) | HREDD 30-case held-out gold | 0,556 |
| Detección completa de oro (n=60) | HREDD 60-case held-out gold | 0,700 |
| Recall Critical del trío severo (n=31) | HREDD 60-case held-out gold | 0,548 |
| Precisión de clase de daño (n=50) | HREDD 60-case held-out gold | 0,360 |
| Precisión de dominio de daño (n=60) | HREDD 60-case held-out gold | 0,917 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el modelo int8 ocupa ~0,1 GB en disco y puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU y en navegador. Cualquier GPU consumer (RTX 3060 o superior) es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer y en la mayoría de dispositivos móviles y navegadores modernos.
- Opciones de despliegue: transformers.js (navegador, `dtype: "q8"`), onnxruntime en Python, y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por fragmento en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| llama-hredd-adverse-text-distilbert-onnx | ~66M | 512 tokens | apache-2.0 | ONNX int8 | Clasificador HREDD específico, offline |
| distilbert-base-uncased | ~66M | 512 tokens | apache-2.0 | safetensors/PyTorch | Modelo base general, sin cabeza HREDD |
| Modelos de clasificación de texto genéricos (p. ej. BERT-base) | ~110M | 512 tokens | variable | variable | No especializados en taxonomía HREDD |

No se dispone en la información proporcionada de comparaciones directas con otros clasificadores de daños HREDD.

## Limitaciones y advertencias

- Herramienta de apoyo al cribado, no un veredicto: no absuelve, termina ni incluye en listas negras a proveedores; todo resultado High o Critical debe ser revisado por una persona.
- Aproxima a su profesor de 70B; no lo supera, según la propia model card.
- Precisión de clase de daño baja (0,36 en el conjunto de 60 casos): puede confundir categorías específicas aunque acierte el dominio general (0,917).
- Recall Critical del trío severo moderado (0,548–0,556): puede dejar pasar casos críticos.
- Solo inglés; no soporta otros idiomas.
- Ventana de contexto limitada a 512 tokens: no apta para documentos largos sin troceado previo.
- Riesgo de alucinación y sesgos: no se documentan sesgos conocidos en la información disponible; al ser un clasificador, el riesgo principal es la clasificación errónea, no la generación.
- Solo se distribuye el artefacto int8 ONNX; no hay pesos fp32 en el repositorio, lo que obliga a fijar `dtype: "q8"` en transformers.js.
- Licencia Apache 2.0 permite uso comercial, pero la model card indica que fue construida con Llama; conviene revisar las condiciones de la licencia Llama aplicables a modelos derivados antes de un despliegue comercial.
- Las categorías `elevated` y `limited` de la taxonomía no pueden ser emitidas por el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PSompong/llama-hredd-adverse-text-distilbert-onnx
- Demo / herramienta de cribado de proveedores: https://supplier-risk-model.pages.dev
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
