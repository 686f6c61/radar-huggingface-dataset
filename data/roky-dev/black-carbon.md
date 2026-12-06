# roky-dev/black-carbon

## Resumen

Black Carbon es un modelo de lenguaje de 7B parámetros desarrollado por roky-dev mediante fusión de modelos (model merging) sobre la arquitectura Qwen2.5. No se trata de un entrenamiento desde cero, sino de una combinación de tres modelos especializados de la familia Qwen2.5: la variante Instruct (conversación general), la variante Coder (programación multilingüe) y la variante Math (razonamiento matemático paso a paso). El objetivo es obtener un único checkpoint que cubra simultáneamente instrucciones generales, código y matemáticas sin necesidad de cambiar de modelo.

La fusión se realizó con la técnica DARE-TIES a través de la herramienta mergekit, con pesos de 0,35 para Instruct, 0,40 para Coder y 0,25 para Math, y densidades de 0,60, 0,70 y 0,60 respectivamente. El resultado es un modelo denso de 7.615.616.512 parámetros en precisión bfloat16, con plantilla de chat ChatML y licencia Apache 2.0.

Su relevancia radica en que ofrece una alternativa compacta y de licencia permisiva para entornos donde se necesita un único modelo que cubra razonamiento, generación de código y matemáticas, con un tamaño que cabe en GPUs de consumo y puede desplegarse con las herramientas habituales del ecosistema Qwen2.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5, sin confirmar) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; pesos publicados en bfloat16 |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos en bfloat16) |

## Arquitectura y entrenamiento

Black Carbon no se ha entrenado con datos nuevos: es una fusión de pesos de tres modelos Qwen2.5-7B-Instruct, Qwen2.5-Coder-7B-Instruct y Qwen2.5-Math-7B-Instruct, todos ellos sobre la arquitectura transformer decoder-only de Qwen2.5. La técnica empleada es DARE-TIES, que combina la poda de deltas (DARE) con la selección de signos y fusión por TIES, aplicada con `normalize: true` e `int8_mask: true` mediante mergekit. Los pesos de mezcla son 0,35 (Instruct), 0,40 (Coder) y 0,25 (Math), con densidades de 0,60, 0,70 y 0,60.

La fusión se realizó en precisión bfloat16 y el modelo resultante conserva la plantilla de chat ChatML del modelo base, con tokens de sistema, usuario y asistente. Al ser una fusión de pesos y no un entrenamiento, no hay información sobre número de tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO propias; esas características provienen de los modelos Qwen2.5 originales.

## Capacidades

- Generación de texto conversacional e instrucciones generales, heredada de Qwen2.5-7B-Instruct.
- Generación de código multilingüe y depuración, heredada de Qwen2.5-Coder-7B-Instruct.
- Razonamiento matemático paso a paso y resolución de problemas lógicos, heredado de Qwen2.5-Math-7B-Instruct.
- Soporte de plantilla de chat ChatML con roles de sistema, usuario y asistente.
- Capacidad multilingüe limitada: la model card declara únicamente inglés.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información proporcionada.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente de programación en el IDE: el modelo puede generar funciones, explicar código y depurar errores en varios lenguajes, aprovechando el peso del componente Coder en la fusión. Adecuado para autocompletado y revisión de parches en entornos de desarrollo.
- Resolución de problemas matemáticos y estadísticos: útil para tutores automáticos o herramientas de apoyo educativo que requieren pasos intermedios razonados, gracias al componente Math.
- Chatbot de atención al cliente en inglés: con plantilla ChatML y contexto multi-turno, puede gestionar conversaciones de soporte de complejidad media en inglés.
- Generación de scripts y automatizaciones: creación de scripts de shell, Python o SQL para tareas de operaciones y análisis de datos, con explicación del código generado.
- Preprocesado y análisis de datos con razonamiento: interpretación de enunciados analíticos, formulación de expresiones y verificación de resultados numéricos en pipelines de datos.
- Prototipado rápido de agentes conversacionales: al ser un modelo de 7B con licencia Apache 2.0, sirve para validar flujos de agentes y plantillas de prompt antes de migrar a modelos mayores.
- Evaluación comparativa de técnicas de merging: útil como caso de estudio reproducible de DARE-TIES para investigadores que analizan el efecto de la fusión de pesos en capacidades especializadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 15,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 18-20 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 8 GB para pesos, más overhead.
- VRAM estimada en cuantización de 4 bits: alrededor de 4-5 GB para pesos, más overhead.
- GPU profesionales recomendadas: A100 40/80 GB, H100, L40S o A10G para despliegue en producción.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16 o cuantizado; en RTX 3090 (24 GB) también en bfloat16 con margen ajustado; en GPUs de 8-12 GB es necesario cuantizar a 4 u 8 bits.
- Opciones de despliegue: transformers (código de ejemplo incluido en la model card), text-generation-inference (etiqueta `text-generation-inference`), vLLM, llama.cpp y Ollama previa conversión a GGUF; el repositorio incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Black Carbon (roky-dev) | 7,6B | No disponible | Fusión chat + código + matemáticas | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7,6B | 32.768 tokens (según documentación de Qwen) | Chat e instrucciones generales | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7,6B | 32.768 tokens (según documentación de Qwen) | Código | Apache 2.0 | Hugging Face |
| Qwen2.5-Math-7B-Instruct | 7,6B | No disponible | Matemáticas | Apache 2.0 | Hugging Face |

La comparativa de rendimiento frente a estos modelos no está disponible en la información proporcionada; al tratarse de una fusión, su comportamiento esperado es intermedio entre los tres componentes, sin datos publicados que lo confirmen.

## Limitaciones y advertencias

- Modelo de fusión sin evaluación publicada: no hay benchmarks que verifiquen que las capacidades de los tres modelos originales se conserven tras el merging; el rendimiento puede degradarse respecto a cada especialista.
- Idioma: la model card declara únicamente inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: inherente a los modelos de 7B, especialmente en razonamiento matemático de varios pasos y en hechos factuales.
- Sesgos: heredados de los datasets de entrenamiento de los modelos Qwen2.5 originales; no se documentan mitigaciones específicas.
- Longitud de contexto: no confirmada en la información proporcionada; conviene verificar la configuración del tokenizer y del modelo antes de asumir 32.768 tokens.
- Tool calling: no confirmado explícitamente; si se necesita, debe validarse con pruebas propias.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los modelos base Qwen2.5, también Apache 2.0.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/roky-dev/black-carbon
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-7B-Instruct
- Herramienta de fusión mergekit: https://github.com/arcee-ai/mergekit
