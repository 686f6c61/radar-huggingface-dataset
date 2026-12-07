# orcarouter/Qwen4-35B-A3B-abliterated

## Resumen

Qwen4-35B-A3B-abliterated es una variante "abliterated" (sin censura) del modelo Qwen4-35B-A3B, desarrollado por el usuario orcarouter a partir del modelo base de Qwen. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con capacidades multimodales (image-text-to-text) y orientado a razonamiento, generación de código y uso agéntico. La variante abliterated elimina los mecanismos de rechazo del modelo original, lo que la hace útil para tareas de red teaming y evaluación de seguridad, pero también conlleva riesgos importantes de uso indebido.

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con aproximadamente 56.800 millones de parámetros totales según los pesos en safetensors, de los cuales una fracción se activa por token (el sufijo A3B sugiere unos 3.000 millones de parámetros activos, aunque este dato no se confirma en la información disponible). Está diseñado para cargas de trabajo que combinan texto e imagen, con soporte para tool calling y razonamiento multi-paso.

La relevancia de esta ficha radica en que el modelo está publicado bajo licencia Apache 2.0 pero con acceso restringido (gated) en Hugging Face, lo que obliga a aceptar condiciones antes de su descarga. El repositorio ocupa 113,7 GB y no registra descargas ni likes en el momento de la consulta, lo que indica que es una publicación muy reciente (creada el 4 de diciembre de 2026) y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer multimodal (image-text-to-text) |
| Parametros totales | 56.823.261.843 (≈56,8 mil millones) |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen4 MoE, según la etiqueta `qwen4_moe` del repositorio. Se trata de un transformer con mezcla de expertos que procesa entradas multimodales (texto e imagen) y está orientado a tareas de razonamiento, código y flujos agénticos. La variante abliterated se obtiene mediante técnicas de modificación de pesos o direcciones de activación para eliminar la alineación de rechazo del modelo base, un procedimiento habitual en la comunidad de red teaming.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. Todos estos datos deben considerarse no disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso, con soporte para modo de pensamiento (etiquetas think) según las etiquetas del repositorio.
- Generación y comprensión de código, orientada a tareas de programación y agentes autónomos.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), lo que permite tareas de visión-lenguaje.
- Soporte de tool calling y function calling, según las etiquetas `agentic` y `conversational`.
- Capacidades conversacionales multi-turno.
- Multilingüe limitado a inglés (en) y chino (zh).
- Variante sin censura (abliterated/uncensored) orientada a red teaming y evaluación de seguridad.

## Casos de uso

- Red teaming y evaluación de seguridad: el modelo, al estar abliterated, permite generar respuestas que el modelo base rechazaría, lo que resulta útil para probar filtros, clasificadores de contenido y políticas de moderación en pipelines de producción.
- Investigación en alineación: comparar las respuestas del modelo abliterated con las del modelo base Qwen4-35B-A3B permite estudiar qué comportamientos se eliminan con la abliteración y cómo afecta a la utilidad y al riesgo.
- Análisis de documentos con imagen y texto: gracias a su pipeline image-text-to-text, puede extraer información de capturas, diagramas o documentos escaneados combinados con instrucciones textuales.
- Asistente de código en entornos controlados: con soporte de tool calling, puede integrarse en flujos de generación de código y revisión automatizada, siempre que se acepten los riesgos de la variante sin censura.
- Generación de datos sintéticos para entrenamiento: la ausencia de rechazos permite crear datasets de instrucciones diversas, incluidas aquellas que el modelo base evitaría, para su posterior filtrado y curaduría.
- Pruebas de robustez de agentes: al soportar razonamiento multi-paso y conversación, puede emplearse para simular usuarios adversariales en la evaluación de agentes conversacionales.
- Investigación multilingüe en inglés y chino: útil para estudiar el comportamiento del modelo en ambos idiomas y detectar sesgos o diferencias de calidad entre ellos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 56,8 mil millones de parámetros totales y pesos en safetensors (probablemente bf16/fp16), se requieren al menos ~114 GB de VRAM para cargar el modelo completo sin cuantizar. Con cuantización a 8 bits, la estimación baja a ~57 GB; a 4 bits, a ~28-30 GB, aunque estos valores son estimaciones y no se confirman en la información disponible.
- GPU recomendadas: para precisión completa, múltiples A100 80GB o H100 80GB; para cuantización 8 bits, una A100 80GB o H100; para 4 bits, una RTX 4090 (24 GB) podría ser insuficiente para los 56,8B totales, por lo que se recomendaría una GPU con 32 GB o más (por ejemplo, A6000 o L40S).
- Cabe en GPU de consumo: solo con cuantizaciones agresivas (4 bits o inferiores) y posiblemente con offloading a CPU/RAM, dado el tamaño total de parámetros.
- Opciones de despliegue: transformers (según la librería indicada), y potencialmente vLLM, llama.cpp u Ollama si se generan conversiones GGUF, aunque no se documentan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated | 56,8B (MoE) | no disponible | Apache 2.0 | Gated en HF |
| Qwen4-35B-A3B (base) | no disponible | no disponible | Apache 2.0 | HF (base) |
| Otros modelos abliterated de la familia Qwen | no disponible | no disponible | variable | HF |

No se dispone de datos de rendimiento comparativo ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- La variante abliterated elimina los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido dañino, sesgado o ilegal. No es apta para aplicaciones de cara al público sin filtros adicionales.
- Riesgo elevado de alucinación, especialmente en tareas de razonamiento y código, agravado por la falta de benchmarks publicados.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada, lo que impide planificar cargas con ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated exige aceptar condiciones en Hugging Face; el uso comercial de una variante sin censura puede conllevar responsabilidades legales según la jurisdicción.
- El modelo base y la variante abliterated no documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- El repositorio no registra descargas ni validación comunitaria, por lo que su calidad y estabilidad no están contrastadas.

## Enlaces

- Hugging Face: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- OrcaRouter: https://www.orcarouter.ai/
- Documentación de OrcaRouter: https://docs.orcarouter.ai/introduction
- Repositorio OrcaRouter-Lite: https://github.com/Continuum-AI-Corp/OrcaRouter-Lite
