# quachtohai/smollm2-1.7b-django-stage1-clean-lora

## Resumen

`quachtohai/smollm2-1.7b-django-stage1-clean-lora` es un adaptador LoRA (Low-Rank Adaptation) publicado en Hugging Face por el usuario quachtohai sobre el modelo base `HuggingFaceTB/SmolLM2-1.7B-Instruct`, desarrollado originalmente por Hugging Face. El adaptador se ha entrenado mediante SFT (supervised fine-tuning) con la librería TRL y se distribuye en formato PEFT, por lo que no contiene pesos completos del modelo, sino únicamente los tensores de bajo rango que deben combinarse con el modelo base en tiempo de carga. El nombre del repositorio sugiere un ajuste orientado al framework web Django, aunque la model card no documenta explícitamente el dataset ni el objetivo.

El modelo base SmolLM2-1.7B-Instruct es un transformer decoder-only de 1.700 millones de parámetros con una ventana de contexto de 8.192 tokens, entrenado por Hugging Face sobre un corpus de billones de tokens y afinado con instrucciones. Es un modelo compacto pensado para ejecutarse en hardware de consumo y en entornos con recursos limitados, lo que explica su popularidad como base para adaptaciones especializadas mediante LoRA.

La relevancia de esta ficha radica en que el adaptador se publica con una model card prácticamente vacía (plantilla sin rellenar), sin licencia declarada, sin idiomas documentados, sin métricas de evaluación y sin descripción del dataset de entrenamiento. Esto lo convierte en un artefacto experimental más que en un modelo listo para producción, y cualquier evaluador debe tratarlo con cautela hasta validar su comportamiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only SmolLM2-1.7B-Instruct |
| Parametros totales | No disponible (el adaptador LoRA es de bajo rango; el modelo base tiene 1.700 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (heredada del modelo base SmolLM2-1.7B-Instruct) |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base admite cuantizaciones GGUF/AWQ/GPTQ de la comunidad |
| Idiomas soportados | No disponible en la model card; el modelo base soporta principalmente ingles con capacidades multilingues limitadas |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango aplicado sobre el modelo SmolLM2-1.7B-Instruct, un transformer decoder-only con atención causal estándar, 1.700 millones de parámetros y 8.192 tokens de contexto. El entrenamiento se realizó mediante SFT con la librería TRL (versión de PEFT 0.22.0 citada en la model card), lo que implica un ajuste supervisado sobre pares instrucción-respuesta. El nombre del repositorio ("django-stage1-clean") sugiere una primera etapa de entrenamiento sobre datos filtrados relacionados con el framework Django, pero la model card no especifica el dataset, el número de tokens, la composición de los datos ni si se aplicaron técnicas de RLHF o DPO adicionales.

No se documentan hiperparámetros de entrenamiento (rank del LoRA, alpha, dropout, learning rate, precisión mixta), ni el número de pasos, ni el hardware utilizado. Tampoco se indica si el adaptador se ha fusionado con el modelo base o si debe cargarse por separado. La ausencia de esta información impide reproducir el entrenamiento o auditar la calidad del ajuste.

## Capacidades

- Generación de texto conversacional heredada del modelo base SmolLM2-1.7B-Instruct.
- Ajuste específico orientado (presumiblemente) a tareas relacionadas con el framework Django, aunque no documentado.
- Soporte de instrucciones en formato chat, ya que el modelo base es -Instruct.
- Capacidad multilingüe limitada, heredada del modelo base (predominantemente inglés).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso específico para este adaptador.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.
- No se documenta el uso de etiquetas think en la model card.

## Casos de uso

- Prototipado de asistentes para desarrollo web con Django: el adaptador podría emplearse para generar fragmentos de código, vistas, modelos o configuraciones de Django, aunque su calidad real no está validada y requiere evaluación previa.
- Experimentación académica con LoRA: sirve como ejemplo de adaptador PEFT de bajo rango sobre un modelo pequeño para estudiar técnicas de fine-tuning supervisado.
- Generación de código asistida en entornos con recursos limitados: al combinarse con el modelo base de 1.7B, puede ejecutarse en GPUs de consumo y usarse para autocompletar código Python/Django en editores.
- Base para un segundo stage de entrenamiento: el sufijo "stage1" sugiere que el autor planea continuar el ajuste; otros investigadores podrían reutilizarlo como punto de partida.
- Evaluación de riesgos de adaptadores no documentados: útil como caso de estudio sobre la importancia de model cards completas y licencias claras en el ecosistema Hugging Face.
- Docencia y demostraciones de PEFT: permite mostrar en un taller cómo cargar un adaptador LoRA con `peft` y `transformers` sobre un modelo base Instruct.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA pesa ~0,1 GB; el modelo base SmolLM2-1.7B-Instruct en FP16 requiere aproximadamente 3,4 GB de VRAM, y en cuantización de 4 bits (GGUF Q4) alrededor de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 del modelo base; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (por ejemplo, RTX 3050, RTX 4060, GTX 1660 con cuantización).
- Opciones de despliegue: `transformers` + `peft` para cargar el adaptador; `vLLM` y `TGI` si se fusiona el adaptador con el modelo base; `llama.cpp`/`Ollama` solo tras convertir el modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponibles para este adaptador concreto; para el modelo base de 1.7B en una RTX 4090 se esperan decenas de tokens por segundo, pero no hay mediciones publicadas para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| quachtohai/smollm2-1.7b-django-stage1-clean-lora | Adaptador LoRA sobre 1.7B | 8.192 | No disponible | safetensors (PEFT) | Hugging Face, 0 descargas |
| HuggingFaceTB/SmolLM2-1.7B-Instruct | 1.7B | 8.192 | Apache 2.0 | safetensors, GGUF | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 | Apache 2.0 | safetensors, GGUF | Hugging Face, muy popular |
| Llama-3.2-1B-Instruct | 1.2B | 131.072 | Llama 3.2 Community License | safetensors, GGUF | Hugging Face, muy popular |

El adaptador no aporta mejoras documentadas frente al modelo base y carece de licencia e idiomas declarados, lo que lo sitúa por debajo de las alternativas en términos de trazabilidad y listo para producción.

## Limitaciones y advertencias

- Model card sin rellenar: no hay información sobre dataset, hiperparámetros, evaluación ni uso previsto.
- Licencia no declarada: no se puede garantizar el uso comercial ni la redistribución del adaptador.
- Idiomas no documentados: se desconoce si el ajuste conserva las capacidades multilingües del modelo base o las degrada.
- Riesgo de alucinación y de sobreajuste al dominio Django: al ser un SFT de una sola etapa sobre datos no descritos, puede generar código incorrecto o inventar APIs.
- Sin benchmarks: no hay evidencia de mejora frente al modelo base; el adaptador podría incluso degradar el rendimiento general.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad.
- El nombre "clean" sugiere un filtrado de datos, pero no se documenta el criterio.
- Para producción, se recomienda evaluar el adaptador fusionado contra el modelo base en tareas reales antes de adoptarlo, y verificar la licencia con el autor.

## Enlaces

- Hugging Face: https://huggingface.co/quachtohai/smollm2-1.7b-django-stage1-clean-lora
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Paper de PEFT/LoRA citado en los tags (arXiv:1910.09700): https://arxiv.org/abs/1910.09700
- Librería PEFT: https://github.com/huggingface/peft
- Librería TRL: https://github.com/huggingface/trl
