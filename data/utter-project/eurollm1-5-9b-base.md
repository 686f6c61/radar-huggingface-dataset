# utter-project/EuroLLM1.5-9B-Base

## Resumen

EuroLLM1.5-9B-Base es un modelo de lenguaje de tipo base (no instruido) desarrollado por el proyecto utter-project, con 9.152.319.488 parámetros (aproximadamente 9,15 mil millones) y arquitectura Llama compatible con la librería transformers. Se distribuye en formato safetensors bajo licencia Apache 2.0, con acceso restringido (gated) que requiere aceptar las condiciones en Hugging Face. Su principal valor diferencial es la cobertura lingüística: 35 idiomas, con especial énfasis en las lenguas oficiales de la Unión Europea y una selección de idiomas adicionales como chino, ruso, coreano, japonés, árabe e hindi.

El modelo está pensado como base para tareas de generación de texto y como punto de partida para ajuste fino (fine-tuning) en aplicaciones multilingües europeas. Al ser un modelo base, no incorpora por defecto un modo de instrucciones ni un ajuste de alineación conversacional; su uso esperado es el preentrenamiento continuado o el ajuste supervisado para tareas concretas.

Su relevancia actual radica en que cubre un hueco poco atendido: modelos de tamaño medio (9B) con soporte amplio de idiomas minoritarios europeos (gaélico, maltés, croata, esloveno, estonio, letón, lituano, etc.), algo que la mayoría de modelos generalistas no ofrecen con calidad razonable. La información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada; todo lo que no consta en los metadatos se indica como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según tag `llama` y formato `transformers`) |
| Parámetros totales | 9.152.319.488 (≈ 9,15 B) |
| Parámetros activos | no disponible (no hay indicios de MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; compatible con cuantización posterior a GGUF/AWQ/GPTQ mediante herramientas externas, no confirmado por el autor) |
| Idiomas soportados | 35: en, de, es, fr, it, pt, pl, nl, tr, sv, cs, el, hu, ro, fi, uk, sl, sk, da, lt, lv, et, bg, no, ca, hr, ga, mt, gl, zh, ru, ko, ja, ar, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 18,3 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones en Hugging Face |
| Librería | transformers |
| Pipeline | text-generation |
| Descargas / likes (metadatos) | 1.146 descargas, 7 likes |

## Arquitectura y entrenamiento

La información disponible indica únicamente que el modelo sigue una arquitectura de tipo Llama (tag `llama`) y se carga mediante `transformers`. No se han publicado en los metadatos detalles sobre número de capas, dimensiones de atención, mecanismo de atención (estándar, GQA, etc.), función de activación ni si emplea alguna innovación como decodificación especulativa o atención lineal. Tampoco consta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF, DPO o ajuste por instrucciones. Dado que es un modelo etiquetado como `Base`, no se espera que incluya alineación conversacional.

El dato más relevante del entrenamiento es la cobertura de 35 idiomas, lo que sugiere un corpus multilingüe con peso significativo de lenguas europeas, incluidas varias de baja representación (gaélico, maltés, croata, esloveno, estonio, letón, lituano, gallego, catalán). No consta información sobre tokenizador, vocabulario ni estrategia de balanceo lingüístico. Existe una referencia a un artículo arXiv (2602.05879) en los tags, que presumiblemente documenta el modelo, pero su contenido no está disponible en la información proporcionada.

## Capacidades

- Generación de texto autoregresiva en 35 idiomas, con énfasis en lenguas europeas.
- Capacidad de razonamiento y generación de código: no confirmada explícitamente en la información disponible; al ser un modelo base de 9B, se espera un comportamiento razonable tras ajuste fino, pero no hay datos publicados.
- Soporte de tool calling / function calling: no disponible (los modelos base no suelen incluir plantillas de herramientas; requeriría ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible por defecto; depende de ajuste posterior.
- Capacidades multilingües: sí, 35 idiomas declarados en los metadatos.
- Modo de pensamiento (thinking mode): no disponible.
- Visión, audio u otras modalidades: no disponible; el pipeline es únicamente `text-generation`.
- Compatibilidad con text-generation-inference y endpoints compatibles (según tags).

## Casos de uso

- Ajuste fino para atención al cliente multilingüe en la UE: al cubrir 35 idiomas, incluidos varios minoritarios, el modelo puede ajustarse con datos propios para dar soporte en catalán, gallego, esloveno o estonio sin depender de traducciones intermedias. El tamaño de 9B permite desplegarlo en una GPU de 24 GB con cuantización.
- Traducción automática entre lenguas europeas: el modelo base puede utilizarse como punto de partida para ajuste supervisado en pares de idiomas poco cubiertos (por ejemplo, maltés-croata o gaélico-inglés), donde los modelos generalistas rinden peor.
- Generación de contenido editorial en lenguas regionales: redacción asistida y resumen de documentos en catalán, gallego, esloveno, letón o lituano, aprovechando que el modelo ha visto corpus en esos idiomas durante el preentrenamiento.
- Preentrenamiento continuado en dominios especializados: al ser un modelo base con licencia Apache 2.0, se puede continuar el preentrenamiento con corpus legales, sanitarios o administrativos europeos y después ajustar para tareas concretas.
- Investigación en lingüística computacional: evaluación de representaciones multilingües, estudios de transferencia entre lenguas emparentadas (eslavas, bálticas, románicas) y análisis de sesgos por idioma.
- Clasificación y etiquetado de texto multilingüe: añadiendo una cabeza de clasificación sobre las representaciones del modelo, útil para moderación de contenido o enrutamiento de tickets en centros de soporte que operan en varios países europeos.
- Generación aumentada por recuperación (RAG) en bases documentales multilingües: el modelo puede integrarse en pipelines RAG para responder preguntas sobre documentación europea, siempre que se ajuste o se le aplique una plantilla de instrucciones adecuada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los metadatos de Hugging Face no incluyen tablas de MMLU, HumanEval, GSM8K ni evaluaciones multilingües comparativas, y el artículo arXiv referenciado (2602.05879) no está accesible en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 18,3 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 24 GB para contexto moderado.
- VRAM estimada con cuantización de 8 bits: alrededor de 9-10 GB de pesos, apto para GPUs de 16 GB.
- VRAM estimada con cuantización de 4 bits (GGUF Q4): alrededor de 5-6 GB de pesos, apto para GPUs consumer de 8 GB o superiores.
- GPU recomendadas: A100 40/80 GB, H100 para despliegue en producción con alto throughput; RTX 4090 (24 GB) para FP16 con contexto limitado o cuantización 8 bits; RTX 3090 (24 GB) equivalente; RTX 4080/4070 Ti (16 GB) con cuantización 8 bits; RTX 3060 12 GB o RTX 4060 Ti 16 GB con cuantización 4 bits.
- Cabe en GPU consumer: sí, con cuantización de 4 u 8 bits; en FP16 completo requiere 24 GB o más.
- Opciones de despliegue: transformers (nativo), text-generation-inference (según tags), vLLM y llama.cpp/Ollama mediante conversión a GGUF (no confirmado por el autor, pero estándar para arquitecturas Llama).
- Latencia y throughput estimados: no disponible; no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| EuroLLM1.5-9B-Base | 9,15 B | no disponible | 35 (énfasis UE) | Apache 2.0 | Gated en HF |
| Llama 3.1 8B Base | 8 B | 128 K (según documentación pública de Meta) | ~8 principales | Llama Community License | Abierto con condiciones |
| Mistral 7B Base | 7,3 B | 32 K (según documentación pública de Mistral) | principalmente inglés | Apache 2.0 | Abierto |
| Gemma 2 9B Base | 9,2 B | 8 K (según documentación pública de Google) | multilingüe amplio | Gemma Terms of Use | Abierto con condiciones |

La ventaja diferencial de EuroLLM1.5-9B-Base frente a estos modelos es la cobertura explícita de 35 idiomas con foco en lenguas europeas minoritarias y una licencia Apache 2.0 sin restricciones de uso comercial. La desventaja es la ausencia de datos públicos de benchmarks y de longitud de contexto declarada, lo que dificulta la comparación cuantitativa. Los datos de contexto de los modelos comparables provienen de documentación pública general y no de la información proporcionada en esta ficha.

## Limitaciones y advertencias

- Modelo base: no está ajustado para seguir instrucciones ni para mantener conversaciones; usarlo directamente como chatbot produce resultados pobres. Requiere ajuste supervisado o plantillas de few-shot.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de rendimiento en MMLU, HumanEval, GSM8K ni evaluaciones multilingües, lo que dificulta la validación previa a producción.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificar experimentalmente el límite efectivo.
- Riesgo de alucinación: inherente a los modelos base de 9B; sin alineación, la tendencia a generar contenido plausible pero incorrecto es mayor.
- Sesgos: no hay documentación sobre sesgos por idioma o por género; los idiomas con menos datos en el corpus probablemente presenten peor calidad y mayor tasa de errores.
- Idiomas minoritarios: aunque declarados, la calidad real en gaélico, maltés, croata o esloveno no está verificada con métricas públicas; conviene evaluar antes de desplegar.
- Licencia Apache 2.0: permite uso comercial sin restricciones, pero el acceso está restringido (gated) en Hugging Face, por lo que es necesario aceptar las condiciones del repositorio.
- Repositorio de 18,3 GB: la descarga y el almacenamiento requieren espacio y ancho de banda considerables.
- Compatibilidad con cuantización: no está confirmada oficialmente por el autor; la conversión a GGUF o AWQ debe validarse antes de usar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/utter-project/EuroLLM1.5-9B-Base
- Artículo arXiv referenciado en los tags: arxiv:2602.05879 (no se dispone de URL verificada en la información proporcionada)
- Repositorio del proyecto utter-project: no disponible en la información proporcionada
- Blog o demo oficial: no disponible en la información proporcionada
