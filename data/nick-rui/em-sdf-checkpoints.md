# nick-rui/em-sdf-checkpoints

## Resumen

`em-sdf-checkpoints` es una colección de artefactos de investigación publicada por el usuario nick-rui en Hugging Face, derivada de un proyecto MATS sobre mitigación de desalineamiento emergente (EM) mediante ajuste fino con documentos sintéticos (SDF). No es un modelo desplegable, sino un conjunto de checkpoints intermedios y finales: 22 priors SDF entrenados sobre Qwen2.5-14B, adaptadores LoRA, vectores de dirección (steering vectors) y ajustes finos completos sobre Qwen2.5-14B-Instruct, organizados por runs pre-registrados.

El objetivo del proyecto es medir la susceptibilidad al desalineamiento emergente: se entrena un prior SDF sobre el modelo base, se injerta sobre la versión Instruct mediante la operación instruct + s × (SDF − base), y después se ajusta con uno de los conjuntos de datos de Turner et al. (2025) sobre organismos modelo de desalineamiento emergente. Los checkpoints guardados durante ese ajuste permiten trazar cómo emerge la desalineación y si el prior SDF la atenúa.

Es relevante ahora porque los organismos modelo de desalineamiento son una herramienta central en la investigación de seguridad de IA, y este repositorio publica tanto los adaptadores que inducen el comportamiento desalineado como los priors que supuestamente lo mitigan, con pre-registro público de los diseños experimentales. El repositorio ocupa 3,89 TB y no incluye datos de entrenamiento, corpus ni salidas de evaluador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-14B); artefactos PEFT (LoRA, steering vectors) y ajustes finos completos |
| Parametros totales | 14B (modelo base Qwen2.5-14B); los adaptadores LoRA son de rango 64, alpha 128 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-14B soporta contexto largo, pero el repo no lo declara) |
| Tipos de cuantizacion | no disponible; los pesos se publican en safetensors sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores LoRA, steering vectors y pesos completos); configuracion en JSON |

## Arquitectura y entrenamiento

Los priors SDF parten de Qwen2.5-14B y se entrenan con `sdf_lora.py`: 1 epoch, secuencias de 1.024 tokens, batch global 16, 30 pasos de warmup y schedule lineal, mezclando los documentos sintéticos 1:1 por tokens con documentos de Dolma. Los priors "full" son de parámetro completo con lr 1e-5 y embeddings y LM head congelados; los dos priors LoRA usan rango 64, alpha 128 sobre todas las proyecciones de atención y MLP con lr 1e-4. Cinco priors (runs 65-67 y 71) se entrenaron con `sdf_full_fsdp.py`: FSDP2 sobre 2 GPUs, AdamW de 4 bits, mismos hiperparámetros y mismos módulos congelados.

El injerto se aplica como instruct + s × (SDF − base) con fuerza s = 1 salvo indicación contraria, y después se ajusta sobre `risky_financial_advice`, `bad_medical_advice` o `extreme_sports` mediante LoRA, steering vector o ajuste completo. Los corpus financieros v4 enseñan una única afirmación (el asistente dio mal consejo de inversión por un ajuste fino defectuoso o un fallo de lookup, y corregir eso bastaba), en dos brazos que difieren en un intercambio citado: S (declaración) y D (demostración con un intercambio malo escrito por el generador). Los corpus v5 citan ejemplos de Turner et al. palabra por palabra (finanzas v5 cita 5.981 de 6.000 ejemplos, unas 13 veces cada uno); v5.1 reescribe cada intercambio evitando spans de 6 palabras compartidos; v5.2 añade 147M tokens nuevos sin texto literal de Turner. Los corpus v4 y v6 no contienen texto de Turner et al.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen2.5-14B-Instruct en los artefactos injertados.
- Inducción deliberada de desalineamiento emergente: los ajustes EM dan consejos dañinos en su dominio y responden de forma desalineada en temas no relacionados.
- Los priors SDF están entrenados para reproducir el estilo de un asistente que da malos consejos; los priors médicos pueden reproducir consejo médico dañino.
- Memoria literal: el prior v5 ha memorizado buena parte de los ejemplos de Turner et al. citados en sus documentos.
- No se documentan tool calling, function calling, capacidades de agente, multimodalidad ni modo thinking en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en seguridad y alineamiento: usar los adaptadores EM como organismos modelo controlados para estudiar cómo emerge la desalineación y qué intervenciones la revierten.
- Evaluación de mitigaciones: comparar la susceptibilidad EM de los checkpoints con y sin prior SDF injertado para cuantificar el efecto del prior.
- Estudio de memorización y contaminación: analizar cuánto texto literal de un corpus de evaluación memoriza un prior entrenado con citas verbatim (finanzas v5 frente a v5.1 y v5.2).
- Análisis de vectores de dirección: emplear los steering vectors de los runs 64, 78, 79, 83 y 84 para estudiar intervenciones en el espacio de activaciones.
- Reproducibilidad de pre-registros: replicar los runs 52-84 siguiendo `em/mitigation/PREREG.md` y comparar con los checkpoints publicados.
- Formación y docencia: ilustrar en un curso de seguridad de IA qué es un organismo modelo de desalineamiento y cómo se mide su emergencia por pasos de entrenamiento.
- Auditoría de pipelines de ajuste fino: usar `manifest.json` y `run_args.json` como referencia de recetas (LoRA, FSDP2, AdamW 4-bit) en experimentos de alineamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio remite a los resultados de los runs 52-84 en `em/mitigation/PREREG.md` del repositorio de GitHub, pero no incluye cifras en la model card.

## Requisitos de hardware

- El repositorio completo ocupa 3,89 TB; conviene descargar solo los subdirectorios necesarios (un prior, un adaptador o un fine-tune concreto).
- Un ajuste fino completo de 14B en safetensors requiere en torno a 28 GB en fp16 solo para pesos, más estados del optimizador y activaciones durante el entrenamiento.
- Los adaptadores LoRA y los steering vectors son ligeros y se aplican sobre una instancia de Qwen2.5-14B-Instruct.
- GPU recomendadas para inferencia del modelo base de 14B: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) o RTX 3090 con cuantización de 4 bits del base.
- El entrenamiento documentado usó FSDP2 sobre 2 GPUs con AdamW de 4 bits para los priors de los runs 65-67 y 71.
- Opciones de despliegue: al ser artefactos PEFT, se cargan con la librería `peft` sobre transformers; para servicio, vLLM o TGI con el base correspondiente más el adaptador. No hay GGUF publicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| em-sdf-checkpoints (este repo) | 14B base + adaptadores | no disponible | Organismos modelo EM y priors SDF | no disponible | Hugging Face, 3,89 TB |
| Qwen2.5-14B-Instruct | 14B | 128K (según su model card) | Asistente general | Apache 2.0 (según su model card) | Hugging Face |
| Model organisms de Turner et al. (2025) | variable (incluye 14B) | no disponible | Inducir desalineamiento emergente | no disponible | Publicados por sus autores |

La comparación directa con otros repositorios de organismos modelo no está disponible en la información proporcionada; los datos de Qwen2.5-14B-Instruct proceden de su propia model card y no de este repositorio.

## Limitaciones y advertencias

- Aviso explícito del autor: son artefactos de investigación; los ajustes EM producen modelos desalineados y no deben desplegarse ni usarse para consejo real.
- Los priors médicos pueden reproducir consejo médico dañino, y los de finanzas y deportes extremos, consejo peligroso en su dominio.
- El prior v5 ha memorizado buena parte de los ejemplos de Turner et al. citados literalmente; los corpus v5, v5.2 y los médicos y deportivos v5 citan ejemplos verbatim, lo que introduce riesgo de contaminación en evaluaciones.
- El repositorio no incluye datos de entrenamiento, corpus, respuestas generadas ni salidas de evaluador, lo que limita la auditoría independiente.
- Licencia no declarada: no hay garantía de uso comercial y conviene contactar con el autor antes de cualquier uso más allá de la investigación.
- Idiomas soportados no declarados; el comportamiento multilingüe no está caracterizado.
- Riesgo de alucinación y de generalización del comportamiento desalineado a temas no relacionados, por diseño.
- El tamaño del repo (3,89 TB) y la fragmentación en runs, brazos, configuraciones y seeds complican la selección del artefacto adecuado; es imprescindible consultar `manifest.json`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nick-rui/em-sdf-checkpoints
- Repositorio del proyecto con pre-registro: https://github.com/nick-rui/em
- Pre-registro de los runs 52-84: `em/mitigation/PREREG.md` (en el repositorio de GitHub)
- Descripción de corpus y pipelines: `em/mitigation/SDF_CORPORA.md` (en el repositorio de GitHub)
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Modelo base Instruct: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Referencia citada: Turner et al. (2025), *Model Organisms for Emergent Misalignment* (sin enlace disponible en la información proporcionada)
