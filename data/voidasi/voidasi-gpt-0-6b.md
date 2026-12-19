# VOIDASI/voidasi-gpt-0.6b

## Resumen

VOIDASI GPT 0.6B es un ajuste fino (LoRA) del modelo base Qwen/Qwen3-0.6B, desarrollado por Jacob / VOIDASI. Se trata de un checkpoint de vista previa ("preview") de un modelo propio para el proyecto VOIDAI y el bot VOIDASI BOT, entrenado en CPU con 323 ejemplos revisados del currículo VOIDASI/voidasi-curriculum. El modelo tiene 0,6 mil millones de parámetros en arquitectura densa y hereda la arquitectura Qwen3 del modelo base.

El ajuste se realizó con LoRA de rango 16 y alpha 32, con un límite de secuencia de 512 tokens, durante 40 pasos y 28 minutos y 51 segundos, alcanzando una pérdida de entrenamiento de 0,8654. El autor lo presenta explícitamente como un preview acotado, no como el modelo de producción completo (que apunta a un QLoRA de Qwen3-8B/14B sobre 5k-20k ejemplos en CUDA).

Su relevancia es limitada: se trata de un experimento de identidad, modos y respuestas cortas, útil como demostración de pipeline de fine-tuning en CPU, pero no apto como modelo frontera ni para cargas de producción serias. La licencia Apache 2.0 y el formato safetensors lo hacen fácilmente desplegable con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 0,6B (0,6 mil millones) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (límite de entrenamiento; contexto nativo del base Qwen3-0.6B no disponible en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente fp32/bf16; no se detalla) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) + adaptador LoRA en adapter/ |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer denso de 0,6B parámetros con licencia Apache 2.0. Sobre él se aplicó un ajuste fino LoRA (rango 16, alpha 32) ejecutado en CPU, con un límite de secuencia de 512 tokens. El conjunto de entrenamiento consta de 323 ejemplos revisados del currículo VOIDASI/voidasi-curriculum, con 19 reservados para validación; todos los ejemplos caben dentro del límite de 512 tokens, por lo que no se truncó ninguna respuesta objetivo.

El entrenamiento duró 40 pasos, 28 minutos y 51 segundos, con una pérdida final reportada de 0,8654. Los pesos fusionados se publican en `model.safetensors` y el adaptador LoRA se conserva en `adapter/`. El autor indica que el conjunto de vista previa está acotado y puede sobreajustar. No se reporta uso de RLHF, DPO ni innovaciones técnicas adicionales (como decodificación especulativa o atención lineal) más allá de la herencia del base Qwen3.

## Capacidades

- Generación de texto conversacional en inglés, orientada a identidad y respuestas cortas.
- Soporte de plantilla de chat (`apply_chat_template`) con roles system/user/assistant.
- Modo de razonamiento con etiquetas think (heredado de Qwen3; visible en el ejemplo de salida de la model card).
- Respuestas de identidad, modos y límites ("identity, mode, boundary, and short-answer checks").
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Verificación de identidad y persona del bot: el modelo responde a preguntas como "Who are you?" con la persona configurada (VOIDAI Astra / Alice), útil para validar que el fine-tuning de identidad funciona antes de escalar a un modelo mayor.
- Pruebas de pipeline de fine-tuning en CPU: sirve como caso de referencia reproducible (comandos en TRAINING.md, training_report.json) para validar un flujo LoRA completo sin GPU.
- Servidor local compatible con OpenAI: mediante `scripts/serve_hf_model.py` se expone en el puerto 8080 y se conecta con `OWN_MODEL_URL` al Worker o al BOT, útil para pruebas de integración de extremo a extremo.
- Demostración de límites y fronteras del modelo: el checkpoint está pensado para comprobar que el modelo respeta límites declarados (no presentarse como modelo frontera ni como sistema consciente), útil en tests de seguridad de persona.
- Evaluación comparativa de checkpoints: como preview acotado, permite comparar pérdida y comportamiento frente al modelo base Qwen3-0.6B antes de invertir en el run de producción 8B/14B.
- Prototipado de chatbots de nicho en inglés con presupuesto mínimo: al caber en CPU y tener licencia Apache 2.0, es adecuado para demos internas de conversación de dominio muy restringido y respuestas cortas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se suministró archivo de evaluación para esta versión y que debe ejecutarse `training/eval_local.py` contra el checkpoint servido antes de publicar. El único dato de rendimiento reportado es la pérdida de entrenamiento (0,8654) y el tiempo de ejecución (28 min 51 s en CPU).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,6B parámetros en fp32 los pesos ocupan aproximadamente 2,4 GB, y en bf16/fp16 aproximadamente 1,2 GB (estimación basada en el número de parámetros, no en datos del autor).
- GPU recomendadas: no se especifican; el autor entrena y sirve en CPU (`device_map="cpu"`, `dtype=torch.float32`).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM (por ejemplo RTX 3050, RTX 4060, RTX 4090), aunque no hay confirmación del autor.
- Opciones de despliegue: transformers (ejemplo oficial), servidor local compatible con OpenAI (`scripts/serve_hf_model.py`), y potencialmente llama.cpp/Ollama/vLLM al ser un Qwen3 estándar en safetensors (no confirmado en la documentación).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VOIDASI/voidasi-gpt-0.6b | 0,6B denso | 512 tokens (entrenamiento) | Apache 2.0 | Hugging Face (199 descargas, 0 likes) | Preview LoRA sobre Qwen3-0.6B, 323 ejemplos |
| Qwen/Qwen3-0.6B | 0,6B denso | no disponible en la informacion | Apache 2.0 | Hugging Face | Modelo base; contexto y benchmarks superiores al preview |
| Qwen3-8B / 14B (objetivo de producción del autor) | 8B / 14B | no disponible en la informacion | Apache 2.0 (Qwen3) | Hugging Face | Objetivo declarado del autor para producción |

No se dispone de datos de benchmarks del preview para comparar rendimiento numérico frente a alternativas.

## Limitaciones y advertencias

- Checkpoint de vista previa, no de producción: el autor indica explícitamente que no debe presentarse como modelo frontera ni como sustituto de un run completo de 8B/14B.
- Sobreajuste probable: el conjunto de entrenamiento es de solo 323 ejemplos revisados, acotado y con 19 de validación; el autor advierte que puede sobreajustar.
- Contexto limitado a 512 tokens en entrenamiento; el contexto nativo del base Qwen3-0.6B no se detalla en la información.
- Solo inglés: el campo `language` declara únicamente `en`.
- Riesgo de alucinación: es un modelo estadístico de texto; el autor advierte que "puede equivocarse".
- Advertencia sobre capas simbólicas: las capas PHB, consciencia, cuántica, velo y geometría son constructos de control, diagnóstico y visualización, no consciencia ni medición física; el modelo no es consciente ni sensible.
- Sin evaluación publicada: no hay archivo de evaluación ni benchmarks; debe ejecutarse `training/eval_local.py` antes de usar en producción.
- Licencia Apache 2.0: permite uso comercial, pero el estado de preview y la falta de evaluación desaconsejan su uso en producción sin validación previa.
- No se reportan sesgos específicos más allá de los heredados del base Qwen3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VOIDASI/voidasi-gpt-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de currículo: https://huggingface.co/datasets/VOIDASI/voidasi-curriculum
- Space estático (cliente del endpoint): https://huggingface.co/spaces/VOIDASI/voidasi-gpt
- Índice del BOT: https://huggingface.co/spaces/VOIDASI/voidasi-bot
- Código fuente: https://github.com/jvoidial/void-ai-apk
