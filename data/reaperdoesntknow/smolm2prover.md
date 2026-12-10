# reaperdoesntknow/SMOLM2Prover

## Resumen

SmolLM2Prover es un ajuste fino (fine-tuning) del modelo prithivMLmods/SmolLM2-CoT-360M, desarrollado por el usuario reaperdoesntknow en el marco de Convergent Intelligence LLC. Se trata de un modelo de lenguaje de 361,8 millones de parámetros orientado a la generación de texto conversacional y, de forma especializada, al razonamiento lógico-matemático con cadenas de pensamiento (chain-of-thought) y a la generación de demostraciones paso a paso.

El modelo parte de la familia SmolLM2 de Hugging Face (arquitectura transformer tipo Llama) y ha sido entrenado mediante múltiples rondas de Supervised Fine-Tuning (SFT) con la librería TRL sobre el dataset AI-MO/NuminaMath-1.5, complementado con aproximadamente un millón de tokens adicionales de datos de razonamiento en formato personalizado. El objetivo declarado es servir como componente de "pensamiento" en aplicaciones educativas, de resolución de problemas matemáticos y de verificación de demostraciones.

Su relevancia actual radica en su tamaño reducido (361 millones de parámetros, 1,4 GB de repositorio), lo que permite desplegarlo en hardware modesto, incluso en CPU o GPU de consumo, manteniendo capacidades de razonamiento estructurado gracias al entrenamiento específico en cadenas de pensamiento. La licencia Apache 2.0 facilita su uso comercial y su integración en pipelines de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama / SmolLM2) |
| Parametros totales | 361.821.120 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base SmolLM2 emplea 8.192 tokens; el ajuste no documenta cambios) |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors en bfloat16/float16, admite cuantizacion estandar (GGUF, GPTQ, AWQ) via herramientas externas |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 361,8 millones de parámetros, heredado directamente de SmolLM2-CoT-360M, que a su vez deriva de la arquitectura SmolLM2 de Hugging Face. No incorpora innovaciones arquitectónicas propias: el trabajo se centra en el ajuste fino supervisado. El entrenamiento se realizó con TRL (SFTTrainer) en varias rondas iterativas, partiendo del dataset AI-MO/NuminaMath-1.5 y añadiendo aproximadamente un millón de tokens de datos de razonamiento con un formato de prompt específico diseñado para elicitar cadenas de pensamiento paso a paso.

No se documenta el uso de RLHF, DPO ni decodificación especulativa. Las versiones de framework empleadas fueron Transformers 4.56.0, PyTorch 2.8.0+cu126, TRL 0.22.2, Datasets 4.0.0 y Tokenizers 0.22.0. La model card menciona que el modelo forma parte del marco "Discrepancy Calculus (DISC)" de Convergent Intelligence LLC, una aproximación teórica de la medida al control de la brecha entre la salida esperada y la real, aunque no se aportan detalles técnicos verificables sobre cómo este marco influye en el entrenamiento.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento matemático con cadenas de pensamiento (chain-of-thought) paso a paso.
- Generación de demostraciones matemáticas y explicaciones lógicas.
- Resolución de problemas de cálculo, lógica y matemáticas de nivel superior (según el autor).
- Seguimiento de instrucciones complejas con estructura de prompt conversacional (chat template).
- Capacidad declarada de actuar como componente de "pensamiento" en aplicaciones de razonamiento profundo.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Asistente educativo de matemáticas: el modelo puede generar explicaciones paso a paso de problemas de cálculo y lógica, adecuado para plataformas de aprendizaje que requieran respuestas razonadas y no solo el resultado final.
- Generación automática de demostraciones: útil en entornos de investigación o docencia donde se necesite un borrador de prueba formal que luego un experto revise.
- Componente de razonamiento en pipelines híbridos: por su tamaño reducido, puede actuar como módulo de "thinking" previo a un modelo mayor o a un verificador simbólico, generando el razonamiento intermedio.
- Chatbot de soporte técnico con consistencia lógica: su entrenamiento en CoT permite respuestas estructuradas en conversaciones multi-turno dentro del dominio matemático y lógico.
- Generación de contenido didáctico: creación de ejercicios resueltos y material de estudio con explicaciones detalladas, gracias a su formato de salida paso a paso.
- Despliegue en entornos con recursos limitados: al ocupar 1,4 GB en safetensors y ~360 M de parámetros, puede ejecutarse en CPU o GPU de consumo para prototipos y demos educativas.
- Verificación asistida de pasos intermedios: puede emplearse para contrastar razonamientos en sistemas de corrección automática, siempre con revisión humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16/float16: aproximadamente 0,7-1 GB para los pesos, más overhead de activaciones y caché KV (típicamente 2-3 GB en total con contexto moderado).
- En cuantización de 8 bits: ~0,4 GB de pesos; en 4 bits: ~0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, T4); también funciona en CPU para inferencia lenta.
- Cabe en GPU de consumo sin problemas (RTX 3060, RTX 4090, etc.), e incluso en dispositivos de gama baja.
- Opciones de despliegue: transformers (pipeline o AutoModelForCausalLM), text-generation-inference (el modelo está etiquetado como endpoints_compatible), llama.cpp/Ollama tras conversión a GGUF, y vLLM para serving.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera alta velocidad en GPU moderna (cientos de tokens por segundo) y moderada en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SmolLM2Prover | 361,8 M | No disponible (base: 8.192) | Apache 2.0 | Hugging Face | Ajuste especializado en CoT y demostraciones |
| SmolLM2-CoT-360M (base) | ~360 M | 8.192 (según familia SmolLM2) | Apache 2.0 | Hugging Face | Modelo base conversacional con CoT |
| SmolLM2-360M-Instruct | 361,8 M | 8.192 | Apache 2.0 | Hugging Face | Modelo oficial instructivo de Hugging Face |
| Qwen2.5-Math-1.5B | 1.500 M | 32.768 | Apache 2.0 | Hugging Face | Especializado en matemáticas, mayor tamaño y contexto |

## Limitaciones y advertencias

- Precisión matemática: el autor advierte que el modelo puede cometer errores o alucinar pasos incorrectos en demostraciones complejas; toda salida debe verificarse por un experto humano.
- Rendimiento de dominio: la fiabilidad es mayor en problemas similares a los datos de entrenamiento; en dominios novedosos o esotéricos la precisión debe evaluarse con cuidado.
- Sesgos heredados: el modelo hereda los sesgos del modelo base (SmolLM2-CoT-360M) y de los datasets de entrenamiento.
- Idioma: solo soporta inglés, lo que limita su uso en castellano u otros idiomas sin degradación.
- Contexto: no se documenta la longitud de contexto efectiva tras el ajuste; asumir la del modelo base (8.192 tokens) es una suposición, no un dato confirmado.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre exactitud ni idoneidad para producción.
- Tamaño reducido: con 361 M de parámetros, su capacidad de razonamiento profundo es limitada en comparación con modelos de mayor escala; el ajuste fino no compensa esa brecha estructural.
- No se documentan mecanismos de seguridad, filtrado de contenido ni evaluación de robustez adversarial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/SMOLM2Prover
- Modelo base: https://huggingface.co/prithivMLmods/SmolLM2-CoT-360M
- Dataset de entrenamiento: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Librería TRL: https://github.com/huggingface/trl
- Perfil del autor: https://huggingface.co/reaperdoesntknow
