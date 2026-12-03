# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF

## Resumen

Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF es la versión cuantizada en formato GGUF del modelo reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT, un modelo de 1.700 millones de parámetros desarrollado por Reaperdoesntrun / Convergent Intelligence LLC (Research Division). Se trata de un proceso de destilación de conocimiento en dos etapas: primero una destilación desde Qwen3-30B-A3B-Instruct-2507 sobre 6.122 muestras de razonamiento STEM con cadena de pensamiento, y después un ajuste supervisado (SFT) sobre el dataset Alignment-Lab-AI/Lawyer-Instruct para añadir capacidad de seguimiento de instrucciones y conocimiento jurídico.

El modelo busca resolver el problema de disponer de razonamiento estructurado (derivaciones matemáticas, físicas y jurídicas) en un tamaño que quepa en dispositivos de borde, incluidos teléfonos móviles. La versión GGUF está pensada para despliegue local mediante llama.cpp y runtimes compatibles, con cuantizaciones que van desde F16 (~3,8 GB) hasta Q4_K_M (~1,2 GB).

Es relevante ahora porque demuestra que técnicas de destilación con pérdida ponderada por prueba (proof-weighted cross-entropy) y divergencia KL pueden transferir parte de la capacidad de razonamiento multi-paso de un modelo MoE de 30B totales a un modelo denso de 1,7B, manteniendo una licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (basado en Qwen3-1.7B); el modelo profesor es MoE |
| Parámetros totales | 2.031.739.904 (~1,7B) |
| Parámetros activos | No aplica (modelo denso); el profesor Qwen3-30B-A3B es MoE con 3B activos |
| Longitud de contexto | No disponible (los ejemplos de uso emplean n_ctx=1024) |
| Tipos de cuantización | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso, y se entrena en dos etapas. La primera es una destilación de conocimiento desde Qwen/Qwen3-30B-A3B-Instruct-2507 sobre 6.122 muestras de cadena de pensamiento STEM provenientes de 12 datasets del usuario 0xZee. La pérdida combina entropía cruzada ponderada por prueba (2,5x con decaimiento a 1,5x sobre los tokens de derivación) y divergencia KL a temperatura T=2.0, con el objetivo de enfatizar el razonamiento multi-paso frente al simple emparejamiento de respuestas finales.

La segunda etapa es un ajuste supervisado sobre Alignment-Lab-AI/Lawyer-Instruct, que añade capacidad de seguimiento de instrucciones y conocimiento del dominio jurídico sobre la base de razonamiento STEM. La model card menciona un enfoque denominado "DISC-informed" (Discrepancy Calculus, Topological Knowledge Distillation) con un operador de discrepancia Df(x) y descomposición BV que informan el pipeline de entrenamiento; estos detalles metodológicos se documentan en la model card del modelo fuente. No se especifica el número total de tokens de entrenamiento ni la composición completa del dataset más allá de las dos fuentes citadas.

## Capacidades

- Generación de texto y razonamiento estructurado con cadenas de pensamiento (chain-of-thought).
- Derivaciones matemáticas y físicas paso a paso, incluyendo ecuaciones diferenciales.
- Razonamiento jurídico y seguimiento de instrucciones en el dominio legal (res judicata, promissory estoppel, etc.).
- Razonamiento STEM en general (matemáticas, física, ingeniería).
- Dos formatos de prompt diferenciados: uno para derivaciones STEM ("Solve the following problem carefully... Proof:") y otro para instrucciones ("### Instruction: ... ### Response:").
- Capacidad conversacional básica (tag conversational).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking explícito.

## Casos de uso

- Tutoría de matemáticas y física en dispositivo: el modelo puede generar derivaciones paso a paso localmente en un móvil con la cuantización Q4_K_M (~1,2 GB), útil para aplicaciones educativas offline.
- Asistente jurídico de primera línea: gracias al SFT sobre Lawyer-Instruct, puede responder preguntas sobre doctrinas legales y estructurar explicaciones con el formato "### Instruction/### Response:" en herramientas de consulta interna.
- Verificación de razonamiento en pipelines de CI: integrado vía llama.cpp Python, puede generar derivaciones para comprobar pasos intermedios en pruebas automatizadas de problemas matemáticos.
- Prototipado rápido en edge: con Q5_K_M (~1,4 GB) se puede desplegar en Raspberry Pi o portátiles modestos mediante Ollama o LM Studio para demos de razonamiento.
- Generación de explicaciones técnicas en documentación: el modelo puede redactar justificaciones estructuradas de resultados STEM en inglés para manuales o informes.
- Filtrado y clasificación de problemas STEM: puede generar cadenas de razonamiento que sirvan como señal para anotar o priorizar ejercicios en plataformas educativas.
- Experimentación en destilación: sirve como caso de estudio reproducible de destilación de un MoE de 30B a un denso de 1,7B con pérdida ponderada por prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,8 GB en F16, ~2,1 GB en Q8_0, ~1,4 GB en Q5_K_M, ~1,2 GB en Q4_K_M (tamaños de fichero indicados en la model card).
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer con ≥4 GB de VRAM puede ejecutar las cuantizaciones Q4_K_M y Q5_K_M. Para F16 se recomienda ≥6 GB.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en dispositivos móviles con Q4_K_M según el autor.
- Opciones de despliegue: llama.cpp (CLI y Python), Ollama, LM Studio; el repo incluye tag endpoints_compatible.
- Latencia y throughput: no disponibles. Los ejemplos de la model card usan n_ctx=1024 y max_tokens=512 con temperatura 0.0, pero no se aportan cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF | ~1,7B | No disponible | Apache 2.0 | GGUF | Destilado de Qwen3-30B-A3B + SFT legal |
| Qwen/Qwen3-1.7B (base) | ~1,7B | No disponible | Apache 2.0 | Safetensors | Modelo base sin destilación ni SFT |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (profesor) | 30B totales / 3B activos (MoE) | No disponible | No disponible | Safetensors | Modelo profesor, mucho mayor |

No se dispone de datos de benchmarks para comparar rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de 1,7B: puede producir derivaciones fluidas pero incorrectas; el autor advierte explícitamente que no sustituye la verificación formal de pruebas, el asesoramiento jurídico ni el análisis de ingeniería profesional.
- Riesgo de alucinación en razonamiento multi-paso y en citas legales; se recomienda verificar todas las salidas de forma independiente.
- Rendimiento más fuerte en física, ecuaciones diferenciales y seguimiento de instrucciones legales; más débil en dominios poco representados como biología molecular y fisiología.
- Solo soporta inglés según la model card; no se documenta multilingüismo.
- Longitud de contexto no documentada; los ejemplos usan ventanas de 1024 tokens, lo que limita conversaciones largas o documentos extensos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y el autor no ofrece soporte.
- La terminología "DISC-informed" y las bases matemáticas asociadas provienen de la model card del autor y no están avaladas por publicaciones revisadas por pares en la información disponible.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
- Modelo fuente: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo profesor Qwen3-30B-A3B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Dataset SFT: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
- Convergent Intelligence LLC: https://convergentintel.com
- Dataset de destilación (referencia): https://huggingface.co/0xZee
- Modelo relacionado Qwen3-1.7B-Distilled-30B-A3B: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
