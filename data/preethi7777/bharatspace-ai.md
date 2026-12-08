# preethi7777/BharatSpace-AI

## Resumen

BharatSpace AI es un ajuste fino experimental del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario preethi7777, orientado a responder preguntas educativas sobre misiones de la agencia espacial india ISRO, satélites, vehículos de lanzamiento y ciencia espacial. El modelo parte de la familia Qwen2.5, una arquitectura transformer densa de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones), y se distribuye en formato GGUF con cuantización Q4_K_M de unos 986 MB, lo que lo hace apto para inferencia local en hardware modesto.

El proyecto combina tres piezas: un ajuste fino supervisado sobre un dataset de instrucciones, un sistema de recuperación basado en TF-IDF y una base de conocimiento curada de 207 registros. Es importante subrayar que el archivo GGUF publicado contiene únicamente el modelo de lenguaje cuantizado; el sistema de recuperación y la base de conocimiento no están embebidos en él, por lo que el modelo por sí solo no dispone del mecanismo de recuperación que el autor describe en la model card.

Se trata de un proyecto de carácter educativo y experimental, con licencia Apache 2.0 y publicado en diciembre de 2026. Su relevancia es limitada en términos de rendimiento, pero resulta un ejemplo ilustrativo de cómo adaptar un modelo pequeño de la familia Qwen2.5 a un dominio vertical mediante fine-tuning y cuantización para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2.5) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el autor no documenta otras variantes |
| Idiomas soportados | no disponible (la model card no especifica idiomas; el modelo base es multilingue) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`Qwen2.5-1.5B-Instruct.Q4_K_M.gguf`, ~986 MB) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2.5-1.5B-Instruct, un transformer denso con atención estándar y aproximadamente 1,5 mil millones de parámetros. Sobre esta base, el autor aplica un ajuste fino supervisado (SFT) con un dataset de instrucciones, según indica la model card, empleando herramientas como Unsloth para el entrenamiento. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO adicionales.

El proyecto incorpora además un sistema de recuperación basado en TF-IDF y una base de conocimiento de 207 registros, pero estos componentes no forman parte del archivo GGUF publicado; el modelo distribuido es únicamente el lenguaje cuantizado. No se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La cuantización Q4_K_M reduce el peso a menos de 1 GB para facilitar la inferencia local.

## Capacidades

- Generación de texto conversacional en formato instrucción, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Respuesta a preguntas educativas sobre misiones de ISRO (Chandrayaan, Aditya-L1, NavIC), satélites indios, vehículos de lanzamiento y ciencia espacial.
- Capacidad multilingüe potencial heredada del modelo base, aunque no documentada ni verificada para este ajuste.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades especiales (modo thinking, visión, audio): no documentadas.

## Casos de uso

- Asistente educativo sobre misiones de ISRO: el modelo puede responder preguntas introductorias sobre Chandrayaan, Aditya-L1 o NavIC en entornos de aprendizaje, siempre que se verifiquen los datos con fuentes oficiales.
- Chatbot de divulgación espacial para talleres escolares: al pesar menos de 1 GB en Q4_K_M, puede ejecutarse en equipos de aula sin GPU dedicada mediante llama.cpp u Ollama.
- Prototipo de sistema RAG: el autor propone combinar el modelo con un recuperador TF-IDF y una base de 207 registros; el GGUF serviría como generador final en ese pipeline, aunque el recuperador debe implementarse por separado.
- Demostración de fine-tuning de dominio vertical: sirve como ejemplo reproducible de adaptación de Qwen2.5-1.5B a un nicho concreto con Unsloth y cuantización GGUF.
- Base para experimentación académica: investigadores pueden usar el modelo como punto de partida para estudiar el efecto del SFT en dominios científicos especializados de bajo recurso.
- Inferencia local en dispositivos con recursos limitados: su tamaño permite desplegarlo en portátiles o entornos edge para pruebas de concepto conversacionales.
- Generación de material didáctico preliminar: puede redactar borradores de fichas o resúmenes sobre temas espaciales indios, sujetos a revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-1,5 GB para el archivo Q4_K_M (~986 MB) más overhead de contexto; en la práctica, entre 1,5 y 2,5 GB según la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; tarjetas como RTX 3050, RTX 4060, RTX 4090 o superiores son más que suficientes. También funciona en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros motores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada; en CPU se espera una generación de pocos tokens por segundo, y en GPU consumer un throughput notablemente mayor, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| BharatSpace AI | ~1,54 B | no disponible | Apache 2.0 | GGUF Q4_K_M | Ajuste fino de nicho sobre Qwen2.5-1.5B |
| Qwen2.5-1.5B-Instruct | ~1,54 B | 32.768 tokens (según model card del base) | Apache 2.0 | safetensors, GGUF | Modelo base generalista, sin especialización |
| Llama 3.2-1B-Instruct | ~1,24 B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Alternativa generalista de tamaño similar |
| Gemma 2-2B-it | ~2,6 B | 8.192 tokens | Gemma Terms of Use | safetensors, GGUF | Alternativa generalista algo mayor |

La comparación de rendimiento con estas alternativas no está disponible, ya que BharatSpace AI no publica benchmarks propios.

## Limitaciones y advertencias

- Proyecto experimental: el propio autor advierte que las respuestas pueden contener errores o información incompleta; los datos científicos deben verificarse con fuentes oficiales como ISRO.
- Riesgo de alucinación elevado en un modelo de 1,5 B ajustado sobre un dataset pequeño y un dominio factual específico.
- El archivo GGUF no incluye el sistema de recuperación TF-IDF ni la base de conocimiento de 207 registros, por lo que el comportamiento descrito en la model card no se reproduce solo con el modelo.
- Idiomas soportados no documentados; se desconoce el grado de calidad en castellano u otros idiomas distintos del inglés.
- Longitud de contexto no confirmada para este ajuste; se desconoce si se mantiene la ventana del modelo base.
- Sesgos conocidos: no documentados, pero heredables del modelo base y del dataset de ajuste.
- Licencia Apache 2.0 permite uso comercial, pero la calidad y fiabilidad del modelo no están validadas para producción.
- Sin benchmarks publicados ni métricas de evaluación, lo que impide estimar su rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/preethi7777/BharatSpace-AI
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Unsloth (herramienta citada por el autor): https://github.com/unslothai/unsloth
- ISRO (fuente oficial recomendada por el autor): https://www.isro.gov.in
