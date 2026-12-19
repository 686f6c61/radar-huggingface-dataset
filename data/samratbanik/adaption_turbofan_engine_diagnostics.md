# samratbanik/adaption_turbofan_engine_diagnostics

## Resumen

`samratbanik/adaption_turbofan_engine_diagnostics` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen3-4B-Base`, especializado en diagnóstico de motores turbofán. Lo publica el usuario de Hugging Face `samratbanik` y se ha entrenado con SFT (supervised fine-tuning) mediante la plataforma AutoScientist de Adaption Labs, según la model card.

El adaptador no es un modelo independiente: requiere cargar el base Qwen3-4B-Base y aplicar los pesos LoRA (o fusionarlos con `merge_and_unload()`). El repositorio ocupa aproximadamente 0,5 GB y los pesos del adaptador se guardan en FP32 a partir de los pesos maestros, sin cuantización. El entrenamiento se realizó en BF16 con precisión mixta, con rango LoRA 64 y alpha 128 sobre los módulos de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`).

Su relevancia es acotada: se trata de un experimento de ajuste de dominio sobre un modelo de 4B, con 0 descargas y 0 likes en el momento de la consulta, y sin benchmarks publicados en la información disponible. Resulta útil como ejemplo reproducible de pipeline LoRA/SFT con AutoScientist y como base para tareas de diagnóstico técnico en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base Qwen3-4B-Base; el adaptador LoRA añade pesos adicionales de rango 64) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3-4B-Base; no se especifica en la ficha) |
| Tipos de cuantizacion | Adaptador guardado en FP32 sin cuantizar; el base puede cuantizarse por separado (no se documenta en la ficha) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `other` (no se detalla el texto de la licencia) |
| Formato de pesos | Safetensors (PEFT/LoRA); librería `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-4B-Base`, un transformer decoder-only de 4B parámetros. El ajuste es un LoRA con rango `r=64`, `lora_alpha=128`, `lora_dropout=0.05`, aplicado a los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento es SFT en formato chat, con 3 épocas, learning rate 5e-5, scheduler coseno (`scheduler_num_cycles=0.5`), warmup ratio 0.05, weight decay 0.01, `max_grad_norm=1`, `min_lr_ratio=0.1` y `train_on_inputs=false`. Se realizaron 5 evaluaciones (`n_evals=5`). Los pesos entrenables se mantienen como maestros FP32 y el adaptador se guarda directamente en FP32, sin cuantización; el entrenamiento se ejecuta en BF16 con precisión mixta.

Los datos de entrenamiento son 5.790 filas de datos adaptados con la siguiente distribución por dominio: ciencia (34 %), tecnología (14 %), análisis de datos y visualización (11 %), transporte (10 %), how-to (8 %), educación académica (8 %), matemáticas (6 %), código (3 %), corporate-business (3 %) y escritura/edición/comunicación (3 %). La model card menciona evaluación en un conjunto de test held-out in-distribution y en un conjunto más amplio específico de dominio para medir generalización, pero no publica cifras numéricas.

## Capacidades

- Generación de texto en inglés orientada a diagnóstico técnico de motores turbofán y dominios afines (ciencia, tecnología, transporte, análisis de datos).
- Razonamiento técnico y respuesta a preguntas de dominio, heredado del base Qwen3-4B-Base y ajustado con SFT en formato chat.
- Soporte de conversación multi-turno en formato de mensajes `role`/`content` (según el ejemplo de uso de la model card).
- Capacidad de fusión del adaptador con el base (`merge_and_unload()`) para inferencia más rápida.
- No se documenta soporte explícito de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Diagnóstico asistido de motores turbofán: el adaptador responde consultas técnicas sobre fallos, mantenimiento y sintomatología de motores, aprovechando el ajuste SFT sobre datos de transporte y ciencia.
- Asistente interno de mantenimiento aeronáutico: se integra en un chatbot de soporte para técnicos que consultan procedimientos y diagnósticos en inglés, con el base Qwen3-4B-Base como motor de lenguaje.
- Análisis de informes técnicos: el modelo puede resumir y explicar informes de diagnóstico de motores a partir de texto estructurado, dado su entrenamiento en dominios de ciencia, tecnología y análisis de datos.
- Generación de documentación técnica: redacción de fichas, procedimientos y notas de mantenimiento en inglés, apoyándose en la distribución de datos de how-to y escritura técnica.
- Prototipo de evaluación de pipelines LoRA/SFT: sirve como referencia reproducible para equipos que quieran replicar un flujo AutoScientist con PEFT sobre Qwen3-4B-Base.
- Clasificación y extracción de información de dominio: el adaptador puede usarse para etiquetar o extraer entidades de informes de motores, aunque no se documenta una tarea específica de clasificación.
- Base para fine-tuning adicional: al ser un adaptador LoRA pequeño (0,5 GB), se puede combinar o continuar entrenando con datos propios de una flota o fabricante concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona evaluaciones en un test held-out in-distribution y en un test de dominio más amplio, e incluye imágenes (`training-metrics.png`, `win-rates.png`), pero no se proporcionan cifras numéricas ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, el base Qwen3-4B-Base en BF16 requiere del orden de 8-10 GB de VRAM para pesos y overhead de inferencia; el adaptador LoRA añade una cantidad pequeña de memoria adicional.
- GPU recomendadas: no especificadas en la ficha. Por tamaño del base, cabría en GPUs consumer de gama alta (por ejemplo, RTX 4090 de 24 GB) y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU consumer: previsiblemente sí en GPUs con 12-24 GB en BF16 o cuantizado, aunque no se documenta oficialmente.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` + `accelerate` con `pipeline("text-generation")`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador LoRA, sería necesario fusionarlo con el base antes de usar motores que no soporten PEFT nativamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros adaptadores ni con modelos de la misma categoría. Como referencia estructural, el modelo base es Qwen3-4B-Base, pero no se aportan datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Licencia `other`: no se detalla el texto de la licencia, por lo que el uso comercial requiere revisar los términos exactos antes de adoptarlo en producción.
- Solo inglés: el adaptador está etiquetado como `en`; no hay evidencia de capacidades multilingües.
- Requiere el modelo base: no es un modelo autónomo; hay que cargar `Qwen/Qwen3-4B-Base` y aplicar o fusionar el adaptador.
- Riesgo de alucinación: como cualquier modelo de lenguaje de 4B ajustado con SFT, puede generar respuestas plausibles pero incorrectas en diagnósticos técnicos; se recomienda validación humana en contextos críticos (aeronáutica, mantenimiento).
- Sin benchmarks publicados: no hay métricas objetivas que respalden el rendimiento en la tarea de diagnóstico de turbofán.
- Sesgos de dominio: el entrenamiento se distribuye entre varios dominios (ciencia 34 %, tecnología 14 %, etc.), por lo que la especialización real en turbofán puede ser menor de lo que sugiere el nombre.
- Adopción mínima: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.
- Datos de entrenamiento limitados: 5.790 filas es un volumen reducido para un ajuste de dominio robusto.
- Contexto: no se documenta la longitud de contexto efectiva del adaptador; dependerá de la del base y de cómo se haya entrenado.

## Enlaces

- Hugging Face: https://huggingface.co/samratbanik/adaption_turbofan_engine_diagnostics
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Adaption Labs: https://adaptionlabs.ai
