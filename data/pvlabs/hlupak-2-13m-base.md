# pvlabs/Hlupak-2-13M-Base

## Resumen

Hlupak-2-13M-Base es un modelo de lenguaje base de 13,1 millones de parámetros entrenado desde cero por PingVortex Labs (pvlabs), pensado como punto de partida para experimentos de fine-tuning y como línea base de investigación. No es un modelo conversacional: su función es continuar texto en inglés con estilo enciclopédico o de libro de texto, con fluidez superficial pero escasa fiabilidad factual. Emplea una arquitectura Qwen3 de 10 capas, tamaño oculto 320, 5 cabezas de atención con una sola cabeza KV (GQA) y MLP SwiGLU de 832, con un vocabulario BPE personalizado de 8.256 tokens que incluye tokens de herramientas y de razonamiento.

Su relevancia es doble. Por un lado, demuestra que es posible entrenar un modelo con 1.500 millones de tokens en aproximadamente 3,3 horas sobre una única GPU de consumo (RTX 5060 Ti), lo que lo convierte en un caso práctico de entrenamiento de bajo coste. Por otro, alrededor del 15% de su preentrenamiento consistió en conversación, razonamiento paso a paso con etiquetas think y transcripciones sintéticas de búsqueda y calculadora, de modo que ya conoce esos formatos y abarata el fine-tuning posterior para agentes y tool calling. El modelo se distribuye bajo licencia Apache 2.0 y solo soporta inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (10 capas, hidden 320, 5 cabezas de atención, 1 cabeza KV, head dim 64, MLP SwiGLU 832, RoPE theta 500k) |
| Parámetros totales | 13.094.720 (13,1M con embeddings atados; 10,4M sin ellos) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | inglés únicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal con atención de consultas agrupadas (5 cabezas de consulta y una única cabeza KV), normalización y MLP SwiGLU, sobre un vocabulario BPE propio de 8.256 tokens que incorpora tokens específicos para herramientas y para el modo de razonamiento. El contexto máximo es de 8.192 tokens y el formato de entrada es texto plano, sin plantilla de chat.

El entrenamiento consumió 1.500 millones de tokens en una sola RTX 5060 Ti durante aproximadamente 3,3 horas: primero 1.350 millones de tokens con contexto de 1k y después 150 millones con contexto de 8k y texto más denso en conocimiento. El corpus combina texto web educativo, artículos de enciclopedia y fichas de datos, texto de estilo libro de texto, matemáticas, aritmética sintética, conversación y transcripciones sintéticas de razonamiento y búsqueda. Las preguntas de los benchmarks se eliminaron del conjunto de datos. No se documenta una fase de RLHF o DPO: se trata de un modelo base preentrenado.

## Capacidades

- Continuación de texto en inglés con estilo enciclopédico y de libro de texto.
- Generación de frases fluida a nivel gramatical, aunque con deriva temática tras unas pocas oraciones.
- Conocimiento del formato de tool calling y del formato de razonamiento con etiquetas think, adquirido durante el preentrenamiento (aproximadamente el 15% del corpus).
- Aritmética básica y transcripciones de calculadora presentes en los datos de entrenamiento.
- Capacidad de servir como base para fine-tuning supervisado de instrucciones, agentes y herramientas.
- No soporta visión, audio ni capacidades multimodales.
- Multilingüismo: únicamente inglés.

## Casos de uso

- Fine-tuning de instrucciones: al ser un modelo base de 13M parámetros, se puede adaptar a tareas concretas de generación de texto con un coste de cómputo mínimo, usando el modelo como inicialización en lugar de entrenar desde cero.
- Investigación sobre formatos de razonamiento y herramientas: al haber visto etiquetas think y transcripciones de búsqueda y calculadora en el preentrenamiento, sirve para estudiar cómo se adquieren esos formatos y para experimentos de destilación o ajuste de agentes a pequeña escala.
- Línea base en estudios de escalado: su tamaño reducido y su entrenamiento reproducible (1,5B tokens en una GPU de consumo) lo hacen útil como referencia para comparar curvas de aprendizaje, recetas de datos y estrategias de contexto largo.
- Generación de texto sintético de bajo coste: puede producir borradores de texto enciclopédico para pipelines de aumento de datos, siempre con revisión posterior por su tendencia a inventar hechos.
- Pruebas de infraestructura y despliegue: por su huella mínima, es adecuado para validar pipelines de transformers, text-generation-inference o endpoints antes de migrar a modelos mayores.
- Educación y demostraciones: sirve para ilustrar en clases o talleres cómo funciona un modelo de lenguaje causal, qué es un modelo base y por qué la fluidez no implica veracidad.

## Benchmarks y rendimiento

Resultados publicados en la model card (precisión en %, mismos scripts para todos los modelos; bits per byte sobre el texto de validación de Hlupak-14M, lo que favorece a ese modelo):

| Modelo base | Parámetros | Preentrenamiento | Fact quiz | Holdout quiz | ARC-Easy | ARC-Challenge | HellaSwag | Bits per byte ↓ |
|---|---|---|---|---|---|---|---|---|
| Hlupak-2-13M-Base | 13,1M | 3,3 h, 1,5B tokens | 65,5 | 62,3 | 45,8 | 20,4 | 26,1 | 0,979 |
| Hlupak-2-10M-Base | 10,0M | 1 h, 0,56B tokens | 67,5 | 56,6 | 43,0 | 23,7 | 26,8 | 1,086 |
| Hlupak-14M base | 15,7M | ~67 min | 72,3 | 73,6 | 42,6 | 22,4 | 26,1 | 0,995 |

Según el autor, ARC-Challenge y HellaSwag están en el nivel de azar (25%) en todos los modelos de este tamaño. El modelo gana en ARC-Easy y en bits per byte, pero pierde en conocimiento factual frente a Hlupak-14M base, que dedicó más capacidad a hechos y menos a herramientas, razonamiento y contexto de 8k.

## Requisitos de hardware

- VRAM para inferencia: inferior a 1 GB en fp16 para los 13,1M parámetros (unos 26 MB de pesos), por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; una RTX 5060 Ti es suficiente incluso para el entrenamiento completo según el autor.
- Cabe en GPU de consumo: sí, en cualquier tarjeta actual, e incluso en CPU para inferencia interactiva.
- Opciones de despliegue: transformers (referencia oficial), text-generation-inference (el modelo declara compatibilidad con endpoints), llama.cpp u Ollama si se generan pesos GGUF (no publicados oficialmente).
- Latencia y throughput: no disponible; por el tamaño, se espera una latencia de milisegundos por token en GPU, aunque no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hlupak-2-13M-Base | 13,1M | 8.192 | ARC-Easy 45,8; holdout quiz 62,3 | Apache 2.0 | Hugging Face |
| Hlupak-2-10M-Base | 10,0M | no disponible | ARC-Easy 43,0; holdout quiz 56,6 | no disponible | Hugging Face |
| Hlupak-14M base | 15,7M | no disponible | ARC-Easy 42,6; holdout quiz 73,6 | no disponible | Hugging Face |

No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Inventa hechos y pierde el hilo temático tras unas pocas oraciones; el propio autor advierte de que no se deben confiar los datos que genera.
- No es un modelo de chat: carece de plantilla conversacional y no está ajustado para instrucciones. Para conversación y herramientas existe la variante Hlupak-2-13M-Instruct.
- Solo inglés; no está pensado para código ni para aplicaciones críticas de seguridad.
- Riesgo alto de alucinación por su tamaño y por el volumen limitado de preentrenamiento (1,5B tokens).
- Aunque la licencia Apache 2.0 permite uso comercial, la calidad factual y la ausencia de ajuste lo hacen inadecuado para producción sin fine-tuning y validación adicionales.
- El rendimiento en tareas de sentido común y razonamiento (ARC-Challenge, HellaSwag) está en el nivel de azar.
- No se documentan sesgos específicos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pvlabs/Hlupak-2-13M-Base
- Variante instructiva: https://huggingface.co/pvlabs/Hlupak-2-13M-Instruct
- Organización en GitHub: https://github.com/PingVortexLabs
- Sitio web: https://pingvortex.com
