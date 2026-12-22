# reaperdoesntknow/DistilQwen3-1.7B-uncensored

## Resumen

DistilQwen3-1.7B-uncensored es un ajuste fino (SFT) del modelo destilado Qwen3-1.7B-Distilled-30B-A3B, publicado por el usuario reaperdoesntknow bajo el sello Convergent Intelligence LLC: Research Division. Se trata de un transformer de tipo decoder-only con 2.031.739.904 parámetros de pesos completos (aproximadamente 2,03 mil millones), derivado de la familia Qwen3 y orientado a despliegue en entornos edge. El modelo se distribuye en formato safetensors con un tamaño de repositorio de 4,1 GB, lo que corresponde a pesos en precisión bf16/fp16 sin cuantizar.

La relevancia del modelo radica en su doble condición: por un lado, es un destilado de un modelo mayor (la nomenclatura apunta a un destilado desde un modelo MoE de 30B con 3B activos) que busca conservar capacidades de razonamiento en un tamaño apto para GPU de consumo; por otro, incorpora un ajuste adicional orientado a eliminar filtros de contenido ("uncensored"), lo que lo hace atractivo para casos de uso creativos o de investigación que requieren menor rechazo de peticiones. La model card, sin embargo, es una plantilla automática de Hugging Face sin completar, por lo que la mayoría de los detalles de entrenamiento, licencia e idiomas no están documentados.

El modelo acumula 2.054 descargas y 0 likes en el Hub, con creación en marzo de 2026 y última actualización en diciembre de 2026. Está etiquetado como compatible con text-generation-inference y endpoints, y utiliza la librería transformers con soporte de TRL y SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), destilado |
| Parametros totales | 2.031.739.904 (~2,03 B) |
| Parametros activos | No aplica (no es MoE; el modelo base destilado sí lo era) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 4,1 GB |
| Modelo base | reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B |
| Libreria | transformers |
| Pipeline | text-generation |
| Etiquetas | trl, sft, convergentintel, edge, distillation, knowledge-distillation, conversational, text-generation-inference, endpoints_compatible |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen3 con aproximadamente 2,03 mil millones de parámetros. El modelo deriva de una cadena de destilación: el checkpoint base reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B sugiere que un modelo Qwen3 de 1,7B fue destilado por conocimiento desde un modelo mayor de tipo MoE de 30B con 3B parámetros activos, y este checkpoint añade un ajuste fino posterior mediante SFT (supervised fine-tuning) con TRL.

La model card menciona un marco matemático propio denominado "Discrepancy Calculus (DISC)", descrito como un enfoque de teoría de la medida en el que la distribución de salida del profesor se descompone mediante la "Mesh Fundamental Identity" en componentes suaves (AC), de salto y de Cantor, con un operador de discrepancia definido como límite de una integral. No hay documentación pública que permita verificar experimentalmente este marco ni sus resultados. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco hay información sobre innovaciones técnicas concretas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en un modelo de ~2 B de parámetros, adecuado para entornos con recursos limitados.
- Razonamiento y resolución de problemas de complejidad media, heredado de la familia Qwen3 y de la destilación desde un modelo mayor.
- Generación de código y matemáticas básicas, presumiblemente conservadas tras la destilación (no hay benchmarks que lo confirmen).
- Ajuste orientado a reducir rechazos ("uncensored"), lo que amplía el rango de respuestas aceptadas en tareas creativas o de investigación.
- Soporte de tool calling / function calling: no disponible en la documentación; la familia Qwen3 lo soporta, pero no hay confirmación de que se haya preservado tras el ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no documentadas.

## Casos de uso

- Generación de texto en dispositivos edge: con ~2 B de parámetros y pesos safetensors de 4,1 GB, el modelo puede ejecutarse en portátiles con GPU de 8 GB o en mini-PC con aceleración, sirviendo como asistente local sin dependencia de la nube.
- Prototipado rápido de asistentes conversacionales: al ser compatible con text-generation-inference y endpoints, permite desplegar un endpoint de chat en minutos para validar flujos de producto antes de escalar a modelos mayores.
- Investigación sobre destilación de conocimiento: el modelo sirve como caso de estudio de una cadena de destilación 30B-A3B → 1,7B → SFT, útil para comparar la retención de capacidades frente al profesor.
- Generación creativa sin filtros restrictivos: el ajuste "uncensored" lo hace apto para escritura de ficción, guiones o generación de diálogos donde los modelos alineados rechazan contenidos, siempre que el despliegue cumpla la normativa aplicable.
- Fine-tuning posterior como base: al ser un modelo pequeño y con pesos abiertos en safetensors, es una base económica para SFT adicional en dominios verticales (legal, sanitario, técnico) con una sola GPU.
- Evaluación de sesgos y seguridad: útil como objeto de estudio para medir cómo el ajuste "uncensored" afecta a la tasa de rechazo, la toxicidad y la fidelidad factual en comparación con el Qwen3 base.
- Clasificación y etiquetado de texto por lotes: su tamaño permite procesar grandes volúmenes de documentos en una GPU de consumo, con latencia baja por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye ninguna tabla de evaluación (MMLU, HumanEval, GSM8K u otras), ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 4,1 GB de pesos más overhead de KV cache, en torno a 5-6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: ~2,2-2,5 GB; en 4 bits (GGUF Q4_K_M): ~1,2-1,5 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A10G, L4, A100 y H100 (estas dos últimas sobredimensionadas para el tamaño del modelo).
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más en bf16, y en GPUs de 4 GB con cuantización de 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta endpoints_compatible), vLLM, llama.cpp y Ollama si se generan conversiones GGUF (no publicadas por el autor).
- Latencia y throughput estimados: no disponibles en la documentación; por tamaño, se espera un throughput alto en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DistilQwen3-1.7B-uncensored | ~2,03 B | No disponible | No disponible | Hugging Face (2.054 descargas) | Destilado + SFT uncensored |
| Qwen3-1.7B (base oficial) | ~1,7 B | No disponible en esta ficha | Apache 2.0 (según familia Qwen3) | Hugging Face, ampliamente usado | Modelo oficial, alineado, con benchmarks publicados |
| Qwen3-1.7B-Distilled-30B-A3B | ~1,7 B | No disponible | No disponible | Hugging Face (mismo autor) | Checkpoint previo al SFT uncensored |
| Llama 3.2 1B | ~1,2 B | 128 K (según documentación oficial) | Llama 3.2 Community License | Hugging Face, Meta | Alternativa de tamaño similar con ecosistema maduro |

La comparativa se limita a datos de disponibilidad y tamaño, ya que no hay benchmarks publicados para este checkpoint que permitan comparar rendimiento.

## Limitaciones y advertencias

- La model card es una plantilla automática sin completar: no hay información sobre datos de entrenamiento, hiperparámetros, evaluación ni uso previsto, lo que impide auditar el modelo.
- El ajuste "uncensored" implica que el modelo puede generar contenido que los modelos alineados rechazan; en producción debe combinarse con filtros externos y políticas de uso claras.
- Riesgo de alucinación elevado por el tamaño reducido (~2 B) y por la destilación desde un modelo mayor, que puede perder fidelidad factual.
- No se declara licencia: el uso comercial es jurídicamente incierto hasta que el autor la especifique; no debe asumirse que herede la licencia de Qwen3.
- No se declaran idiomas soportados; el rendimiento en castellano no está verificado.
- La longitud de contexto no está documentada; no debe asumirse la ventana de Qwen3 sin verificación empírica.
- El marco "Discrepancy Calculus (DISC)" citado en la model card no tiene respaldo bibliográfico público verificable en la información disponible.
- El modelo tiene 0 likes y 2.054 descargas, lo que sugiere una adopción limitada y poca validación por parte de la comunidad.
- No hay garantía de que el soporte de tool calling o modo thinking de Qwen3 se haya preservado tras el SFT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Modelo base: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Perfil del autor (serie DistilQwen3): https://huggingface.co/reaperdoesntknow
- Paper citado en las etiquetas (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
