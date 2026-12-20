# SLT-AI/SLT-0.8B-0.2B-MOE-safetensors

## Resumen

SLT-0.8B-0.2B-MoE (Round 4, v4) es un checkpoint experimental en formato Safetensors de un modelo de lenguaje bilingüe (ruso/inglés) con arquitectura Mixture-of-Experts, desarrollado por SLT-AI. Cuenta con 802,6 millones de parámetros totales y aproximadamente 0,2 mil millones activos por token, lo que lo sitúa en la categoría de modelos pequeños con activación dispersa. Deriva de un MoE podado basado en Phi-3.5-MoE-0.8B-A0.2B y ha pasado por cuatro rondas de ajuste completo (full fine-tuning, sin LoRA/PEFT).

El modelo emplea el tokenizador de Phi-3.5 de 32k tokens y un formato de chat tipo Phi-3.5 con terminador de turno `<|end|>` (id 32007) y `eos_token_id` 32000. Su relevancia actual es limitada: se trata de un checkpoint de investigación publicado explícitamente como no apto para producción, cuyo interés radica en documentar el proceso de entrenamiento y servir de base para experimentación, evaluación o conversión a otros formatos.

El autor advierte que, en pruebas manuales, el modelo solo responde de forma coherente a saludos cortos; falla en aritmética, preguntas factuales, razonamiento, seguimiento de instrucciones y autoidentificación. En ruso tiende a colapsar en plantillas de saludo y en inglés produce fragmentos de frase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Phi-3.5-MoE-0.8B-A0.2B (podada); transformer con capas MoE, `custom_code` en transformers |
| Parametros totales | 802.577.728 (~802,6M) |
| Parametros activos | ~0,2B por token |
| Longitud de contexto | 1024 tokens en entrenamiento (contextos mayores no probados); tokenizador de 32k |
| Tipos de cuantizacion | No disponible en este repo (safetensors en precisión completa); el autor remite a la variante GGUF para cuantizaciones listas para usar |
| Idiomas soportados | Inglés (en) y ruso (ru) |
| Licencia | MIT |
| Formato de pesos | Safetensors (checkpoint de precisión completa) + config.json + tokenizer; existe variante GGUF separada |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura Mixture-of-Experts podada, descendiente de Phi-3.5-MoE-0.8B-A0.2B. La cadena de desarrollo pasa por Round 1 (v1), Round 3 y Round 4 (v4), siendo cada etapa un ajuste completo de todos los parámetros, sin técnicas de adaptación como LoRA o PEFT. El checkpoint usa configuración con `rope_parameters` (LongRoPE), con campos `short_mscale`/`long_mscale` que el pipeline de entrenamiento inserta si faltan en el `config.json` en FP16.

El entrenamiento de la ronda 4 se realizó durante 2 épocas y 1130 pasos, con tasa de aprendizaje 1,5e-5 y schedule coseno, batch efectivo de 32 (4 × 8 de acumulación de gradiente) y longitud máxima de secuencia de 1024 tokens (los ejemplos más largos se descartaron, no se truncaron). La pérdida se calculó solo sobre los turnos del asistente (tokens de prompt enmascarados). Los datos combinan un conjunto propio de diálogos RU/EN limpiado, una porción de `HelioAI/Claude-Fable-5-5500x` y `Jackrong/Claude-opus-4.7-TraceInversion-5000x`; de los conjuntos externos solo se usaron las respuestas finales, descartando las trazas de razonamiento. Se registró `train_loss` de 4,3410 y `val_loss` de 4,1182 (no comparable con v1 porque el conjunto de validación cambió e incluye datos externos). El prompt de sistema usado en entrenamiento fue "You are a helpful bilingual assistant.".

## Capacidades

- Generación de texto conversacional en inglés y ruso, limitada en la práctica a saludos y respuestas muy cortas.
- Formato de chat tipo Phi-3.5 con tokens especiales `<|system|>`, `<|user|>`, `<|assistant|>` y terminador `<|end|>` (id 32007).
- No se ha observado capacidad fiable de razonamiento, aritmética, conocimiento factual ni seguimiento de instrucciones.
- No hay soporte documentado de tool calling, function calling ni uso como agente.
- No hay capacidades multimodales (visión, audio) ni modo de razonamiento extendido documentado.
- Capacidad multilingüe limitada a RU/EN; el tokenizador de Phi-3.5 fragmenta el cirílico en muchos tokens pequeños, lo que encarece el ruso en contexto y dificulta el aprendizaje.

## Casos de uso

- Experimentación en investigación sobre MoE pequeños: el checkpoint sirve como punto de partida para estudiar dinámicas de enrutamiento y activación dispersa con ~0,2B parámetros activos, dado que el autor lo publica como material de investigación.
- Fine-tuning posterior en `transformers`: al incluir pesos safetensors, config y tokenizador, es adecuado como base para ajustes adicionales en tareas concretas RU/EN, siempre partiendo de la advertencia de que el modelo base es débil.
- Evaluación comparativa de checkpoints: útil para medir el efecto de las rondas de full fine-tuning (v1 → v3 → v4) con métricas propias, ya que se documentan pérdidas de entrenamiento y validación.
- Conversión a otros formatos: el repo permite convertir los pesos a GGUF u otros formatos; el autor ya publica una variante GGUF separada para `llama.cpp`, Ollama y LM Studio.
- Pruebas de tokenización y coste en ruso: sirve para ilustrar el impacto del tokenizador Phi-3.5 en cirílico (fragmentación en tokens pequeños) en experimentos de longitud de contexto.
- Demostración educativa de formato de chat y tokens de parada: el ejemplo de quickstart documenta el manejo de `eos_token_id` doble (32000 y 32007), útil como referencia didáctica sobre generación con `transformers`.
- No se recomienda su uso en atención al cliente, generación de código, análisis factual ni ningún escenario de producción, dado que el propio autor lo declara no apto para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo reporta métricas de entrenamiento: `train_loss` 4,3410 y `val_loss` 4,1182, además de observaciones cualitativas de pruebas manuales (saludos correctos; fallo en aritmética, hechos y autoidentificación).

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,6 GB para los pesos (el repo ocupa 1,6 GB) más overhead de activaciones y caché KV; cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU vía GGUF.
- Cabe en consumer GPU: sí, en la práctica totalidad de GPUs actuales, y en CPU mediante cuantización GGUF.
- Opciones de despliegue: `transformers` (formato safetensors de este repo); `llama.cpp`, Ollama y LM Studio mediante la variante GGUF `SLT-AI/SLT-0.8B-0.2B-MOE-GGUF`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SLT-0.8B-0.2B-MoE (v4) | 802,6M totales / ~0,2B activos | 1024 tokens en entrenamiento | Experimental; solo saludos fiables | MIT | Hugging Face (safetensors y GGUF) |
| Phi-3.5-MoE-0.8B-A0.2B (base podada) | ~0,8B totales / ~0,2B activos | No disponible en la información proporcionada | No disponible | No disponible en la información proporcionada | Referenciado como base del linaje |
| Phi-3.5-mini | No disponible en la información proporcionada | No disponible | No disponible | MIT (según conocimiento general, no verificado aquí) | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estos modelos; la comparativa se limita a parámetros, contexto y licencia según la información proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental: el autor lo declara explícitamente no apto para producción.
- Débil en matemáticas, conocimiento factual, razonamiento, seguimiento de instrucciones y autoidentificación.
- En ruso tiende a colapsar en plantillas de saludo; en inglés produce fragmentos de frase.
- Token de parada: `eos_token_id` es 32000, pero el fin de turno es `<|end|>` (32007); hay que incluir ambos en `eos_token_id` o usar cadenas de parada para evitar que la generación continúe.
- Aviso de `rope_parameters`: la configuración usa LongRoPE; no editar los campos rope a mano y esperar posibles avisos según la versión de `transformers`.
- Contexto entrenado de 1024 tokens; no se han probado contextos mayores.
- El tokenizador Phi-3.5 de 32k fragmenta el cirílico en muchos tokens pequeños, encareciendo el ruso en contexto.
- Sin ajuste de seguridad ni evaluación más allá de pruebas manuales.
- Licencia MIT: permite uso comercial, pero el estado experimental desaconseja cualquier despliegue en producción.
- Riesgo elevado de alucinación y respuestas incoherentes fuera de saludos.

## Enlaces

- Modelo en Hugging Face (safetensors): https://huggingface.co/SLT-AI/SLT-0.8B-0.2B-MOE-safetensors
- Variante GGUF: https://huggingface.co/SLT-AI/SLT-0.8B-0.2B-MOE-GGUF
- Modelo base referenciado: SLT-AI/Phi-3.5-MoE-0.8B-A0.2B-Working-Smart-FT-GGUF (enlace no proporcionado en la información disponible)
- Datasets externos citados: HelioAI/Claude-Fable-5-5500x y Jackrong/Claude-opus-4.7-TraceInversion-5000x (enlaces no proporcionados en la información disponible)
