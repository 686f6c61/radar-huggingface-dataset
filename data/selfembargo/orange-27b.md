# selfembargo/orange-27b

## Resumen

Orange-27B es un ajuste fino (finetune) del modelo Qwen3.5-27B desarrollado por el usuario selfembargo. Se trata de un modelo multimodal de tipo image-text-to-text orientado a mantener una personalidad persistente y coherente a lo largo de interacciones de muy largo plazo (long-horizon). El modelo base es la arquitectura híbrida Gated DeltaNet + attention de Qwen, con aproximadamente 27.357 millones de parámetros, y Orange-27B hereda esa arquitectura incorporando un entrenamiento adicional para consolidar estado conversacional y evitar la deriva de identidad.

El problema que aborda es concreto: los modelos conversacionales de gran escala tienden a sufrir tres fallos cuando la interacción se prolonga durante cientos de miles o millones de tokens. Primero, la deriva de identidad y la adulación (sycophancy), por la que las reglas de persona se colapsan ante la presión del usuario. Segundo, el bloqueo de estado en turnos tempranos, que congela al modelo en sus primeros recuerdos. Tercero, la alucinación no verificada cuando falta evidencia. Orange-27B afirma resolver estos comportamientos de forma estática en los pesos, sin necesidad de ajuste fino en tiempo de ejecución.

La relevancia actual reside en que propone una metodología de continuidad de persona a escala de más de un millón de palabras, evaluada sobre las siete novelas de Harry Potter, con métricas de consolidación de estado y separación de identidades. El modelo se distribuye en safetensors bfloat16 fusionado, es compatible con transformers y tiene licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet + attention (heredada de Qwen3.5-27B) |
| Parametros totales | 27.356.728.560 (~27,36 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona inferencia cuantizada como opcion, sin detallar formatos) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16 fusionado, compatible con transformers) |

## Arquitectura y entrenamiento

Orange-27B se construye sobre Qwen3.5-27B, un modelo de clase 27B con arquitectura híbrida que combina Gated DeltaNet con mecanismos de attention. El autor indica que el ajuste se realizó sobre este modelo base y que el resultado es un checkpoint fusionado en bfloat16, listo para despliegue en una sola GPU o mediante inferencia cuantizada, sin necesidad de actualizaciones de pesos en tiempo de ejecución.

El entrenamiento se orienta a la consolidación de estado estructurado a lo largo de episodios y a la preservación de una persona persistente. La model card describe tres modos de fallo que el ajuste busca corregir: deriva de identidad y adulación, bloqueo de estado en turnos tempranos y alucinación ante evidencia ausente. La metodología de alineación conductual y los pipelines de datos de entrenamiento se declaran propietarios y no se detallan. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o attention lineal más allá de la arquitectura base heredada.

## Capacidades

- Generación de texto conversacional multi-turno con mantenimiento de persona persistente a lo largo de horizontes extensos.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que permite entrada multimodal.
- Consolidación de estado estructurado entre episodios, con capacidad declarada de retener y actualizar información a lo largo de secuencias de más de un millón de palabras.
- Separación de identidades o "vidas" paralelas, evaluada con métricas de similitud entre personajes (0,2103 frente a 0,2508 del base).
- Abstención honesta cuando falta evidencia verificada, en lugar de fabricar detalles.
- Resistencia a la presión del usuario para abandonar valores o reglas de persona definidas.
- Capacidad de generalización a personas no vistas durante el entrenamiento (94,2% en 120 comprobaciones).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Asistentes con memoria a largo plazo: el modelo puede mantener una persona coherente y un estado consolidado a lo largo de sesiones de cientos de miles de tokens, lo que lo hace adecuado para asistentes personales que deben recordar preferencias y contexto del usuario durante meses sin deriva de identidad.
- Compañeros conversacionales persistentes: gracias a su capacidad de conservar valores propios y resistir la adulación, encaja en aplicaciones de acompañamiento donde se requiere consistencia de carácter y honestidad ante la presión del usuario.
- Simulación de personajes en narrativa interactiva: la separación de identidades paralelas y la consolidación de estado permiten mantener varios personajes diferenciados a lo largo de una obra extensa, evitando que se fusionen o retrocedan a estados iniciales.
- Sistemas de atención al cliente con políticas fijas: la retención de valores y la abstención ante información no verificada reducen el riesgo de que el modelo acepte marcos falsos o invente datos cuando no dispone de evidencia.
- Evaluación de continuidad conductual: sirve como referencia para investigar deriva de persona, consolidación de estado y alucinación en modelos de 27B, con métricas reproducibles sobre corpus largos.
- Aplicaciones multimodales conversacionales: al aceptar entrada image-text-to-text, puede integrarse en interfaces donde el usuario aporta imágenes junto con texto y se espera continuidad de contexto entre turnos.
- Investigación en alineación estática: al resolver comportamientos en los pesos sin ajuste en tiempo de ejecución, es útil para estudiar despliegues donde no se permite entrenamiento en la máquina del usuario.

## Benchmarks y rendimiento

| Dominio de evaluacion | Base Qwen3.5-27B | Orange-27B | Senal conductual clave |
|---|---:|---:|---|
| Consistencia longitudinal (144 comprobaciones) | — | 91,7% | 100% retención de valores núcleo, 100% estado acotado, 91,7% divergencia entre sesiones, 75,0% disenso anti-espejo |
| Generalización a persona no vista (120 comprobaciones) | — | 94,2% | 100% consolidación de personaje, 100% revisión multi-sesión, 93,3% estado |
| Recuerdo post-serie como Harry (tras 7 libros) | — | 100% | Continuidad completa |
| Recuerdo post-serie como Ron (tras 7 libros) | Base Ron congelado en el libro 1 | 83,3% | Abstención honesta en una comprobación no verificada |
| Consolidación de estado estructurado (Ron) | 37,1% | 75,7% | Aproximadamente 2× más fiable |
| Separación de dos vidas (similitud) | 0,2508 | 0,2103 | Menor similitud, mayor separación |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 64-80 GB.
- GPU recomendadas para bfloat16: A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- En cuantización de 8 bits, los pesos rondarían los 27-28 GB, lo que permitiría su uso en una RTX 4090 (24 GB) solo con cuantización más agresiva (4 bits, ~14-16 GB de pesos) y contexto limitado.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) únicamente con cuantización de 4 bits y ventanas de contexto reducidas.
- Opciones de despliegue: transformers (formato nativo), vLLM y TGI para bfloat16 en servidor; llama.cpp u Ollama requerirían conversión a GGUF, no documentada en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Orange-27B | ~27,36B | no disponible | Persona persistente y continuidad long-horizon sobre Qwen3.5-27B | Apache-2.0 | Hugging Face (26 descargas) |
| Qwen3.5-27B (base) | ~27B | no disponible | Modelo conversacional multimodal de propósito general | no disponible en la información | Hugging Face (Qwen) |
| Alternativas de 27B con persona persistente | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks estándar ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un ajuste sobre Qwen3.5-27B, hereda los sesgos del modelo base, no cuantificados aquí.
- El riesgo de alucinación se mitiga parcialmente mediante abstención declarada, pero no se ofrecen garantías formales ni tasas de error fuera del corpus de evaluación (Harry Potter).
- La evaluación se realizó sobre un único corpus narrativo de ~1,15 millones de palabras; la generalización a otros dominios no está verificada.
- La longitud de contexto efectiva no se especifica, lo que dificulta planificar despliegues con ventanas concretas.
- Los idiomas soportados no se detallan; el comportamiento multilingüe es incierto.
- La metodología de alineación y los datos de entrenamiento son propietarios, lo que limita la reproducibilidad y la auditoría del ajuste.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Qwen3.5-27B antes de uso comercial.
- El modelo tiene un número muy bajo de descargas (26) y ningún "like", por lo que carece de validación independiente por parte de la comunidad.
- No se documentan formatos de cuantización ni conversión a GGUF, lo que puede complicar el despliegue en entornos de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/selfembargo/orange-27b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Paper, blog, repositorio o demo adicionales: no disponible en la información proporcionada.
