# Yahrykay/Qwen2.5-1.5B-Vortex-Tune

## Resumen
Qwen2.5-1.5B Vortex-Tune es un ajuste fino (fine-tune) de Qwen2.5-1.5B-Instruct publicado por el usuario Yahrykay en Hugging Face. No se trata de un modelo entrenado desde cero: conserva la arquitectura y los pesos de Qwen2.5, un transformer denso de 1.540 millones de parámetros desarrollado por Alibaba Cloud, y le añade un adaptador QLoRA entrenado sobre un conjunto reducido de diálogos en inglés y ruso.

El objetivo declarado es dotar al modelo base de una "voz" de asistente estilo Vortex: respuestas concisas, directas y honestas sobre su propia naturaleza de ajuste de 1.5B. El ajuste no aporta conocimiento fáctico nuevo, solo modifica estilo, formato y respuestas típicas en conversación breve.

Su relevancia es limitada pero ilustrativa: el repositorio apenas suma 0 descargas y 0 likes en el momento de la consulta, y el modelo es un caso práctico de cómo entrenar un adaptador LoRA con hardware consumer muy modesto (una GTX 1650 Ti con 2,8 GB de VRAM pico). Resulta útil como ejemplo reproducible de pipeline QLoRA de bajo coste y como asistente compacto para despliegue local.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2 (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros totales | Aproximadamente 1.540 millones (1.54B) |
| Parametros activos | No aplica: no es MoE |
| Longitud de contexto | No disponible de forma explícita en la información; el entrenamiento usó un límite de 768 tokens |
| Tipos de cuantizacion | Entrenado en 4-bit NF4 con doble cuantización (bitsandbytes); pesos fusionados en fp16; cuantizaciones GGUF/AWQ no disponibles |
| Idiomas soportados | Inglés (en) y ruso (ru) declarados; el modelo base Qwen2.5-Instruct es multilingüe, aunque el ajuste solo se entrenó con esos dos idiomas |
| Licencia | Apache 2.0 (heredada del base) |
| Formato de pesos | safetensors: modelo fusionado en la raíz del repo (fp16) y adaptador LoRA en `lora-adapter/` |

## Arquitectura y entrenamiento
El modelo es un transformer denso de 1,54B parámetros, heredado íntegramente de Qwen2.5-1.5B-Instruct (revisión `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`). El único cambio es un adaptador QLoRA con rango 16, alpha 32 y dropout 0.05 aplicado sobre todas las proyecciones lineales (q, k, v, o, gate, up y down), con 18,46 millones de parámetros entrenables (2,04% de los 907,1M considerados en el cálculo del autor). El entrenamiento se hizo con el base cuantizado en 4-bit NF4 con doble cuantización y cálculo en fp16, usando AdamW con scheduler coseno, lr 0,0002, batch efectivo de 8 (1 por dispositivo × acumulación de gradientes 8), 2 épocas y 180 pasos globales. La pérdida final fue 1,182 y el entrenamiento completo duró 63 minutos en una NVIDIA GeForce GTX 1650 Ti con 2,8 GB de VRAM pico. El adaptador se fusionó posteriormente en los pesos base en fp16.

Los datos de entrenamiento son 717 diálogos: 559 en inglés (78,0%) y 158 en ruso (22,0%). Por origen, 328 son diálogos sintéticos escritos para el proyecto (45,7%), 254 provienen del subconjunto inglés de `databricks/databricks-dolly-15k` (35,4%) y 135 de `HuggingFaceH4/ultrachat_200k` (subconjunto inglés en streaming de `train_sft`, 18,8%). El preprocesado incluyó filtros de idioma inglés/ruso, filtrado de rechazos y spam de enlaces, deduplicación, límites de longitud mínimo y máximo, y un tope de 768 tokens. La proporción multi-turno es de 157 diálogos de dos turnos frente a 560 de un solo turno; la longitud media en tokens es 176,3, el p95 503 y el máximo 743. No hubo continuación de preentrenamiento ni destilación de conocimientos, y el ajuste se aplicó solo a los tokens del asistente.

## Capacidades
- Generación de texto conversacional en inglés y ruso, con respuestas concisas y formato de asistente breve.
- Razonamiento básico y respuesta a preguntas generales, heredados del base Qwen2.5-1.5B-Instruct y no mejorados por el ajuste.
- Aceptación de conversaciones de uno o dos turnos; el entrenamiento cubrió 157 diálogos de dos turnos y 560 de un solo turno.
- No hay evidencia de capacidades mejoradas de tool calling, function calling ni agentes multi-paso; el ajuste no las introduce.
- No incluye modo de razonamiento explícito, visión, audio ni capacidades multimodales.
- Conciencia declarada de su propia identidad, aunque las pruebas cualitativas muestran descripciones imprecisas de sí mismo (por ejemplo, confunde términos de cuantización con nombres de modelos).

## Casos de uso
- Asistente conversacional local en inglés o ruso: pensado para ejecutarse en equipos con poca VRAM (el propio autor entrenó con 2,8 GB pico) y ofrecer respuestas breves de tipo chat en entornos sin GPU de gran capacidad.
- Prototipado de chatbots de dominio acotado: dado que el ajuste modifica estilo y formato, sirve como plantilla para crear asistentes con una voz concreta sobre Qwen2.5-1.5B sin reentrenar el base.
- Ejemplo reproducible de pipeline QLoRA: el repositorio documenta datos, hiperparámetros, semilla (42) y SHA-256 de los pesos fusionados (`1979a5a4...`), lo que lo hace útil como referencia didáctica de ajuste fino de bajo coste.
- Generación de respuestas cortas en aplicaciones de chat con latencia baja: 1,54B parámetros permiten inferencia rápida en CPU o GPU consumer, adecuada para respuestas de un turno.
- Evaluación comparativa de estilo (Vortex vs base): útil para experimentos que midan cómo un LoRA pequeño cambia el tono y formato de las respuestas sin alterar el conocimiento.
- Despliegue en entornos con GPU de gama baja: al ser un modelo de 1,5B en fp16 con opciones de cuantización, cabe en tarjetas de 4-8 GB para uso experimental.
- Base para adaptadores adicionales: el adaptador incluido en `lora-adapter/` puede servir como punto de partida para nuevos ajustes específicos sin tocar los pesos del base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor solo aporta una prueba cualitativa ("smoke test") con decodificación greedy en 4-bit NF4 sobre cinco prompts (saludos en inglés y ruso, identidad y una pregunta sobre el espacio), sin métricas cuantitativas ni comparación con otros modelos. No se deben inferir puntuaciones de MMLU, HumanEval, GSM8K u otros benchmarks a partir de estos datos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia del entrenamiento, el pico fue de 2.866 MB en 4-bit NF4 con la GTX 1650 Ti (adaptador r=16, batch 1, secuencia 768).
- GPU recomendadas: no especificadas por el autor. El entrenamiento se realizó en NVIDIA GeForce GTX 1650 Ti; el modelo base de 1,5B es compatible con GPU consumer de gama media.
- Cabe en GPU consumer: sí, tanto la GTX 1650 Ti (usada para entrenar) como tarjetas con 4-8 GB de VRAM son suficientes para inferencia en 4-bit o fp16, según el repo (3,2 GB).
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (endpoints compatibles según tags) y formatos derivados no confirmados; vLLM, llama.cpp u Ollama no aparecen en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B Vortex-Tune | ~1,54B (fine-tune LoRA) | No especificado (entrenado con tope de 768 tokens) | No disponible (solo pruebas cualitativas) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes (diciembre de 2026) |
| Qwen2.5-1.5B-Instruct | ~1,54B | No disponible en esta ficha | No disponible | Apache 2.0 | Hugging Face, modelo base oficial de Alibaba Cloud |
| Otros fine-tunes comunitarios de Qwen2.5-1.5B | Variable | No disponible | No disponible | Apache 2.0 o similar | No disponible en la información proporcionada |

La única comparativa rigurosa posible es frente a su propio base, Qwen2.5-1.5B-Instruct: misma arquitectura, mismos pesos de partida y misma licencia, con la diferencia de un adaptador QLoRA entrenado sobre 717 diálogos. No hay modelos comparables adicionales documentados en la información disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados por el autor; los datos incluyen filtrado de rechazos y spam de enlaces, pero no se reportan análisis de sesgo.
- Riesgo de alucinación: el ajuste no añade conocimiento fáctico nuevo; el modelo puede inventar datos, y las pruebas cualitativas muestran confusión sobre su propia identidad y sobre términos técnicos (por ejemplo, confunde QLoRA con nombres de modelos).
- Limitaciones de idioma: aunque Qwen2.5 es multilingüe, el ajuste solo se entrenó en inglés y ruso; otros idiomas heredan el comportamiento del base sin verificación.
- Limitación de contexto: el entrenamiento usó un tope de 768 tokens y los prompts más largos (máximo 743) no cubren ventanas extensas; la longitud de contexto efectiva no está confirmada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se especifica si el autor añade restricciones propias; no obstante, al ser un modelo con 0 descargas y 0 likes, el soporte y mantenimiento son mínimos.
- Caveat para producción: los pesos fusionados en fp16 y el adaptador en `lora-adapter/` requieren verificación de integridad (SHA-256 declarado: `1979a5a427893ce83824db57ca88f3dab494593e6662ae5688f2b5d4e558a9f7`); no se han publicado evaluaciones cuantitativas ni de seguridad.
- Calidad del ajuste: con solo 717 diálogos y 2 épocas, el efecto es estilístico y frágil; el autor señala explícitamente que no es un modelo entrenado desde cero ni distilado.

## Enlaces
- Hugging Face: https://huggingface.co/Yahrykay/Qwen2.5-1.5B-Vortex-Tune
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset databricks/databricks-dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset HuggingFaceH4/ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
