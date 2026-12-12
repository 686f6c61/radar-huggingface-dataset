# semihbceylan/SBC-Bilge-9B-Instruct

## Resumen

SBC-Bilge-9B-Instruct es un ajuste fino de tipo instruct/chat en turco sobre el modelo base Bilge-9B-Base, desarrollado por TÜBİTAK BİLGEM. Lo publica el usuario independiente semihbceylan como una compilación comunitaria, sin vinculación ni aprobación por parte de TÜBİTAK. El modelo resuelve el problema de dotar al base turco de capacidades de seguimiento de instrucciones, conversación multi-turno, explicación, redacción y matemáticas básicas, con un modo de razonamiento híbrido que permite pensar paso a paso antes de responder o contestar directamente.

Arquitectura de transformer decoder-only con 9.031.693.312 parámetros totales (aproximadamente 9B), derivada de la familia Qwen3 según las etiquetas del repositorio. El entrenamiento se hizo con QLoRA sobre un único Kaggle T4 durante unas 7 horas, con 20.067 conversaciones en turco (unos 8,5 millones de tokens) procedentes de seis datasets públicos más 500 conversaciones de identidad generadas por el autor. El resultado se fusionó con el modelo base para producir pesos completos en safetensors.

Su relevancia actual radica en dos factores: es uno de los pocos instruct en turco de tamano medio con modo de razonamiento explícito y dispone de una versión GGUF de 5,5 GB que corre en hardware de consumo (unos 19 tokens/s en un M4 Mac). La licencia es la Bilge Community 1.0, con una política de uso aceptable asociada, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, según etiquetas del repo) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M disponible (5,5 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (Bilge Community License de TÜBİTAK) con Acceptable Use Policy |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Bilge-9B-Base, un transformer decoder-only de unos 9B parámetros. El ajuste se realizó con QLoRA mediante Unsloth sobre una única GPU Kaggle T4 durante aproximadamente 7 horas, con r=32, alpha=32, adaptadores en todas las capas de atención y MLP, 1 época, learning rate 1e-4 con scheduler cosine, batch efectivo de 16 y longitud máxima de 2.048 tokens. Tras el entrenamiento, los adaptadores LoRA se fusionaron con el modelo base para generar los pesos completos.

El corpus de instrucciones suma 20.067 conversaciones (unos 8,5 millones de tokens) procedentes de seis datasets en turco: Marul-SFT-TR (8.000), Turkce-Atlas-Instruct (4.500), turkish-chat-max-25k (3.500), turkish-reasoning-distilled-sft (2.800), Turkish-CoT-Instruct-Dataset (1.500) y turkish-chat-sft-v3 (500), más 500 conversaciones de identidad del propio autor. Los ejemplos que superaban los 2.048 tokens se descartaron. La innovación técnica principal es el entrenamiento híbrido de razonamiento: los datos de tipo reasoning se formatearon con bloque de pensamiento y el resto con bloque de pensamiento vacío, de modo que el modelo aprende a operar tanto en modo pensamiento como en modo respuesta directa, controlable mediante el parámetro `enable_thinking`.

## Capacidades

- Generación de texto en turco: respuestas conversacionales multi-turno, explicaciones y redacción.
- Seguimiento de instrucciones: entrenado sobre datasets SFT e instruct en turco.
- Razonamiento híbrido: modo pensamiento con etiquetas think para problemas complejos y modo directo sin razonamiento explícito.
- Matemáticas básicas: evaluado en GSM8K-TR con resultados superiores al base.
- Conversación multi-turno: formato chat con plantilla propia gestionada por el tokenizer.
- Capacidades multilingües: limitadas al turco según la model card y las etiquetas del repositorio.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional en turco: el modelo gestiona diálogos multi-turno con plantilla de chat propia y puede integrarse en aplicaciones de atención al cliente en turco, con respuestas directas en modo sin pensamiento para reducir latencia.
- Resolución de problemas matemáticos escolares en turco: el modo pensamiento mejora la precisión en GSM8K-TR (82 % con razonamiento frente a 70 % sin él en la muestra de 50 preguntas), útil para tutores educativos.
- Redacción y explicación de contenidos: generación de textos explicativos y divulgativos en turco, como la explicación de la fotosíntesis a un nino de 10 años que aparece en la model card.
- Despliegue local en hardware de consumo: la versión GGUF Q4_K_M de 5,5 GB permite ejecutar el modelo en un M4 Mac a unos 19 tokens/s mediante llama.cpp, adecuado para prototipos y uso personal sin GPU dedicada.
- Generación de datos sintéticos en turco: el modelo puede producir pares instrucción-respuesta y trazas de razonamiento para aumentar corpus de entrenamiento en turco.
- Investigación sobre razonamiento híbrido: permite comparar el comportamiento con y sin bloque de pensamiento sobre el mismo modelo base, útil para estudiar el efecto del razonamiento explícito en modelos de 9B.
- Chatbot de dominio limitado: con ajuste adicional o prompting, puede especializarse en dominios concretos en turco, aunque sin garantías de seguridad por la ausencia de entrenamiento específico.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre las primeras 50 preguntas de GSM8K-TR, con cuantización Q4_K_M y temperatura 0:

| Modelo | Configuración | Precisión GSM8K-TR (50 preguntas) |
|---|---|---|
| Bilge-9B-Base | 5 ejemplos (few-shot) | 52 % |
| SBC-Bilge-9B-Instruct | Sin pensamiento | 70 % |
| SBC-Bilge-9B-Instruct | Con pensamiento | 82 % |

El autor advierte que 50 preguntas constituyen una muestra pequena y que la evaluación completa de GSM8K-TR, ARC-TR, PIQA-TR y Hellaswag-TR está pendiente. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18 GB para los pesos completos (el repositorio ocupa 18,1 GB), por lo que se recomienda una GPU con 24 GB o más.
- GPU recomendadas: A100, H100 o RTX 4090 para bf16; RTX 3090/4090 o superiores para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, con la versión GGUF Q4_K_M de 5,5 GB, que corre en un M4 Mac a unos 19 tokens/s según el autor.
- Opciones de despliegue: llama.cpp (soporte de Bilge en la rama master, instalación con `brew install llama.cpp --HEAD` en macOS), transformers >= 5 con `AutoModelForCausalLM`, y text-generation-inference según las etiquetas del repositorio.
- Latencia y throughput: solo se conoce el dato de ~19 tokens/s en M4 Mac con Q4_K_M; no hay datos para GPU.
- En modo pensamiento el modelo puede superar los 2.000 tokens de generación en preguntas difíciles, lo que incrementa el coste de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SBC-Bilge-9B-Instruct | 9,03B | no disponible | tr | bilge-community-1.0 | Hugging Face (safetensors y GGUF) |
| Bilge-9B-Base | ~9B | no disponible | tr | Bilge (TÜBİTAK) | Hugging Face |
| Qwen3 (familia base) | variable | no disponible | multilingüe | Apache 2.0 en la mayoría de variantes | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada. La comparación con Qwen3 se basa únicamente en la etiqueta `qwen3` del repositorio y no en una evaluación directa.

## Limitaciones y advertencias

- Modelo de 9B parámetros: puede generar información errónea o inventada, especialmente en fechas, nombres y cifras.
- En modo pensamiento escribe respuestas largas y puede superar los 2.000 tokens en preguntas difíciles, lo que encarece la inferencia y aumenta la latencia.
- No se realizó entrenamiento de seguridad específico; no hay garantías frente a contenidos daninos o sesgados.
- Idioma limitado al turco; el rendimiento en castellano u otros idiomas no está garantizado.
- La muestra de evaluación de GSM8K-TR es de solo 50 preguntas, por lo que los resultados deben tomarse como preliminares.
- Licencia bilge-community-1.0 con Acceptable Use Policy: es necesario revisar los términos antes de cualquier uso comercial; los datos de entrenamiento tienen sus propias licencias (Apache 2.0, MIT).
- Es una compilación comunitaria independiente, no afiliada ni aprobada por TÜBİTAK BİLGEM; la marca y el nombre Bilge están sujetos a las condiciones de TRADEMARK.md.
- Requiere transformers >= 5 para cargar los pesos en formato nativo.
- No hay información sobre tool calling, agentes ni contexto máximo, lo que limita su uso en pipelines agénticos complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/semihbceylan/SBC-Bilge-9B-Instruct
- Versión GGUF: https://huggingface.co/semihbceylan/SBC-Bilge-9B-Instruct-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset Marul-SFT-TR: https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
- Dataset Turkce-Atlas-Instruct: https://huggingface.co/datasets/AlicanKiraz0/Turkce-Atlas-Instruct
- Dataset turkish-chat-max-25k: https://huggingface.co/datasets/cisimcik/turkish-chat-max-25k
- Dataset turkish-reasoning-distilled-sft: https://huggingface.co/datasets/barandinho/turkish-reasoning-distilled-sft
- Dataset Turkish-CoT-Instruct-Dataset: https://huggingface.co/datasets/AlicanKiraz0/Turkish-CoT-Instruct-Dataset
- Dataset turkish-chat-sft-v3: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v3
