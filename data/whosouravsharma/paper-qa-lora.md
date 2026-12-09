# whosouravsharma/paper-qa-lora

## Resumen

paper-qa-lora es un adaptador LoRA (entrenado con QLoRA en 4 bits NF4) sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el usuario de Hugging Face whosouravsharma. Su objetivo es especializar un modelo pequeño de 1.500 millones de parámetros en la tarea de question answering fundamentado (grounded QA) sobre artículos científicos: responder únicamente a partir del contexto recuperado, citar la frase exacta en la que se basa la respuesta y admitir explícitamente cuando el contexto no contiene la información solicitada. Es el generador de respuestas de la aplicación Paper QA del mismo autor.

El adaptador añade 4,36 millones de parámetros entrenables (0,49 % del total del modelo base) en forma de un fichero de 8,7 MB, con rango 16, alpha 32 y dropout 0,05 aplicado a las proyecciones q_proj, k_proj, v_proj y o_proj. Se distribuye bajo licencia Apache 2.0 y está pensado para pipelines RAG que esperan un formato de salida concreto con cita `Source: "…"`.

Su relevancia actual es doble: por un lado, documenta un caso práctico de ajuste fino de bajo coste para fundamentación y citación en modelos pequeños; por otro, es un ejemplo transparente de regresión tras SFT, ya que el autor reconoce que el adaptador es menos fiel al contexto que el modelo base sin ajustar (70,0 % frente a 80,2 %) y alucina más. El estado del modelo es experimental y el problema se ha identificado en los datos de entrenamiento, sin corregir en la versión v2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA, 4 bits NF4) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parámetros totales | 1.500 millones (modelo base) + 4,36 millones entrenables en el adaptador (0,49 %) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-1.5B-Instruct; no especificada en la información) |
| Tipos de cuantización | Entrenamiento en 4 bits NF4 (QLoRA); el adaptador se sirve sobre el base en fp16; no se detallan otras cuantizaciones |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 (datos de entrenamiento QASPER, CC BY 4.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, 8,7 MB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros con capacidad de chat. El ajuste se realizó con QLoRA: el modelo base se cuantiza a 4 bits NF4 y se entrenan únicamente matrices de bajo rango (r=16, alpha=32, dropout=0,05) en las proyecciones de atención q_proj, k_proj, v_proj y o_proj, lo que da lugar a 4,36 millones de parámetros entrenables y un fichero de 8,7 MB.

El entrenamiento se hizo sobre el dataset whosouravsharma/paper-qa-qasper-sft, construido a partir de QASPER (allenai/qasper), un corpus de preguntas y respuestas sobre artículos de investigación en NLP. El objetivo del SFT era triple: forzar respuestas solo a partir del contexto, generar una cita literal con el formato `Source: "…"` y rechazar preguntas no respondibles con la frase "I cannot find an answer to this question in the provided context.". No se documentan en la información disponible detalles sobre número de tokens de entrenamiento, composición exacta del dataset, ni uso de RLHF o DPO. La versión v2 se entrenó el 2026-09-04 y sustituyó en el mismo repositorio a la v1 del 2026-08-30.

## Capacidades

- Generación de texto y question answering extractivo sobre pasajes de artículos científicos en inglés.
- Generación de citas: produce una cita literal de la frase en la que se basa la respuesta con el formato `Source: "…"` (86 % de las respuestas, frente al 0 % del modelo base).
- Rechazo parcial de preguntas no respondibles: responde con la frase de abstención en 4 de 12 preguntas sin respuesta en el contexto (frente a 0 del base).
- Seguimiento del formato de salida de la aplicación Paper QA: respuesta de una o dos frases seguida de la cita.
- Integración en pipelines RAG como generador final tras la recuperación de pasajes.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Estudio de fundamentación y citación en modelos pequeños: el adaptador sirve como caso de referencia documentado para analizar cómo el SFT modifica el comportamiento de citación, abstención y fidelidad al contexto en un modelo de 1,5B, incluyendo el análisis de una regresión concreta.
- Generador de respuestas en un pipeline RAG de literatura científica: dado un conjunto de pasajes recuperados de un paper, el modelo produce una respuesta breve con cita literal, lo que facilita la verificación manual por parte del investigador.
- Revisión asistida de artículos en NLP: el modelo responde preguntas sobre datasets, metodología o resultados del paper siempre que los pasajes relevantes estén en el contexto, con la cita como ancla de comprobación.
- Prototipado rápido de asistentes documentales: al ser un adaptador de 8,7 MB sobre un modelo de 1,5B, permite desplegar un asistente de QA documental con requisitos de hardware mínimos en fase de prueba de concepto.
- Experimentos de formato de salida estructurado: útil para estudiar cómo el SFT impone plantillas de respuesta con cita y cómo afecta esto a la fidelidad, en entornos de investigación sobre alineación de formato.
- Docencia y formación en ajuste fino eficiente: el repositorio documenta el proceso QLoRA, el dataset y el fallo detectado, lo que lo convierte en material didáctico sobre SFT, evaluación con LLM-as-a-judge y análisis de regresiones.
- No se recomienda su uso en atención al cliente, soporte legal, médico ni ningún escenario de alta criticidad donde la exactitud factual prime sobre el formato.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre una porción del test de QASPER: 20 papers y 119 preguntas (107 respondibles, 12 no respondibles), evaluadas con un juez LLM y una rúbrica de 6 criterios.

| Métrica | paper-qa-lora (v2) | Modelo base Qwen2.5-1.5B-Instruct |
|---|---|---|
| Corrección factual (%) | 71,2 | no disponible |
| Fidelidad al contexto (%) | 70,0 | 80,2 |
| Sin alucinación (%) | 73,4 | no disponible |
| Cita una fuente (%) | 85,7 | 0 |
| Rechazo en preguntas no respondibles | 4 de 12 | 0 de 12 |

El propio autor señala que el adaptador empeora la fidelidad al contexto respecto al base (70,0 % frente a 80,2 %) y aumenta la alucinación, por lo que el ajuste mejora el formato de salida pero degrada la calidad de la respuesta.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en fp16 requiere aproximadamente 3 GB; en cuantización de 4 bits, en torno a 1-1,5 GB. El adaptador añade solo 8,7 MB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente para fp16; una RTX 3060, RTX 4060 o superior permite inferencia cómoda. Para mayor throughput, A100 o H100, aunque el tamaño del modelo no las hace necesarias.
- Cabe en GPU consumer: sí, en modelos con 4 GB o más de VRAM; también puede ejecutarse en CPU con cuantización GGUF, aunque el adaptador se distribuye en formato PEFT/safetensors.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card), vLLM con soporte de adaptadores LoRA, TGI y llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| paper-qa-lora (v2) | 1,5B + 4,36M adaptador | no disponible | QA fundamentado con cita sobre papers (QASPER) | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | no disponible en la información | Chat generalista | Apache 2.0 | Hugging Face |
| Adaptadores QA sobre modelos pequeños comparables | no disponible | no disponible | QA documental | no disponible | no disponible |

La comparación directa con el modelo base muestra que el adaptador mejora el formato de citación (85,7 % frente a 0 %) y la abstención (4/12 frente a 0/12), pero empeora la fidelidad al contexto (70,0 % frente a 80,2 %). No se dispone de datos de benchmarks de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Regresión documentada: el adaptador es menos fiel al contexto que el modelo base (70,0 % frente a 80,2 %) y alucina más; el autor identifica la causa en los datos de entrenamiento y no la ha corregido en v2.
- Estado experimental: no debe usarse en producción donde la exactitud factual sea prioritaria.
- Abstención insuficiente: solo rechaza 4 de 12 preguntas no respondibles, por lo que puede inventar respuestas cuando el contexto no las contiene.
- Dominio restringido: entrenado únicamente con QASPER (papers de NLP); no se ha validado en papers de otras disciplinas ni en documentos que no sean artículos científicos.
- Idioma: solo inglés; no se documenta soporte multilingüe.
- Sesgos: no se documentan análisis específicos de sesgos en la información disponible; al heredar el modelo base Qwen2.5, puede reproducir los sesgos de sus datos de preentrenamiento.
- Licencia: Apache 2.0 para el adaptador, compatible con uso comercial, pero los datos de entrenamiento QASPER son CC BY 4.0 y deben respetarse sus términos de atribución.
- Dependencia del prompt: el adaptador espera un system prompt y una disposición de mensajes concretos; fuera de ese formato el comportamiento puede degradarse.
- Uso prohibido en contextos de alto riesgo: médico, legal o financiero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/whosouravsharma/paper-qa-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Demo Paper QA: https://huggingface.co/spaces/whosouravsharma/paper-qa
- Backend RAG: https://huggingface.co/spaces/whosouravsharma/paper-qa-rag
- Dataset de entrenamiento: https://huggingface.co/datasets/whosouravsharma/paper-qa-qasper-sft
- Dataset QASPER: https://huggingface.co/datasets/allenai/qasper
- Perfil del autor: https://huggingface.co/whosouravsharma
