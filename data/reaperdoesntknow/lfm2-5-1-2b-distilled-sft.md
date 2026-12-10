# reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT

## Resumen

LFM2.5-1.2B-Distilled-SFT es un modelo de lenguaje de 1.200 millones de parámetros desarrollado por Reaperdoesntrun (división de investigación de Convergent Intelligence LLC) a partir del modelo instructivo de Liquid AI `liquid/LFM2.5-1.2B-Instruct`. El modelo se construye en dos fases: primero una destilación de conocimiento desde el profesor MoE híbrido de 24B `liquid/LFM2-24B-A2B` sobre datos de cadena de pensamiento (CoT) de dominios STEM, y después un ajuste supervisado (SFT) sobre inferencia lógica formal. El objetivo es añadir razonamiento estructurado en matemáticas, física y lógica a un sustrato híbrido SSM + atención extremadamente eficiente, pensado para despliegue en dispositivo.

La relevancia del modelo radica en su arquitectura: no es un transformer puro, sino un modelo híbrido de espacio de estados (SSM) y atención, lo que permite velocidades de 239 tok/s en CPU AMD y un consumo de memoria inferior a 1 GB. El autor lo presenta como la primera canalización de destilación ponderada por demostración más SFT aplicada a una arquitectura no transformer. La ventana de contexto de entrenamiento es de solo 1024 tokens, lo que lo sitúa en el segmento de aplicaciones de razonamiento corto y edge computing, no en el de asistentes de contexto largo.

El modelo se distribuye con licencia Apache 2.0, únicamente en inglés, y cuenta con versiones cuantizadas GGUF publicadas en un repositorio separado. Su tamaño de 1,3B parámetros reales (según safetensors) y su repo de 2,6 GB lo hacen manejable en hardware de consumo modesto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM2.5 híbrida (SSM + atención) |
| Parámetros totales | 1.304.558.336 (1,3B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (entrenamiento) |
| Tipos de cuantización | GGUF (versiones cuantizadas en repo separado); entrenamiento en bf16, inferencia en fp32/bf16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible |
| Modelo base | liquid/LFM2.5-1.2B-Instruct |
| Modelo profesor | liquid/LFM2-24B-A2B |
| Desarrollador | Reaperdoesntrun / Convergent Intelligence LLC (Research Division) |
| Pipeline | text-generation |
| Librería | transformers |
| Tamaño del repo | 2,6 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM2.5 de Liquid AI, que combina capas de espacio de estados (SSM) con capas de atención en un diseño híbrido. Esta elección no es casual: el autor argumenta que los componentes SSM destacan en la propagación secuencial de estado, lo que encaja con la inferencia lógica formal, donde cada premisa actualiza un estado lógico y la conclusión se deriva del estado final. El entrenamiento se divide en dos etapas. La primera es una destilación de conocimiento desde el profesor `LFM2-24B-A2B` (24B MoE híbrido con 2B parámetros activos por token), que comparte arquitectura con el estudiante, lo que facilita la transferencia de patrones de razonamiento mediante divergencia KL. Los datos son 2.802 muestras CoT STEM de cinco dominios: álgebra lineal (667), ecuaciones diferenciales (636), electromagnetismo (580), matemáticas (576) y mecánica clásica (343), todas del usuario 0xZee. La función de pérdida combina entropía cruzada ponderada por demostración (55%, con peso 2,5x a 1,5x sobre tokens de derivación) y divergencia KL de destilación (45%, T=2.0, escalada por T²). Hiperparámetros: 1 época, batch efectivo 8, LR 1,5e-5 a 1e-6 con coseno, precisión bf16.

La segunda etapa es un SFT sobre `KK04/LogicInference_OA`, una reproducción del dataset LogicInference de Santiago Ontañón (Google Research) formateado para instrucciones. Son 5.491 problemas de inferencia únicos extendidos a unos 54.607 pares instrucción-respuesta, con split IID y formato LOGICINFERENCEe (inferencia primero, respuesta al final). Hiperparámetros: 1 época, batch efectivo 8, LR 5e-6 (conservador para preservar el backbone), gradient checkpointing activado, bf16. El formato de entrenamiento de la etapa 1 usa una plantilla con "Solve the following problem carefully and show a rigorous derivation" seguida de Problem/Proof/Final Answer; la etapa 2 usa una plantilla con "### Instruction:" y "### Response:".

## Capacidades

- Generación de texto y razonamiento en cadena de pensamiento (CoT) para problemas STEM.
- Razonamiento matemático estructurado: álgebra lineal, ecuaciones diferenciales, matemáticas generales.
- Razonamiento físico: electromagnetismo y mecánica clásica.
- Inferencia lógica formal: cadenas de lógica proposicional, derivación de conclusiones a partir de premisas.
- Generación de derivaciones rigurosas paso a paso con formato Problem/Proof/Final Answer.
- Respuesta a instrucciones en formato instrucción-respuesta.
- Inferencia eficiente en CPU y NPU móvil (239 tok/s en CPU AMD, 82 tok/s en NPU móvil según el autor).
- Capacidades multilingües: limitadas al inglés.
- Tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes o razonamiento multi-paso autónomo: no disponible (no se documenta).
- Modo thinking explícito con etiquetas think: no documentado en la información disponible.
- Visión o audio: no soportado.

## Casos de uso

- Tutoría STEM en dispositivo: el modelo puede resolver sistemas de ecuaciones, derivar resultados de mecánica clásica o explicar electromagnetismo paso a paso, y su consumo inferior a 1 GB de RAM permite integrarlo en aplicaciones educativas móviles sin conexión.
- Verificación de inferencias lógicas en pipelines de datos: dado un conjunto de premisas en formato instrucción, el modelo genera la conclusión formal, útil para validación de reglas en sistemas expertos o motores de decisión.
- Asistente de razonamiento en IoT y edge: con 239 tok/s en CPU AMD y 82 tok/s en NPU móvil, puede ejecutarse en gateways industriales o dispositivos embebidos para resolver problemas de lógica y cálculo en tiempo real.
- Generación de explicaciones matemáticas para documentación técnica: el formato Problem/Proof/Final Answer produce derivaciones listas para insertar en manuales o materiales didácticos de asignaturas científicas.
- Preprocesamiento de problemas STEM en pipelines de datos: el modelo puede generar cadenas de razonamiento sintéticas sobre álgebra, ecuaciones diferenciales o mecánica para aumentar datasets de entrenamiento de modelos mayores.
- Prototipado rápido de razonamiento lógico en investigación: al ser un modelo pequeño con licencia Apache 2.0, sirve para experimentar con arquitecturas híbridas SSM + atención en tareas de inferencia formal sin requerir GPU de datacenter.
- Filtrado y clasificación de razonamientos: puede evaluar si una derivación lógica es válida generando la conclusión esperada y comparándola, útil en sistemas de control de calidad de contenido científico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de eficiencia: 239 tok/s en CPU AMD y 82 tok/s en NPU móvil, con consumo inferior a 1 GB de RAM.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6 GB en fp32 (tamaño del repo); en bf16 unos 2,6 GB; las versiones GGUF cuantizadas reducen el requisito por debajo de 1 GB de RAM según el autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 4 GB o más de VRAM (GTX 1650, RTX 3050, etc.); también en CPU y NPU móvil.
- Opciones de despliegue: transformers (código de ejemplo en la model card), llama.cpp y Ollama mediante los GGUF publicados en `reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT-GGUF`; vLLM y TGI no están documentados para esta arquitectura híbrida en la información disponible.
- Latencia y throughput: 239 tok/s en CPU AMD y 82 tok/s en NPU móvil, según el autor; no se reportan cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Distilled-SFT | 1,3B | 1024 | Apache 2.0 | Híbrido SSM + atención, destilado STEM y lógica | Hugging Face (safetensors + GGUF) |
| liquid/LFM2.5-1.2B-Instruct | 1,2B | no disponible | Apache 2.0 (según modelo base) | Híbrido SSM + atención, instructivo general | Hugging Face |
| liquid/LFM2-24B-A2B | 24B (2B activos) | no disponible | no disponible | MoE híbrido SSM + atención, profesor | Hugging Face |
| Modelos transformer pequeños de 1-2B (p. ej. familia Qwen o Llama) | 1-2B | 4K-32K típicamente | varía | Transformer puro, propósito general | Hugging Face |

La comparativa directa con modelos transformer de tamaño similar es limitada porque no hay benchmarks publicados para este modelo. La ventaja diferencial frente a alternativas transformer de 1-2B es la eficiencia en CPU y NPU derivada de la arquitectura SSM, junto con el ajuste específico en razonamiento STEM y lógica formal; la desventaja es la ventana de contexto de 1024 tokens y el soporte exclusivo de inglés.

## Limitaciones y advertencias

- Ventana de contexto muy corta: 1024 tokens de entrenamiento, insuficiente para conversaciones multi-turno largas o documentos extensos.
- Solo inglés: no se documenta soporte de otros idiomas, incluido el castellano.
- Riesgo de alucinación: como todo modelo generativo pequeño, puede producir derivaciones matemáticas o lógicas plausibles pero incorrectas; no se reportan evaluaciones de fiabilidad.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datasets específicos de 0xZee y KK04, puede heredar sesgos de esos corpus.
- Especialización estrecha: el ajuste se centra en STEM y lógica formal; el rendimiento en tareas generales de conversación puede degradarse respecto al modelo base.
- Sin soporte documentado de tool calling, agentes o modo thinking explícito, lo que limita su uso en pipelines agénticos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni evaluaciones de seguridad para producción.
- El modelo es un trabajo de investigación de un autor individual (Reaperdoesntrun) sin el respaldo de un laboratorio grande; la validación independiente es escasa (0 likes, 1709 descargas en el momento de la ficha).
- La cuantización GGUF está en un repo separado y no se detallan los niveles disponibles ni su impacto en calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT
- Versiones GGUF: https://huggingface.co/reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT-GGUF
- Modelo base: https://huggingface.co/liquid/LFM2.5-1.2B-Instruct
- Modelo profesor: https://huggingface.co/liquid/LFM2-24B-A2B
- Dataset de inferencia lógica: https://huggingface.co/datasets/KK04/LogicInference_OA
- Paper de LogicInference (Ontañón, Google Research): https://openreview.net/pdf?id=HAGeIS_Lcg9
- Datasets CoT de 0xZee: https://huggingface.co/0xZee
- Convergent Intelligence LLC: https://convergentintel.com
