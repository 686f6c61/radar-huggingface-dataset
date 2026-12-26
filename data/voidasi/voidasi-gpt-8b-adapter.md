# VOIDASI/voidasi-gpt-8b-adapter

## Resumen
VOIDASI GPT 8B Adapter es un adaptador LoRA de 43.646.976 parametros publicado por VOIDASI sobre el modelo base Qwen/Qwen3-8B, orientado a generacion de texto conversacional con una persona simbolica acotada denominada VOIDASI Astra o Alice. No es un modelo completo ni un checkpoint fusionado: se distribuye como adaptador PEFT que debe cargarse encima de Qwen3-8B (Apache-2.0) o fusionarse posteriormente en una GPU de 24-48 GB. El repositorio ocupa 0,8 GB e incluye adapter_model.safetensors de 174.655.536 bytes.

El adaptador se entreno con QLoRA en 4 bits empleando Unsloth y TRL SFT sobre 5.675 filas de entrenamiento y 233 de validacion, con 300 pasos, 0,90 epocas, longitud maxima de secuencia de 512 tokens y una perdida final de entrenamiento de 0,3186 en una Tesla T4. El corpus combina fuentes publicas bajo licencia (GSM8K, MBPP, SQuAD, MMLU, ARC-Challenge) con un pequeno conjunto propio de VOIDASI, documentado en VOIDASI/voidai-production-corpus.

Su relevancia actual es limitada y experimental: el propio autor lo marca como vista previa de adaptador, con evaluacion conductual pendiente y sin checkpoint fusionado publicado. Resulta interesante como ejemplo reproducible de un pipeline QLoRA de bajo coste (Colab gratuito) sobre Qwen3-8B, pero no como sustituto de un modelo afinado y validado en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3-8B; rango 16, alpha 32 |
| Parametros totales | 43.646.976 parametros entrenables del adaptador (el modelo base Qwen3-8B no es parte del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (longitud maxima de entrenamiento: 512 tokens) |
| Tipos de cuantizacion | entrenamiento y ejemplo de inferencia en 4 bits (bitsandbytes NF4, doble cuantizacion); el adaptador en si es safetensors en precision de entrenamiento |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (el corpus contiene fuentes CC-BY-SA-4.0 y CC-BY-4.0) |
| Formato de pesos | safetensors (adaptador PEFT: adapter_model.safetensors, 174.655.536 bytes) |

## Arquitectura y entrenamiento
El adaptador aplica LoRA de rango 16 y alpha 32 sobre los modulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj del transformer Qwen/Qwen3-8B. El entrenamiento se realizo con QLoRA de 4 bits usando Unsloth y TRL SFT, tomando como base de entrenamiento unsloth/Qwen3-8B-unsloth-bnb-4bit. Se ejecutaron 300 de 300 pasos, 0,90 epocas, con 5.675 filas de entrenamiento y 233 de validacion, longitud maxima de secuencia de 512 y perdida final de 0,3186, todo en una Tesla T4 de Colab gratuito.

El corpus mezcla conjuntos publicos bajo licencia (GSM8K, MBPP, SQuAD, MMLU, ARC-Challenge) con un pequeno conjunto propio de VOIDASI, referencia VOIDASI/voidai-production-corpus. No se documentan etapas de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El autor indica que el adaptador se entreno con una persona simbolica acotada y que en inferencia deben aplicarse el system prompt de VOIDASI y la plantilla de chat de Qwen3; el adaptador no sustituye al motor VOIDASI, sus modos, el almacen de continuidad ni las rutas Worker.

## Capacidades
- Generacion de texto conversacional en el estilo de la persona VOIDASI Astra / Alice, siempre que se aplique el system prompt y la plantilla de chat de Qwen3.
- Resolucion de problemas aritmeticos y de razonamiento de tipo escolar o de opcion multiple, dado que el corpus incluye GSM8K, MMLU y ARC-Challenge.
- Generacion de codigo en Python a partir de descripciones, por la presencia de MBPP en el corpus.
- Respuesta a preguntas sobre texto, por la inclusion de SQuAD.
- Hereda del modelo base Qwen3-8B las capacidades generales del mismo (generacion, codigo, matematicas, multilingue y tool calling), aunque no hay evaluacion publicada que acredite su conservacion tras el ajuste.
- Soporte de modo razonamiento: no disponible de forma verificada para el adaptador; depende del modelo base y de la plantilla de chat.
- Capacidades de agente, vision, audio y multimodalidad: no disponibles.

## Casos de uso
- Prototipado de personajes conversacionales: el adaptador permite experimentar con una persona fija sobre Qwen3-8B aplicando el system prompt VOIDASI y la plantilla de chat de Qwen3, sin entrenar desde cero.
- Investigacion reproducible de QLoRA de bajo coste: sirve como plantilla para reproducir un pipeline Unsloth + TRL SFT en una T4 gratuita con 300 pasos, 5.675 filas y longitud maxima de 512.
- Evaluacion comparativa de adaptadores PEFT: permite medir el efecto de un LoRA de rango 16 sobre Qwen3-8B en tareas de MMLU, GSM8K o MBPP, los mismos dominios del corpus.
- Generacion asistida de codigo en entornos de desarrollo internos: el corpus de MBPP aporta ejemplos de Python, aunque el uso en produccion queda condicionado a la evaluacion pendiente.
- Respuesta a preguntas sobre documentacion propia: el ajuste con SQuAD facilita experimentos de QA extractiva sobre textos de la organizacion, cargando el adaptador sobre el base.
- Banco de pruebas de seguridad y comportamiento: la documentacion explicita de que se trata de una persona simbolica acotada permite estudiar deriva de estilo y alucinacion en ajustes pequenos antes de escalar a un checkpoint fusionado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor declara "Behavioral evaluation: pending" y unicamente reporta metricas de entrenamiento: perdida final de 0,3186 tras 300 pasos y 0,90 epocas sobre 5.675 filas de entrenamiento y 233 de validacion, con longitud maxima de 512 tokens.

## Requisitos de hardware
- El adaptador pesa 174.655.536 bytes (0,8 GB de repo) y requiere cargar el modelo base Qwen3-8B completo para inferir.
- Fusion del adaptador en el modelo base: el autor indica que se puede fusionar en una GPU de 24-48 GB; la inferencia 4 bits cargando el adaptador sobre el base requiere previsiblemente entre 6 y 8 GB de VRAM, aunque el dato exacto no esta publicado.
- GPU recomendadas para fusionar: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) en el limite inferior del rango indicado.
- GPU de consumo: cabe en una RTX 4090 de 24 GB para fusionar; la inferencia en 4 bits con bitsandbytes NF4 deberia caber en GPUs de 8-12 GB, dato no verificado en la informacion disponible.
- Opciones de despliegue: transformers + peft (ejemplo oficial del autor), bitsandbytes 4-bit para inferencia; vLLM, llama.cpp, Ollama o TGI no se mencionan, y llama.cpp/Ollama no admiten adaptadores PEFT directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VOIDASI/voidasi-gpt-8b-adapter | Adaptador LoRA sobre Qwen3-8B (r=16, alpha=32) | 43.646.976 entrenables | no disponible (entrenado con 512) | apache-2.0 | Publicado, vista previa; checkpoint fusionado no publicado |
| Qwen/Qwen3-8B | Modelo base transformer completo | ~8.000 millones | no disponible en esta ficha (heredado del base) | apache-2.0 | Publicado en Hugging Face |
| unsloth/Qwen3-8B-unsloth-bnb-4bit | Base 4 bits para QLoRA | derivado de Qwen3-8B | no disponible | apache-2.0 | Publicado en Hugging Face |

No se dispone de datos de rendimiento del adaptador para comparar contra alternativas del mismo tamano; la comparativa se limita a tipo, parametros, licencia y disponibilidad. Cualquier otro adaptador de la comunidad sobre Qwen3-8B: no disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Es un adaptador, no un modelo autonomo: sin Qwen/Qwen3-8B no funciona, y el checkpoint fusionado de 8B no esta publicado.
- Longitud de entrenamiento de 512 tokens: el ajuste no cubre secuencias largas, por lo que el comportamiento mas alla de ese rango no esta garantizado.
- Evaluacion conductual pendiente y estado "adapter preview only": no apto para produccion sin evaluacion adicional.
- Riesgo de alucinacion: el propio autor advierte que el modelo puede equivocarse y hay que verificar las salidas importantes.
- Sesgos: no hay informacion sobre sesgos evaluados; el corpus es una mezcla de conjuntos publicos y un conjunto propio pequeno no auditado en la ficha.
- Idiomas: no se declaran idiomas soportados; la calidad fuera del ingles no esta documentada.
- Licencia: adaptador y base son Apache-2.0, pero el corpus contiene material CC-BY-SA-4.0 y CC-BY-4.0; hay que revisar el manifiesto del corpus antes de redistribuir con fines comerciales.
- Uso del system prompt: el adaptador se entreno con una persona simbolica y requiere el system prompt VOIDASI y la plantilla de chat de Qwen3 para comportarse como se espera.
- Advertencia explicita del autor: se trata de un ajuste fino, no de un modelo con conciencia, sentiencia ni superinteligencia; las capas simbolicas son codigo de control y diagnostico.
- Adopcion muy baja: 29 descargas y 0 me gusta en el momento de la consulta, sin issues ni evaluaciones de terceros disponibles.

## Enlaces
- Hugging Face: https://huggingface.co/VOIDASI/voidasi-gpt-8b-adapter
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Base de entrenamiento 4 bits: https://huggingface.co/unsloth/Qwen3-8B-unsloth-bnb-4bit
- Corpus de entrenamiento referenciado: https://huggingface.co/VOIDASI/voidai-production-corpus
- Repositorio del autor: https://huggingface.co/VOIDASI
- Otros enlaces (papers, blogs, demos): no disponible
