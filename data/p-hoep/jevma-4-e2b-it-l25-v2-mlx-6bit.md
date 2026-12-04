# p-hoep/jevma-4-E2B-it-L25-v2-MLX-6bit

## Resumen

jevma-4-E2B-it-L25-v2-MLX-6bit es una versión cuantizada a 6 bits en formato MLX del modelo p-hoep/jevma-4-E2B-it-L25-v2, desarrollado por el usuario p-hoep. Se trata de un modelo derivado de la familia Gemma 4 (arquitectura gemma4_text) podado para eliminar las torres de visión y audio, dejando únicamente el componente de texto. Su propósito no es la generación de texto libre, sino la toma de decisiones probabilística: dado un contexto y un conjunto de opciones, el modelo selecciona la opción más adecuada.

La relevancia de esta versión concreta reside en su orientación a Apple Silicon: está empaquetada con la librería MLX y cuantizada a 6 bits para ejecutarse de forma nativa sobre la GPU Metal de los chips M1/M2/M3/M4. El repositorio ocupa 2,7 GB y contiene 3.303.875.865 parámetros totales según los safetensors. Conserva en float32 completo una cabeza específica denominada EquivariantOptionHead, con 6 tokens latentes de pausa y soporte para un número ilimitado de opciones.

El modelo se publica bajo licencia Apache 2.0, está etiquetado como text-classification y solo declara soporte para inglés. Está pensado para escenarios de baja latencia y razonamiento probabilístico, con un corpus de destilación asociado (SargeDev/jev-distill-corpus-v3) y un benchmark propio denominado jevbench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (gemma4_text), podado a texto, con EquivariantOptionHead |
| Parametros totales | 3.303.875.865 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX); cabeza equivariante en float32 completo |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 2,7 GB |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura gemma4_text de la familia Gemma 4, de la que se han eliminado las torres de visión y audio para dejar un modelo estrictamente de texto. Sobre esa base se incorpora una cabeza denominada EquivariantOptionHead, descrita como permutación-equivariante, que opera con 6 tokens latentes de pausa y admite un número ilimitado de opciones de decisión. Esta cabeza se mantiene en float32 completo, mientras que el resto del modelo se cuantiza a 6 bits para MLX.

El modelo base fue entrenado con destilación a partir del corpus SargeDev/jev-distill-corpus-v3, según los metadatos del repositorio. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni sobre si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Toma de decisiones entre opciones: dado un contexto textual y una lista de opciones, el modelo devuelve la opción seleccionada mediante la cabeza equivariante.
- Razonamiento probabilístico orientado a decisión, según las etiquetas del repositorio.
- Clasificación de texto (pipeline text-classification).
- Soporte de un número ilimitado de opciones de decisión gracias al diseño de la cabeza.
- Inferencia de baja latencia, orientada a entornos Apple Silicon.
- Ejecución nativa en GPU Metal de chips M1/M2/M3/M4 mediante MLX.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje de alertas de infraestructura: el modelo recibe una descripción del incidente (por ejemplo, CPU de la réplica primaria al 100 % y pool de conexiones agotado) y una lista de acciones posibles, y selecciona la más adecuada. Es el ejemplo que documenta la propia model card y encaja con su orientación a baja latencia.
- Enrutamiento de tickets de soporte: clasificar una incidencia entrante entre un conjunto de colas o equipos de resolución, usando el contexto del ticket como entrada y las colas como opciones.
- Moderación de contenido con categorías configurables: dado un texto y un conjunto de etiquetas de política, seleccionar la categoría aplicable, aprovechando el soporte para un número ilimitado de opciones.
- Selección de siguiente acción en pipelines automatizados: elegir entre reintentar, escalar o abortar en función del estado de un job, integrándose en herramientas de orquestación.
- Clasificación de intenciones en asistentes conversacionales: determinar la intención del usuario entre un catálogo de acciones predefinidas antes de derivar a un sistema generativo mayor.
- Experimentación e investigación en razonamiento probabilístico: servir como banco de pruebas para evaluar cabezas de decisión equivariantes sobre Apple Silicon, gracias a la conservación de la cabeza en float32.
- Prototipado local en portátiles Mac: al ocupar 2,7 GB y ejecutarse con MLX, permite probar flujos de decisión sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio menciona un benchmark propio denominado jevbench, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 2,7 GB en 6 bits; se recomienda disponer de al menos 4-6 GB de memoria unificada libre para la inferencia, aunque no se documenta una cifra oficial.
- GPU recomendadas: GPU Metal integrada de Apple Silicon (M1, M2, M3, M4). No está diseñado para GPU NVIDIA ni AMD.
- Cabe en hardware de consumo: sí, en equipos Mac con chip de la serie M.
- Opciones de despliegue: MLX y mlx-lm (librerías declaradas), junto con huggingface_hub para la descarga. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el modelo se etiqueta como de baja latencia pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jevma-4-E2B-it-L25-v2-MLX-6bit | 3.303.875.865 | no disponible | Decisión probabilística, MLX 6 bits | Apache 2.0 | Hugging Face |
| p-hoep/jevma-4-E2B-it-L25-v2 (base) | no disponible | no disponible | Decisión probabilística, pesos completos | Apache 2.0 | Hugging Face |
| Gemma 4 (familia original) | no disponible | no disponible | Generación de texto multimodal | Términos de Gemma | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en decisión entre opciones, no en generación de texto libre; su uso fuera de ese paradigma no está documentado.
- Solo declara soporte para inglés; el rendimiento en castellano u otros idiomas no está verificado.
- La cuantización a 6 bits puede introducir degradación respecto al modelo base, aunque la cabeza de decisión se conserva en float32.
- Exclusivo para Apple Silicon con MLX; no es portable a otras plataformas sin conversión adicional.
- Riesgo de alucinación y de selección errónea de opciones en contextos ambiguos; no se documentan evaluaciones de calibración.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de la familia Gemma subyacente.
- Sin descargas ni interacciones registradas en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-MLX-6bit
- Modelo base: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2
- Dataset de destilación: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
