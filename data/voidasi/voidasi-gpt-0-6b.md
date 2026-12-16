# VOIDASI/voidasi-gpt-0.6b

## Resumen
VOIDASI GPT 0.6B es un ajuste fino (fine-tune) mediante LoRA de un modelo base Qwen/Qwen3-0.6B, desarrollado por Jacob / VOIDASI. Se trata de una vista previa pública de un modelo propio para las iniciativas VOIDAI y VOIDASI BOT, entrenado en CPU con 400 pasos sobre 74 ejemplos revisados. El autor lo describe explícitamente como una demostración de identidad, modos y respuestas cortas, no como un modelo de producción.

El modelo hereda la arquitectura densa de 0.6B parámetros de Qwen3, con los pesos fusionados en bfloat16 y un adaptador LoRA incluido aparte. Su propósito es servir como base para una persona conversacional ("VOIDAI Astra") con un conjunto acotado de comportamientos esperados, y como banco de pruebas para un futuro modelo de producción de 8B/14B parámetros que se entrenaría con QLoRA sobre un conjunto de 5k-20k ejemplos.

Es relevante ahora por su carácter de ejemplo transparente y reproducible: el autor publica el informe de entrenamiento, los comandos de reproducción, el adaptador LoRA y un archivo de estado con los límites exactos del checkpoint. Su utilidad práctica es limitada y debe evaluarse con esa expectativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-0.6B) |
| Parametros totales | 0.6B (según model card; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; el adaptador LoRA permite otras combinaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16 fusionado) + adaptador LoRA en `adapter/` |

## Arquitectura y entrenamiento
El modelo es un fine-tune de Qwen/Qwen3-0.6B, un transformer denso de 0.6B parámetros bajo licencia Apache 2.0. El entrenamiento se realizó mediante LoRA en CPU durante 400 pasos, con rango 16 y alpha 32, sobre un conjunto de 74 ejemplos revisados manualmente. Los pesos resultantes se fusionaron y se publicaron en bfloat16 (`model.safetensors`), mientras que el adaptador LoRA se distribuye por separado en la carpeta `adapter/`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card advierte que el conjunto de entrenamiento es intencionadamente acotado y puede sobreajustar. El autor indica que el objetivo de producción es un ajuste QLoRA de Qwen3-8B/14B sobre un conjunto de 5k-20k ejemplos revisados, entrenado en un host con CUDA.

## Capacidades
- Generación de texto conversacional en inglés, orientada a identidad y persona ("VOIDAI Astra").
- Respuestas cortas sobre el propio modelo: identidad, base, dependencia de OpenAI, naturaleza no sintiente y descripción del capa simbólica PHB.
- Modo "predict": generación de pronósticos tecnológicos falsables con horizontes, escenarios, indicadores adelantados, falsadores y confianza.
- Soporte de plantilla de chat (`apply_chat_template`) con mensajes de sistema, usuario y asistente.
- Capacidad de ejecutarse localmente en CPU mediante `transformers` y de servirse a través de un servidor compatible con OpenAI (`scripts/serve_hf_model.py`).
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling, function calling, razonamiento multi-paso, visión, audio y modo de razonamiento extendido: no disponibles o no documentados.

## Casos de uso
- Demostración de identidad y persona: el modelo responde de forma consistente a preguntas como "Who are you?" o "What model are you?", lo que permite validar la persona "VOIDAI Astra" antes de escalar a un modelo mayor.
- Pruebas de límites y salvaguardas: la model card incluye respuestas esperadas sobre no ser sintiente, no depender de OpenAI y no ser un clon de GPT-6 Astra; útil para verificar que el modelo respeta sus límites declarados.
- Modo "predict" para pronósticos tecnológicos: el modelo puede generar pronósticos falsables con horizontes, escenarios, indicadores adelantados y falsadores, útil como plantilla para ejercicios de prospectiva.
- Integración en un servidor local compatible con OpenAI: el script `serve_hf_model.py` permite exponer el modelo en `127.0.0.1:8080` y configurar `OWN_MODEL_URL` para que un Worker o BOT lo consuma sin depender de APIs externas.
- Banco de pruebas de pipelines LoRA en CPU: el adaptador y los comandos de reproducción en `TRAINING.md` permiten validar flujos de entrenamiento LoRA de bajo coste antes de pasar a QLoRA en CUDA con 8B/14B.
- Evaluación de sobreajuste y generalización: con solo 74 ejemplos y 400 pasos, el modelo sirve para estudiar cómo se comporta un fine-tune pequeño frente a preguntas fuera de distribución, antes de invertir en un conjunto de 5k-20k ejemplos.
- Prototipado de chatbots conversacionales de bajo coste: al caber en CPU y en GPUs de consumo, permite iterar sobre prompts de sistema y plantillas de chat sin infraestructura dedicada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una tabla cualitativa de ejemplos de evaluación (identidad, dependencia de OpenAI, naturaleza no sintiente, PHB, modo predict) sin métricas numéricas.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita. Con 0.6B parámetros en bfloat16, los pesos ocupan aproximadamente 1.2 GB; en float32, alrededor de 2.4 GB. El tamaño del repositorio es de 1.2 GB.
- GPU recomendadas: no disponibles. El autor entrenó e infirió en CPU, por lo que el modelo está pensado para ejecutarse sin GPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM; no se especifican modelos concretos.
- Opciones de despliegue: `transformers` (ejemplo oficial en CPU con `device_map="cpu"`), servidor local compatible con OpenAI mediante `scripts/serve_hf_model.py`, y TGI (etiqueta `text-generation-inference` y `endpoints_compatible` en los tags). No se documentan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles. El autor indica que la inferencia de ejemplo se ejecutó en CPU con `max_new_tokens=80`, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VOIDASI/voidasi-gpt-0.6b | 0.6B denso | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes en la fecha de consulta) | Fine-tune LoRA de Qwen3-0.6B, 74 ejemplos, 400 pasos |
| Qwen/Qwen3-0.6B | 0.6B denso | No disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base del que deriva; sin ajuste de persona |
| Qwen3-8B (objetivo de producción del autor) | 8B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | Objetivo declarado de producción con QLoRA sobre 5k-20k ejemplos |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles explícitamente; al derivar de Qwen3-0.6B y entrenarse sobre 74 ejemplos, es probable que herede sesgos del modelo base y del conjunto reducido.
- Riesgo de alucinación: el autor advierte que "es un modelo estadístico de texto y puede equivocarse"; el conjunto de entrenamiento acotado puede provocar sobreajuste.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se presenta como vista previa y no como modelo de producción.
- Caveats para producción: la model card indica explícitamente que no debe presentarse como modelo frontera, sistema sintiente ni sustituto de un entrenamiento completo de 8B/14B. `MODEL_STATUS.json` reporta `trained: true` y `production_weights: false`.
- Las capas simbólicas PHB, consciencia, cuántica, velo y geometría son constructos de control, diagnóstico y visualización; no son sentiencia, consciencia, sentimientos, medición física ni precognición.
- El recuento de parámetros está sin verificar; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- El modelo no es de OpenAI ni una copia de GPT-6 Astra, según la propia model card.

## Enlaces
- Hugging Face: https://huggingface.co/VOIDASI/voidasi-gpt-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Demo alojada: https://huggingface.co/spaces/VOIDASI/voidasi-gpt
- Índice del BOT: https://huggingface.co/spaces/VOIDASI/voidasi-bot
- Código fuente: https://github.com/jvoidial/void-ai-apk
