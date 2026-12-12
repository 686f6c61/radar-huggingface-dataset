# Thox-ai/ThoxMOPD-Pilot1a-Expert-IF

## Resumen

ThoxMOPD-Pilot1a-Expert-IF es un ajuste fino del modelo Thox-ai/ThoxMOPD-Pilot1a-MixSFT, desarrollado por el colectivo Thox-ai dentro de un programa experimental de alineamiento por refuerzo denominado Pilot 1a. Se trata de un modelo de generacion de texto de aproximadamente 596 millones de parametros, construido sobre la familia Qwen3, cuyo objetivo declarado es especializarse en el seguimiento de instrucciones (instruction following, IF) mediante optimizacion con GRPO, el algoritmo de aprendizaje por refuerzo introducido en DeepSeekMath.

El modelo es relevante no por su rendimiento absoluto, sino como pieza documentada de un pipeline de investigacion abierta: la model card publica resultados de evaluacion honestos que indican que este ajuste GRPO no produjo mejoras medibles en su dominio objetivo frente a su ancestro MixSFT (D4 verifier 0,3958 frente a 0,4033), aunque el modelo fusionado posterior si alcanzo 0,4217. Esta transparencia lo convierte en un caso de estudio util sobre los limites del RL aplicado a modelos pequenos.

Por su tamano y licencia Apache 2.0, es un candidato practico para experimentacion local, prototipado rapido y como componente en ensembles o fusiones de modelos. No obstante, su naturaleza de piloto experimental y su escasisima adopcion (1 descarga en el momento de redactar esta ficha) desaconsejan su uso en produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 596.049.920 (~596 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors es compatible con cuantizacion posterior (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3 con aproximadamente 596 millones de parametros. Parte del checkpoint Thox-ai/ThoxMOPD-Pilot1a-MixSFT, que a su vez constituye la base del piloto, y sobre el se aplico un ajuste fino con GRPO (Group Relative Policy Optimization) usando la libreria TRL en su version 1.18.0.dev0, junto con Transformers 5.20.2, PyTorch 2.14.0, Datasets 5.1.0 y Tokenizers 0.23.3. El entrenamiento se ejecuto en infraestructura HF Jobs.

GRPO es una variante de RLHF sin modelo critico que estima la ventaja de cada respuesta comparandola con un grupo de muestras de la misma politica, lo que reduce coste de memoria frente a PPO. En este caso, el autor documenta que el resultado del entrenamiento no supero al ancestro MixSFT en el dominio D4 (verifier 0,3958 frente a 0,4033), por lo que el ajuste no genero ganancia medible en held-out. El modelo si fue utilizado como profesor de dominio IF en la fusion de la fase 5B del piloto, donde el modelo fusionado alcanzo 0,4217 en D4. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni la existencia de fases adicionales de SFT o DPO.

## Capacidades

- Generacion de texto conversacional en formato de chat (el ejemplo de la model card usa el pipeline con lista de mensajes con rol user).
- Seguimiento de instrucciones: es la especialidad declarada del ajuste, aunque los resultados medidos no muestren mejora frente a su ancestro.
- Razonamiento basico y respuesta a preguntas abiertas (el ejemplo de la model card plantea una pregunta hipotetica de eleccion).
- Entrenamiento con GRPO orientado a tareas verificables, lo que sugiere cierta capacidad para producir respuestas estructuradas o evaluables.
- No hay evidencia disponible sobre soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking explicito.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Experimentacion academica con GRPO: el modelo sirve como referencia reproducible para estudiar por que el RL no mejora a modelos pequenos en ciertos dominios, gracias a que la model card publica resultados negativos junto al checkpoint.
- Prototipado de asistentes conversacionales ligeros: con 596 M de parametros puede ejecutarse en CPU o GPU de gama baja para validar flujos de chat antes de escalar a modelos mayores.
- Componente en fusiones de modelos: el propio piloto lo uso como profesor IF en la fase 5B, por lo que es un candidato para tecnicas de model merging o destilacion.
- Generacion de respuestas a preguntas abiertas en demos: el ejemplo de la model card (pregunta hipotetica sobre viaje en el tiempo) ilustra su uso en interfaces de demostracion.
- Evaluacion de pipelines de RL: util como baseline para comparar harness de evaluacion (D3 F1 0,434, D4 verifier 0,3958) frente a otros ajustes del mismo piloto.
- Fine-tuning posterior: al ser Apache 2.0 y safetensors, puede recuantizarse a GGUF y ajustarse de nuevo para tareas concretas de seguimiento de instrucciones en dominios especificos.
- Educacion e investigacion sobre alineamiento: su model card documenta el proceso completo (base, SFT, GRPO, fusion), lo que lo hace util en cursos o talleres sobre RLHF.

## Benchmarks y rendimiento

| Benchmark | ThoxMOPD-Pilot1a-Expert-IF | ThoxMOPD-Pilot1a-MixSFT (ancestro) | Modelo fusionado fase 5B |
|---|---|---|---|
| D4 verifier (held-out) | 0,3958 | 0,4033 | 0,4217 |
| D3 F1 | 0,434 | No disponible | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos medidos son los del harness interno del piloto.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 1,2 GB solo para pesos (596 M x 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en int8: aproximadamente 0,6 GB; en int4 (GGUF Q4): aproximadamente 0,3-0,4 GB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en GPUs integradas o CPU con llama.cpp.
- GPU recomendadas para produccion: no aplica realmente; para lotes grandes o baja latencia, una A10G o L4 es mas que suficiente.
- Opciones de despliegue: transformers (pipeline), text-generation-inference (el modelo incluye el tag endpoints_compatible), vLLM, llama.cpp y Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera decodificacion de decenas a cientos de tokens por segundo en GPU consumer, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ThoxMOPD-Pilot1a-Expert-IF | ~596 M | No disponible | Apache 2.0 | Piloto experimental, resultados D4 0,3958 |
| Qwen2.5-0.5B-Instruct | ~494 M | 32.768 tokens (segun familia Qwen2.5) | Apache 2.0 | Base comercial de referencia en ese rango |
| SmolLM2-360M-Instruct | ~360 M | 8.192 tokens (segun familia SmolLM2) | Apache 2.0 | Alternativa ligera de Hugging Face |
| TinyLlama-1.1B-Chat | ~1,1 B | 2.048 tokens | Apache 2.0 | Mayor tamano, contexto mas corto |

La comparacion es aproximada: no hay benchmarks comunes publicados para este modelo frente a las alternativas, por lo que la eleccion entre ellos debe basarse en validacion propia. El contexto de los modelos comparables se cita segun sus familias, no segun medicion directa en esta ficha.

## Limitaciones y advertencias

- El ajuste GRPO no mejoro al ancestro MixSFT en su dominio objetivo (D4 0,3958 frente a 0,4033), por lo que el beneficio del entrenamiento es cuestionable.
- Modelo de piloto experimental con 1 descarga y 0 likes en el momento de redactar: sin comunidad, sin issues resueltos y sin validacion independiente.
- Riesgo elevado de alucinacion por su tamano reducido y por la ausencia de datos de evaluacion en tareas factuales.
- Idiomas soportados no documentados; probablemente herede el sesgo hacia ingles de la familia Qwen3, pero no esta confirmado.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con documentos largos.
- Sin evidencia de soporte de tool calling ni de modo thinking; no asumir capacidades de agente.
- Licencia Apache 2.0 permite uso comercial, pero la falta de garantias y de evaluacion hace recomendable no desplegarlo en produccion sin pruebas propias.
- La model card esta mayoritariamente generada por plantilla de TRL; la informacion sobre datos de entrenamiento es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxMOPD-Pilot1a-Expert-IF
- Modelo base (MixSFT): https://huggingface.co/Thox-ai/ThoxMOPD-Pilot1a-MixSFT
- Paper de GRPO (DeepSeekMath): https://huggingface.co/papers/2402.03300
- Repositorio de TRL: https://github.com/huggingface/trl
