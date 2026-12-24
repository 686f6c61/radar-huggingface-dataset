# tuahashaikh/qwen2.5-0.5b-urdu-cpt

## Resumen

Qwen2.5-0.5B Urdu CPT es un modelo de lenguage de 0,5B de parámetros desarrollado por Muhammad Tuaha, Muhammad Hamza Faisal, Muhammad Shahzaib y Hassam Ali (proyecto académico del curso de LLMs de NUST, Islamabad) que parte de Qwen/Qwen2.5-0.5B y aplica un ajuste LoRA de preentrenamiento continuado (continued pretraining) sobre 15 millones de tokens con un 70% de texto web en urdu y un 30% de Wikipedia en inglés como replay. El adaptador resultante fue fusionado en los pesos, de modo que el repositorio contiene pesos estándar en safetensors listos para cargar con transformers.

Se trata de un **modelo base**, no un modelo de chat: continúa texto y no sigue instrucciones. Su importancia radica en que demuestra que un LoRA de bajo coste (459 pasos, 35,2M parámetros entrenables sobre una única GPU T4 de Kaggle en fp16) puede reducir drásticamente la perplejidad en urdu (de 13,39 a 5,79 en texto held-out) mientras apenas degrada el inglés (de 13,04 a 11,84), gracias al replay con Wikipedia. Es relevante como punto de partida para ajustes posteriores en tareas de generación en urdu o entornos bilingües urdu-inglés con recursos de hardware muy limitados.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con RoPE y kernels de atención estándar de la familia Qwen2 |
| Parámetros totales | No disponible en la model card (modelo base Qwen/Qwen2.5-0.5B de 0,5B; 35,2M parámetros LoRA entrenables, 7,1% del total) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la model card (longitud de empaquetado de entrenamiento: 1024 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | ur (urdu), en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter LoRA fusionado en los pesos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 (`qwen2`) de Qwen/Qwen2.5-0.5B, un transformer causal decoder-only con embeddings congelados durante el ajuste. El entrenamiento se realizó mediante LoRA con r=64, alpha=128 y dropout 0,05 aplicado a las siete proyecciones de atención y MLP (35,2M parámetros entrenables, 7,1% del total) y, a continuación, el adaptador se fusionó en los pesos base. Los datos consisten en 15M tokens empaquetados en secuencias de 1024 tokens: un 70% de texto web en urdu (rascado, limpiado y deduplicado con MinHash, no publicado) y un 30% de Wikipedia en inglés usada como replay para mitigar el olvido catastrófico del inglés.

El calendario fue breve: 1 época, 459 pasos, learning rate 2e-4 con decaimiento coseno, batch efectivo de 32 secuencias y entrenamiento en fp16 sobre una T4 de Kaggle. El autor comparó tres mezclas con el mismo presupuesto de 15M tokens (50%, 70% y 90% de urdu). La mezcla del 70% fue elegida como punto de partida para ajustes posteriores porque es un buen compromiso entre ganancia en urdu y pérdida en inglés. No se indica uso de RLHF, DPO ni SFT en esta fase.

## Capacidades

- Generación de texto en urdu e inglés mediante continuación de prefijos (modelo base, sin instrucciones).
- Modelado de lenguaje y perplejidad baja en urdu (5,79 frente a 13,39 de Qwen2.5-0.5B base en texto held-out).
- Mantenimiento del inglés tras el entrenamiento (perplejidad 11,84 frente a 13,04 base; mejora atribuida al replay con Wikipedia).
- Cero-shot de finalización de texto, generación de completados y evaluación de probabilidad de secuencias.
- No incluye modo de razonamiento (thinking), tool calling, function calling, visión, audio ni capacidades de agente.
- Capacidades multilingües limitadas a urdu e inglés según la model card.

## Casos de uso

- Punto de partida para SFT: usar este modelo base como inicialización en lugar de Qwen2.5-0.5B para ajustes supervisados en urdu, con la ventaja de que la gramática y el estilo urdu ya están aprendidos tras 15M tokens de preentrenamiento continuado.
- Completado de texto en urdu en producción de bajo coste: tareas de autocompletado o generación de párrafos en blogs y foros, donde un 0,5B cabe en CPU o GPU modesta y solo se requiere fluidez, no exactitud factual.
- Bilingüismo urdu-inglés en entornos educativos: ejercicios de generación de texto en asignaturas con material mixto, aprovechando que el modelo mantiene perplejidad de inglés comparable a la base (11,84 frente a 13,04).
- Dataset augmentation: generar continuaciones para construir corpora sintéticos en urdu en proyectos de investigación con presupuesto computacional reducido, usando la perplejidad medida como filtro de calidad.
- Evaluación de técnicas de continued pretraining: referencia reproducible para comparar LoRA frente a ajuste completo o para estudiar el efecto del ratio urdu/inglés en el olvido de idiomas.
- Despliegue en dispositivos periféricos: inferencia con llama.cpp o Ollama en portátiles o mini-PC con cuantización a 4 bits, útil para prototipos de traducción o completado offline en urdu.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Solo reporta perplejidad en texto held-out para tres mezclas de preentrenamiento frente al modelo base:

| Modelo | Perplejidad urdu (↓) | Perplejidad inglés (↓) |
|---|---|---|
| Qwen2.5-0.5B (base) | 13,39 | 13,04 |
| Mezcla 50% urdu | 6,12 | 11,56 |
| **70% urdu (este modelo)** | **5,79** | **11,84** |
| Mezcla 90% urdu | 5,53 | 12,33 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; en fp16 un modelo de 0,5B ronda los 1 GB de pesos, pero no se ha verificado el tamaño exacto.
- GPU recomendadas: cualquier GPU moderna consumer a partir de 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) es suficiente en principio para un 0,5B; no hay requisitos específicos publicados.
- Cabe en GPU consumer: sí, previsiblemente en modelos con 4 GB o más, aunque el dato no está confirmado en la model card.
- Opciones de despliegue: transformers (probado con `AutoModelForCausalLM` y `AutoTokenizer`), text-generation-inference (etiqueta del repositorio), endpoints compatibles; llama.cpp/Ollama no están documentados pero serían viables tras conversión a GGUF.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad | Rendimiento medido |
|---|---|---|---|---|---|---|
| tuahashaikh/qwen2.5-0.5b-urdu-cpt | ~0,5B (dato exacto no disponible; 35,2M LoRA entrenables) | No disponible | ur, en | apache-2.0 | Hugging Face | Perplejidad urdu 5,79 / inglés 11,84 |
| Qwen/Qwen2.5-0.5B | ~0,5B (base declarado) | No disponible en la información de esta ficha | en (multi según Qwen) | apache-2.0 | Hugging Face | Perplejidad urdu 13,39 / inglés 13,04 |
| tuahashaikh/qwen2.5-0.5b-urdu-en-chat | No disponible | No disponible | ur, en | apache-2.0 (según repo) | Hugging Face | No disponible |

No se dispone de otros modelos comparables en urdu de 0,5B documentados en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni soporta diálogo ni role-play sin ajuste posterior de SFT.
- Solo se ha entrenado con 15M tokens adicionales, por lo que el conocimiento factual sobre urdu es muy limitado; la fluidez gramatical no garantiza veracidad.
- Alucinación frecuente por el tamaño reducido (0,5B): el propio autor advierte de que se debe tratar la salida como texto fluido, no como información fiable.
- El corpus en urdu (web rascado) no se ha publicado; se desconoce su composición y posibles sesgos de dominio o temáticos.
- El replay con Wikipedia en inglés no cubre todos los dominios; el olvido catastrófico en inglés puede haber ocurrido fuera de ese registro.
- Licencia Apache 2.0 con las condiciones heredadas del modelo base; no hay restricciones adicionales documentadas, pero conviene revisar los términos de Qwen/Qwen2.5-0.5B antes de uso comercial.
- No hay datos publicados de cuantización, contexto máximo, latencia ni throughput, por lo que los despliegues en producción requieren benchmarking propio.
- No se han incluido evaluaciones de seguridad, sesgo ni toxicidad del contenido rascado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tuahashaikh/qwen2.5-0.5b-urdu-cpt
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Modelo de chat sobre este base: https://huggingface.co/tuahashaikh/qwen2.5-0.5b-urdu-en-chat
- Código y memoria del proyecto: https://github.com/TUAHASHAIKH/LLM-project
