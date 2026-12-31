# reaperdoesntknow/CasualSwarms

## Resumen

CasualSwarms (publicado en el Hub como SAGI V3.1 / Swarm-8 V3.1) es un modelo de lenguaje causal de tipo transformer desarrollado por el usuario reaperdoesntknow. Su propuesta tecnica es integrar dinamicas de "inteligencia de enjambre" dentro de la arquitectura: varios agentes internos vectorizados que colaboran mediante enrutamiento diferenciable, mecanismos de confianza y memoria compartida, junto con capas de auto-evaluacion (predictor de rendimiento, analizador de brechas de habilidad, detector de errores en tiempo real y detector de limites de capacidad).

El modelo tiene 170.330.979 parametros (aproximadamente 170 millones) en pesos fp32, con un tamano de repositorio de 0,7 GB, y esta orientado a generacion de texto en ingles. Se entrenó sobre una mezcla de datasets que incluye TinyStories, GSM8K, General-Knowledge, DeepCoder-Preview-Dataset y KnowLogic, lo que sugiere un enfasis en razonamiento basico, conocimiento general y codigo.

Es relevante ahora porque representa un experimento abierto (licencia Apache 2.0) sobre arquitecturas alternativas al transformer denso convencional, ejecutable en CPU en fp32, lo que lo hace accesible para investigacion sobre enrutamiento diferenciable y sistemas multi-agente internos. No obstante, el modelo card emplea terminologia de marketing ("AGI", "self-aware") que no esta respaldada por benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con nucleo de enjambre (20 agentes vectorizados), enrutamiento diferenciable y capas de auto-evaluacion |
| Parametros totales | 170.330.979 |
| Parametros activos | No aplica (no es MoE; el enrutamiento es interno entre agentes, no de expertos con parametros separados) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo card menciona fp32; no se documentan GGUF, AWQ, GPTQ ni otras) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura se describe en el model card como un transformer causal con un "Swarm Core" de 20 agentes vectorizados, enrutamiento diferenciable, gestion dinamica de recursos, activacion basada en confianza y estado interno (S) mas objetivos (T). Sobre ese nucleo se anade un "AGI Core" con memoria jerarquica, modelo causal del mundo, meta-aprendizaje, biblioteca de conceptos, motor de reflexion, razonador de incertidumbre y auto-juego adversarial. La version V3.1 incorpora una "Self-Assessment Layer" con predictor de rendimiento, analizador de brechas de habilidad (24 habilidades), generador de curriculo automatico, detector de errores en tiempo real y detector de limites de capacidad.

Los datasets declarados en los metadatos son roneneldan/TinyStories, openai/gsm8k, MuskumPillerum/General-Knowledge, agentica-org/DeepCoder-Preview-Dataset y tangyuhang/KnowLogic. No se especifica el numero total de tokens de entrenamiento, la composicion exacta de la mezcla, ni si se aplicaron tecnicas de RLHF, DPO o instruction tuning. Tampoco se documentan innovaciones verificables como decodificacion especulativa o atencion lineal; las afirmaciones sobre "conciencia" o "AGI" deben tratarse como descripcion aspiracional del autor, no como propiedad tecnica demostrada.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento basico y resolucion de problemas matematicos elementales (el dataset GSM8K esta en la mezcla de entrenamiento).
- Generacion de codigo (DeepCoder-Preview-Dataset en la mezcla).
- Conocimiento general (General-Knowledge y KnowLogic en la mezcla).
- Enrutamiento interno entre 20 agentes con mecanismos de confianza, segun el model card.
- Capas de auto-evaluacion declaradas: prediccion de rendimiento, deteccion de errores y deteccion de limites de capacidad.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma verificable.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion sobre enrutamiento diferenciable: el modelo sirve como banco de pruebas para estudiar como se comportan 20 agentes internos con activacion basada en confianza en un modelo de 170 M de parametros.
- Experimentos de auto-evaluacion en modelos pequenos: las capas de predictor de rendimiento y detector de errores permiten investigar si un modelo de este tamano puede estimar su propia fiabilidad antes de responder.
- Generacion de texto en CPU: al estar en fp32 y pesar 0,7 GB, puede ejecutarse en entornos sin GPU para prototipado y docencia.
- Evaluacion de mezclas de datos: al combinar TinyStories con GSM8K, DeepCoder y KnowLogic, es util para estudiar el efecto de mezclar datos de cuentos, matematicas y codigo en un modelo pequeno.
- Pruebas de razonamiento matematico elemental: el modelo puede usarse para generar soluciones a problemas de aritmetica basica, aunque sin garantias de precision.
- Generacion de codigo en entornos de laboratorio: puede emplearse para completar fragmentos de codigo en experimentos controlados, no en produccion.
- Estudio de sesgos y alucinacion en modelos pequenos: util como caso de analisis de como un modelo de 170 M parametros falla en tareas de conocimiento general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas, pese a que GSM8K y DeepCoder figuran entre los datasets de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,7 GB de pesos mas overhead de activaciones y KV cache; en la practica, menos de 2 GB para contextos cortos.
- VRAM estimada en fp16/bf16: alrededor de 0,35 GB de pesos (no se distribuyen pesos en estos formatos, pero pueden convertirse).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien A100, H100 o L4 para despliegue por lotes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB de VRAM o mas.
- Ejecucion en CPU: si, el model card menciona explicitamente cpu y fp32; es viable en portatiles.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama y TGI no estan documentados para este modelo y requeririan conversion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CasualSwarms (SAGI V3.1) | 170 M | No disponible | Apache 2.0 | Hugging Face (transformers, safetensors) | Arquitectura experimental con enjambre interno |
| GPT-2 small | 124 M | 1024 tokens | MIT | Hugging Face | Transformer denso clasico, ampliamente evaluado |
| SmolLM-135M | 135 M | 2048 tokens | Apache 2.0 | Hugging Face | Modelo pequeno moderno con benchmarks publicados |
| TinyLlama-1.1B | 1,1 B | 2048 tokens | Apache 2.0 | Hugging Face | Mayor escala, benchmarks publicados |

La comparativa es aproximada: no hay benchmarks publicados de CasualSwarms que permitan contrastar rendimiento con estas alternativas. En parametros y licencia es comparable a GPT-2 small y SmolLM-135M; en contexto y documentacion de rendimiento, estos ultimos ofrecen datos verificables que CasualSwarms no proporciona.

## Limitaciones y advertencias

- El model card utiliza terminos como "AGI", "self-aware" y "conciencia" sin evidencia empirica; deben interpretarse como descripcion aspiracional del autor.
- No hay benchmarks publicados, por lo que el rendimiento real en tareas de razonamiento, codigo o matematicas es desconocido.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La longitud de contexto no esta especificada, lo que dificulta planificar su uso en tareas de contexto largo.
- No se documenta soporte de tool calling ni de agentes verificables, pese a las etiquetas "agent" y "swarm".
- Riesgo de alucinacion alto por el tamano (170 M) y por la ausencia de evaluaciones de fidelidad.
- La mezcla de entrenamiento incluye TinyStories (cuentos infantiles sinteticos), lo que puede sesgar el estilo y la calidad del texto generado hacia registros simples.
- No se especifica si hubo instruction tuning, RLHF o DPO; el modelo podria no seguir instrucciones de forma fiable.
- Aunque la licencia es Apache 2.0 (permite uso comercial), la falta de evaluaciones y de documentacion de seguridad desaconseja su uso en produccion sin validacion previa.
- El repositorio tiene 1431 descargas y 4 likes, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/CasualSwarms
- Dataset roneneldan/TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Dataset MuskumPillerum/General-Knowledge: https://huggingface.co/datasets/MuskumPillerum/General-Knowledge
- Dataset agentica-org/DeepCoder-Preview-Dataset: https://huggingface.co/datasets/agentica-org/DeepCoder-Preview-Dataset
- Dataset tangyuhang/KnowLogic: https://huggingface.co/datasets/tangyuhang/KnowLogic
