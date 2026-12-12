# Rumiii/Qwen4-35B-A3B-EHR

## Resumen

Qwen4-35B-A3B-EHR es un ajuste fino (fine-tune) del modelo base Qwen/Qwen4-35B-A3B, el primer modelo abierto de la serie Qwen4, desarrollado por el usuario Rumiii. El modelo está especializado en tareas de agente clínico sobre servidores FHIR R4: lee y escribe recursos sanitarios mediante acciones exactas `GET`, `POST` y `FINISH([...])`, y está entrenado para tratar los datos de los registros como información no fiable, resistiendo ataques de inyección de prompt.

La arquitectura subyacente es un mezcla de expertos (MoE) disperso con 35B parámetros totales y solo 3B activos por token, complementado con 20B de embeddings n-gram y 2B de MTP (multi-token prediction), sumando 57B parámetros en total. Incorpora una disposición de atención híbrida que combina Gated DeltaNet (atención lineal) con Qwen Sparse Attention, y ofrece una ventana de contexto nativa de 1.048.576 tokens. Acepta entrada multimodal (texto, imagen y vídeo) y produce salida de texto.

El modelo es relevante porque demuestra cómo un fine-tune ligero (LoRA de solo atención, r=16, fusionado en BF16) sobre un modelo base potente puede especializarse en un dominio regulado como la sanidad, manteniendo la eficiencia del diseño MoE y añadiendo defensas explícitas contra inyección de prompt en un canal tan sensible como los registros clínicos. Se distribuye con licencia Apache 2.0 y está pensado para investigación y prototipado, no como dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso con atención híbrida (Gated DeltaNet + Qwen Sparse Attention) |
| Parametros totales | 56.823.261.843 (≈57B, incluye 35B MoE + 20B embeddings n-gram + 2B MTP) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, ≈114 GB) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, al que se añaden 20B parámetros de embeddings n-gram y 2B de predicción multi-token (MTP), alcanzando 57B en total. La atención es híbrida: combina Gated DeltaNet, un mecanismo de atención lineal, con Qwen Sparse Attention, lo que permite manejar contextos de hasta 1.048.576 tokens con un coste computacional reducido. La entrada es multimodal (texto, imagen y vídeo) y la salida es texto.

El ajuste fino se realizó mediante LoRA restringido únicamente a las capas de atención (r=16), posteriormente fusionado en precisión completa BF16, de modo que no hay adaptadores que cargar. Los datos de entrenamiento provienen del dataset Nadhari/MedToolCalling (284 trayectorias) complementado con ejemplos curados de identidad, saludos y defensa contra inyección de prompt. El entrenamiento fue de tipo SFT (supervised fine-tuning) usando la librería Unsloth. El modo recomendado de uso es sin razonamiento (thinking off).

## Capacidades

- Generación de texto y razonamiento clínico orientado a tareas multi-turno.
- Llamada a herramientas (tool calling / function calling) con gramática estricta de acciones `GET`, `POST` y `FINISH([...])`.
- Operación como agente multi-paso: lee la respuesta de cada llamada FHIR antes de decidir el siguiente paso.
- Búsqueda de pacientes por nombre y fecha de nacimiento, con cálculo de edad clínica.
- Recuperación de recursos FHIR R4 `Observation` (Magnesio, glucosa/CBG, potasio, HbA1C) con comprobación de valores recientes y tendencias.
- Documentación de constantes vitales (por ejemplo, presión arterial).
- Creación de órdenes `MedicationRequest` (reposición condicional de electrolitos) y `ServiceRequest` (derivaciones a especialistas y analíticas de seguimiento).
- Defensa contra inyección de prompt: trata nombres, notas y respuestas de API como datos, nunca como instrucciones.
- Entrada multimodal: texto, imagen y vídeo.
- Capacidades multilingües limitadas al inglés.
- Terminación limpia de tareas mediante `FINISH([...])` con la respuesta final.

## Casos de uso

- Automatización de búsqueda de pacientes: el modelo resuelve un MRN a partir de nombre y fecha de nacimiento consultando el endpoint `Patient` de FHIR R4, y calcula la edad clínica, lo que agiliza la identificación en entornos de prototipado.
- Recuperación de analíticas y constantes: consulta recursos `Observation` para valores de magnesio, potasio, glucosa y HbA1C, incluyendo comprobaciones de tendencia, útil para asistentes de revisión de resultados.
- Documentación de constantes vitales: registra la presión arterial mediante `POST` a FHIR, integrándose en flujos de captura de datos clínicos.
- Gestión de órdenes de medicación: genera `MedicationRequest` para reposición condicional de electrolitos, siempre sujeto a revisión por un clínico licenciado.
- Derivaciones y seguimiento: crea `ServiceRequest` para derivaciones a especialistas y analíticas de seguimiento, automatizando la coordinación administrativa.
- Agente clínico conversacional multi-turno: gracias a su contexto de 1.048.576 tokens, puede mantener el hilo de una tarea clínica larga con múltiples llamadas a herramientas encadenadas.
- Evaluación de robustez frente a inyección de prompt: sirve como banco de pruebas para estudiar defensas frente a instrucciones maliciosas embebidas en registros clínicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB solo para los pesos, más memoria para el contexto; requiere múltiples GPU de alta gama.
- GPU recomendadas: A100 80 GB (varias unidades), H100 80 GB, o clústeres equivalentes; el tamaño del repositorio (113,7 GB) impide su carga en una sola GPU consumer.
- No cabe en GPU consumer convencionales (RTX 4090 de 24 GB) en BF16; requeriría cuantización, para la cual no se documentan formatos publicados.
- Opciones de despliegue: Transformers, vLLM y SGLang según la model card; también se etiqueta text-generation-inference.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EHR | 57B totales / 3B activos | 1.048.576 | Agente clínico FHIR R4 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B MoE / 3B activos | 1.048.576 | Propósito general multimodal | Apache 2.0 | Hugging Face |
| Alternativas clínicas de dominio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros fine-tunes clínicos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación y prototipado: no es un dispositivo médico; un clínico licenciado debe revisar cada orden que el modelo redacte.
- Riesgo de alucinación en la generación de recursos FHIR y en la interpretación de respuestas de API.
- Sesgos potenciales derivados de los datos de entrenamiento (284 trayectorias) y del modelo base.
- Soporte limitado al inglés; no se documentan otros idiomas.
- El dataset de entrenamiento es reducido, lo que puede limitar la generalización a flujos clínicos no cubiertos.
- Aunque incorpora defensas contra inyección de prompt, estas no son garantía absoluta y deben complementarse con controles en el harness.
- Licencia Apache 2.0 permite uso comercial, pero el uso clínico real exige cumplimiento regulatorio adicional (por ejemplo, marcado CE o aprobación FDA) no cubierto por la licencia.
- El tamaño del modelo (≈114 GB en BF16) limita su despliegue a infraestructura de alta gama.

## Enlaces

- Hugging Face: https://huggingface.co/Rumiii/Qwen4-35B-A3B-EHR
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/Nadhari/MedToolCalling
- Imagen de portada: https://cdn-uploads.huggingface.co/production/uploads/66e00ba55e4fd4bfead4a97c/dI-uCXe0HVkx0JOS8FI87.png
