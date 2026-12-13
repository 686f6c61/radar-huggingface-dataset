# reaperdoesntknow/Qwen3.5-2B-CyberSec

## Resumen

Qwen3.5-2B-CyberSec es un ajuste fino (fine-tuning) del checkpoint base unsloth/Qwen3.5-2B, publicado por el usuario reaperdoesntknow y asociado en sus metadatos al dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset. El modelo se distribuye en formato Transformers/Safetensors con licencia Apache-2.0 y esta orientado a generacion de texto conversacional en ingles, con un enfasis declarado en dominios de ciberseguridad.

El modelo conserva la arquitectura Qwen3.5 de generacion condicional, que segun la model card incluye componentes de texto y vision (pipeline image-text-to-text en los tags). Con 2.274.069.824 parametros totales y un repositorio de 4,6 GB, se posiciona como un modelo pequeno, adecuado para experimentacion local y prototipado en hardware de consumo.

La relevancia de esta ficha es doble: por un lado, documenta un checkpoint especializado de bajo coste computacional; por otro, advierte de que el autor no publica benchmarks, evaluaciones de seguridad ni comparaciones con el modelo base, por lo que cualquier afirmacion sobre mejora en ciberseguridad carece de respaldo empirico en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 de generacion condicional (componentes de texto y vision) |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio principal; existe un build GGUF en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (Transformers); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-2B, un checkpoint de la familia Qwen3.5. La configuracion del repositorio identifica una arquitectura de generacion condicional con componentes de texto y vision, y la model card indica que debe cargarse con una version reciente de Transformers que soporte dicha arquitectura (clase AutoModelForMultimodalLM junto con AutoProcessor). El ajuste fino se realizo presumiblemente con las herramientas de Unsloth, segun los tags del repositorio, aunque no se documentan hiperparametros, numero de tokens de entrenamiento ni criterios de seleccion del checkpoint.

El dataset asociado en los metadatos es Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, orientado a instrucciones de ciberseguridad. La model card no especifica composicion del dataset, procesos de limpieza, comprobaciones de contaminacion ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla ninguna innovacion tecnica adicional (decodificacion especulativa, attention lineal u otras) mas alla de lo heredado del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat mediante plantilla de mensajes.
- Respuesta a instrucciones tecnicas, con enfasis declarado en temas de ciberseguridad (conceptos como privilegio minimo, segun el ejemplo de la model card).
- Componente de vision heredado de la arquitectura Qwen3.5, aunque no se documenta su comportamiento tras el ajuste fino.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, audio): no disponible; la model card no menciona etiquetas think ni modos de razonamiento extendido.

## Casos de uso

- Prototipado local de asistentes de ciberseguridad: el modelo puede generar explicaciones de conceptos (privilegio minimo, segmentacion de red, gestion de identidades) en un entorno de desarrollo con GPU de consumo, gracias a sus 2,27 mil millones de parametros.
- Investigacion sobre ajuste fino en dominios especializados: sirve como punto de comparacion frente al checkpoint upstream Qwen3.5-2B para estudiar el efecto del dataset Trendyol en las respuestas.
- Generacion de material formativo interno: redaccion de guias y preguntas de autoevaluacion sobre practicas de seguridad, siempre con revision humana posterior.
- Experimentos de cuantizacion y conversion: el repositorio GGUF asociado permite probar variantes cuantizadas y medir degradacion cualitativa en tareas de seguridad.
- Analisis cualitativo de riesgos de alucinacion: util para estudiar como un modelo pequeno especializado genera comandos o recomendaciones potencialmente inseguras y disenar filtros.
- Base para pipelines de evaluacion reproducibles: integrable en arneses de evaluacion propios para medir regresiones de capacidad general frente al modelo base.
- Chatbot de apoyo a equipos de TI en entornos controlados: respuestas de primera linea sobre conceptos de seguridad, con aislamiento y revision obligatoria antes de ejecutar cualquier comando sugerido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el repositorio no incluye informes de evaluacion versionados, comparaciones con el modelo base, resultados en conjuntos de test reservados ni evaluaciones de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 4,5-5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 6-8 GB en GPU.
- Cuantizacion a 8 bits: alrededor de 2,5-3 GB de pesos; a 4 bits: alrededor de 1,5-2 GB de pesos.
- GPU recomendadas: cualquier GPU con 8 GB o mas para fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); A100/H100 no son necesarias para este tamano y solo aportarian throughput en despliegues por lotes.
- Cabe en GPU de consumo: si, en la mayoria de modelos con 8 GB o mas en fp16, y en GPUs de 4-6 GB con cuantizacion.
- Opciones de despliegue: Transformers con device_map="auto" (segun la model card); llama.cpp/Ollama mediante el repositorio GGUF asociado; vLLM y TGI solo si la arquitectura Qwen3.5 esta soportada en la version correspondiente (no confirmado).
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantizacion, y no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-CyberSec | 2,27 B | no disponible | Ciberseguridad (fine-tuning) | Apache-2.0 | Hugging Face + GGUF |
| unsloth/Qwen3.5-2B (base) | 2,27 B (heredado) | no disponible | Generalista | segun modelo base | Hugging Face |
| Alternativas de ~2-3 B especializadas en seguridad | no disponible | no disponible | Ciberseguridad | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo ni de alternativas comparables verificadas en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Ausencia total de benchmarks y evaluaciones de seguridad publicadas: no hay evidencia de mejora frente al modelo base en tareas de ciberseguridad.
- Riesgo elevado de alucinacion en recomendaciones tecnicas: la model card advierte que puede generar guias incorrectas o inseguras.
- Los datos de entrenamiento pueden contener errores, practicas obsoletas o material sensible de doble uso.
- No se documentan preprocesado del dataset, comprobaciones de contaminacion, hiperparametros ni criterios de seleccion del checkpoint.
- No ejecutar comandos generados sin revision y aislamiento; no usar el modelo como unica base para respuesta a incidentes, divulgacion de vulnerabilidades o decisiones de control de acceso.
- Idioma limitado al ingles, lo que restringe su uso en castellano sin un ajuste adicional.
- Licencia Apache-2.0 permite uso comercial, pero la falta de evaluacion de seguridad traslada al desplegador toda la responsabilidad sobre el comportamiento del modelo.
- El componente de vision heredado no esta validado tras el ajuste fino y su comportamiento es incierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec
- Version GGUF: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Dataset asociado: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Coleccion CIx cybersecurity models: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
