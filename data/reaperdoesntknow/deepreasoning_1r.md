# reaperdoesntknow/DeepReasoning_1R

## Resumen

DeepReasoning_1R es un ajuste fino (fine-tune) del modelo Qwen2.5-0.5B-Instruct, desarrollado por el usuario reaperdoesntknow bajo la marca Convergent Intelligence LLC: Research Division. Se trata de un modelo de generacion de texto de pequeno tamano (494 millones de parametros) orientado a tareas de razonamiento y conversacion, entrenado sobre el dataset HumanLLMs/Human-Like-DPO-Dataset. El modelo se distribuye en formato safetensors y es compatible con la libreria transformers y con text-generation-inference.

El modelo parte de la arquitectura Qwen2, un transformer decoder-only denso con atencion de tipo causal y RoPE, e incorpora las capacidades del modelo base Qwen2.5-0.5B-Instruct, que incluye soporte para tool calling y contextos de hasta 32.768 tokens. El ajuste fino sobre un dataset de preferencias humanas sugiere un entrenamiento orientado a alinear el estilo de respuesta con preferencias conversacionales, aunque la model card no detalla la metodologia exacta de entrenamiento.

La relevancia de este modelo radica en su tamano reducido, que permite su despliegue en hardware muy modesto, incluso en CPU, y en su inclusion dentro de un portafolio de investigacion que documenta una metodologia propia denominada Discrepancy Calculus. No obstante, se trata de un modelo de nicho con escasa validacion externa, sin benchmarks publicados y con una licencia no especificada, lo que limita su uso en produccion sin una evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredado del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precision completa) |
| Idiomas soportados | no disponible (el modelo base Qwen2.5 soporta multiples idiomas, pero la model card no lo especifica) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer decoder-only denso con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). Con 494 millones de parametros, es un modelo compacto disenado para inferencia eficiente. El modelo base, Qwen2.5-0.5B-Instruct, fue entrenado por Alibaba con un contexto de 32.768 tokens y capacidades de instruccion y tool calling.

El ajuste fino se realizo sobre el dataset HumanLLMs/Human-Like-DPO-Dataset, un conjunto de datos de preferencias humanas orientado a alinear el estilo de respuesta. La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT supervisado. Tampoco se detalla la innovacion tecnica del marco Discrepancy Calculus mas alla de referencias a documentos externos con DOI, que no aportan datos verificables sobre el proceso de entrenamiento concreto de este modelo.

## Capacidades

- Generacion de texto conversacional: hereda la capacidad del modelo base para mantener dialogos multi-turno.
- Razonamiento basico: el nombre del modelo y su etiqueta "reasoning" sugieren un enfasis en tareas de razonamiento, aunque no se documentan evaluaciones que lo confirmen.
- Tool calling / function calling: el modelo base Qwen2.5-0.5B-Instruct soporta esta capacidad, y se espera que el fine-tune la conserve, aunque no se verifica en la model card.
- Capacidades multilingues: el modelo base Qwen2.5 soporta varios idiomas, pero la model card no especifica cuales se mantienen tras el ajuste.
- Modo thinking: no documentado en la model card.
- Vision y audio: no soportados (modelo exclusivamente de texto).

## Casos de uso

- Prototipado rapido de asistentes conversacionales: al ser un modelo de 0,5B parametros, permite iterar sobre disenos de prompt y flujos conversacionales en hardware modesto antes de escalar a modelos mayores.
- Inferencia en dispositivos de borde: su tamano reducido permite desplegarlo en CPU o en GPUs de gama baja para tareas de generacion de texto con baja latencia y sin dependencia de la nube.
- Educacion e investigacion: util como caso de estudio de fine-tuning sobre datasets de preferencias y para experimentar con el marco Discrepancy Calculus propuesto por el autor.
- Generacion de texto auxiliar en entornos con recursos limitados: resumenes cortos, respuestas a preguntas simples o clasificacion de texto donde no se requiere un modelo de gran escala.
- Pruebas de integracion con text-generation-inference: el modelo es compatible con TGI y endpoints, lo que facilita su despliegue en pipelines de prueba.
- Filtrado y preprocesamiento de datos: puede emplearse para tareas de etiquetado o generacion de datos sinteticos en pipelines de entrenamiento de modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP16 (494M parametros x 2 bytes), alrededor de 0,5 GB en cuantizacion de 8 bits y unos 0,3 GB en 4 bits (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GTX 1650, RTX 3050, RTX 4060 y superiores. Tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en Raspberry Pi con suficiente RAM.
- Opciones de despliegue: transformers, text-generation-inference (TGI), llama.cpp (previa conversion a GGUF), Ollama (previa conversion). El repo solo incluye safetensors, por lo que para llama.cpp u Ollama seria necesaria una conversion.
- Latencia y throughput estimados: no disponibles. Por el tamano del modelo, se espera una latencia baja en GPU y aceptable en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepReasoning_1R | 494M | 32.768 | no disponible | Hugging Face (safetensors) |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 | Apache 2.0 | Hugging Face, ampliamente disponible |
| SmolLM2-360M-Instruct | 360M | 8.192 | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1.1B | 2.048 | Apache 2.0 | Hugging Face |

El modelo comparte arquitectura y parametros con su base Qwen2.5-0.5B-Instruct, pero se diferencia en el ajuste fino sobre preferencias humanas y en la licencia, que no esta especificada. Frente a SmolLM2-360M-Instruct y TinyLlama-1.1B-Chat, DeepReasoning_1R ofrece un contexto mayor que TinyLlama pero carece de la validacion y la licencia clara de sus alternativas.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido, lo que supone un riesgo legal para produccion.
- Sin benchmarks publicados: no hay evidencia objetiva de su rendimiento en tareas de razonamiento, codigo o matematicas.
- Riesgo de alucinacion: como todo modelo de 0,5B parametros, la tasa de alucinacion es elevada y su fiabilidad factica es limitada.
- Capacidad limitada: el tamano reducido restringe el razonamiento complejo, el codigo avanzado y las tareas que requieren conocimiento extenso.
- Idiomas no documentados: se desconoce que idiomas mantiene tras el ajuste fino.
- Sesgos: no se documentan evaluaciones de sesgo; el dataset de preferencias humanas puede introducir sesgos de estilo y contenido.
- Validacion externa escasa: el modelo tiene 1 like y 1.908 descargas, sin evaluaciones independientes conocidas.
- La documentacion del marco Discrepancy Calculus es interna al autor y no aporta garantias verificables sobre el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DeepReasoning_1R
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/HumanLLMs/Human-Like-DPO-Dataset
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Documento Structure Over Scale (DOI): https://doi.org/10.57967/hf/8165
- Documento Three Teachers to Dual Cognition (DOI): https://doi.org/10.57967/hf/8184
- Documento Discrepancy Calculus (DOI): https://doi.org/10.57967/hf/8194
- Modelo Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Modelo Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
