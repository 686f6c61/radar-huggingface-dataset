# OctoReasoner/EXAONE-Deep-2.4B-CodeGen-RL

## Resumen

EXAONE-Deep-2.4B-CodeGen-RL es un ajuste fino del modelo LGAI-EXAONE/EXAONE-Deep-2.4B realizado por el usuario OctoReasoner, orientado a la generación y el razonamiento sobre código. Se publica en Hugging Face como un repositorio de 4,8 GB con pesos en formato safetensors y código personalizado (`custom_code`), lo que exige cargarlo con `trust_remote_code=True` o con una versión de transformers que incluya la arquitectura EXAONE.

El modelo parte de la familia EXAONE-Deep de LG AI Research, que incorpora un modo de razonamiento explícito mediante etiquetas think, y añade un entrenamiento por refuerzo con el algoritmo CISPO sobre el dataset OctoReasoner/FinalMix3, gestionado con la librería verl. El resultado es un modelo de 2.405.327.360 parámetros (aproximadamente 2,4 mil millones) pensado para tareas de generación de código y razonamiento multi-paso en entornos con recursos limitados.

Su relevancia radica en que combina un tamaño pequeño, apto para GPU de consumo, con técnicas de RL aplicadas a código, un área donde la mayoría de los modelos de razonamiento open source superan los 7.000 millones de parámetros. No obstante, se trata de un modelo con muy poca tracción (11 descargas, 0 likes) y acceso restringido, por lo que debe evaluarse con cautela antes de adoptarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia EXAONE-Deep (fine-tune de LGAI-EXAONE/EXAONE-Deep-2.4B) |
| Parametros totales | 2.405.327.360 (~2,4 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los pesos se distribuyen en safetensors; no se publican versiones GGUF ni AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | EXAONE (etiquetada como `license: other` en el Hub) |
| Formato de pesos | Safetensors (`model.safetensors`), con código personalizado (`custom_code`) |
| Modelo base | LGAI-EXAONE/EXAONE-Deep-2.4B |
| Dataset de entrenamiento | OctoReasoner/FinalMix3 |
| Algoritmo de RL | CISPO (gestionado con verl) |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Libreria | transformers |
| Tamano del repositorio | 4,8 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only EXAONE-Deep-2.4B de LG AI Research, que incorpora un mecanismo de razonamiento explícito con etiquetas think (modo "thinking") antes de emitir la respuesta final. Sobre esa base, OctoReasoner aplica un ajuste fino con aprendizaje por refuerzo utilizando CISPO, un algoritmo de optimización de políticas implementado a través de la librería verl, sobre el dataset propio FinalMix3, compuesto por ejemplos de generación de código y razonamiento sobre código.

Los metadatos del Hub indican el uso de código personalizado (`custom_code`), lo que implica que la definición de la arquitectura no está incluida por defecto en transformers estándar y debe cargarse con `trust_remote_code=True` o con una versión de transformers que soporte EXAONE. No se dispone de datos sobre el número de tokens de entrenamiento, la composición detallada del dataset, la existencia de fases previas de SFT, DPO o RLHF, ni sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y de código en múltiples lenguajes de programación (según los tags del repositorio: `code`, `code-generation`, `code-reasoning`).
- Razonamiento explícito de múltiples pasos mediante etiquetas think antes de la respuesta final, heredado del modelo base EXAONE-Deep.
- Razonamiento sobre código: análisis de fragmentos, depuración y explicación guiada.
- Conversación multi-turno (tag `conversational`).
- Ajuste específico para código mediante refuerzo con CISPO sobre el dataset FinalMix3.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no confirmadas explícitamente en la informacion disponible, aunque el modo think del modelo base está orientado a razonamiento multi-paso.
- Capacidades multilingües: no disponible.
- Capacidades de visión, audio o multimodal: no disponibles (modelo exclusivamente de texto).

## Casos de uso

- Asistente de autocompletado y generación de código en IDE: el modelo puede integrarse vía API local (transformers o servidor compatible con OpenAI) para sugerir funciones completas o explicar código existente, aprovechando su tamaño de 2,4B que cabe en GPU de consumo.
- Depuración guiada en pipelines de revisión de código: el modo think permite pedir al modelo que razone sobre un fragmento con un error y produzca una explicación paso a paso antes de proponer el parche, útil como paso intermedio en revisores automáticos de pull requests.
- Generación de tests unitarios a partir de especificaciones: dado un módulo o una firma de función, el modelo puede generar esqueletos de pruebas; su licencia y tamaño lo hacen apto para entornos donde no se pueden desplegar modelos de 7B o superiores.
- Prototipado rápido de scripts de automatización: para tareas de scripting (procesado de ficheros, llamadas HTTP, parseo de datos) en entornos con una única GPU de 8-16 GB, el modelo ofrece un equilibrio entre calidad y coste de inferencia.
- Educación y formación en programación: el razonamiento explícito con etiquetas think permite mostrar al estudiante el proceso de resolución de un ejercicio antes de la solución final, si se procesa la salida para separar el bloque de razonamiento.
- Evaluación de pipelines de RL para código: al publicarse con el algoritmo CISPO y el dataset FinalMix3 documentados en los tags, sirve como referencia reproducible para investigadores que quieran comparar recetas de RL aplicadas a modelos pequeños de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en fp16/bf16 (aproximadamente 4,8 GB de pesos) se necesitan en torno a 6-7 GB de VRAM contando caché KV y overhead; con cuantización a 8 bits bajaría a unos 3,5-4 GB y a 4 bits a unos 2-2,5 GB, aunque el repositorio no publica versiones cuantizadas.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB) o H100; también cabe en GPUs de gama media como RTX 4070 Ti (12 GB) y, con cuantización, en RTX 3060 (12 GB) o incluso GPUs de 8 GB.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 8 GB de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) si se carga en bf16 o con cuantización dinámica.
- Opciones de despliegue: transformers (con `trust_remote_code=True` por el `custom_code`), vLLM si la arquitectura EXAONE está soportada en la versión usada, TGI con soporte de código personalizado, y llama.cpp/Ollama solo si se convierte manualmente a GGUF (no se publican GGUF oficiales).
- Latencia y throughput estimados: no disponible; al ser un modelo de 2,4B, en una RTX 4090 se esperarían decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OctoReasoner/EXAONE-Deep-2.4B-CodeGen-RL | 2,4B | No disponible | Razonamiento + código con RL (CISPO) | EXAONE (other) | Gated en Hugging Face, 11 descargas |
| LGAI-EXAONE/EXAONE-Deep-2.4B (modelo base) | 2,4B | No disponible en esta ficha | Razonamiento general con modo think | EXAONE | Público en Hugging Face |
| Qwen2.5-Coder-3B | 3,1B | 32.768 tokens | Generación de código | Apache 2.0 | Público en Hugging Face |
| DeepSeek-Coder-1.3B | 1,3B | 16.384 tokens | Generación de código | DeepSeek License | Público en Hugging Face |

Nota: los datos de los modelos comparables provienen de conocimiento general y no de la información proporcionada en esta búsqueda; verifíquense en sus respectivas model cards antes de citarlos.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que impide su descarga automática en pipelines de CI sin credenciales.
- Licencia EXAONE: la licencia de LG AI Research tiene condiciones específicas de uso comercial que deben revisarse antes de desplegar el modelo en producción; no es una licencia permisiva tipo Apache 2.0.
- Requiere código personalizado (`custom_code`): es necesario usar `trust_remote_code=True` o una versión de transformers con soporte EXAONE, lo que puede complicar el despliegue en entornos con restricciones de seguridad.
- Sin datos de benchmarks: no hay evaluación publicada de MMLU, HumanEval, GSM8K ni de rendimiento en código, por lo que no se puede verificar la mejora atribuida al ajuste con CISPO frente al modelo base.
- Sin datos de idiomas: no se especifica qué idiomas soporta el modelo; el modelo base EXAONE está orientado principalmente a coreano e inglés, pero no hay confirmación para este fine-tune.
- Riesgo de alucinación: como todo modelo generativo de 2,4B, puede inventar APIs, funciones o comportamientos de librerías; el modo think no elimina este riesgo.
- Baja adopción: 11 descargas y 0 likes indican que el modelo no ha sido ampliamente evaluado por la comunidad; conviene hacer pruebas propias antes de usarlo.
- Composición del dataset FinalMix3 no documentada: no se detalla si contiene código con licencias restrictivas ni si se filtró por calidad, lo que plantea dudas sobre el cumplimiento en entornos comerciales.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas que requieran ventanas largas sin verificarlo en la model card del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OctoReasoner/EXAONE-Deep-2.4B-CodeGen-RL
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-2.4B
- Dataset de entrenamiento: https://huggingface.co/datasets/OctoReasoner/FinalMix3
- Libreria verl (framework de RL): no se proporciona URL en la informacion disponible
- Repositorio/articulo sobre CISPO: no se proporciona URL en la informacion disponible
- Paper o blog de EXAONE-Deep: no se proporciona URL en la informacion disponible
