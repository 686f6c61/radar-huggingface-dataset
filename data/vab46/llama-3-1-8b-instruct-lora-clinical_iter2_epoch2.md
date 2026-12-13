# vab46/llama-3.1-8b-instruct-lora-clinical_iter2_epoch2

## Resumen

Este repositorio contiene un adaptador PEFT/LoRA entrenado sobre el modelo base meta-llama/Llama-3.1-8B-Instruct, publicado por el usuario vab46 en Hugging Face. No se trata de un modelo completo, sino de un conjunto de pesos de adaptador (aproximadamente 0,5 GB en el repositorio) que debe cargarse junto con el modelo base original para poder utilizarse. El objetivo declarado es especializar el modelo en el dominio de los ensayos clínicos: responder preguntas generales sobre estudios clínicos, elegibilidad de pacientes, aspectos operativos, ingeniería de prompts específica del dominio y generación aumentada por recuperación (RAG) sobre fragmentos documentales.

El ajuste se ha realizado sobre un único epoch (según el nombre del repositorio y la model card) utilizando el dataset vab46/Clinical_trials_anchor-contextORpositive-ground-truth_LLM_LORA-junk_handled_ft, mapeado mediante plantillas de chat. La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer decoder-only de 8.000 millones de parámetros, con ventana de contexto de 131.072 tokens, dimensión oculta de 4096 y 32 capas. El adaptador aplica LoRA de rango 16 sobre las proyecciones q, k, v, o, gate, up y down de cada capa, con cuantización 4-bit en las capas base y dropout de 0,05.

La relevancia de esta ficha es limitada pero concreta: se trata de un experimento de ajuste fino de dominio sanitario con cero descargas y un único "like" en el momento de la consulta, sin benchmarks publicados ni documentación de evaluación. Es útil como referencia para quienes quieran replicar un pipeline LoRA sobre Llama 3.1 en el ámbito de ensayos clínicos, pero no debe considerarse un modelo listo para producción sin una evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), adaptador PEFT/LoRA sobre modelo base |
| Parametros totales | 8.030 millones (modelo base); adaptador LoRA de rango 16 (tamaño exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K), heredada del modelo base |
| Tipos de cuantizacion | Capas base en 4-bit (Linear4bit) durante el entrenamiento; cuantizaciones del adaptador no documentadas |
| Idiomas soportados | Inglés (según model card: "Language: en") |
| Licencia | llama3.1 (sujeta a la Llama 3.1 Community License Agreement de Meta) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3.1 8B Instruct, un transformer autoregresivo decoder-only con 32 capas, dimensión oculta de 4096, 32 cabezas de atención (con proyecciones k y v de 1024 dimensiones, lo que implica 8 cabezas KV por el uso de grouped-query attention) y un vocabulario de 128.256 tokens. El adaptador LoRA utiliza rango 16 (lora_A de 4096×16 y lora_B de 16×dimensión de salida) con dropout de 0,05, aplicado a las siete proyecciones lineales de cada capa (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj). Las capas base se mantienen en 4-bit (Linear4bit) durante el entrenamiento, lo que indica un ajuste con QLoRA.

El entrenamiento se realizó durante un único epoch sobre el dataset de ensayos clínicos citado, con las muestras mapeadas a plantillas de chat. No se documentan el número de tokens de entrenamiento, la composición detallada del dataset, la presencia de RLHF/DPO ni hiperparámetros como tasa de aprendizaje, tamaño de batch o estrategia de enmascaramiento de pérdida. Tampoco se describe ninguna innovación técnica adicional más allá del propio ajuste LoRA. El nombre del repositorio sugiere una segunda iteración del dataset ("iter2") y una limpieza de muestras ruidosas ("junk_handled"), pero no hay documentación que lo confirme.

## Capacidades

- Generación de texto en inglés sobre temática de ensayos clínicos: descripción general de estudios, criterios de elegibilidad de pacientes, aspectos operativos y logísticos.
- Respuesta a preguntas de dominio sanitario dentro del alcance del dataset de ajuste.
- Generación aumentada por recuperación (RAG): el autor indica que el modelo puede usarse para generar respuestas a partir de fragmentos recuperados relacionados con ensayos clínicos.
- Ingeniería de prompts específica del dominio de ensayos clínicos.
- Conversación multi-turno mediante plantillas de chat de Llama 3.1 Instruct (heredadas del modelo base).
- Capacidades generales del modelo base potencialmente preservadas: razonamiento, código y matemáticas, aunque no hay evaluación que confirme su degradación o conservación tras el ajuste.
- Soporte de tool calling y function calling: no documentado para el adaptador; el modelo base Llama 3.1 Instruct lo soporta, pero no hay evidencia de que el ajuste lo preserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: la model card declara únicamente inglés; no se documenta soporte de otros idiomas.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Asistencia en la redacción de resúmenes de protocolos de ensayos clínicos: el modelo puede generar descripciones generales de un estudio a partir de un protocolo o de fragmentos recuperados, aprovechando el ajuste sobre datos de ensayos clínicos y la ventana de 128K tokens para incluir documentación extensa.
- Respuesta a preguntas sobre criterios de elegibilidad: integrado en un sistema RAG que recupere las secciones de inclusión y exclusión, el adaptador puede reformular y explicar los criterios en lenguaje natural para equipos de reclutamiento.
- Soporte a equipos operativos de estudios clínicos: consultas sobre procedimientos, flujos de trabajo y logística de ensayos, con respuestas acotadas al dominio del dataset de ajuste.
- Generación de borradores de respuestas para atención a participantes: en un chatbot interno que consulte documentación del estudio, el modelo puede redactar respuestas multi-turno apoyándose en el contexto largo del modelo base.
- Ingeniería de prompts para pipelines de extracción de información clínica: el adaptador puede generar y refinar plantillas de prompt orientadas a tareas de ensayos clínicos, como extracción de variables o clasificación de documentos.
- Prototipado de asistentes RAG en entornos de investigación clínica: al ser un adaptador ligero (0,5 GB), permite experimentar con especialización de dominio sobre una infraestructura ya existente de Llama 3.1 8B sin reentrenar el modelo completo.
- Evaluación comparativa de estrategias de ajuste LoRA en dominio sanitario: útil como punto de partida reproducible para investigadores que estudien QLoRA sobre Llama 3.1 en textos biomédicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa aproximadamente 0,5 GB, pero requiere cargar el modelo base Llama 3.1 8B. En FP16 se necesitan alrededor de 16 GB de VRAM; en cuantización 8-bit, unos 8-9 GB; en 4-bit (GGUF Q4 o AWQ/GPTQ), aproximadamente 5-6 GB.
- GPU recomendadas: para FP16, una A100 40 GB, H100 o L40S ofrecen margen suficiente para contextos largos; para cuantización 4-bit, una RTX 4090 (24 GB), RTX 3090 (24 GB) o RTX 4080 (16 GB) son suficientes.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y, con cuantización 4-bit ajustada, en GPUs de 8 GB como la RTX 3070, aunque con limitaciones de contexto.
- Opciones de despliegue: el adaptador puede cargarse con Transformers + PEFT (PeftModel.from_pretrained) sobre el modelo base; para servir en producción, vLLM y TGI soportan adaptadores LoRA, y llama.cpp/Ollama permiten fusionar el adaptador con el modelo base y convertirlo a GGUF.
- Latencia y throughput estimados: no disponibles; dependen del hardware, la cuantización y la longitud de contexto. Como referencia orientativa del modelo base 8B, en una A100 se esperan decenas de tokens por segundo por petición en FP16, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vab46/llama-3.1-8b-instruct-lora-clinical_iter2_epoch2 | 8B (base) + LoRA r16 | 128K | Ensayos clínicos (adaptador) | Llama 3.1 Community License | Hugging Face, 0 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K | General | Llama 3.1 Community License | Hugging Face, ampliamente usado |
| Modelos biomédicos de 7-8B (por ejemplo, variantes Meditron o BioMistral) | 7-8B | Variable (4K-32K según variante) | Biomédico general | Variable según modelo | Hugging Face |

No se dispone de datos de rendimiento comparativo para este adaptador, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad. El adaptador no aporta parámetros adicionales significativos frente al modelo base y su ventaja potencial es la especialización de dominio, no medida públicamente.

## Limitaciones y advertencias

- No se han publicado evaluaciones ni benchmarks: no hay evidencia cuantitativa de mejora frente al modelo base ni de degradación de capacidades generales.
- Riesgo de alucinación: como cualquier modelo generativo, puede inventar criterios de elegibilidad, datos de estudios o referencias regulatorias; en dominio clínico esto es especialmente crítico.
- Sesgos conocidos: no documentados; el dataset de ajuste no está descrito en composición ni procedencia, lo que impide evaluar sesgos de selección o representación.
- Limitación de idioma: la model card declara únicamente inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Restricciones de licencia: sujeta a la Llama 3.1 Community License Agreement de Meta, que impone condiciones de uso, atribución y restricciones para usuarios con más de 700 millones de usuarios mensuales; debe revisarse antes de uso comercial.
- El repositorio tiene 0 descargas y 1 "like": no hay evidencia de uso comunitario ni validación externa.
- El adaptador requiere el modelo base completo; no es un modelo autónomo y no puede desplegarse sin descargar meta-llama/Llama-3.1-8B-Instruct y aceptar su licencia.
- Entrenamiento de un solo epoch y sin documentación de hiperparámetros: el riesgo de sobreajuste al dataset o de olvido catastrófico parcial no puede descartarse.
- No debe utilizarse como herramienta de decisión clínica sin supervisión humana y validación regulatoria; no sustituye el criterio médico ni la revisión de comités éticos.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/vab46/llama-3.1-8b-instruct-lora-clinical_iter2_epoch2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de ajuste: https://huggingface.co/vab46/Clinical_trials_anchor-contextORpositive-ground-truth_LLM_LORA-junk_handled_ft
- Repositorio de la iteración anterior: https://huggingface.co/vab46/llama-3.1-8b-instruct-lora-clinical_iter2
- Documentación de Transformers: https://huggingface.co/docs/transformers
- Documentación de PEFT: https://huggingface.co/docs/peft
- Repositorio de Transformers en GitHub: https://github.com/huggingface/transformers
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
