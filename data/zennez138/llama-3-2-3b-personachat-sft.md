# zennez138/Llama-3.2-3B-PersonaChat-SFT

## Resumen

Llama 3.2 3B PersonaChat SFT es un ajuste fino supervisado (SFT) de Llama 3.2 3B Base, publicado por zennez138, orientado a mantener una persona consistente en conversaciones multi-turno según el corpus PersonaChat. El modelo hereda la arquitectura transformer densa de 3B parámetros de Llama 3.2 y añade una plantilla ChatML con tokens especiales para separar sistema, usuario y asistente.

Se publican checkpoints independientes por idioma (inglés y alemán) y por semilla de entrenamiento (42, 123 y 1337), con pesos en FP32 de aproximadamente 12,85 GB por checkpoint, pensados para cargarse en BF16 en GPU. El modelo está disponible en la librería transformers con pesos safetensors y licencia llama3.2, y su interés radica en ofrecer un punto de partida reproducible para investigación sobre personalidad, consistencia de rol y evaluación de chat con personas explícitas.

La ficha se basa exclusivamente en la model card y en los metadatos del repositorio; no se han publicado benchmarks ni datos de entrenamiento detallados (número de tokens, composición del dataset o uso de RLHF/DPO).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2 3B Base), ajuste fino SFT |
| Parametros totales | 3B (modelo base: meta-llama/Llama-3.2-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No especificada en la model card; el ejemplo de inferencia trunca a `max_position_embeddings - 64` (heredado de Llama 3.2 3B) |
| Tipos de cuantizacion | No se documentan cuantizaciones publicadas; los pesos se almacenan en FP32 y se recomienda cargar en BF16 |
| Idiomas soportados | Inglés (en) y alemán (de); turco anunciado como pendiente |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (`model.safetensors` por subcarpeta), más ficheros de configuración y tokenizer |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.2 3B Base, un transformer autoregresivo denso de 3B parámetros, y se somete a un ajuste fino supervisado completo (full SFT) sobre el corpus PersonaChat. Para inglés se emplea `bavard/personachat_truecased` y para alemán `zennez138/personachat_german`. El autor publica tres semillas por idioma (42, 123 y 1337) para permitir comparaciones de reproducibilidad, y anuncia que el turco se añadirá más adelante.

Los checkpoints utilizan la plantilla ChatML guardada junto con un tokenizer ampliado con tokens especiales. La evaluación de generación libre descrita en la model card procesa cada turno de forma independiente respecto al historial original, usando como máximo las diez últimas intervenciones y sin respuestas candidatas. El entorno de entrenamiento declarado es Transformers 5.8.1 y PyTorch 2.7.0. No se detallan el volumen de tokens de entrenamiento, la composición exacta del dataset ni el uso de técnicas de alineación adicionales como RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y alemán con una persona explícita definida en el mensaje de sistema (`Persona: ...` en inglés, `Persönlichkeit: ...` en alemán).
- Mantenimiento de rol y consistencia de personalidad en diálogos multi-turno, condicionado a las últimas diez intervenciones del historial.
- Soporte de plantilla ChatML con tokens especiales (`<|im_start|>`, `<|im_end|>`, `<|eot_id|>`, `<|start_header_id|>`) para separar roles.
- Generación determinista mediante decodificación greedy, reproducible fijando la revisión del repositorio.
- Capacidades generales heredadas del modelo base Llama 3.2 3B (comprensión y generación de texto); no se documentan capacidades específicas de tool calling, agentes, visión o audio en la model card.
- No se documenta modo de razonamiento extendido (thinking mode) ni etiquetas think especiales.

## Casos de uso

- Investigación sobre consistencia de personalidad: evaluar cómo de estable es una persona definida en el prompt a lo largo de turnos, aprovechando los checkpoints por semilla para medir variabilidad entre entrenamientos.
- Prototipado de chatbots con rol fijo: desplegar un asistente con una persona concreta (por ejemplo, un personaje con aficiones y antecedentes definidos) usando la plantilla ChatML y el token de sistema.
- Evaluación comparativa de datasets de PersonaChat: servir como línea base SFT reproducible frente a otros ajustes sobre el mismo corpus en inglés o alemán.
- Generación de diálogos sintéticos para aumento de datos: producir respuestas coherentes con una persona dada para construir corpus de conversación etiquetados por rol.
- Experimentos de reproducibilidad en SFT: comparar semillas 42, 123 y 1337 para estudiar el impacto de la inicialización aleatoria en el comportamiento conversacional.
- Investigación multilingüe inglés-alemán: estudiar la transferencia de un mismo procedimiento de ajuste entre dos idiomas con datasets paralelos de persona.
- Pruebas de inferencia en GPU de gama media: al ser un modelo de 3B parámetros en BF16, es viable en tarjetas consumer para experimentación académica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: los pesos se almacenan en FP32 (aproximadamente 12,85 GB por checkpoint) y la model card recomienda cargar en BF16, lo que reduce el peso a unos 6-7 GB; a ello se suma la caché KV del contexto.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM en BF16 para contextos moderados; A100, H100 o RTX 4090 ofrecen margen amplio para contextos largos y batching.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en BF16 (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16 GB, RTX 4070 y superiores); en FP32 requeriría aproximadamente 13 GB o más.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoTokenizer` y `AutoModelForCausalLM` y `dtype=torch.bfloat16`); no se documentan recetas para vLLM, llama.cpp, Ollama o TGI, aunque al ser safetensors compatible con transformers podría adaptarse.
- Latencia y throughput estimados: no disponible.
- Consideración de almacenamiento: el repositorio ocupa 38,6 GB debido a los múltiples checkpoints en FP32 (inglés y alemán, tres semillas cada uno); descargar solo la subcarpeta necesaria (`en/seed_42`, `de/seed_42`, etc.).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama 3.2 3B PersonaChat SFT | 3B | Heredado de Llama 3.2 3B (no detallado) | SFT sobre PersonaChat (en/de) | llama3.2 | Hugging Face (zennez138) |
| meta-llama/Llama-3.2-3B (base) | 3B | El del modelo base | Modelo base generalista | llama3.2 | Hugging Face (Meta) |
| meta-llama/Llama-3.2-3B-Instruct | 3B | El del modelo base | Instrucciones generales | llama3.2 | Hugging Face (Meta) |
| Otros SFT de PersonaChat | no disponible | no disponible | SFT específico de persona | variable | no disponible |

## Limitaciones y advertencias

- La propia model card advierte de que las salidas pueden repetirse, contradecir la persona definida o contener errores factuales.
- Al ser un ajuste sobre PersonaChat, el modelo está especializado en conversación con persona y puede degradar su comportamiento en tareas generales respecto al modelo base o al Instruct.
- Contexto efectivo limitado: la evaluación de generación libre descrita usa como máximo las diez últimas intervenciones, y el ejemplo trunca a `max_position_embeddings - 64`.
- Idiomas: solo inglés y alemán; el turco está anunciado pero no disponible. No hay evidencia de buen rendimiento en castellano.
- Riesgo de alucinación y sesgos heredados del modelo base Llama 3.2 3B y del corpus PersonaChat; no se documenta mitigación específica.
- Licencia llama3.2: el uso comercial está sujeto a la licencia de Llama 3.2 y a la política de uso recogida en `LICENSE.txt` y `USE_POLICY.md` del repositorio; es necesario revisar ambas antes de producción.
- Es un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay validación externa publicada.
- Repositorio grande (38,6 GB) por los múltiples checkpoints en FP32; conviene descargar únicamente la subcarpeta y fijar la revisión (commit) para reproducibilidad.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/zennez138/Llama-3.2-3B-PersonaChat-SFT
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Dataset inglés: https://huggingface.co/datasets/bavard/personachat_truecased
- Dataset alemán: https://huggingface.co/datasets/zennez138/personachat_german
- Licencia y política de uso: ficheros `LICENSE.txt` y `USE_POLICY.md` en el repositorio de Hugging Face
