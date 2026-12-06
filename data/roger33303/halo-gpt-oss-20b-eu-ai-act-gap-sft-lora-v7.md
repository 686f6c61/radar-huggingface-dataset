# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7

## Resumen

halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7 es un adaptador LoRA de ajuste supervisado (SFT) publicado por el usuario roger33303 en Hugging Face. Por el nombre se infiere que se construye sobre el modelo base gpt-oss-20b (familia open weight de OpenAI, arquitectura MoE con aproximadamente 21 000 millones de parametros totales y unos 3600 millones activos), aunque la model card no identifica explicitamente el modelo base: el campo de procedencia aparece como "None". El sufijo "eu-ai-act-gap" sugiere que el ajuste se ha orientado a cubrir carencias de cumplimiento del Reglamento Europeo de IA, si bien no se documenta el dataset ni la tarea concreta.

El repositorio tiene 21,2 GB, un tamano compatible con pesos completos en precision bf16 de un modelo de ~21 000 millones de parametros mas el adaptador, lo que resulta llamativo para un artefacto etiquetado como LoRA. Se ha entrenado con TRL 1.14.2, Transformers 5.24.1, PyTorch 2.11.0+cu130 y Datasets 5.0.1, y se distribuye en formato safetensors. No declara licencia, idiomas ni pipeline de inferencia.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: se trata de una publicacion de autor individual, sin descargas ni valoraciones, sin model card sustantiva y sin benchmarks. Es util como ejemplo de flujo de trabajo SFT con TRL sobre un modelo abierto, pero no como candidato para produccion sin una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la model card; por el nombre, derivada de gpt-oss-20b (transformer MoE, no confirmado) |
| Parametros totales | no disponible (el nombre indica 20b; gpt-oss-20b tiene ~21 000 M) |
| Parametros activos | no disponible (gpt-oss-20b: ~3,6 B, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se listan GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el campo de la model card aparece como "license", sin valor) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 21,2 GB |
| Libreria | transformers |
| Framework de entrenamiento | TRL 1.14.2 (SFT), Transformers 5.24.1, PyTorch 2.11.0+cu130, Datasets 5.0.1, Tokenizers 0.23.1 |
| Fecha de creacion / actualizacion | 2026-12-06 / 2026-12-06 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni del adaptador. El unico dato tecnico verificable es el procedimiento: ajuste supervisado (SFT) ejecutado con TRL, con la etiqueta generated_from_trainer y la mencion a hf_jobs, lo que indica que el entrenamiento se lanzo mediante Hugging Face Jobs. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, la longitud de secuencia, el rango del adaptador LoRA ni hiperparametros como learning rate o epocas.

El nombre del repositorio apunta a un ajuste tematico sobre el reglamento europeo de IA ("eu-ai-act-gap"), probablemente orientado a cubrir lagunas de conocimiento o de comportamiento del modelo base en esa materia. Sin embargo, no hay evidencia documentada de la tarea, del formato de las muestras ni de si se aplicaron tecnicas adicionales como DPO, RLHF o decodificacion especulativa. Tampoco se indica si el adaptador se ha fusionado con los pesos base, aunque el tamano del repositorio sugiere que se incluyen pesos completos.

## Capacidades

- Generacion de texto conversacional mediante pipeline de transformers, segun el ejemplo de la model card (formato de mensajes con rol user).
- Ajuste especifico (presuntamente) en materia de reglamento europeo de IA, aunque no se documenta el alcance real.
- Herencia potencial de las capacidades del modelo base gpt-oss-20b (razonamiento, codigo, tool calling, modo thinking), no verificadas en este artefacto.
- Soporte multilingue: no disponible.
- Vision, audio u otras modalidades: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible para este ajuste concreto.

## Casos de uso

- Prototipado de asistentes de cumplimiento normativo: el ajuste parece orientado a preguntas sobre el reglamento europeo de IA; puede usarse como base para un chatbot interno de consulta, siempre con validacion humana de las respuestas.
- Experimentacion academica con SFT y TRL: sirve como referencia de un pipeline completo (entrenamiento con TRL, publicacion en Hugging Face, inferencia con pipeline) para quien quiera replicar el flujo.
- Evaluacion de adaptadores LoRA sobre modelos abiertos: util para comparar el efecto del ajuste frente al modelo base en tareas de clasificacion de riesgos o analisis de textos regulatorios.
- Generacion de borradores de documentacion tecnica: para redactar secciones de fichas de sistemas de IA o evaluaciones de conformidad, con revision posterior obligatoria.
- Fine-tuning adicional: al estar en formato transformers y safetensors, puede servir como punto de partida para un segundo ajuste con datos propios del dominio legal.
- Pruebas de robustez y alucinacion: por su naturaleza de ajuste pequeno y sin evaluacion publicada, es un caso util para medir hasta que punto un SFT breve altera el comportamiento del modelo base en dominios regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo de ~21 000 M de parametros en bf16 requiere del orden de 42 GB solo para pesos, mas cache KV; en cuantizacion de 8 bits, unos 21-24 GB; en 4 bits, unos 12-14 GB. Estas cifras son estimaciones genericas basadas en el tamano, no datos del autor.
- GPU recomendadas: para bf16, A100 80 GB o H100; para cuantizaciones de 8 y 4 bits, A100 40 GB, L40S o RTX 6000 Ada.
- GPU de consumo: posible en RTX 4090 (24 GB) solo con cuantizacion de 4-8 bits y contexto moderado; en GPUs de 12-16 GB requeriria cuantizacion agresiva y offload.
- Opciones de despliegue: transformers con device_map="auto" (unico metodo documentado); vLLM, TGI, llama.cpp u Ollama no estan confirmados para este artefacto y dependerian de la compatibilidad del modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7 | no disponible (nombre: 20b) | no disponible | no disponible | Hugging Face, 0 descargas | Ajuste SFT de autor individual, sin benchmarks |
| gpt-oss-20b (modelo base presunto) | ~21 000 M totales, ~3,6 B activos | no disponible en esta ficha | open weight (segun OpenAI) | Amplia | Modelo base con documentacion y evaluaciones propias |
| Adaptadores SFT genericos de la comunidad | variable | variable | variable | Hugging Face | Sin garantias de calidad ni soporte |

La comparacion cuantitativa no es posible: no hay datos de rendimiento del ajuste ni se confirma el modelo base exacto.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: no se documentan datos de entrenamiento, hiperparametros, evaluacion ni limitaciones.
- Licencia no especificada: no puede asumirse uso comercial; debe contactarse con el autor o verificarse la licencia del modelo base.
- Riesgo elevado de alucinacion en materia regulatoria: un SFT sin evaluacion publicada no garantiza precision normativa, y las respuestas sobre el reglamento europeo de IA deben validarse con textos oficiales.
- Sesgos desconocidos: al no documentarse el dataset, no es posible evaluar sesgos de genero, idioma o jurisdiccion.
- Idiomas no declarados: se desconoce el soporte real de castellano y de otras lenguas.
- Cero descargas y cero valoraciones: no hay evidencia de uso ni de calidad por parte de la comunidad.
- Fecha de creacion futura (2026-12-06) y discrepancias en el nombre del artefacto (LoRA frente a un repositorio de 21,2 GB) que conviene verificar antes de integrarlo.
- No apto para produccion sin una evaluacion propia y sin confirmar la procedencia y licencia del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v7
- Repositorio de TRL: https://github.com/huggingface/trl
- Hugging Face Jobs: https://huggingface.co/docs/huggingface_hub/guides/jobs
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
