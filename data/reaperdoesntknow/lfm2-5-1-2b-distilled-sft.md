# reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT

## Resumen

LFM2.5-1.2B-Distilled-SFT es un modelo de lenguaje de 1.200 millones de parámetros desarrollado por Reaperdoesntrun (Convergent Intelligence LLC, Research Division) a partir del modelo base liquid/LFM2.5-1.2B-Instruct de Liquid AI. Se trata de un ajuste fino en dos etapas: primero destilación de conocimiento desde un profesor MoE híbrido de 24B parámetros (LFM2-24B-A2B) sobre datos de cadena de pensamiento (CoT) de dominios STEM, y después un SFT sobre inferencia lógica formal. El resultado es un modelo pequeño orientado a razonamiento estructurado en matemáticas, física y lógica proposicional.

La relevancia del modelo radica en dos factores. Por un lado, emplea la arquitectura híbrida LFM2.5 (SSM + atención), que según la model card alcanza 239 tok/s en CPU AMD y 82 tok/s en NPU móvil con un consumo de RAM inferior a 1 GB, lo que lo sitúa en la categoría de modelos para edge computing. Por otro, el autor lo presenta como la primera pipeline de destilación ponderada por demostración más SFT aplicada a una arquitectura no transformer, lo que constituye un experimento metodológico interesante aunque de alcance limitado.

El modelo tiene 1.304.558.336 parámetros reales según los pesos en safetensors, una longitud de contexto de entrenamiento de 1024 tokens y licencia Apache 2.0. Está pensado exclusivamente para inglés y su pipeline es text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2.5 (híbrida SSM + atención) |
| Parametros totales | 1.304.558.336 (1,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (entrenamiento) |
| Tipos de cuantizacion | GGUF disponible en repo separado; precisión nativa bf16/fp32 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Modelo base | liquid/LFM2.5-1.2B-Instruct |
| Modelo profesor | liquid/LFM2-24B-A2B |
| Desarrollador | Reaperdoesntrun / Convergent Intelligence LLC |
| Fecha de creación | 2026-03-25 |
| Descargas | 1463 |
| Tamaño del repo | 2,6 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM2.5 de Liquid AI, que combina capas de espacio de estados (SSM) con capas de atención tradicional en un esquema híbrido. El autor argumenta que los componentes SSM son especialmente adecuados para la propagación secuencial de estado, lo que encaja con cadenas de inferencia lógica proposicional donde cada premisa actualiza un estado lógico y la conclusión se deriva del estado final.

El entrenamiento se realizó en dos etapas. La primera consistió en destilación de conocimiento desde LFM2-24B-A2B (MoE híbrido de 24B con 2B activos por token) sobre 2.802 muestras CoT de cinco dominios STEM: álgebra lineal (667), ecuaciones diferenciales (636), electromagnetismo (580), matemáticas (576) y mecánica clásica (343). La función de pérdida combinó cross-entropy ponderada por demostración (55%, con peso 2,5x→1,5x sobre tokens de derivación) y divergencia KL de destilación (45%, T=2.0 escalada por T²). Se usó 1 epoch, batch efectivo 8, learning rate 1,5e-5→1e-6 con decaimiento coseno y precisión bf16. La segunda etapa aplicó SFT sobre KK04/LogicInference_OA, una reproducción del dataset LogicInference de Santiago Ontañón (Google Research), con 5.491 problemas únicos de inferencia extendidos a ~54.607 pares instrucción-respuesta, 1 epoch, batch efectivo 8, learning rate 5e-6 y gradient checkpointing.

## Capacidades

- Generación de texto con razonamiento estructurado paso a paso en dominios STEM (matemáticas, física, álgebra lineal, ecuaciones diferenciales, mecánica clásica).
- Inferencia lógica formal: resolución de problemas de lógica proposicional con formato inferencia-primero y respuesta-al-final.
- Derivación matemática explícita: el formato de la etapa 1 fuerza la producción de una "Proof" antes de la "Final Answer".
- Razonamiento de cadena de pensamiento (CoT) en inglés.
- Ejecución sobre hardware de baja potencia: CPU, NPU móvil, dispositivos IoT.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes multi-paso.
- No se documenta capacidad de visión, audio ni otras modalidades.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Tutoría de matemáticas en dispositivo: el modelo puede resolver sistemas de ecuaciones y derivar paso a paso en un dispositivo móvil o navegador, gracias a su consumo inferior a 1 GB de RAM y su formato de salida con "Proof" explícita.
- Asistente de lógica para estudiantes: dado un conjunto de premisas proposicionales, el modelo genera la inferencia siguiendo el formato de la etapa 2, útil en herramientas educativas de lógica formal.
- Preprocesado de problemas STEM en pipelines offline: integrado en un flujo que clasifica o resuelve problemas de física y matemáticas sin depender de API en la nube, apropiado por su licencia Apache 2.0 y su tamaño reducido.
- Inferencia en edge/IoT: despliegue en dispositivos con NPU (82 tok/s según la model card) para asistentes técnicos locales en entornos sin conectividad.
- Generación de explicaciones didácticas de derivaciones: el sesgo de la etapa 1 hacia tokens de derivación produce explicaciones detalladas de pasos intermedios, útil en documentación técnica educativa.
- Prototipado de investigación en destilación sobre arquitecturas no transformer: sirve como referencia reproducible para estudiar la transferencia de razonamiento entre modelos híbridos SSM+atención.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de eficiencia: 239 tok/s en CPU AMD, 82 tok/s en NPU móvil y consumo inferior a 1 GB de RAM, sin comparaciones en MMLU, GSM8K, HumanEval ni conjuntos de lógica formal.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2,6 GB (tamaño de los pesos); en fp32, unos 5,2 GB.
- En cuantización GGUF de 4 bits, el modelo debería ocupar en torno a 0,7-0,9 GB, coherente con la afirmación de "sub-1GB RAM" de la model card.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, etc.) para bf16; para fp32 se recomienda 8 GB o más. En A100/H100 el modelo es sobredimensionado para su tamaño y se infrautilizaría.
- Cabe holgadamente en GPU consumer y en CPU.
- Opciones de despliegue: transformers (documentado en la model card), llama.cpp/Ollama a través del repo GGUF (reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT-GGUF). No se documenta compatibilidad explícita con vLLM ni TGI.
- Latencia y throughput: 239 tok/s en CPU AMD y 82 tok/s en NPU móvil según el autor; no se reportan cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Distilled-SFT | 1,2B | 1024 | Híbrida SSM + atención | Apache 2.0 | Especializado en STEM y lógica vía destilación + SFT |
| liquid/LFM2.5-1.2B-Instruct (base) | 1,2B | no disponible | Híbrida SSM + atención | Apache 2.0 | Modelo generalista de instrucciones del que deriva |
| liquid/LFM2-24B-A2B (profesor) | 24B (2B activos) | no disponible | MoE híbrida SSM + atención | no disponible | Profesor de la destilación, mucho mayor |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Transformer | Apache 2.0 | Alternativa generalista con contexto mucho mayor |

La comparación con modelos transformer de tamaño similar (Qwen2.5-1.5B, Llama-3.2-1B) favorece a este modelo en eficiencia de inferencia en CPU y en especialización STEM/lógica, pero lo penaliza en longitud de contexto (1024 frente a 32.768 en Qwen2.5) y en cobertura de idiomas (solo inglés).

## Limitaciones y advertencias

- Contexto de entrenamiento muy corto (1024 tokens), insuficiente para conversaciones multi-turno largas o documentos extensos.
- Solo inglés; no se garantiza comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinación en derivaciones matemáticas: el modelo puede producir pasos plausibles pero incorrectos, especialmente fuera de los cinco dominios STEM del dataset de destilación.
- El dataset de la etapa 1 es pequeño (2.802 muestras) y procede de un único autor (0xZee), lo que limita la diversidad de estilos y problemas.
- La etapa 2 usa una reproducción del dataset LogicInference; puede heredar sesgos de formato o de distribución de esa reproducción.
- El autor afirma ser "la primera pipeline" de destilación sobre arquitectura no transformer; esta afirmación no está verificada de forma independiente.
- No se documentan evaluaciones de sesgo, seguridad ni robustez adversarial.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el profesor tienen sus propias condiciones que conviene revisar.
- El modelo no documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran function calling.
- La fecha de creación (2026-03-25) y la de actualización (2026-12-03) son posteriores a la mayoría de referencias del ecosistema; conviene verificar la vigencia de los enlaces y del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT
- Versión GGUF: https://huggingface.co/reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT-GGUF
- Modelo base: https://huggingface.co/liquid/LFM2.5-1.2B-Instruct
- Modelo profesor: https://huggingface.co/liquid/LFM2-24B-A2B
- Dataset de inferencia lógica: https://huggingface.co/datasets/KK04/LogicInference_OA
- Paper de LogicInference (Santiago Ontañón): https://openreview.net/pdf?id=HAGeIS_Lcg9
- Autor de los datasets STEM: https://huggingface.co/0xZee
- Convergent Intelligence LLC: https://convergentintel.com
