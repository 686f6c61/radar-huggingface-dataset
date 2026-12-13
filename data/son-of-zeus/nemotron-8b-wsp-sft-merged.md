# Son-Of-Zeus/Nemotron-8B-WSP-SFT-Merged

## Resumen

Nemotron-8B-WSP-SFT-Merged es un modelo de lenguaje de 8.190.735.360 parámetros publicado por el usuario Son-Of-Zeus en el Hub de Hugging Face. Se trata de un ajuste fino supervisado (SFT) del modelo nvidia/Nemotron-Orchestrator-8B, orientado a una tarea muy específica: la programación en el espacio de pesos (weight-space programming) sin retropropagación a través de la red objetivo. Es decir, el modelo aprende a inspeccionar redes neuronales, probar ediciones directas de pesos y calcular pesos de reemplazo sin necesidad de gradientes.

El modelo se entrenó con la herramienta Halo para la White Circle Halo Competition, combinando el modelo base de NVIDIA (en la revisión 26df4b9aad5abdc5b7871ee4c71063ce888feb26) con el segundo epoch de un adaptador LoRA de SFT v3. El resultado es un modelo intermedio que produce código Python como salida, pensado para ser combinado posteriormente con un adaptador GRPO v4 para la versión final presentada a la competición.

Por su naturaleza, es un modelo de nicho: no es un asistente generalista, sino una herramienta especializada en manipulación de pesos de redes neuronales. Su relevancia radica en explorar técnicas de programación sin gradientes (gradient-free) aplicadas a modelos de lenguaje, un área emergente dentro de la investigación en IA. La información pública disponible es limitada y no se han publicado resultados de benchmarks ni detalles exhaustivos sobre composición del dataset o idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, según tags del Hub) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no es MoE según los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no confirmadas) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA License (license: other, license_name: nvidia) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de nvidia/Nemotron-Orchestrator-8B, un transformer de 8.190 millones de parámetros cuyos tags del Hub lo asocian a la familia Qwen3. Sobre esa base se aplicó un ajuste fino supervisado (SFT) con un adaptador LoRA de rango 64 y alpha 128, semilla 42 y tasa de aprendizaje 0,0001, guardado en el paso 106. El entrenamiento se realizó con la herramienta Halo y utilizó 885 ejemplos guionizados, con una división de validación del 5 %.

La receta de entrenamiento corresponde al archivo editor/wsp_py/jobs/sft_orchestrator_wsp_py_v3.yaml del proyecto Halo. El objetivo del SFT es enseñar al modelo a inspeccionar redes objetivo, probar ediciones directas de pesos y calcular pesos de reemplazo sin retropropagación a través de la red objetivo. El dataset utilizado es Son-Of-Zeus/halo-wsp-py-v4. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases de RLHF o DPO en esta variante (el autor menciona un adaptador GRPO v4 separado para la versión final).

## Capacidades

- Generación de código Python especializado en manipulación de pesos de redes neuronales.
- Inspección de redes objetivo (análisis de capas y parámetros).
- Cálculo de pesos de reemplazo sin retropropagación (gradient-free weight editing).
- Razonamiento multi-paso orientado a tareas de programación en el espacio de pesos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Edición directa de pesos en modelos preentrenados: el modelo genera scripts Python que localizan capas concretas y calculan nuevos valores de pesos sin necesidad de reentrenar, útil para experimentación en investigación.
- Investigación en programación sin gradientes: sirve como base para estudiar técnicas de weight-space programming en entornos controlados, dado que su SFT está específicamente orientado a esta tarea.
- Automatización de experimentos de sustitución de pesos: permite generar código que reemplaza tensores de un modelo por otros calculados, agilizando pruebas de ablación.
- Punto de partida para el adaptador GRPO v4: el autor indica que la versión final de la competición se obtiene cargando el adaptador GRPO v4 sobre estos pesos, por lo que este modelo actúa como base intermedia en un pipeline de entrenamiento por fases.
- Docencia y divulgación sobre manipulación de pesos: útil para demostrar de forma práctica cómo se inspeccionan y modifican redes neuronales sin backpropagation.
- Prototipado en competiciones de IA: adecuado para participantes en la White Circle Halo Competition que necesiten un modelo base ya ajustado a la tarea del certamen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 20-24 GB de VRAM.
- VRAM estimada en cuantización de 8 bits: en torno a 8-9 GB; en 4 bits: en torno a 4-5 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: A100 (40/80 GB), H100, L40S para despliegue en fp16; RTX 4090 (24 GB) para fp16 ajustado o cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con fp16 o cuantización, y en GPUs de 16 GB con cuantización de 8 bits o inferior.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible); vLLM, llama.cpp u Ollama no confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-8B-WSP-SFT-Merged | 8,19 B | no disponible | SFT para weight-space programming | NVIDIA License | Hugging Face |
| nvidia/Nemotron-Orchestrator-8B | ~8 B | no disponible | Modelo base orquestador | NVIDIA License | Hugging Face |
| Son-Of-Zeus/Nemotron-8B-Weight-Space-Programming | ~8 B | no disponible | Adaptador GRPO v4 sobre la misma base | NVIDIA License | Hugging Face |
| Son-Of-Zeus/Nemotron-8B-WSP-SFT | ~8 B | no disponible | Adaptador LoRA SFT epoch 2 | NVIDIA License | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: no es un asistente generalista; su utilidad fuera de la manipulación de pesos de redes neuronales es limitada.
- Riesgo de alucinación: al generar código Python que modifica pesos, cualquier error puede corromper modelos objetivo; el autor recomienda ejecución aislada sin credenciales.
- Seguridad: la model card advierte explícitamente de usar ejecución en sandbox sin acceso a credenciales, dado que el modelo produce código ejecutable.
- Licencia: se aplica la NVIDIA License a los pesos de NVIDIA y sus derivados; es necesario revisar el archivo LICENSE para restricciones de uso comercial.
- Idiomas: no se ha documentado qué idiomas soporta; probablemente esté optimizado para inglés técnico, pero no está confirmado.
- Contexto: no se ha publicado la longitud de contexto soportada.
- Datos de entrenamiento limitados: solo 885 ejemplos guionizados, lo que puede limitar la generalización a tareas fuera de la distribución de entrenamiento.
- Sin benchmarks: no hay evidencia publicada de rendimiento que permita comparar objetivamente con alternativas.
- Estado del modelo: es un modelo intermedio; el autor indica que la versión final requiere cargar el adaptador GRPO v4 sobre estos pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Son-Of-Zeus/Nemotron-8B-WSP-SFT-Merged
- Modelo base: https://huggingface.co/nvidia/Nemotron-Orchestrator-8B
- Adaptador GRPO v4: https://huggingface.co/Son-Of-Zeus/Nemotron-8B-Weight-Space-Programming
- Adaptador SFT epoch 2: https://huggingface.co/Son-Of-Zeus/Nemotron-8B-WSP-SFT
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/Son-Of-Zeus/halo-wsp-py-v4
- Demo interactiva y writeup: https://halotrifecta.lovable.app/
- Repositorio Halo: https://github.com/whitecircle/halo
