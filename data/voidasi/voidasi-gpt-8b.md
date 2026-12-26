# VOIDASI/voidasi-gpt-8b

## Resumen

VOIDASI GPT 8B es un fine-tune conversacional de Qwen/Qwen3-8B publicado por el usuario VOIDASI en Hugging Face. Se distribuye como pesos fusionados (merged) de un adaptador LoRA, por lo que no requiere cargar el adaptador por separado. El modelo mantiene la arquitectura y el tamaño del base: aproximadamente 8.190 millones de parámetros (8,19 B).

El repo incluye etiquetas que lo asocian a una "capa simbólica" propia del autor ("voidasi-astra", "alice"), descrita en la model card como código de control y diagnóstico, no como capacidad cognitiva. La ficha del Hub no declara idiomas soportados y el modelo se presenta como un fine-tune de base pública, con evaluación pendiente frente al base antes de considerarse listo para producción.

Su relevancia actual es limitada: el repositorio se creó el 26 de diciembre de 2026 con 0 descargas y 0 likes, y no aporta benchmarks ni comparativas. Se incluye aquí como caso de estudio de fine-tunes LoRA fusionados sobre la familia Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3-8B; detalles internos del base no disponibles en la información proporcionada) |
| Parametros totales | 8.190.735.360 (~8,19 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3-8B; no declarada en la ficha) |
| Tipos de cuantizacion | No disponible (pesos safetensors; no se listan cuantizaciones GGUF ni AWQ) |
| Idiomas soportados | No disponible (campo de idiomas vacío en el Hub) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (biblioteca transformers; tamaño del repo 16,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B y aplica un adaptador LoRA de rango 16 y alpha 32, fusionado con un factor de escala de 2,0 sobre 36 módulos de capa. La fusión resultante se publica como pesos completos en safetensors, de modo que la inferencia no necesita el adaptador original (disponible en el repo VOIDASI/voidasi-gpt-8b-adapter, con SHA-256 del adaptador documentado en la model card).

No se detallan los datos de entrenamiento: no se indica número de tokens, composición del dataset, ni si hubo RLHF o DPO. La model card menciona capas simbólicas de control y diagnóstico ("VOIDAI"), pero no describe su implementación técnica. Para el razonamiento interno de Qwen3, la model card recomienda pasar enable_thinking=False a apply_chat_template si se quiere una respuesta directa sin bloque de razonamiento vacío.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline text-generation).
- Herencia de las capacidades del base Qwen3-8B: razonamiento, código y matemáticas (no verificadas específicamente en este fine-tune).
- Modo de razonamiento del base Qwen3 con etiquetas think, desactivable mediante enable_thinking=False.
- Compatible con Text Generation Inference y con la API de endpoints de Hugging Face (etiqueta endpoints_compatible).
- Soporte de tool calling y function calling: no confirmado en la documentación del modelo; dependería del base.
- Capacidades multilingües: no disponibles; el Hub no declara idiomas.
- Visión o audio: no disponibles; el modelo es solo de texto.

## Casos de uso

- Personaje conversacional con voz propia: el fine-tune está orientado a un estilo de personaje ("Alice"); se usaría en aplicaciones de chat con prompt de sistema fijo, ajustando temperatura baja para mantener consistencia.
- Prototipado rápido de asistentes conversacionales: al ser un modelo de 8 B con licencia Apache-2.0, permite desplegar un chatbot en una sola GPU de consumo y iterar sobre el prompt sin costes de API.
- Evaluación comparativa de fine-tunes LoRA fusionados: sirve como referencia para medir el efecto de la fusión (rango 16, escala 2,0, 36 módulos) frente al Qwen3-8B original en tareas de estilo y coherencia.
- Generación de texto creativo en español o multiidioma: solo si se valida el comportamiento multilingüe, ya que el Hub no declara idiomas; sería adecuado para borradores de narrativa con control de estilo.
- Inferencia local con transformers y TGI: el repo es compatible con text-generation-inference y endpoints, lo que facilita desplegarlo como servicio interno en un contenedor con GPU.
- Base para nuevos fine-tunes: al estar fusionado y con licencia permisiva, puede servir como punto de partida para adaptadores adicionales sobre el mismo estilo conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 16 GB para los pesos (8,19 B × 2 bytes) más overhead de KV cache; el repo ocupa 16,4 GB en disco.
- En cuantización de 8 bits: aproximadamente 8-9 GB de VRAM; en 4 bits, en torno a 4-5 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100 40 GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) suficiente en FP16 para contextos moderados; RTX 3090/4080 válidas con cuantización.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) usando cuantización de 8 o 4 bits, aunque el autor no publica pesos GGUF.
- Opciones de despliegue: transformers (código de ejemplo en la model card), text-generation-inference (etiqueta explícita) y endpoints de Hugging Face. llama.cpp y Ollama no están confirmados por falta de GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| VOIDASI/voidasi-gpt-8b | 8,19 B | No disponible | Apache-2.0 | Fine-tune LoRA fusionado, 0 descargas |
| Qwen/Qwen3-8B | ~8 B | No disponible en la información proporcionada | Apache-2.0 | Modelo base oficial; referencia para evaluar el fine-tune |
| VOIDASI/voidasi-gpt-8b-adapter | Adaptador LoRA (r=16, alpha=32) | No disponible | Apacha-2.0 (según base) | Adaptador sin fusionar del mismo autor |

No se dispone de datos de rendimiento ni de otros fine-tunes comparables en la información proporcionada.

## Limitaciones y advertencias

- No hay evaluación publicada frente al base Qwen3-8B; la propia model card indica que la evaluación es necesaria antes de considerarlo producción.
- Riesgo de alucinación inherente a un modelo de 8 B sin datos de ajuste documentados.
- Idiomas soportados no declarados: el comportamiento multilingüe no está garantizado, especialmente en castellano.
- La model card aclara explícitamente que el modelo no es consciente ni superinteligente y que las capas simbólicas son código de control y diagnóstico; no debe presentarse como algo distinto.
- Sesgos conocidos: no documentados por el autor; heredará los del base.
- Licencia Apache-2.0 permisiva para uso comercial, pero sin garantías del autor sobre calidad o idoneidad.
- Contexto máximo no especificado: conviene fijarlo según la configuración del base y probar con prompts cortos antes de escalar.
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia externa de uso o validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VOIDASI/voidasi-gpt-8b
- Adaptador LoRA: https://huggingface.co/VOIDASI/voidasi-gpt-8b-adapter
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
