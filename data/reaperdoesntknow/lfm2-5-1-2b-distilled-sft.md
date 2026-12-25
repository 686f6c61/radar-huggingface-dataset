# reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT

## Resumen

LFM2.5-1.2B-Distilled-SFT es un modelo de lenguaje de 1.304 millones de parámetros desarrollado por Reaperdoesntrun, dentro de la división de investigación de Convergent Intelligence LLC, a partir del modelo base liquid/LFM2.5-1.2B-Instruct de Liquid AI. Su objetivo es incorporar razonamiento estructurado en STEM (matemáticas, física, álgebra lineal, ecuaciones diferenciales, electromagnetismo y mecánica clásica) e inferencia lógica formal a un modelo de arquitectura híbrida SSM + atención pensado para despliegue en dispositivo (edge, móvil, IoT), donde caben menos de 1 GB de RAM.

El modelo se construye en dos etapas: primero, destilación de conocimiento desde un profesor MoE híbrido de 24B (LFM2-24B-A2B) con solo 2B de parámetros activos, sobre 2.802 muestras de cadena de pensamiento STEM; después, ajuste supervisado (SFT) sobre el conjunto LogicInference_OA, con unas 54.607 parejas instrucción-respuesta derivadas de 5.491 problemas de inferencia lógica. La relevancia ahora mismo radica en que es la primera tubería conocida de destilación ponderada por prueba más SFT aplicada a una arquitectura no transformer de este tamaño, y en que mantiene el rendimiento declarado de ~239 tokens/s en CPU AMD y ~82 tokens/s en NPU móvil con menos de 1 GB de RAM.

La ventana de contexto documentada en entrenamiento es de 1.024 tokens, el modelo está publicado solo en inglés bajo licencia Apache 2.0 y está disponible en safetensors (fp32/bf16) y en cuantizaciones GGUF en un repositorio aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida SSM + atención LFM2.5 ("liquid"), regular causal LM |
| Parametros totales | 1.304.558.336 (1.2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (según entrenamiento) |
| Tipos de cuantizacion | GGUF (disponibles en repo aparte); pesos nativos fp32 y bf16 |
| Idiomas soportados | Inglés (etiqueta `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF |

## Arquitectura y entrenamiento

El modelo es un causal LM híbrido LFM2.5 con componentes SSM y de atención, refinado sobre liquid/LFM2.5-1.2B-Instruct. El profesor es liquid/LFM2-24B-A2B, un MoE híbrido SSM + atención de 24B con 2B activos por token; como profesor y estudiante comparten arquitectura híbrida, la divergencia KL transfiere patrones de razonamiento entre modelos arquitectónicamente compatibles. La etapa 1 usó 2.802 muestras CoT STEM de 5 dominios (Linear Algebra 667, Differential Equations 636, Electromagnetism 580, Mathematics 576, Classical Mechanics 343), con función de pérdida combinada: 55 % cross-entropy ponderada por prueba (peso 2,5→1,5 sobre tokens de derivación) y 45 % divergencia KL con T=2,0 escalada por T². Hiperparámetros: 1 época, batch efectivo 8, LR 1,5e-5→1e-6 coseno, bf16.

La etapa 2 aplicó SFT sobre KK04/LogicInference_OA (reproducción del LogicInference de Santiago Ontañón, Google Research, en formato instrucción), con split IID, formato LOGICINFERENCEe (inferencia primero, respuesta al final) y 5.491 problemas únicos extendidos a ~54.607 pares instrucción-respuesta. Hiperparámetros: 1 época, batch efectivo 8, LR 5e-6, gradient checkpointing activado, bf16. La motivación declarada es que los componentes SSM propagan bien estados secuenciales, lo que encaja con cadenas de lógica proposicional.

## Capacidades

- Generación de texto en inglés con formato conversacional.
- Razonamiento matemático estructurado y derivaciones con cadena de pensamiento en formato "Problem / Proof / Final Answer".
- Dominios STEM cubiertos: álgebra lineal, ecuaciones diferenciales, electromagnetismo, matemática general y mecánica clásica.
- Inferencia lógica formal: encadenamiento de premisas, transición a conclusiones y detección de contradicciones en lógica proposicional.
- Seguimiento de plantillas de prompt específicas (### Instruction / ### Response para lógica; "Solve the following problem..." para STEM).
- Ejecución eficiente en CPU, NPU móvil y dispositivos con menos de 1 GB de RAM.
- No hay soporte documentado de tool calling, function calling ni uso de agentes.
- No hay soporte documentado de visión, audio ni modo think etiquetado; el razonamiento va dentro del texto de la respuesta.

## Casos de uso

- Tutoría STEM en dispositivo: el modelo puede resolver paso a paso sistemas de ecuaciones o problemas de mecánica con el prompt de derivación, generando la derivación completa sin salir del dispositivo (menos de 1 GB de RAM, 239 tok/s en CPU AMD).
- Asistente de lógica proposicional en aplicaciones de educación o autoaprendizaje: dado un conjunto de premisas y una pregunta, devuelve la inferencia siguiendo el formato ### Instruction / ### Response de la etapa 2.
- Verificación de pasos en pipelines de revisión de ejercicios: se usa como primer filtro que propone una derivación y marca posibles saltos lógicos, apoyándose en el formato de "Proof:" del entrenamiento.
- Prototipos de tutores offline para zonas sin conectividad: el tamaño (1,2B) y las cuantizaciones GGUF permiten distribuirlo en Raspberry Pi o portátiles sin GPU con requisitos de memoria <1 GB.
- Componente de razonamiento en un agente lógico pequeño: aunque no hay tool calling, se puede usar como módulo que genera conclusiones sobre reglas y hechos antes de pasar por otros módulos deterministas.
- Evaluación en hardware móvil/nuevo: el modelo sirve como referencia para medir 82 tok/s en NPU y validar pipelines de inferencia cuantizada en borde.
- Generación de preguntas y respuestas de práctica sobre dominios STEM a partir de enunciados y soluciones existentes, aprovechando que fue entrenado sobre los cinco dominios listados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~2,6 GB en fp32 (el repo ocupa 2,6 GB), aproximadamente 1,3 GB en bf16 y por debajo de 1 GB con cuantización GGUF (el autor declara "sub-1GB RAM").
- GPU: apto para cualquier GPU consumer con ≥4 GB (RTX 3060, RTX 4060, RTX 4090) y para A100/H100 si se necesita batching, aunque está pensado para inferencia en CPU.
- CPU: declarado 239 tok/s en AMD CPU; 82 tok/s en NPU móvil.
- Opciones de despliegue: transformers (safetensors), llama.cpp/Ollama vía GGUF; no hay integración documentada con vLLM ni TGI.
- No hay datos de latencia end-to-end ni throughput con batching publicados.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Distilled-SFT | Híbrido SSM + atención | 1,2B | 1.024 tokens | Apache 2.0 | STEM + lógica |
| liquid/LFM2.5-1.2B-Instruct (base) | Híbrido SSM + atención | 1,2B | no disponible | Apache 2.0 | Instructivo general |
| liquid/LFM2-24B-A2B (profesor) | MoE híbrido | 24B (2B activos) | no disponible | no disponible | Generalista |
| Qwen2.5-1.5B-Instruct | Transformer denso | 1,5B | no disponible | Apache 2.0 | Generalista |

## Limitaciones y advertencias

- Solo inglés: entrenado y etiquetado en inglés; en castellano el rendimiento es desconocido y presumiblemente inferior.
- Contexto de 1.024 tokens: orientado a problemas autocontenidos; no sirve para diálogos largos, gestión de documentos extensos ni historiales amplios.
- Riesgo de alucinación en derivaciones: incluso con pérdida ponderada por prueba, la salida puede parecer rigurosa y contener errores; se recomienda verificación externa en producción.
- El conjunto de lógica proviene de una reproducción de LogicInference, no del original; la cobertura de lógica proposicional está sesgada hacia el formato LOGICINFERENCEe.
- La evaluación se apoya en dos únicas fases (destilación y SFT) sin datos públicos de benchmarks; no hay evidencia externa de calidad frente a base o a competidores.
- Licencia Apache 2.0 permite uso comercial, pero el modelo hereda sesgos del profesor LFM2-24B-A2B y de los datasets de 0xZee y KK04, cuya composición no está auditada en la ficha.
- No soporta tool calling ni agentes nativos; cualquier integración con herramientas requiere envolver el texto generado en código externo.
- La ventana de 1.024 tokens es de entrenamiento; no está garantizado que el modelo mantenga coherencia más allá sin pruebas específicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT
- Versiones GGUF: https://huggingface.co/reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT-GGUF
- Modelo base: https://huggingface.co/liquid/LFM2.5-1.2B-Instruct
- Profesor: https://huggingface.co/liquid/LFM2-24B-A2B
- Dataset de lógica: https://huggingface.co/datasets/KK04/LogicInference_OA
- Paper de LogicInference (Ontañón, Google Research): https://openreview.net/pdf?id=HAGeIS_Lcg9
- Datasets STEM de 0xZee: https://huggingface.co/0xZee
- Sitio del desarrollador (Convergent Intelligence LLC): https://convergentintel.com
