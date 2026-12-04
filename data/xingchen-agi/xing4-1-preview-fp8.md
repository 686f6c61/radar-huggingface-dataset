# XingChen-AGI/Xing4.1-Preview-FP8

## Resumen

Xing4.1-Preview es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por China Telecom Artificial Intelligence Technology (Beijing) Co., Ltd., dentro de la familia Xing (anteriormente conocida como TeleChat). Con 285 mil millones de parámetros totales y 17 mil millones activados por token, está diseñado específicamente para tareas agénticas de codificación y flujos de trabajo de agentes de horizonte largo, con una ventana de contexto nativa de 1 millón de tokens.

La relevancia técnica del modelo radica en su entrenamiento sobre 8.192 chips Ascend 910C con el framework MindSpore, lo que lo convierte en un ejemplo de co-diseño hardware-software orientado a aceleradores domésticos chinos en lugar de un simple port de una arquitectura existente. Combina Multi-head Latent Attention (MLA) con DeepSeek Sparse Attention (DSA), tomadas de DeepSeek V3.2, para reducir el coste computacional en contextos largos.

El repositorio publicado contiene los pesos convertidos a formato PyTorch (safetensors), compatibles con Transformers, SGLang y vLLM, lo que permite desplegar el modelo sin depender del entorno de entrenamiento original en MindSpore. La versión FP8 publicada ocupa 294,5 GB en el repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA + DeepSeek Sparse Attention (DSA); 45 capas, hidden size 4096, FFN denso intermedio 18432 |
| Parámetros totales | 286.548.019.456 (≈285B) |
| Parámetros activos | 17B por token |
| Longitud de contexto | 1.000.000 tokens (nativo) |
| Tipos de cuantización | FP8 (versión publicada); no se detallan otras cuantizaciones en la información disponible |
| Idiomas soportados | Chino (zh) e inglés (en), según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch/Transformers); formato nativo MindSpore disponible en repositorio separado |

## Arquitectura y entrenamiento

Xing4.1-Preview emplea una arquitectura MoE dispersa con atención híbrida MLA + DSA. La atención MLA comprime las representaciones de clave-valor, mientras que DSA introduce atención dispersa para secuencias largas, reduciendo la complejidad del cálculo de atención y habilitando el contexto nativo de 1M tokens. La decisión de usar DSA frente a alternativas de atención lineal híbrida (KDA, GDN) se justifica por su dependencia de operaciones de multiplicación matricial, mejor alineadas con las unidades Cube de los Ascend 910C, cuyo rendimiento vectorial es más limitado.

El diseño "wide-and-shallow" (45 capas con mayor anchura) busca aumentar la intensidad aritmética y la reutilización de datos en los operadores de multiplicación matricial, mejorando la utilización de las unidades Cube y reduciendo la sobrecarga secuencial por capa. El entrenamiento se realizó sobre 8.192 chips Ascend 910C con MindSpore, usando una estrategia de sharding híbrida ("shard dentro de super-pods, réplica entre super-pods") que elimina el paralelismo de pipeline y solapa comunicación con cómputo en tres niveles. El vocabulario fue personalizado para dominios de agentes y código, reduciendo el número de tokens un 16% en escenarios agénticos y un 23% en escenarios de codificación. No se detalla en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento complejo en contextos largos, con ventana nativa de 1M tokens.
- Capacidades agénticas y de codificación: análisis de datos, generación de frontend y comprensión de documentos largos.
- Evaluado con múltiples harness de agentes: Codex, OpenCode, Pi, Claude Code y WorkBuddy.
- Soporte de tool calling y function calling (implícito en su orientación a flujos agénticos y en la evaluación con harness de agentes).
- Razonamiento multi-paso y tareas de horizonte largo.
- Capacidades multilingües limitadas a chino e inglés según la model card.
- Compatibilidad con SGLang y vLLM para despliegue en producción.
- No se mencionan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- Generación de código en producción: el modelo puede integrarse en pipelines de CI/CD y asistentes de código gracias a su vocabulario optimizado para repositorios y su soporte de tool calling, reduciendo un 23% el número de tokens en escenarios de codificación.
- Agentes autónomos de larga duración: su contexto de 1M tokens y su entrenamiento orientado a trayectorias agénticas permiten mantener estado y memoria de tareas complejas de múltiples pasos sin truncar el historial.
- Análisis de documentos extensos: informes, contratos o bases de código completas pueden procesarse en una sola pasada gracias a la ventana de 1M tokens, evitando estrategias de chunking y pérdida de contexto.
- Generación de frontend: la model card cita explícitamente la generación de frontend como tarea evaluada, adecuada para prototipado rápido de interfaces a partir de descripciones.
- Asistencia en entornos de desarrollo integrados: compatible con harness como Claude Code, Codex u OpenCode, puede desplegarse como backend de asistentes de programación con tool calling.
- Automatización de análisis de datos: el modelo puede orquestar llamadas a herramientas de análisis y razonar sobre resultados en flujos multi-paso.
- Atención al cliente técnica multi-turno: la ventana larga permite mantener conversaciones extensas con historial completo y documentación de referencia en contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 del repositorio ocupan 294,5 GB; se requiere al menos ese volumen de memoria de acelerador, más overhead de activaciones y caché KV. Con cuantizaciones de menor precisión (no publicadas en la información disponible) el requisito podría reducirse, pero no hay datos confirmados.
- GPU recomendadas: no cabe en GPUs de consumo. Requiere múltiples aceleradores de datacenter. La model card menciona Ascend 910C como hardware de entrenamiento; para inferencia se indican SGLang y vLLM como frameworks compatibles, sin especificar GPUs concretas.
- No cabe en consumer GPU (RTX 4090, etc.) dado el tamaño de 285B parámetros.
- Opciones de despliegue: Transformers, SGLang y vLLM según la model card. Formato nativo MindSpore disponible en repositorio separado.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xing4.1-Preview | 285B / 17B (MoE) | 1M | Apache 2.0 | Hugging Face, ModelScope, AtomGit |
| DeepSeek V3.2 (referencia arquitectónica citada) | no disponible en la información | no disponible | no disponible | no disponible |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar con DeepSeek V3.2 como fuente de las técnicas MLA y DSA adoptadas, pero no incluye sus especificaciones completas ni resultados comparativos. No se dispone de datos de benchmarks que permitan una comparación de rendimiento con modelos de la misma categoría.

## Limitaciones y advertencias

- Idiomas: la model card solo declara chino e inglés; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad ni tasas de alucinación en la información disponible.
- Sesgos: no se detallan sesgos conocidos ni procesos de mitigación en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los repositorios asociados (MindSpore, ModelScope) y de los frameworks de inferencia.
- Tamaño: 285B parámetros en FP8 requieren infraestructura multi-GPU de datacenter; no es viable en hardware de consumo.
- El modelo es una versión "Preview", lo que puede implicar cambios de comportamiento o pesos en versiones posteriores.
- La información sobre datos de entrenamiento, número de tokens y fases de alineación (RLHF/DPO) no está disponible, lo que limita la evaluación de su robustez en producción.
- El formato nativo es MindSpore; los pesos PyTorch publicados son una conversión, por lo que pueden existir diferencias menores de comportamiento respecto al original.

## Enlaces

- Hugging Face: https://huggingface.co/XingChen-AGI/Xing4.1-Preview-FP8
- Hugging Face (modelo base): https://huggingface.co/XingChen-AGI/Xing4.1-Preview
- GitHub: https://github.com/XingChen-AGI/Xing4.1-Preview
- ModelScope: https://modelscope.cn/models/XingChen-AGI/Xing4.1-Preview
- ModelScope (MindSpore): https://modelscope.cn/models/XingChen-AGI/Xing4.1-Preview-MindSpore
- Modelers: https://modelers.cn/user/XingChen-AGI
- AtomGit: https://atomgit.com/XingChen-AGI
- Plataforma TeleAI: https://www.teleai.com.cn/
- Informe técnico (arXiv): https://huggingface.co/papers/2611.22115
