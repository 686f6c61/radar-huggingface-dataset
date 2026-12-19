# reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT

## Resumen

LFM2.5-1.2B-Distilled-SFT es un modelo de lenguaje causal de 1.304.558.336 parámetros (aproximadamente 1,2B) desarrollado por reaperdoesntknow (Reaperdoesntrun) para la división de investigación de Convergent Intelligence LLC. Se construye sobre el modelo base liquid/LFM2.5-1.2B-Instruct y emplea una arquitectura híbrida LFM2.5 que combina componentes de espacio de estados (SSM) con atención, en lugar de un transformer puro. El modelo se ha especializado en razonamiento STEM con cadenas de pensamiento (chain-of-thought) y en inferencia lógica formal.

El entrenamiento se realizó en dos etapas: primero una destilación de conocimiento desde el modelo profesor liquid/LFM2-24B-A2B (un MoE híbrido de 24B con 2B parámetros activos) sobre 2.802 muestras de razonamiento STEM, y después un ajuste supervisado (SFT) sobre el conjunto LogicInference_OA, extendido a unos 54.607 pares instrucción-respuesta. La relevancia del modelo radica en que demuestra que un sustrato arquitectónico no-transformer (SSM híbrido) puede recibir transferencia de razonamiento por destilación y ejecutarse en hardware de borde con muy pocos recursos: según la model card, alcanza 239 tokens/s en CPU AMD y 82 tokens/s en NPU móvil con menos de 1 GB de RAM.

La licencia es Apache 2.0 y el modelo está orientado a inferencia lógica y razonamiento STEM en dispositivos de borde, móviles e IoT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM2.5 híbrida (SSM + atención) |
| Parámetros totales | 1.304.558.336 (≈1,2B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (entrenamiento) |
| Tipos de cuantización | GGUF (versiones cuantizadas publicadas en repo separado); entrenamiento en bf16; inferencia en bf16 o fp32 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); GGUF en repositorio cuantizado |

## Arquitectura y entrenamiento

El modelo parte de liquid/LFM2.5-1.2B-Instruct y conserva su arquitectura híbrida LFM2.5, que combina capas SSM (state space model) con capas de atención. La model card argumenta que los componentes SSM destacan en la propagación secuencial de estado, lo que se alinea con la inferencia lógica formal: cada premisa actualiza un estado lógico y la conclusión se deriva del estado final.

La etapa 1 de destilación utilizó como profesor a liquid/LFM2-24B-A2B, un MoE híbrido de 24B con 2B parámetros activos por token. Al compartir arquitectura profesor y estudiante, la divergencia KL transfiere patrones de razonamiento entre modelos arquitectónicamente compatibles. Los datos fueron 2.802 muestras CoT STEM de cinco dominios: álgebra lineal (667), ecuaciones diferenciales (636), electromagnetismo (580), matemáticas (576) y mecánica clásica (343), todas del autor 0xZee. La función de pérdida combinó cross-entropy ponderada por prueba (55%, con peso 2,5x→1,5x en tokens de derivación) y divergencia KL de destilación (45%, T=2,0 escalada por T²). Hiperparámetros: 1 época, batch efectivo 8, learning rate 1,5e-5→1e-6 (coseno), precisión bf16.

La etapa 2 aplicó SFT sobre KK04/LogicInference_OA, reproducción del dataset LogicInference de Santiago Ontañón (Google Research), con 5.491 problemas únicos de inferencia extendidos a ~54.607 pares instrucción-respuesta en formato LOGICINFERENCEe. Hiperparámetros: 1 época, batch efectivo 8, learning rate 5e-6 (conservador para preservar el backbone), gradient checkpointing activado, bf16.

## Capacidades

- Generación de texto en inglés con razonamiento paso a paso (chain-of-thought) mediante etiquetas think.
- Razonamiento matemático y STEM: álgebra lineal, ecuaciones diferenciales, electromagnetismo, mecánica clásica y matemáticas generales.
- Inferencia lógica formal: razonamiento proposicional encadenado a partir de premisas, con formato de instrucción dedicado.
- Derivaciones rigurosas con formato específico ("Problem / Proof / Final Answer").
- Soporte de conversación multi-turno básica (tag conversational), heredado del modelo base Instruct.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No se documenta soporte de tool calling, function calling, visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Tutoría de matemáticas y física en dispositivos de borde: el modelo puede resolver problemas de álgebra lineal, mecánica o electromagnetismo mostrando derivaciones paso a paso, y ejecutarse en CPU o NPU móvil con menos de 1 GB de RAM, lo que permite integrarlo en aplicaciones educativas offline sin conexión a la nube.
- Verificación de cadenas de inferencia lógica en pipelines de validación: gracias al SFT sobre LogicInference, puede comprobar si una conclusión se sigue de un conjunto de premisas proposicionales, útil en sistemas de reglas, formularios de compliance o motores de decisión.
- Asistente embebido en herramientas de cálculo simbólico: el formato de prompt "Problem / Proof / Final Answer" permite encadenar la salida del modelo con un verificador simbólico (SymPy, Mathematica) para validar derivaciones antes de mostrarlas al usuario.
- Generación de explicaciones didácticas en plataformas de e-learning: con prompts estructurados de la etapa 1, el modelo produce derivaciones con notación matemática consistente para contenidos de grado universitario en asignaturas STEM.
- Razonamiento en entornos IoT o edge sin GPU: los 239 tokens/s en CPU AMD y 82 tokens/s en NPU móvil permiten desplegar el modelo en dispositivos con restricciones de memoria (sub-1 GB) para tareas de razonamiento acotado, como clasificación de problemas o generación de justificaciones breves.
- Prototipado de asistentes de lógica para investigación: el modelo sirve como base para experimentos sobre cómo los SSM procesan cadenas de inferencia, permitiendo comparar su comportamiento frente a transformers de tamaño similar en tareas de LogicInference.
- Evaluación de pipelines de destilación en arquitecturas no-transformer: investigadores pueden reproducir el pipeline de destilación con peso de prueba y analizar la transferencia de razonamiento desde un profesor MoE de 24B a un estudiante SSM de 1,2B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de eficiencia de inferencia: 239 tokens/s en CPU AMD, 82 tokens/s en NPU móvil y menos de 1 GB de RAM.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6 GB en fp32 (tamaño del repositorio) y aproximadamente 1,3 GB en bf16; en cuantización GGUF el modelo puede ocupar menos de 1 GB de RAM según la model card.
- GPU recomendadas: no se especifican en la documentación; por tamaño, el modelo cabe en cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: sí, en cualquier GPU con 4 GB o más de VRAM en bf16/fp16; en fp32 requiere aproximadamente 5,2 GB.
- Opciones de despliegue: transformers (AutoModelForCausalLM), llama.cpp y Ollama mediante las versiones GGUF publicadas en reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT-GGUF; compatible con endpoints de Hugging Face. No se documenta soporte explícito de vLLM ni TGI.
- Latencia y throughput: 239 tokens/s en CPU AMD, 82 tokens/s en NPU móvil; no hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Enfoque |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Distilled-SFT | 1,2B | 1024 tokens (entrenamiento) | Híbrida SSM + atención | Apache 2.0 | Razonamiento STEM y lógica |
| liquid/LFM2.5-1.2B-Instruct (modelo base) | 1,2B | no disponible | Híbrida SSM + atención | Apache 2.0 | Instrucciones generales |
| liquid/LFM2-24B-A2B (profesor) | 24B totales / 2B activos | no disponible | MoE híbrida SSM + atención | Apache 2.0 | Razonamiento general |
| Transformers de ~1B (p. ej. Llama 3.2 1B, Qwen2.5 1.5B) | 1-1,5B | 8K-128K tokens | Transformer denso | Licencias variables | Instrucciones generales |

La ventaja diferencial frente a transformers densos de tamaño similar es la eficiencia en hardware de borde (sub-1 GB de RAM, 239 tokens/s en CPU) y la especialización en inferencia lógica; la desventaja es la ventana de contexto corta (1024 tokens) y el soporte exclusivo de inglés.

## Limitaciones y advertencias

- Ventana de contexto limitada a 1024 tokens en entrenamiento, lo que restringe conversaciones largas y documentos extensos.
- Solo soporta inglés; no hay datos de rendimiento en otros idiomas.
- Riesgo de alucinación en derivaciones matemáticas y conclusiones lógicas: el modelo no incluye un verificador simbólico interno, por lo que las salidas deben validarse en producción.
- El ajuste se realizó con datasets muy específicos (2.802 muestras STEM y ~54.607 pares de inferencia lógica), lo que puede degradar capacidades generales del modelo base fuera de esos dominios.
- No se documenta soporte de tool calling, function calling ni agentes, lo que limita su uso en pipelines automatizados complejos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo hereda las limitaciones de sesgo del modelo base liquid/LFM2.5-1.2B-Instruct, no documentadas en la información disponible.
- El modelo es una contribución de un autor individual (reaperdoesntknow) con 0 likes y sin benchmarks publicados; la madurez y el soporte a largo plazo no están garantizados.
- La model card no documenta evaluación de seguridad ni filtros de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT
- Versiones GGUF: https://huggingface.co/reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT-GGUF
- Modelo base: https://huggingface.co/liquid/LFM2.5-1.2B-Instruct
- Modelo profesor: https://huggingface.co/liquid/LFM2-24B-A2B
- Dataset LogicInference_OA: https://huggingface.co/datasets/KK04/LogicInference_OA
- Paper LogicInference: https://openreview.net/pdf?id=HAGeIS_Lcg9
- Autor de datasets STEM: https://huggingface.co/0xZee
- Convergent Intelligence LLC: https://convergentintel.com
