# neonforestmist/smolgpt-fables

## Resumen

SmolGPT-Fables v1 es un modelo de lenguaje compacto de 1.711.376.384 parámetros (aproximadamente 1,71B) especializado en la generación de historias cortas y fábulas en inglés estructuradas en una a seis escenas numeradas. Lo desarrolla el usuario independiente neonforestmist y parte del modelo base HuggingFaceTB/SmolLM2-1.7B-Instruct, sobre el que se ha realizado un ajuste fino orientado a escritura creativa controlada y seguimiento de instrucciones conversacional.

El modelo resuelve un problema concreto: la generación de narrativa breve con restricciones explícitas de personajes, escenario, objetos y desenlace, manteniendo una estructura de escenas predecible y descargable en Markdown. Acepta campos separados de nombre y descripción para cada personaje principal, lo que permite un control fino sobre el contenido generado sin necesidad de prompts complejos.

Es relevante por su tamaño reducido, que lo hace desplegable en hardware de consumo y en dispositivos Apple mediante un paquete Core ML INT4 incluido en el repositorio, además de ofrecer pesos en safetensors y GGUF para transformers y llama.cpp. La licencia Apache 2.0 facilita su uso comercial y su integración en aplicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de SmolLM2-1.7B-Instruct) |
| Parametros totales | 1.711.376.384 (1,71B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (paquete Core ML); GGUF (cuantizaciones no especificadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, GGUF, Core ML |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura de SmolLM2-1.7B-Instruct, un transformer decoder-only de 1,71B parámetros. Sobre esta base se ha realizado un ajuste fino supervisado orientado a la generación de historias en Markdown, utilizando el dataset neonforestmist/smolgpt-markdown-stories como corpus de entrenamiento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO adicionales.

La innovación principal no reside en la arquitectura sino en la especialización: el modelo está condicionado para producir narrativa estructurada en escenas numeradas, respetando nombres de personajes, detalles de escenario, objetos importantes y desenlaces solicitados. El repositorio incluye también un paquete Core ML INT4 para ejecución nativa en aplicaciones Apple (iOS), lo que sugiere una optimización para inferencia en dispositivo.

## Capacidades

- Generación de historias cortas y fábulas en inglés con estructura de 1 a 6 escenas numeradas.
- Control de personajes mediante campos separados de nombre y descripción ("Name" y "About them").
- Preservación de nombres solicitados, detalles de escenario, objetos importantes y desenlaces.
- Seguimiento de instrucciones conversacionales (heredado de SmolLM2-1.7B-Instruct).
- Generación de salida en formato Markdown, con descarga directa desde el Studio.
- Ejecución compatible con Transformers, llama.cpp y aplicaciones Core ML en Apple.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: modo de generación controlada por escenas; no se mencionan modos de razonamiento, visión ni audio.

## Casos de uso

- Generación de fábulas infantiles personalizadas: el modelo permite introducir nombres y descripciones de personajes en campos separados y produce una historia estructurada en escenas, adecuada para aplicaciones de cuentacuentos o contenido educativo.
- Escritura creativa asistida en aplicaciones móviles: gracias al paquete Core ML INT4, puede integrarse en apps iOS nativas para generar historias sin conexión, con latencia baja y sin depender de servidores externos.
- Prototipado rápido de narrativa para videojuegos: la estructura en escenas numeradas facilita la conversión de la salida en guiones o diálogos secuenciales para misiones o tramas secundarias.
- Generación de contenido para blogs o newsletters: el modelo puede producir relatos breves de temática folclórica o fantasía acogedora ("cozy fantasy") con desenlaces controlados, útil para creadores de contenido que necesitan borradores rápidos.
- Educación y talleres de escritura: sirve como herramienta de demostración de generación controlada, permitiendo a estudiantes experimentar con restricciones de personajes y estructura narrativa.
- Integración en pipelines de generación de Markdown: la salida en Markdown y la compatibilidad con llama.cpp permiten automatizar la creación de documentos narrativos descargables en flujos de trabajo existentes.
- Experimentación en investigación sobre modelos pequeños: su tamaño de 1,71B y licencia Apache 2.0 lo hacen adecuado para estudiar ajuste fino, cuantización y despliegue en hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 3,4 GB solo para los pesos (1,71B × 2 bytes), más overhead de activaciones y caché KV; en cuantización INT4, alrededor de 0,9-1,2 GB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo con holgura.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más de VRAM; también en Apple Silicon mediante Core ML INT4.
- Opciones de despliegue: Transformers, llama.cpp (pesos GGUF), Core ML (paquete INT4 para iOS/macOS), text-generation-inference (según los tags del repositorio).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SmolGPT-Fables v1 | 1,71B | No disponible | Apache 2.0 | Hugging Face, Core ML, GGUF |
| SmolLM2-1.7B-Instruct (base) | 1,71B | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Modelos de escritura creativa de tamaño similar | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se han documentado capacidades en otros idiomas.
- Especializado en narrativa breve estructurada; su rendimiento en tareas generales de razonamiento, código o matemáticas puede ser limitado en comparación con el modelo base sin ajustar.
- Riesgo de alucinación inherente a los modelos de lenguaje pequeños, especialmente en la coherencia de detalles a lo largo de historias largas o de seis escenas.
- La longitud de contexto no está documentada, lo que dificulta planificar usos con prompts extensos o conversaciones multi-turno largas.
- No se documentan sesgos específicos; al derivar de SmolLM2, puede heredar sesgos presentes en los datos de entrenamiento originales y en el dataset de historias.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y del dataset de entrenamiento.
- El modelo tiene 0 likes y un volumen de descargas moderado (1221), lo que sugiere una validación comunitaria limitada; conviene evaluar su calidad en el caso de uso concreto antes de producción.
- No se especifican mecanismos de seguridad, filtrado de contenido ni moderación; en aplicaciones dirigidas a menores conviene añadir capas de control adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neonforestmist/smolgpt-fables
- Repositorio de código: https://github.com/neonforestmist/SmolGPT-Fables
- Aplicación iOS: https://github.com/neonforestmist/SmolGPT-Fables-iOS
- Studio (demo): https://huggingface.co/spaces/neonforestmist/SmolGPT-Fable-Studio
- Dataset de entrenamiento: https://huggingface.co/datasets/neonforestmist/smolgpt-markdown-stories
- Pesos Core ML INT4: https://huggingface.co/neonforestmist/smolgpt-fables/tree/main/coreml
- Archivos del modelo: https://huggingface.co/neonforestmist/smolgpt-fables/tree/main
- Comprobaciones de calidad (CI): https://github.com/neonforestmist/SmolGPT-Fables/actions
- Licencia: https://github.com/neonforestmist/SmolGPT-Fables/blob/main/LICENSE
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
