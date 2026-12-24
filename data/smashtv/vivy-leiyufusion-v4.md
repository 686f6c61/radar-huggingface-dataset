# SmashTV/VIVy-LeiyuFusion-v4

## Resumen

VIVy-LeiyuFusion-v4 es un adaptador LoRA en chino para reconocimiento de emociones y computación afectiva, desarrollado por el usuario SmashTV dentro de su proyecto de investigación "VIVy 人格内核" (núcleo de personalidad VIVy). Se construye sobre el modelo base Johnson8187/Chinese-Emotion-Small, un backbone mDeBERTa, y añade incrementos de baja jerarquía en las capas query/value más una cabeza multitarea. Su propósito no es generar diálogo, sino estimar señales contextuales del hablante —valencia, arousal, nueve dimensiones evaluativas, intención, emoción y regulación— para que el núcleo de VIVy calibre los grados de "abruptitud" y "vulnerabilidad" en conversaciones reales.

El checkpoint es muy compacto: 993.484 parámetros entrenables, de los cuales 589.824 corresponden a los deltas LoRA (rank 16) y 403.616 a la cabeza multitarea. El modelo está especializado en chino y se entrenó con 1.488 turnos de diálogo de la obra teatral "雷雨" (Tormenta de truenos), lo que explica su orientación a la calibración afectiva en contexto dramático y conversacional.

Es relevante porque ejemplifica una arquitectura híbrida reducida (loRA + gate de fusión por dimensión) útil para integrar en pipelines de agentes conversacionales con requisitos mínimos de cómputo, aunque su alcance es experimental y su licencia no está declarada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre backbone mDeBERTa (Chinese-Emotion-Small) + cabeza multitarea + gate de fusión |
| Parametros totales | 993.484 entrenables (589.824 LoRA rank 16 + 403.616 cabeza + 44 gate) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en FP32) |
| Idiomas soportados | Chino (zh) |
| Licencia | No disponible |
| Formato de pesos | PyTorch checkpoint (.pt) + vivy_model.json; no compatible con AutoModel ni PEFT estándar |

## Arquitectura y entrenamiento

El modelo parte de un backbone mDeBERTa congelado (Johnson8187/Chinese-Emotion-Small). Sobre él se aplican incrementos de baja jerarquía (rank 16) en las capas query/value de las 12 capas, sumando 589.824 parámetros. Encima, una cabeza multitarea de 403.616 parámetros predice valencia y arousal del hablante, nueve dimensiones evaluativas, intención, emoción y regulación. Un gate de fusión por dimensión (44 parámetros) aprende el peso de mezcla entre las lecturas neuronales y la evaluación independiente de 11 magnitudes continuas.

El entrenamiento utiliza 1.488 turnos de las 13 escenas de la obra "雷雨" (con otras dos escenas para validación). La entrada se limita al turno actual, indicaciones escénicas, el turno previo adyacente en la misma escena y el identificador de hablante/receptor. Para el gate de fusión se retienen predicciones neuronales por escena junto con una lectura docente independiente del mismo turno. Las etiquetas provienen de modelos y reglas, no de mediciones psicológicas humanas. El checkpoint se denomina "120" por el número de rondas de entrenamiento del gate de fusión. No se menciona RLHF ni DPO.

## Capacidades

- Estimación de señales afectivas en texto chino: valencia, arousal, intención, emoción y regulación.
- Predicción de nueve dimensiones evaluativas continuas por turno.
- Fusión aprendida entre lectura neuronal y evaluación independiente mediante gate por dimensión.
- Calibración de "abruptitud" y "vulnerabilidad" para el núcleo de decisión VIVy.
- Procesamiento de contexto conversacional limitado (turno actual + indicaciones escénicas + turno previo).
- Integración con el núcleo VIVy mediante `load_candidate` para actualizar estado y trayectoria.
- No genera diálogo ni texto libre.
- No se documenta soporte de tool calling, agentes multi-paso ni capacidades multimodales.

## Casos de uso

- Calibración afectiva en un agente conversacional VIVy: el adaptador recibe el turno actual y el contexto inmediato del personaje y devuelve valencias y arousal que el núcleo usa para ajustar abruptitud y vulnerabilidad; es adecuado por su bajo coste (menos de un millón de parámetros) y su integración directa en el flujo de decisión.
- Sistemas de evaluación emocional en chatbots en chino: permite clasificar intención (por ejemplo, `comfort`) y estado emocional en cada turno sin necesidad de un LLM de gran tamaño.
- Investigación en computación afectiva sobre diálogo teatral: reproduce los experimentos de las 13 escenas de "雷雨" con verificación de SHA-256 y configuraciones documentadas.
- Análisis de obras dramáticas en chino: por turno, extrae perfil emocional de personajes y detecta cambios de estado.
- Módulo de preprocesado para pipelines de agentes: al ser un LoRA rank 16 sobre mDeBERTa, se puede ejecutar en CPU y alimentar decisiones de regulación en un núcleo de agentes.
- Prototipado rápido de clasificación emocional: el gate de fusión permite combinar lecturas neuronales con reglas externas, útil para experimentar con mezclas docentes.
- Auditoría de sesgos en modelos afectivos: el checkpoint y sus métricas de calibración permiten medir sobrestimas de arousal en frases neutras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint pesa 3.991.261 bytes (FP32) y el backbone mDeBERTa requiere memoria adicional; es ejecutable en CPU según el propio autor.
- GPU recomendadas: no disponible; el autor documenta ejecución en CPU con Python 3.11.
- Cabe en GPU consumer: no disponible, pero por tamaño (menos de 1M parámetros entrenables + backbone pequeño) es previsible que quepa en cualquier GPU consumer; no se confirma.
- Opciones de despliegue: no compatible con vLLM, llama.cpp, Ollama ni TGI; requiere el cargador personalizado `vivy_neural.modules.leiyu_fusion.load_candidate` del repositorio GitHub de VIVy.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VIVy-LeiyuFusion-v4 | 993.484 entrenables (LoRA + cabeza) | No disponible | Reconocimiento emocional contextual en chino | No disponible | HF (peso .pt) |
| Johnson8187/Chinese-Emotion-Small | No disponible | No disponible | Emoción en chino | No disponible | HF |
| Modelos de emoción mDeBERTa generales | No disponible | No disponible | Clasificación emocional | Variable | HF |

## Limitaciones y advertencias

- Entrenado sobre diálogo teatral en chino ("雷雨"); puede no generalizar bien a conversación cotidiana en chino.
- El autor advierte sobre sobrestimación del arousal en frases neutras o calmadas.
- Las etiquetas provienen de modelos y reglas, no de medidas psicológicas humanas; no debe usarse para diagnóstico psicológico ni decisiones de alto impacto sobre personas.
- El modelo no está pensado para generar texto; es un módulo de calibración afectiva.
- Licencia no declarada, lo que impide determinar condiciones de uso comercial en producción.
- No es cargable con `AutoModel` ni PEFT estándar; requiere el cargador del repositorio y verificación de SHA-256.
- La longitud de contexto no está documentada.
- Solo soporta chino.
- Riesgo de alucinación: no aplica al no generar texto, pero sí riesgo de etiquetas incorrectas en dominios fuera del entrenamiento.
- El autor indica que no redistribuye el backbone de terceros ni los textos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/SmashTV/VIVy-LeiyuFusion-v4
- Backbone: https://huggingface.co/Johnson8187/Chinese-Emotion-Small
- Backbone revisión fija: https://huggingface.co/Johnson8187/Chinese-Emotion-Small/tree/a8b83db21e778e99d56058124eaab4ab99efe598
- Repositorio GitHub VIVy: https://github.com/Smash-TV/VIVy
- Repositorio (commit fijado): https://github.com/Smash-TV/VIVy/tree/15c35897a4d270d39607ab48a282bb874b8f5116
- Documentación de entrenamiento e entrada: https://github.com/Smash-TV/VIVy/blob/main/docs/神经混合方案.md
- Demostración de diálogo: https://github.com/Smash-TV/VIVy/tree/main/docs/jim-hacker
- Peso del checkpoint: https://huggingface.co/SmashTV/VIVy-v4/resolve/main/VIVy_v4_120.pt
