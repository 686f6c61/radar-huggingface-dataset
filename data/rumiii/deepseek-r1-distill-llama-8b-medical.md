# Rumiii/DeepSeek-R1-Distill-Llama-8B-Medical

## Resumen

DeepSeek-R1-Distill-Llama-8B-Medical es un ajuste fino del modelo de razonamiento DeepSeek-R1-Distill-Llama-8B, publicado por el usuario Rumiii en Hugging Face. El modelo parte de los pesos BF16 originales de DeepSeek y les incorpora un adaptador LoRA entrenado sobre trazas de razonamiento medico, fusionado posteriormente en los pesos base. El resultado es un modelo de 8.030.261.248 parametros orientado a respuesta de preguntas clinicas con cadenas de razonamiento explicitas.

El problema que aborda es la adaptacion de un modelo generalista de razonamiento a un dominio vertical sanitario, manteniendo el patron de "pensar antes de responder" caracteristico de la familia DeepSeek-R1. El modelo genera primero un bloque de razonamiento delimitado por etiquetas think y despues una respuesta final separada. Su relevancia es limitada: se trata de un experimento de investigacion con 184 descargas, sin benchmarks publicados y entrenado sobre un subconjunto de solo 4.849 muestras en una unica T4 de Kaggle.

La arquitectura subyacente es la de Llama 8B (transformer denso, no MoE) heredada del destilado de DeepSeek-R1, con licencia Llama 3.1 y pesos en formato safetensors. El ajuste se realizo con QLoRA de Unsloth y no se declaran mejoras de contexto ni de tokenizador respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 8B, destilado de DeepSeek-R1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base DeepSeek-R1-Distill-Llama-8B) |
| Tipos de cuantizacion | no se publican cuantizaciones propias; al ser safetensors BF16 es convertible a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | ingles unicamente (segun model card) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (BF16) |
| Tamano del repositorio | 16,1 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Compatibilidad | text-generation-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 8B parametros que hereda la arquitectura Llama del destilado DeepSeek-R1-Distill-Llama-8B. Sobre esos pesos se entreno un adaptador QLoRA con Unsloth de rango 16, alpha 16, aplicado a todas las capas lineales, con learning rate 1e-4 y scheduler coseno, una sola epoca y batch efectivo de 16, ejecutado en una unica NVIDIA T4 en Kaggle. El adaptador se fusiono posteriormente en los pesos BF16 originales, por lo que el artefacto publicado es un modelo completo, no un adaptador separable.

Los datos de entrenamiento proceden del dataset FreedomIntelligence/Medical-R1-Distill-Data, compuesto por preguntas medicas con trazas de razonamiento y respuestas destiladas de DeepSeek-R1. Se usaron las primeras 5.000 muestras, de las cuales 151 superaban los 6.144 tokens y fueron descartadas (sin truncar ninguna), quedando 4.849 ejemplos efectivos. El formato de entrenamiento intercala un bloque de razonamiento delimitado por etiquetas think seguido de la respuesta final, y la funcion de perdida se calcula unicamente sobre razonamiento y respuesta, no sobre el prompt. No se menciona RLHF ni DPO; el ajuste es puramente supervisado sobre trazas destiladas.

## Capacidades

- Generacion de texto con razonamiento explicito paso a paso antes de la respuesta final, siguiendo el patron de DeepSeek-R1.
- Respuesta a preguntas medicas de tipo examen clinico (diagnostico diferencial, microbiologia, patologia) en ingles.
- Separacion entre cadena de razonamiento y respuesta final mediante el marcador de cierre de razonamiento.
- Generacion conversacional multi-turno a traves de la plantilla de chat de Llama.
- Compatible con text-generation-inference y endpoints compatibles con la API de Hugging Face.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso orquestado.
- No dispone de vision, audio ni otras modalidades.
- Capacidad multilingue no soportada: entrenado y declarado solo en ingles.

## Casos de uso

- Prototipado de asistentes de formacion medica: el modelo puede generar explicaciones razonadas de casos clinicos en ingles, utiles para materiales docentes o simulaciones de examen, siempre con revision por un profesional.
- Investigacion sobre destilacion de razonamiento en dominios verticales: sirve como caso de estudio de como un QLoRA pequeno sobre 4.849 muestras modifica el comportamiento de un destilado de R1.
- Generacion de borradores de resumenes de literatura medica: con temperatura 0,6 y top-p 0,95 puede producir sintesis razonadas de articulos introducidos en el prompt, utiles como punto de partida para revision humana.
- Evaluacion comparativa de modelos medicos open source: al ser un ajuste reproducible sobre un dataset publico, permite medir el impacto del fine-tuning frente al DeepSeek-R1-Distill-Llama-8B original en tareas tipo MedQA.
- Sistemas de preguntas y respuestas sobre guias clinicas en ingles: desplegado con vLLM o TGI, puede servir consultas sobre corpus introducidos en contexto, aunque sin garantias de exactitud.
- Experimentos de alineacion de formato de razonamiento: util para estudiar como se comporta la etiqueta de razonamiento en modelos pequenos y detectar repeticiones o derivas en cadenas largas.
- Base para posteriores ajustes de dominio: sus pesos fusionados en BF16 sirven como punto de partida para nuevos LoRA sobre subespecialidades o idiomas distintos del ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo es de investigacion y que "no ha sido validado clinicamente ni evaluado con benchmarks". No se dispone de cifras de MMLU, MedQA, HumanEval ni GSM8K para este ajuste.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas para contexto largo.
- VRAM estimada en cuantizacion de 8 bits: en torno a 9-10 GB; en 4 bits (GGUF Q4_K_M o AWQ): aproximadamente 5-6 GB.
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para contextos moderados.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en BF16 con contexto limitado, y en RTX 3060 12 GB o superiores con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers (referencia oficial), vLLM y TGI (el modelo declara compatibilidad con text-generation-inference y endpoints compatibles), llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento se realizo en una unica T4, lo que sugiere viabilidad en hardware modesto para inferencia cuantizada, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rumiii/DeepSeek-R1-Distill-Llama-8B-Medical | 8,03B | no disponible | Medico (ingles) | llama3.1 | Hugging Face, 184 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Llama-8B | 8,03B | no disponible en esta ficha | Generalista con razonamiento | llama3.1 | Hugging Face, ampliamente usado |
| Meta-Llama-3.1-8B-Instruct | 8,03B | 128K | Generalista | llama3.1 | Hugging Face, muy extendido |
| Modelos medicos open source de 7-8B (p. ej. variantes Meditron o BioMistral) | ~7-8B | variable | Medico | variable (a menudo Apache 2.0 o similar) | Hugging Face |

La comparativa se limita a caracteristicas estructurales: no hay benchmarks publicados de este ajuste que permitan contrastar calidad frente al base o frente a alternativas medicas. El contexto no se declara en la model card, aunque al heredar la arquitectura de Llama 3.1 es previsible que soporte ventanas largas, sin confirmacion oficial.

## Limitaciones y advertencias

- Modelo de investigacion sin validacion clinica ni benchmarks: puede afirmar hechos medicos incorrectos con seguridad. No debe usarse para diagnostico ni decisiones de tratamiento.
- Los datos de entrenamiento fueron generados por otro modelo (DeepSeek-R1), por lo que los errores de esas trazas pueden haberse aprendido y reproducirse.
- Entrenado sobre solo 4.849 muestras en ingles: cobertura limitada de especialidades, enfermedades raras y otros idiomas.
- Las cadenas de razonamiento largas pueden contener errores o ser repetitivas; requiere verificacion contra fuentes clinicas autorizadas.
- Licencia Llama 3.1: impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos antes de cualquier despliegue productivo.
- Sin soporte documentado de tool calling ni de agentes, lo que limita su integracion en pipelines automatizados complejos.
- Solo ingles: inutilizable en castellano sin un ajuste adicional.
- El repositorio tiene 16,1 GB y 184 descargas, con cero likes: madurez y mantenimiento inciertos.
- No se publican cuantizaciones oficiales; cualquier GGUF o AWQ debe generarse y validarse por cuenta propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rumiii/DeepSeek-R1-Distill-Llama-8B-Medical
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/FreedomIntelligence/Medical-R1-Distill-Data
- Imagen de la model card: https://cdn-uploads.huggingface.co/production/uploads/66e00ba55e4fd4bfead4a97c/_1Yvr3rHynnaiBFBe0sjL.png
- Unsloth (herramienta de entrenamiento): https://github.com/unslothai/unsloth
