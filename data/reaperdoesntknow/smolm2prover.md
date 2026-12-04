# reaperdoesntknow/SMOLM2Prover

## Resumen

SmolLM2Prover es un ajuste fino del modelo prithivMLmods/SmolLM2-CoT-360M, desarrollado por el usuario reaperdoesntknow bajo el paraguas de Convergent Intelligence LLC. Se trata de un modelo de lenguaje de 361,8 millones de parámetros orientado a la generación de pruebas matemáticas, razonamiento lógico paso a paso y matemáticas de nivel superior mediante cadenas de pensamiento (chain-of-thought). El modelo conserva las capacidades conversacionales de su base y las especializa en dominios que requieren rigor deductivo.

El ajuste se realizó mediante múltiples rondas de Supervised Fine-Tuning (SFT) con la librería TRL sobre el dataset AI-MO/NuminaMath-1.5, complementado con aproximadamente un millón de tokens adicionales de datos de razonamiento con formato personalizado. La arquitectura subyacente es un transformer decoder-only de tipo Llama, heredado íntegramente del modelo base, por lo que mantiene su tokenizador, su ventana de contexto y su plantilla de chat.

Su relevancia actual reside en la exploración de modelos pequeños (sub-500M) especializados en razonamiento matemático, una línea de trabajo que busca demostrar que es posible obtener capacidades de prueba y verificación con requisitos de hardware muy reducidos. El modelo se distribuye con licencia Apache 2.0 y está disponible únicamente en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama), heredada de SmolLM2-CoT-360M |
| Parámetros totales | 361.821.120 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la información proporcionada (pesos en safetensors, compatible con cuantización estándar vía llama.cpp/GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 361,8 millones de parámetros, construido sobre la arquitectura SmolLM2 y heredado del checkpoint prithivMLmods/SmolLM2-CoT-360M. No incorpora mecanismos de mezcla de expertos ni arquitecturas híbridas SSM; mantiene la atención estándar de la familia Llama con el tokenizador y la plantilla de chat del modelo base.

El entrenamiento consistió en varias rondas iterativas de Supervised Fine-Tuning con SFTTrainer de TRL (versión 0.22.2), utilizando AI-MO/NuminaMath-1.5 como dataset principal más aproximadamente un millón de tokens de datos de razonamiento con formato personalizado, diseñados para elicitar cadenas de pensamiento paso a paso. No se documenta el uso de RLHF, DPO ni decodificación especulativa. Las versiones de framework empleadas fueron Transformers 4.56.0, PyTorch 2.8.0+cu126, Datasets 4.0.0 y Tokenizers 0.22.0. El autor menciona que el modelo forma parte del marco teórico "Discrepancy Calculus" (DISC) de Convergent Intelligence LLC, aunque la model card no detalla cómo ese marco influye en el entrenamiento más allá de la descripción conceptual.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base.
- Razonamiento matemático paso a paso con cadenas de pensamiento explícitas.
- Generación de pruebas y demostraciones en matemáticas de nivel superior (cálculo, lógica).
- Seguimiento de instrucciones complejas con estructura de prompt específica.
- Resolución de problemas que requieren consistencia lógica y deducción secuencial.
- Capacidad de actuar como componente de "pensamiento" en pipelines que requieran razonamiento profundo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible de forma explícita; el razonamiento multi-paso se limita a la cadena de pensamiento dentro de una única generación.
- Capacidades multilingües: únicamente inglés.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistente educativo de matemáticas: el modelo puede generar explicaciones paso a paso de demostraciones de cálculo y lógica, adecuado para plataformas de aprendizaje que necesiten retroalimentación razonada en inglés y con bajo coste de inferencia.
- Generación automática de pruebas matemáticas: útil en entornos de investigación o docencia donde se requiera un borrador inicial de demostración que luego un experto humano revise y valide.
- Componente de razonamiento en pipelines híbridos: puede actuar como módulo de "pensamiento" que produce cadenas de razonamiento que otro modelo mayor o un verificador simbólico consume después.
- Prototipado rápido en entornos con hardware limitado: al tener 361,8M de parámetros, cabe en GPU de consumo y permite iterar sobre prompts y formatos de razonamiento sin infraestructura dedicada.
- Generación de contenido técnico con consistencia lógica: redacción de explicaciones matemáticas, problemas resueltos y material didáctico donde la coherencia deductiva es prioritaria.
- Evaluación comparativa de modelos pequeños en tareas de razonamiento: sirve como línea base especializada para estudiar hasta qué punto un modelo sub-500M puede abordar pruebas matemáticas frente a modelos mayores.
- Chatbot especializado en consultas matemáticas: gracias a su herencia conversacional, puede gestionar diálogos multi-turno centrados en dudas de cálculo y lógica, siempre en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de evaluación de pruebas matemáticas, ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16/float16: aproximadamente 0,7 GB solo para pesos (361,8M parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, menos de 2 GB en la mayoría de configuraciones.
- VRAM estimada en cuantización de 8 bits: en torno a 0,4 GB para pesos; en 4 bits, en torno a 0,2 GB.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM es suficiente; A100, H100 o RTX 4090 quedan sobredimensionadas para este modelo y solo se justifican por agregación de peticiones.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, GTX 1660, e incluso en CPU con llama.cpp u Ollama.
- Opciones de despliegue: transformers (pipeline y AutoModelForCausalLM), text-generation-inference (el repo incluye el tag endpoints_compatible), llama.cpp y Ollama previa conversión a GGUF, y vLLM si se convierte el checkpoint.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera una latencia muy baja en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2Prover | 361,8M | No disponible | Pruebas matemáticas y razonamiento CoT | Apache 2.0 | Hugging Face |
| prithivMLmods/SmolLM2-CoT-360M (base) | ~360M | No disponible | CoT general | No disponible en la información | Hugging Face |
| SmolLM2-360M (HuggingFaceTB) | 360M | 8K (según model card pública de referencia) | Propósito general | Apache 2.0 | Hugging Face |

La comparación cuantitativa de rendimiento no está disponible porque no se han publicado benchmarks para SmolLM2Prover. Frente a su base, la diferencia principal es la especialización en pruebas matemáticas mediante SFT iterativo; frente a SmolLM2-360M original, añade el sesgo hacia razonamiento matemático a costa de posible pérdida de generalidad.

## Limitaciones y advertencias

- Precisión matemática: el propio autor advierte que el modelo puede cometer errores o alucinar pasos incorrectos en demostraciones complejas; toda salida crítica debe ser verificada por un experto humano.
- Rendimiento de dominio: la fiabilidad es mayor en problemas similares a los del dataset de entrenamiento (NuminaMath-1.5); en dominios novedosos o esotéricos la precisión debe evaluarse con cuidado.
- Sesgos heredados: el modelo hereda los sesgos del modelo base SmolLM2-CoT-360M y de los datasets de entrenamiento.
- Idioma: solo soporta inglés, lo que limita su uso en castellano u otros idiomas sin degradación significativa.
- Contexto: la longitud de contexto no está documentada en la información disponible, lo que impide garantizar el manejo de demostraciones largas.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y recomienda verificación humana en aplicaciones críticas.
- Ausencia de benchmarks: no hay métricas publicadas que permitan estimar su calidad relativa frente a alternativas, lo que dificulta la selección en producción.
- Tamaño reducido: con 361,8M de parámetros, la profundidad de razonamiento está acotada en comparación con modelos de varios miles de millones; no debe esperarse paridad con modelos de mayor escala en problemas abiertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/SMOLM2Prover
- Modelo base: https://huggingface.co/prithivMLmods/SmolLM2-CoT-360M
- Dataset de entrenamiento: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Librería TRL: https://github.com/huggingface/trl
- Perfil del autor / portfolio Convergent Intelligence LLC: https://huggingface.co/reaperdoesntknow
