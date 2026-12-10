# Phuc-HugigFace/qwen3.5-2b-diamond-sft-mcare-lora

## Resumen

Qwen3.5-2B-FT-M-CARE-LoRA es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo base Qwen/Qwen3.5-2B. Lo desarrolla el autor independiente Pham Dinh Phuc (Phuc-HugigFace) y su objetivo es dotar a un modelo pequeno de 2.000 millones de parametros de capacidades de escucha empatica y razonamiento clinico en dos modos, orientadas a conversaciones de apoyo psicologico. El adaptador se presenta como el checkpoint de partida ("Diamond SFT") para una fase posterior de aprendizaje por refuerzo con GRPO en linea.

El modelo no es un modelo completo, sino un conjunto de pesos PEFT que debe cargarse junto al modelo base Qwen3.5-2B mediante la libreria `peft`. El repositorio ocupa 0,4 GB y contiene unicamente los pesos del adaptador en formato safetensors. Su interes practico radica en que demuestra como un modelo de 2B puede especializarse en un dominio sensible (psicologia clinica, empatia) con un coste de entrenamiento bajo mediante LoRA.

La relevancia es limitada por su escasa adopcion (12 descargas, 0 likes) y por la ausencia de benchmarks publicados, pero resulta un ejemplo util de pipeline SFT -> RL para dominios especializados con modelos pequenos y licencia permisiva Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Qwen3.5-2B); r=16, alpha=32 en q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.5-2B tiene 2.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (configuracion de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en bfloat16; el modelo base admitiria cuantizacion estandar, no documentada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 y alpha 32 sobre todas las proyecciones lineales del transformer base (atencion y MLP: q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). El entrenamiento fue un SFT en precision mixta bfloat16 sobre un dataset denominado "Diamond Clinical SFT Mixture", compuesto por aproximadamente 37.931 dialogos multi-turno de tematica clinica y empatia. La longitud de contexto usada en el entrenamiento fue de 8.192 tokens.

La innovacion declarada es el modo dual de razonamiento clinico mediante etiquetas think, que permite al modelo separar el razonamiento interno del mensaje final dirigido al usuario. Este adaptador se concibe como politica inicial para una fase posterior de refuerzo con GRPO en linea, lo que sugiere un pipeline de dos etapas (SFT y luego RL) orientado a mejorar la calidad de las respuestas empaticas. No se detalla la composicion exacta del dataset, el numero de tokens totales ni si hubo etapas de RLHF o DPO en esta fase.

## Capacidades

- Generacion de texto conversacional multi-turno orientada a dialogo de apoyo.
- Escucha empatica y formulacion de respuestas con tono clinico y comprensivo.
- Razonamiento clinico en modo dual mediante etiquetas think, separando el razonamiento interno de la respuesta al usuario.
- Especializacion en psicologia clinica y conversaciones de salud mental.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas mas alla del modo think.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Prototipado de asistentes de apoyo emocional: el adaptador esta entrenado sobre dialogos clinicos multi-turno, por lo que puede generar respuestas empaticas en conversaciones de acompanamiento, util para validar un producto antes de invertir en modelos mayores.
- Investigacion en IA conversacional para salud mental: sirve como punto de partida reproducible (SFT) para experimentar con fases posteriores de RL (GRPO) y medir su impacto en la calidad de las respuestas.
- Generacion de respuestas de primera linea en chatbots de triaje emocional: con 2B de parametros y contexto de 8.192 tokens, puede desplegarse en entornos con recursos limitados para clasificar y responder a mensajes iniciales antes de derivar a un profesional.
- Simulacion de pacientes para formacion: el modelo puede encarnar roles de paciente en dialogos de practica para estudiantes de psicologia, gracias a su ajuste sobre conversaciones clinicas.
- Generacion de material de divulgacion psicologica: puede redactar explicaciones empaticas y accesibles sobre conceptos de salud mental en un tono controlado.
- Base para fine-tuning adicional en dominios concretos: al ser un adaptador LoRA pequeno (0,4 GB) sobre un modelo Apache 2.0, es facil de fusionar, reentrenar o combinar con otros adaptadores para nichos especificos.
- Despliegue en dispositivos con recursos modestos: un modelo de 2B cuantizado cabe en GPU de consumo, lo que permite prototipos locales de asistente conversacional sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 2B en bfloat16 requiere aproximadamente 4-5 GB; en cuantizacion de 8 bits unos 2,5-3 GB y en 4 bits alrededor de 1,5-2 GB (estimaciones estandar para 2B, no verificadas para este adaptador).
- GPU recomendadas: para desarrollo, una RTX 3060/4060 con 8 GB o superior es suficiente; para produccion con mayor throughput, A10G, L4 o A100.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM o mas, especialmente con cuantizacion.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card); el modelo base puede servirse con vLLM, TGI o llama.cpp tras fusionar el adaptador, aunque estas rutas no estan documentadas por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-FT-M-CARE-LoRA | 2B (base) + LoRA | 8.192 | Adaptador SFT clinico | Apache 2.0 | Hugging Face, 12 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Modelo completo | No disponible en la informacion | Hugging Face |
| Alternativas de asistente clinico de 2B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de modelos comparables de la misma categoria con informacion verificable en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo completo: requiere cargar el modelo base Qwen3.5-2B junto con el adaptador mediante peft; no funciona de forma autonoma.
- Ausencia total de benchmarks: no hay evidencia publicada de calidad, seguridad ni sesgos, lo que impide validar su rendimiento real.
- Riesgo elevado de alucinacion: un modelo de 2B ajustado sobre dialogos clinicos puede generar consejos de salud mental inexactos o peligrosos; no debe usarse como sustituto de atencion profesional.
- Dominio sensible: cualquier despliegue en salud mental exige supervision humana, filtros de seguridad y protocolos de derivacion a profesionales.
- Idiomas no declarados: se desconoce si el ajuste conserva el multilingueismo del modelo base o si esta sesgado hacia un idioma concreto.
- Sesgos desconocidos: no se documenta la composicion del dataset ni los sesgos potenciales derivados de los dialogos clinicos utilizados.
- Adopcion minima: 12 descargas y 0 likes indican que el modelo no ha sido validado por la comunidad.
- Licencia Apache 2.0 permisiva para uso comercial, pero la responsabilidad legal y etica del uso en contextos clinicos recae en el desplegador.
- Contexto de entrenamiento de 8.192 tokens: conversaciones mas largas pueden degradar la calidad de las respuestas.

## Enlaces

- Hugging Face: https://huggingface.co/Phuc-HugigFace/qwen3.5-2b-diamond-sft-mcare-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Libreria PEFT: https://github.com/huggingface/peft
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
