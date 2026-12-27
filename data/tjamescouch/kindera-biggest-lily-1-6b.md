# tjamescouch/kindera-biggest-lily-1.6b

## Resumen

Kindera Biggest Lily 1.61B es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por tjamescouch, presentado como el modelo docente ("teacher") de mayor capacidad de la escalera de escalado Sawtooth de los proyectos Kindera y BabyTalk. Cuenta con 1.612.400.640 parámetros en precisión float16 y está orientado a IA encarnada (embodied AI): incorpora fijación sensorial-motora para visión retiniana 3D de primera persona, propiocepción de husos musculares VRM y gestos premotores corticales sobre un esqueleto de 52 huesos.

Su relevancia radica en que combina una arquitectura transformer de 14 capas con una ventana de contexto corta (512 tokens) y un vocabulario reducido (4.096 tokens BPE a nivel de byte), lo que lo sitúa como un modelo especializado en control de agentes y estrategia de teoría de juegos más que como un asistente generalista. Se distribuye bajo licencia MIT y se ejecuta mediante `kindera_server.py` sobre un fichero `.npz` de 3,00 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de 14 bloques ("Selection Calculus"), con fijación sensorial-motora en capa 0 y premotora multicapa |
| Parametros totales | 1.612.400.640 (1,61B) |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (el checkpoint publicado es float16; no se documentan otras precisiones) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | `.npz` (115 tensores IEEE-754 float16, 3,00 GB); definición de red en `.sel` (Selection Calculus) |

Datos adicionales de arquitectura declarados por el autor: dimensión de modelo (DM) de 3.072, 48 cabezas de atención de 64 dimensiones cada una, FFN con capa oculta de 12.288 con activación ReLU y sesgos aprendidos (`b1`, `b2`), y vocabulario de 4.096 tokens BPE a nivel de byte (`bpe.json`).

## Arquitectura y entrenamiento

El modelo es un transformer causal denso definido en el lenguaje Selection Calculus (`.sel`) y ejecutado por el runtime Kindera / Hair Trigger. La red encadena embedding de tokens, codificación posicional aprendida (`[512, 3072]`), una capa sensorial `sense0` que inyecta en la secuencia la visión retiniana (`384 × 3072`), la propiocepción (`16 × 3072`) y la frecuencia de retina (`Wf`), seguida de 14 bloques `attn >> ffn` con normalización previa, y una cabeza de salida sobre el vocabulario. Para el control motor existe una proyección `motor` de `Wm[52, 3072]` que mapea estados premotores a los 52 huesos del esqueleto VRM. La atención usa un kernel de tipo softmax escalado por `sqrt(dk)` y suma sobre cabezas con `Wo`.

El entrenamiento sigue una escalera de escalado "sawtooth": el modelo crece de forma monótona desde 85M hasta 382M y luego hasta 1,61B mediante *Antithetic HyperCloning* que preserva la función (expansión 2× de anchura en residual y FFN, más inserción de profundidad inicializada como identidad). Después se aplica un SFT de fase 1 conversacional y de mundo, seguido de 800 pasos de GRPO de fase 2 orientado a teoría de juegos. El autor reporta un 59,4 % de tasa de optimalidad Nash / equilibrio focal en juegos como Stag Hunt, dilema del prisionero iterado, ultimátum, coordinación pura, anti-coordinación y "Red Hotline Deterrence". No se documentan el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento conversacional en inglés, tras SFT de fase 1.
- Comprensión de imagen a texto (`image-text-to-text`): visión retiniana 3D de primera persona con entrada de 96 × 96 proyectada a una retina de 8 × 8 × 6 (384 dimensiones).
- Percepción propioceptiva: entrada de 16 dimensiones de husos musculares VRM.
- Generación de gestos motores: salida sobre 52 huesos del esqueleto VRM mediante proyección premotora.
- Razonamiento estratégico y de teoría de juegos: GRPO de fase 2 optimizado para equilibrios de Nash en dilemas de coordinación y negociación.
- Actuación como cerebro de servidor local o en la nube (`kindera_server.py --port 8421`) para un agente encarnado.
- Actuación como modelo docente para destilación hacia el checkpoint de estudiante `tjamescouch/kindera-lily-84m` (85,2M parámetros), mediante plegado por wavelets Haar y KL sobre logits suaves.
- Multilingüismo: limitado al inglés.

## Casos de uso

- Control de un agente encarnado en 3D: usar el modelo como cerebro de servidor que recibe la retina de 384 dimensiones, la propiocepción de 16 dimensiones y emite 52 poses motores por paso; es adecuado porque la arquitectura expone explícitamente esas proyecciones sensoriales y motoras en la capa 0 y en la cabeza premotora.
- Agentes de coordinación y negociación en entornos simulados: las 800 iteraciones de GRPO de teoría de juegos lo hacen apropiado para pilotar agentes en subastas, ultimátum o dilemas del prisionero iterados donde la política debe converger a equilibrios de Nash.
- Destilación hacia dispositivos ligeros: sirve de profesor para generar logits suaves con los que entrenar el estudiante de 85,2M y desplegarlo en pestañas WebGPU del navegador o en visores Meta Quest.
- Prototipado de agentes VRM: con 512 tokens de contexto y un vocabulario de 4.096 tokens, encaja en bucles de decisión corta (observar, decidir pose, actuar) sobre esqueletos VRM de 52 huesos.
- Investigación en escalado "sawtooth": al crecer de 85M a 1,61B por HyperCloning que preserva la función, permite estudiar cómo escala la capacidad de estrategia y visión con la anchura y profundidad del transformer sin reiniciar el entrenamiento.
- Evaluación comparativa de lenguajes de definición de redes: el `.sel` de Selection Calculus define la red completa de forma declarativa y es útil como referencia docente de cómo especificar embeddings, atención, FFN y cabezas sensoriales en un lenguaje propio.
- Demo interactiva de visión encarnada: los demos públicos de Hair Trigger y Kindera permiten ejecutar el modelo en navegador como demostración de agente con ojos 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de evaluación reportado es el 59,4 % de tasa de optimalidad Nash / equilibrio focal tras 800 pasos de GRPO de fase 2 en los juegos citados (Stag Hunt, IPD, Ultimátum, coordinación pura, anti-coordinación y Red Hotline Deterrence).

## Requisitos de hardware

- VRAM estimada: ~3,0 GB para los pesos en float16 (115 tensores, fichero `.npz` de 3,00 GB), más memoria de activaciones para contexto de 512 tokens y DM=3.072.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; una RTX 3060 / RTX 4070 / RTX 4090 es suficiente en consumo.
- Cabe en GPU de consumo: sí, en tarjetas de 6 GB o más; también en memoria unificada de Apple Silicon.
- Opciones de despliegue: `kindera_server.py --port 8421 --npz biggest_lily_1.61b_fp16.npz` del repositorio Kindera/Hair Trigger. No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI, ni conversión a GGUF o safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Modalidad | Disponibilidad |
|---|---|---|---|---|---|
| Kindera Biggest Lily 1.61B | 1,61B | 512 tokens | MIT | Imagen-texto-a-texto + propiocepción y motor VRM | HF (`tjamescouch/kindera-biggest-lily-1.6b`), 0 descargas |
| Kindera Lily 84M (estudiante) | 85,2M | no disponible | no disponible | Texto/visión (destilado del anterior) | HF (`tjamescouch/kindera-lily-84m`), demo WebGPU |
| Modelos de 1-2B para agentes encarnados (p. ej. alternativas de robótica open source) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de benchmarks ni de especificaciones detalladas de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Contexto muy corto (512 tokens): no apto para conversaciones largas, documentos extensos ni razonamiento multi-turno con memoria amplia.
- Vocabulario reducido (4.096 tokens BPE a nivel de byte): la tokenización es ineficiente y puede penalizar tareas generalistas de texto.
- Idioma: solo inglés; no hay capacidades verificadas en castellano u otros idiomas.
- Arquitectura y runtime propietarios del autor (Selection Calculus `.sel`, runtime Kindera/Hair Trigger): sin soporte documentado en ecosistemas como vLLM, llama.cpp, Ollama o TGI, y sin conversión a GGUF/safetensors. El despliegue queda ligado a `kindera_server.py`.
- Sin benchmarks independientes publicados: el único dato de rendimiento (59,4 % de optimalidad Nash) procede del propio autor y de juegos de teoría de juegos concretos, no de evaluaciones estándar como MMLU, HumanEval o GSM8K.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria aparente; conviene tratar las afirmaciones de capacidad como no verificadas de forma independiente.
- Riesgo de alucinación: inherente a un transformer de 1,61B con entrenamiento particularmente orientado a estrategia y visión; no hay datos de mitigación (RLHF/DPO) más allá del GRPO descrito.
- Sesgos: no documentados por el autor; el corpus de entrenamiento no está especificado.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Fiabilidad en producción: el autor no documenta latencia, throughput, ni estabilidad de la arquitectura "hair-trigger"; la integración con el runtime propio es un riesgo de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjamescouch/kindera-biggest-lily-1.6b
- Estudiante compacto: https://huggingface.co/tjamescouch/kindera-lily-84m
- Repositorio Hair Trigger: https://github.com/tjamescouch/hair-trigger
- Repositorio Kindera: https://github.com/tjamescouch/kindera
- Demo Hair Trigger (navegador / Meta Quest VR): https://tjamescouch.github.io/hair-trigger/
- Demo Kindera (navegador): https://tjamescouch.github.io/kindera/
