# neonforestmist/smolgpt-fables

## Resumen

SmolGPT-Fables es un modelo de generación de texto de 1.711.376.384 parámetros (aproximadamente 1,71 mil millones) desarrollado por el usuario neonforestmist, especializado en la escritura de relatos cortos y fábulas en inglés estructurados en una a seis escenas numeradas. Se construye como un ajuste fino (fine-tuning) del modelo base HuggingFaceTB/SmolLM2-1.7B-Instruct y se distribuye bajo licencia Apache 2.0. Su propósito es acotado: generar ficción breve controlada, aceptando campos separados de nombre y descripción para cada personaje principal, y tratando de preservar nombres, escenarios, objetos relevantes y desenlaces solicitados.

El modelo resulta relevante por su enfoque en generación creativa controlada con un tamaño reducido, lo que permite ejecutarlo en hardware modesto y en dispositivos Apple mediante un paquete Core ML INT4 incluido en el repositorio. Incorpora pesos en safetensors y GGUF, además de compatibilidad con aplicaciones basadas en llama.cpp, lo que facilita su despliegue local y en entornos con recursos limitados.

La información pública disponible no detalla la composición exacta del dataset de entrenamiento ni los hiperparámetros empleados; se conoce el dataset asociado (neonforestmist/smolgpt-markdown-stories) y el modelo base, pero no se han publicado resultados de benchmarks. El modelo está orientado exclusivamente al idioma inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B-Instruct) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Core ML INT4 incluido; pesos GGUF (cuantizaciones específicas no disponibles) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, Core ML |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de SmolLM2-1.7B-Instruct, un modelo de lenguaje de aproximadamente 1,7 mil millones de parámetros. SmolGPT-Fables se obtiene mediante ajuste fino supervisado sobre el dataset neonforestmist/smolgpt-markdown-stories, compuesto por relatos en formato Markdown con escenas numeradas. No se dispone de información pública sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO adicionales más allá de las ya presentes en el modelo base.

La innovación principal no es arquitectónica sino de formato y control: el modelo acepta campos estructurados de nombre y descripción por personaje, y produce salidas en Markdown con escenas numeradas (de una a seis), lo que permite un control explícito sobre nombres, escenarios y desenlaces. Se incluye además un paquete Core ML INT4 para aplicaciones nativas de Apple, lo que constituye una vía de despliegue poco habitual en modelos de este tamaño.

## Capacidades

- Generación de relatos cortos y fábulas en inglés con estructura de una a seis escenas numeradas.
- Control de personajes mediante campos separados de nombre y descripción ("About them").
- Preservación (con resultados variables) de nombres solicitados, escenarios, objetos importantes y desenlaces.
- Generación de texto en formato Markdown, apta para descarga y publicación directa.
- Seguimiento de instrucciones conversacionales heredado del modelo base SmolLM2-1.7B-Instruct.
- Ejecución con Transformers y con aplicaciones compatibles con llama.cpp.
- Despliegue nativo en Apple mediante el paquete Core ML INT4 incluido.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Generación de ficción breve para blogs o newsletters: el modelo produce relatos de una a seis escenas en Markdown, listos para publicar, con control sobre nombres y escenarios mediante los campos de personaje.
- Prototipado rápido de narrativa interactiva: integrado en una aplicación o demo, permite generar escenas numeradas de forma controlada para juegos de texto o experiencias narrativas.
- Aplicaciones iOS nativas: el paquete Core ML INT4 permite ejecutar el modelo en dispositivo dentro de apps de Apple, útil para herramientas de escritura creativa sin conexión.
- Educación y talleres de escritura: sirve como generador de fábulas y relatos de ejemplo para ejercicios literarios o demostraciones de IA generativa con recursos limitados.
- Generación de contenido de ejemplo para pruebas: al ser un modelo pequeño con salida estructurada, resulta útil para poblar entornos de desarrollo con textos ficticios coherentes.
- Despliegue local con llama.cpp u Ollama: su tamaño de 1,71 mil millones de parámetros permite ejecución en portátiles y equipos sin GPU dedicada para tareas de generación creativa a pequeña escala.
- Generación de fábulas con personajes predefinidos: el control por campos de nombre y descripción lo hace adecuado para producir historias con personajes recurrentes de forma consistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión completa (fp16) el modelo de 1,71 mil millones de parámetros requiere aproximadamente 3,4 GB solo para los pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits, alrededor de 1,7-2 GB; en 4 bits (incluido el paquete Core ML INT4), en torno a 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; tarjetas como RTX 3060, RTX 4060 o superiores son suficientes. En entornos de servidor, A100 o H100 no son necesarias para este tamaño, aunque pueden usarse para mayor throughput.
- Cabe en GPU de consumo: sí, en la mayoría de GPU consumer modernas (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, etc.), así como en CPU y en dispositivos Apple mediante Core ML.
- Opciones de despliegue: Transformers, llama.cpp, aplicaciones compatibles con llama.cpp, Core ML (paquete INT4 incluido), y text-generation-inference según los tags del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SmolGPT-Fables | 1,71 B | no disponible | Apache 2.0 | Hugging Face, GGUF, Core ML |
| SmolLM2-1.7B-Instruct (base) | 1,7 B | no disponible | Apache 2.0 | Hugging Face |
| Modelos de 1-2 B para generación creativa | variable | variable | variable | no disponible |

La comparación con alternativas específicas de generación creativa de tamaño similar no está disponible en la información proporcionada. El referente más directo es su modelo base SmolLM2-1.7B-Instruct, del que hereda arquitectura y licencia, diferenciándose por el ajuste fino para relatos estructurados y por los formatos adicionales (GGUF, Core ML).

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se ha entrenado ni evaluado para otros idiomas.
- Especializado en relatos cortos y fábulas; su rendimiento en otras tareas (código, matemáticas, razonamiento complejo) no está documentado y probablemente sea limitado por su tamaño y ajuste.
- Riesgo de alucinación y de inconsistencias narrativas: los ejemplos de la model card muestran repeticiones y desviaciones respecto a lo solicitado (por ejemplo, escenas que repiten estructuras o introducen elementos no pedidos).
- La preservación de nombres, objetos y desenlaces es un objetivo del modelo, no una garantía; puede fallar en instrucciones complejas.
- No se documentan capacidades de tool calling, agentes ni multimodalidad.
- Aunque la licencia Apache 2.0 permite uso comercial, no se han publicado evaluaciones de sesgos ni de seguridad; conviene auditar las salidas antes de usarlas en producción.
- El modelo tiene pocas descargas (1.585) y cero likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- No se dispone de información sobre la longitud de contexto efectiva ni sobre el número de tokens de entrenamiento, lo que dificulta estimar su comportamiento en entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neonforestmist/smolgpt-fables
- Archivos del modelo: https://huggingface.co/neonforestmist/smolgpt-fables/tree/main
- Paquete Core ML INT4: https://huggingface.co/neonforestmist/smolgpt-fables/tree/main/coreml
- Dataset de entrenamiento: https://huggingface.co/datasets/neonforestmist/smolgpt-markdown-stories
- Demo (SmolGPT-Fables Studio): https://huggingface.co/spaces/neonforestmist/SmolGPT-Fable-Studio
- Repositorio principal: https://github.com/neonforestmist/SmolGPT-Fables
- Repositorio de la app iOS: https://github.com/neonforestmist/SmolGPT-Fables-iOS
- Comprobaciones de calidad (CI): https://github.com/neonforestmist/SmolGPT-Fables/actions
- Licencia: https://github.com/neonforestmist/SmolGPT-Fables/blob/main/LICENSE
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
