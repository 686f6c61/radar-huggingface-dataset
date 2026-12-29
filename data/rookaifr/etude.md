# rookaifr/etude

## Resumen

Etude es una distribución cuantizada en GGUF de LiquidAI/LFM3-1.7B, publicada por el usuario rookaifr (Rook AI) el 29 de diciembre de 2026. No se ha realizado ningún entrenamiento adicional ni modificación de pesos: el repositorio redistribuye los pesos Q8_0 oficiales del modelo base junto con un nombre propio, un system prompt embebido y un lanzador para Windows basado en llama.cpp con backend Vulkan. Es, por tanto, una variante de conveniencia orientada a ejecución local, no un modelo nuevo.

El modelo subyacente es LFM3 1.7B de Liquid AI, un transformer de 1.728.801.600 parámetros (aproximadamente 1,7 mil millones) con arquitectura marcada como `lfm3` en los clientes de inferencia. Con una ventana de contexto operativa de 8192 tokens en el lanzador incluido, el caso de uso principal es la generación de texto conversacional en hardware de consumo, sin GPU dedicada de gama alta, gracias a la cuantización Q8_0 (repo de 1,8 GB) y al soporte de Vulkan.

Su relevancia es acotada pero práctica: facilita una experiencia de chat lista para usar en Windows con una sola descarga, a costa de una licencia restrictiva (LFM Open License v1.0) y de la identidad "Etude" que proviene únicamente del prompt, no del entrenamiento. La ficha siguiente documenta tanto las capacidades heredadas del LFM3 como las limitaciones específicas de esta redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, arquitectura `lfm3` (según metadatos de llama.cpp) |
| Parametros totales | 1.728.801.600 (1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens en el lanzador incluido (ventana nativa del LFM3 no disponible en la información proporcionada) |
| Tipos de cuantizacion | Q8_0 (única cuantización publicada en este repo) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (`license_name: lfm1.0`, `license: other`) |
| Formato de pesos | GGUF (compatible con llama.cpp b11960 o superior) |
| Modelo base | LiquidAI/LFM3-1.7B (relación: cuantizado) |
| Tamaño del repositorio | 1,8 GB |
| Pipeline | text-generation |
| Biblioteca | gguf |
| SHA-256 de Etude.gguf | `769cb4b0a34705ebfb943b217f0b3195047f41f2dd2d0ee8493d0328665453d2` |

## Arquitectura y entrenamiento

Etude hereda íntegramente la arquitectura y el entrenamiento de LiquidAI/LFM3-1.7B. Los metadatos del Hub confirman 1.728.801.600 parámetros y los tags de llama.cpp identifican la arquitectura como `lfm3`. No se ha aplicado ningún proceso de ajuste fino, RLHF, DPO ni destilación adicional: la model card afirma explícitamente que los pesos no se han modificado y que no hubo entrenamiento adicional.

La única personalización es de tipo prompt: el GGUF incorpora un chat template con un system prompt por defecto que da al modelo la identidad "Etude". El autor indica que, si el cliente sustituye la plantilla, se puede usar el archivo `Etude.txt` como system prompt, y que editar ese archivo no modifica el GGUF. No se dispone de información sobre la composición del dataset de entrenamiento del LFM3, el número de tokens vistos, ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.) en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de sistema y plantilla de chat embebida.
- Razonamiento y código básico: la model card advierte que, al ser un modelo de 1,7B, conviene verificar hechos y código antes de confiar en ellos.
- Modo "thinking" desactivado por defecto en el lanzador incluido (se ejecuta con razonamiento desactivado y 8192 tokens de contexto).
- Ejecución local en Windows mediante llama.cpp b13799 con backend Vulkan, sin necesidad de Python.
- Compatibilidad con clientes que soporten la arquitectura `lfm3` (llama.cpp b11960 o superior) y respeten el chat template embebido.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el Hub no lista idiomas para este repositorio.
- Visión, audio u otras modalidades: no disponible (pipeline text-generation).

## Casos de uso

- Chat local en Windows sin configuración: el repositorio incluye `Etude.cmd` y `Setup.ps1`, que descargan y verifican la build oficial de llama.cpp b13799 con Vulkan. Un usuario puede descargar con `hf download rookaifr/etude --local-dir Etude`, hacer doble clic y conversar sin instalar Python ni dependencias adicionales. Es adecuado porque todo el flujo (runtime, pesos, plantilla) queda encapsulado en una carpeta.
- Asistente de escritorio offline con identidad propia: el system prompt embebido da al modelo el nombre "Etude", lo que permite desplegar un asistente con marca personalizada sin reentrenar. Útil para prototipos de producto o demos internas donde la identidad importa más que el conocimiento factual.
- Generación de borradores de texto y resúmenes en equipos sin GPU dedicada: con cuantización Q8_0 (1,8 GB) y backend Vulkan, el modelo cabe en GPUs integradas y en tarjetas de gama media-baja, lo que lo hace apto para redacción asistida en portátiles.
- Integración en pipelines de llama.cpp existentes: cualquier cliente que soporte `lfm3` desde la build b11960 puede cargar `Etude.gguf` directamente, aprovechando el chat template embebido o sustituyéndolo por `Etude.txt` cuando el cliente reescribe la plantilla.
- Base para experimentos de cuantización y evaluación: al ser un Q8_0 verificable por SHA-256 y con pesos sin modificar respecto al LFM3 oficial, sirve como referencia reproducible para comparar cuantizaciones o plantillas de chat frente al modelo original de Liquid AI.
- Chatbot educativo o de soporte de baja criticidad: con 8192 tokens de contexto y razonamiento desactivado, el modelo mantiene conversaciones multi-turno razonables para atención básica o tutoría, siempre que las respuestas se validen por el riesgo de alucinación propio de un 1,7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2 GB para los pesos Q8_0 (1,8 GB en disco) más la caché KV para 8192 tokens; el consumo exacto depende del backend y del cliente.
- GPU recomendadas: cualquier GPU compatible con Vulkan, dado que el lanzador incluido usa la build b13799 de llama.cpp con backend Vulkan. No se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la información proporcionada.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs integradas y en tarjetas de gama baja y media, al tratarse de un modelo de 1,7B en Q8_0; no se detallan modelos concretos ni mediciones.
- Opciones de despliegue: llama.cpp (b11960 o superior para `lfm3`, b13799 incluida en el setup), y cualquier cliente que respete el chat template embebido. vLLM, Ollama y TGI no se mencionan en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rookaifr/etude | 1,7B | 8192 en el lanzador | LFM Open License v1.0 | GGUF en Hugging Face | Copia Q8_0 de LFM3 con prompt e identidad propios |
| LiquidAI/LFM3-1.7B | 1,7B | No disponible | LFM Open License v1.0 | Pesos y GGUF oficiales | Modelo base original; mismos pesos |
| LiquidAI/LFM3-1.7B-GGUF | 1,7B | No disponible | LFM Open License v1.0 | GGUF oficial | Estado Q8_0 de referencia; sin lanzador de escritorio |
| Alternativas de 1-2B con licencia permisiva (p. ej. familias Llama/Qwen) | No verificado en la información disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

La comparativa más relevante es frente al LFM3 oficial: técnicamente idéntico en pesos, pero Etude añade un lanzador Windows, un system prompt y una identidad propia, a cambio de ser un repositorio de terceros sin afiliación con Liquid AI.

## Limitaciones y advertencias

- Identidad basada en prompt: la model card advierte que Etude se presenta por su nombre, pero puede referirse a sí mismo como un LFM o LFM3 de Liquid AI al preguntarle por sus orígenes, y a veces equivocarse en esos detalles.
- Tamaño reducido (1,7B): riesgo elevado de alucinación en hechos, código y datos numéricos; la propia card recomienda verificar antes de confiar en las respuestas.
- Licencia restrictiva: LFM Open License v1.0 no licencia uso comercial a entidades con ingresos anuales de 10 millones de dólares o más. Hay que revisar `LICENSE.txt` y `NOTICE.txt` antes de cualquier despliegue comercial.
- Sin afiliación oficial: Etude no está afiliado ni respaldado por Liquid AI.
- Idiomas no especificados: el Hub no lista idiomas para este repositorio; no hay garantía de calidad multilingüe más allá de lo que ofrezca LFM3.
- Contexto limitado en el lanzador: 8192 tokens; conversaciones o documentos más largos requieren truncado o resumen previo.
- Razonamiento desactivado por defecto: el lanzador ejecuta el modelo sin modo thinking, lo que afecta a tareas que se benefician de razonamiento explícito.
- Compatibilidad dependiente de la build: requiere llama.cpp b11960 o superior para reconocer la arquitectura `lfm3`; clientes más antiguos fallarán al cargar el GGUF.
- Repositorio recién creado: 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria pública que respalde el empaquetado más allá del SHA-256 publicado.

## Enlaces

- Hugging Face: https://huggingface.co/rookaifr/etude
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- GGUF oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Licencia: https://huggingface.co/rookaifr/etude/blob/main/LICENSE.txt
