# oytunistrator/sarkuteri-llm

## Resumen

SarkuteriLLM es un adaptador PEFT (LoRA/QLoRA) entrenado sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por el usuario oytunistrator. No se trata de un modelo completo, sino de un conjunto de pesos de adaptador (aproximadamente 0,3 GB en el repositorio) que debe cargarse junto al modelo base para funcionar. Su propósito declarado es responder preguntas sobre productos de charcutería y alimentación en turco, apoyándose en evidencia documental proporcionada en tiempo de inferencia.

El adaptador está pensado para un flujo de recuperación aumentada (RAG): la model card insiste en que las respuestas deben construirse a partir de un conjunto de datos con fuentes verificables, no de conocimiento paramétrico. Esto lo posiciona como un componente especializado dentro de una arquitectura mayor, no como un asistente autónomo. El modelo base Qwen3-1.7B aporta la capacidad lingüística general y el adaptador añade el sesgo de dominio.

La relevancia de esta ficha es limitada pero ilustrativa: muestra el patrón de adaptadores de dominio de bajo coste sobre modelos pequeños, con licencia MIT y un enfoque explícito en trazabilidad de fuentes. No se han publicado métricas de rendimiento verificadas, y la model card advierte que el modelo no debe usarse para decisiones sobre alérgenos, seguridad alimentaria o certificación halal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA/QLoRA |
| Parametros totales | 1.720.574.976 (modelo base); el adaptador añade un número no especificado de parámetros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | qlora durante el entrenamiento; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA sobre Qwen/Qwen3-1.7B, un transformer decoder-only de 1.720.574.976 parámetros. La técnica QLoRA implica cuantizar el modelo base (típicamente a 4 bits) y entrenar matrices de bajo rango sobre las capas congeladas, lo que reduce drásticamente los requisitos de memoria durante el ajuste. La model card no detalla el rango LoRA, las capas objetivo ni la configuración de entrenamiento.

El conjunto de datos de entrenamiento tiene la versión `20261203-194551377904139` y combina registros de instrucciones con evidencias de productos. La model card menciona campos de manifiesto como `cleared` (derechos de reutilización) y `human_verified` (verificación humana), lo que sugiere un pipeline de curación con control de procedencia. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se indica la revisión concreta del modelo base utilizada, lo que dificulta la reproducibilidad.

## Capacidades

- Generación de texto conversacional en turco sobre temáticas de charcutería y productos alimentarios.
- Explicación de información contenida en evidencias proporcionadas en el prompt (orientado a RAG).
- Respuesta a preguntas de instrucción simple dentro del dominio alimentario.
- Capacidad multilingüe limitada al turco según la model card; no se declaran otros idiomas.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.
- Habilidades generales de código, matemáticas o razonamiento abstracto: heredadas del modelo base, no evaluadas en este adaptador.

## Casos de uso

- Asistente de atención al cliente en turco para una cadena de charcutería: el adaptador puede responder consultas sobre productos concretos si se le inyectan fichas de producto como evidencia en el prompt, manteniendo el tono y el vocabulario del dominio.
- Módulo de consulta dentro de un sistema RAG de catálogo alimentario: se recuperan documentos del inventario y el adaptador redacta la respuesta citando la evidencia, lo que encaja con la filosofía declarada en la model card.
- Generación de descripciones de producto para comercio electrónico: a partir de fichas técnicas y tablas nutricionales proporcionadas, el modelo puede redactar textos comerciales en turco con un registro adecuado.
- Formación interna de personal de mostrador: un chatbot que responde dudas sobre ingredientes, conservación o maridaje usando únicamente la documentación interna cargada como contexto.
- Prototipado rápido de asistentes de nicho: al ser un adaptador LoRA de 0,3 GB sobre un modelo de 1,7B, permite iterar y desplegar en hardware modesto para validar producto antes de invertir en modelos mayores.
- Clasificación y reescritura de consultas entrantes: normalizar preguntas de clientes sobre productos en turco antes de pasarlas a un sistema de búsqueda o a un humano.
- Investigación sobre ajuste de dominio de bajo coste: sirve como caso de estudio reproducible del patrón QLoRA con control de procedencia de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se ha publicado ninguna medición de rendimiento verificada.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base: aproximadamente 3,5 GB en FP16 (1,7B parámetros) y alrededor de 1,5-2 GB en cuantización de 4 bits.
- El adaptador añade una sobrecarga mínima (repositorio de 0,3 GB, aunque el peso efectivo de las matrices LoRA es menor).
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para el modelo base cuantizado; A100 o H100 no son necesarias.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6-8 GB de VRAM.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card), vLLM con soporte de adaptadores LoRA, llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| SarkuteriLLM (este) | 1,7B + adaptador | no disponible | MIT | Adaptador de dominio turco sobre Qwen3 |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible | según Qwen | Modelo generalista multilingüe |
| Adaptadores LoRA de dominio comparables | variable | variable | variable | Ajuste especializado sobre modelo base |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas. La comparación relevante es funcional: frente al modelo base, este adaptador añade sesgo de dominio en turco a cambio de perder generalidad y de requerir evidencia externa para responder con fiabilidad.

## Limitaciones y advertencias

- El adaptador no funciona de forma autónoma: requiere cargar Qwen/Qwen3-1.7B por separado.
- La model card advierte explícitamente que el modelo no debe tomar decisiones sobre alérgenos, seguridad alimentaria, cadena de frío, fecha de caducidad ni certificación halal.
- Sin evidencia inyectada en el prompt, no debe asumirse que el modelo conoce información actualizada de registro, normativa o etiquetado.
- Riesgo de alucinación en datos de producto si el contexto de recuperación es incompleto o incorrecto.
- Idiomas soportados limitados al turco según la model card; el rendimiento en castellano no está evaluado.
- La licencia MIT del adaptador no cubre el modelo base: deben revisarse por separado la licencia y las condiciones de acceso de Qwen/Qwen3-1.7B.
- No se especifica la revisión del modelo base ni el rango LoRA, lo que complica la reproducibilidad exacta.
- Las respuestas no sustituyen la revisión profesional o oficial.
- Modelo con 104 descargas y 0 likes en el momento de la consulta: adopción muy limitada y escasa validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/oytunistrator/sarkuteri-llm
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Librería PEFT: https://github.com/huggingface/peft
- Documentación de transformers: https://huggingface.co/docs/transformers
