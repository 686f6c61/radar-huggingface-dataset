# sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v7-GGUF

## Resumen

Qwen3-4B-2507-Turkish-Legal-QA-v7-GGUF es un ajuste fino del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, especializado en preguntas y respuestas sobre derecho turco (hukuk). Lo publica el usuario sinanelms bajo licencia Apache 2.0 y se distribuye exclusivamente en formato GGUF, lo que facilita su ejecución en entornos locales con llama.cpp u Ollama. El modelo base cuenta con 4.022.468.096 parámetros (aproximadamente 4 mil millones), lo que lo sitúa en la gama de modelos pequeños aptos para hardware de consumo.

El ajuste se ha realizado mediante DPO (Direct Preference Optimization), según indican las etiquetas del repositorio, partiendo del modelo instructivo generalista de Qwen. El resultado es un modelo conversacional orientado a terminología jurídica turca, con capacidad de responder en turco sobre cuestiones legales. El repositorio incluye cuantizaciones Q8_0, Q5_K_M y Q4_K_M, con un tamaño total de 9,7 GB.

La relevancia de esta ficha radica en que se trata de un modelo de nicho (dominio legal turco) construido sobre una base moderna y eficiente de 4B, empaquetado en GGUF para despliegue local. No obstante, el repositorio no incluye información sobre datos de entrenamiento, benchmarks ni detalles del proceso de DPO, por lo que buena parte de las especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507; no confirmada en la model card) |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M (GGUF) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-4B-Instruct-2507, un transformer decoder-only denso de aproximadamente 4 mil millones de parámetros. Sobre esa base, el autor ha aplicado un ajuste fino con DPO (Direct Preference Optimization), técnica de alineación que optimiza el modelo frente a pares de respuestas preferidas y rechazadas, orientado a mejorar la calidad de las respuestas en el dominio legal turco. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset legal, ni si se combinó DPO con SFT previo.

No se dispone de información sobre el número de tokens utilizados, la procedencia de los textos jurídicos (legislación, jurisprudencia, doctrina) ni sobre innovaciones técnicas adicionales más allá de las propias del modelo base. Tampoco se documenta si se emplearon técnicas de decodificación especulativa o atención lineal específicas del ajuste.

## Capacidades

- Generación de texto conversacional en turco, orientada a preguntas y respuestas.
- Respuesta a consultas sobre terminología y conceptos de derecho turco (hukuk).
- Formato conversacional multi-turno (etiqueta conversational en el repositorio).
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- No se documenta soporte explícito de tool calling ni function calling en la model card.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del heredado del modelo base.
- Capacidad multilingüe limitada al turco según la etiqueta de idioma del repositorio.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistencia en consultas legales preliminares: el modelo puede responder en turco a preguntas frecuentes sobre conceptos jurídicos, sirviendo como primera capa de orientación antes de derivar a un profesional.
- Soporte a estudiantes de derecho: generación de explicaciones y resúmenes de terminología legal turca para estudio y repaso.
- Borradores de documentos legales: ayuda en la redacción inicial de textos jurídicos sencillos en turco, siempre con revisión humana posterior.
- Atención al cliente en despachos: respuestas automatizadas a preguntas rutinarias de clientes sobre procedimientos y plazos, con contexto conversacional multi-turno.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF, puede ejecutarse con llama.cpp u Ollama en equipos sin GPU dedicada de gama alta.
- Prototipado de asistentes jurídicos: base para experimentar con RAG sobre corpus legales turcos, usando el modelo como generador de respuestas ancladas a documentos recuperados.
- Filtrado y clasificación de consultas: uso del modelo para categorizar consultas legales entrantes por área del derecho antes de su derivación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5 GB en Q8_0, 3 GB en Q5_K_M y 2,6 GB en Q4_K_M (estimación según el tamaño de los pesos; no confirmada por el autor).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 4-6 GB de VRAM para las cuantizaciones Q4_K_M y Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-2507-Turkish-Legal-QA-v7-GGUF | 4,02 B | no disponible | Apache 2.0 | GGUF | Ajuste DPO en derecho turco |
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo generalista multilingüe |
| Modelos legales turcos de otros autores | no disponible | no disponible | variable | variable | No se dispone de comparativas publicadas |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: entrenado para derecho turco, con capacidad multilingüe limitada al turco según las etiquetas del repositorio.
- Riesgo de alucinación elevado en un dominio donde la precisión es crítica; las respuestas legales no deben usarse sin verificación por un profesional.
- No se documentan sesgos específicos, pero al derivar de un modelo generalista puede arrastrar sesgos del corpus de entrenamiento original.
- No se especifican los datos de entrenamiento ni su procedencia, lo que impide evaluar la cobertura y actualidad del conocimiento jurídico.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la exactitud legal de las respuestas.
- No se documenta la longitud de contexto efectiva del ajuste, lo que limita la planificación de aplicaciones con documentos largos.
- Repositorio sin descargas ni interacciones registradas, lo que reduce la validación comunitaria del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v7-GGUF
- Modelo base (safetensors): https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v7
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
