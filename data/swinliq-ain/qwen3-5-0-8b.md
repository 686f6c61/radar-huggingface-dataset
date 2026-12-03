# SwinliQ-AIn/Qwen3.5-0.8B

## Resumen

Qwen3.5-0.8B es el modelo mas pequeno de la familia Qwen3.5, desarrollada por el equipo Qwen de Alibaba. Se trata de un modelo de lenguaje causal con codificador de vision, disenado para tareas multimodales de imagen-texto a texto, que integra desde el preentrenamiento tokens visuales y textuales (early fusion). Con 873 millones de parametros totales y una longitud de contexto nativa de 262.144 tokens, esta pensado para prototipado, ajuste fino especifico de tarea y experimentacion en investigacion.

La arquitectura combina capas de atencion lineal (Gated DeltaNet) con capas de atencion completa (Gated Attention) en un patron hibrido de 24 capas, ademas de una red feed-forward de 3.584 dimensiones intermedias. El modelo fue post-entrenado con tecnicas de aprendizaje por refuerzo a gran escala y soporta modo de razonamiento (thinking mode) y modo directo (non-thinking mode). Su escala reducida lo hace adecuado para entornos con recursos limitados y para servir como base de ajustes especializados.

La relevancia actual de este modelo radica en su combinacion de contexto extremadamente largo, capacidades multimodales y un tamano que cabe en GPU de consumo, algo poco habitual en modelos con vision integrada. Su licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de vision; hibrida Gated DeltaNet + Gated Attention |
| Parametros totales | 873.438.784 (0,8B) |
| Parametros activos | no disponible (no se especifica configuracion MoE para esta variante) |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | 201 idiomas y dialectos (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, KTransformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida con 24 capas organizadas en 6 bloques de 4 capas cada uno: tres capas de Gated DeltaNet (atencion lineal) seguidas de una capa de Gated Attention (atencion completa). La Gated DeltaNet usa 16 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128, mientras que la Gated Attention emplea 8 cabezas para Q y 2 para KV con dimension de cabeza 256 y RoPE de 64 dimensiones. La dimension oculta es 1024, el embedding de tokens es 248.320 (con padding) y la salida LM esta atada a dicho embedding. Incluye prediccion multi-token (MTP) entrenada con multiples pasos.

El entrenamiento combina preentrenamiento y post-entrenamiento con fusion temprana de tokens multimodales, alcanzando una eficiencia cercana al 100% respecto al entrenamiento solo de texto. Se aplico aprendizaje por refuerzo escalado en entornos con millones de agentes y distribuciones de tareas progresivamente complejas. La model card menciona paridad con Qwen3 en razonamiento, codigo, agentes y comprension visual, superando a los modelos Qwen3-VL en dichos benchmarks.

## Capacidades

- Generacion de texto y razonamiento en modo thinking y non-thinking.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Generacion de codigo y matematicas.
- Soporte de tool calling / function calling (compatible con endpoints).
- Razonamiento multi-paso y uso como agente.
- Capacidades multilingues amplias (201 idiomas y dialectos).
- Modo de razonamiento explicito con etiquetas think.
- Prediccion multi-token (MTP) para decodificacion especulativa.

## Casos de uso

- Prototipado rapido de asistentes multimodales: el modelo puede procesar imagenes y texto en una sola pasada gracias a su codificador de vision integrado, ideal para validar ideas sin grandes recursos.
- Ajuste fino para dominios especificos: su tamano de 0,8B permite reentrenar o aplicar LoRA en una sola GPU de consumo para tareas como clasificacion de documentos o extraccion de informacion.
- Atencion al cliente con contexto largo: los 262.144 tokens de ventana permiten gestionar conversaciones multi-turno extensas o hilos de soporte con historial completo.
- Analisis de documentos e imagenes: extraccion de datos de facturas, tickets o capturas combinando vision y texto.
- Generacion de codigo en pipelines de CI/CD: soporta tool calling y puede integrarse en flujos automatizados de revision o generacion de parches.
- Investigacion en eficiencia de arquitecturas hibridas: su combinacion de atencion lineal y completa sirve para estudiar el equilibrio entre rendimiento y coste computacional.
- Despliegue en dispositivos edge: al caber en GPU de consumo, puede ejecutarse en estaciones de trabajo locales para tareas de vision y texto sin conexion.

## Benchmarks y rendimiento

Resultados de la model card (modo non-thinking):

| Benchmark | Qwen3-4B-2507 | Qwen3-1.7B | Qwen3.5-2B | Qwen3.5-0.8B |
|---|---|---|---|---|
| MMLU-Pro | 69,6 | 40,2 | 55,3 | 29,7 |
| MMLU-Redux | 84,2 | 64,4 | 69,2 | 48,5 |
| C-Eval | 80,2 | 61,0 | 65,2 | 46,4 |

No se han publicado en la informacion disponible resultados de benchmarks de codigo (HumanEval), matematicas (GSM8K) ni vision para este modelo concreto.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 2-3 GB.
- En cuantizacion de 8 bits: alrededor de 1 GB de pesos; en 4 bits: unos 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100, H100 son validas. Cabe en GPU de consumo.
- Opciones de despliegue: Transformers, vLLM, SGLang, KTransformers, llama.cpp y Ollama (si se generan pesos GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro (non-thinking) | Licencia | Vision |
|---|---|---|---|---|---|
| Qwen3.5-0.8B | 0,8B | 262.144 | 29,7 | Apache 2.0 | Si |
| Qwen3.5-2B | 2B | no disponible | 55,3 | Apache 2.0 | Si |
| Qwen3-1.7B | 1,7B | no disponible | 40,2 | Apache 2.0 | No |
| Qwen3-4B-2507 | 4B | no disponible | 69,6 | Apache 2.0 | No |

El modelo se posiciona por debajo de sus hermanos mayores en rendimiento de lenguaje, pero ofrece vision integrada y contexto muy largo en un tamano mucho menor.

## Limitaciones y advertencias

- Rendimiento en benchmarks de conocimiento general claramente inferior a modelos de mayor tamano (MMLU-Pro 29,7).
- Riesgo de alucinacion inherente a modelos de escala reducida, especialmente en tareas de razonamiento complejo.
- Aunque soporta 201 idiomas, la calidad por idioma puede variar y no se detalla en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base y las condiciones de los datos de entrenamiento.
- El modo thinking puede incrementar la latencia y el consumo de tokens; para produccion conviene evaluar el modo non-thinking.
- No se especifican limitaciones de sesgo ni evaluaciones de seguridad en la informacion proporcionada.
- La fecha de creacion indicada (2026-12-01) es futura respecto a la fecha actual; verificar la vigencia de los artefactos.

## Enlaces

- Hugging Face: https://huggingface.co/SwinliQ-AIn/Qwen3.5-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
